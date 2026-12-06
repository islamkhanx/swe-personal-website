import os
from concurrent.futures import ThreadPoolExecutor
from uuid import uuid4

import pytest
from pydantic import ValidationError

from backend.video_generation.migrate import migrate
from backend.video_generation.models import Edit, Scene, Storyboard, Submission
from backend.video_generation.provider import generate_with_openai
from backend.video_generation.standalone import create_app
from backend.video_generation.store import Boards
from backend.video_generation.worker import process
from conftest import SAMPLES, fixture_generator, sample_story

API = "/api/video/storyboards"


def payload(locale="en"):
    return {"submission_id": str(uuid4()), "language": locale, "note": SAMPLES["input"][locale]}


@pytest.mark.parametrize("locale", ["kk", "ru", "en"])
def test_sb01_sdk_contract_creation_edit_and_saved_result(setup, account, locale):
    original = payload(locale)
    res = setup.api.post(API, json=original, headers=account.headers)
    assert res.status_code == 202 and res.headers["Cache-Control"] == "private, no-store"
    board_id = res.json()["id"]
    process(setup.store, board_id, fixture_generator)
    board = setup.api.get(f"{API}/{board_id}", headers=account.headers).json()
    assert board["status"] == "ready" and board["language"] == locale
    assert board["scenes"] == sample_story(locale)["scenes"]
    scene = {**board["scenes"][1], "visual": SAMPLES["editExample"][locale]}
    edited = setup.api.put(f"{API}/{board_id}/scenes/2", headers=account.headers,
                           json={"revision": 1, "scene": scene})
    assert edited.status_code == 200 and edited.json()["revision"] == 2
    # Construct a fresh app and data-access object against the same database.
    from fastapi.testclient import TestClient
    with TestClient(create_app(get_boards=lambda: Boards(setup.dsn, setup.store.enqueue))) as reopened:
        assert reopened.get(f"{API}/{board_id}", headers=account.headers).json()["scenes"][1] == scene


def test_sb02_concurrent_replays_same_job_and_one_queue_record(setup, account):
    sub = Submission(**payload())
    with ThreadPoolExecutor(max_workers=3) as pool:
        results = list(pool.map(lambda _: setup.store.create(account.id, sub), range(3)))
    ids = {str(r["id"]) for r in results}
    assert len(ids) == 1
    board_id = ids.pop()
    with setup.store.connection() as conn:
        count = conn.execute("SELECT count(*) AS n FROM procrastinate_jobs WHERE args->>'board_id' = %s",
                             (board_id,)).fetchone()["n"]
    assert count == 1
    process(setup.store, board_id, fixture_generator)
    replay = setup.store.create(account.id, sub)
    assert str(replay["id"]) == board_id and replay["revision"] == 1
    assert len(setup.store.list(account.id)) == 1


def test_sb03_submission_id_with_different_note_is_conflict(setup, account):
    body = payload()
    setup.api.post(API, json=body, headers=account.headers).raise_for_status()
    res = setup.api.post(API, json={**body, "note": "Different"}, headers=account.headers)
    assert (res.status_code, res.json()["detail"]) == (409, "submission_conflict")


def test_sb04_atomic_enqueue_rollback(setup, account):
    def fail(conn, board_id):
        raise RuntimeError("fixture queue error")
    with pytest.raises(RuntimeError):
        Boards(setup.dsn, fail).create(account.id, Submission(**payload()))
    assert setup.store.list(account.id) == []


def test_sb05_replacement_attempt_rejects_late_success_or_failure(setup, account):
    sub = Submission(**payload())
    job = setup.store.create(account.id, sub)
    old = setup.store.claim(job["id"])
    assert setup.store.create(account.id, sub)["status"] == "running"
    fresh = setup.store.claim(job["id"])
    result = Storyboard(**sample_story("en"))
    assert not setup.store.finish(job["id"], old["attempt"], result)
    assert setup.store.finish(job["id"], fresh["attempt"], result)
    assert not setup.store.finish(job["id"], old["attempt"], None)
    assert setup.store.claim(job["id"]) is None


def test_sb06_failed_provider_can_retry_same_job_without_duplicate(setup, account):
    board_id = setup.store.create(account.id, Submission(**payload()))["id"]
    def refuse(*args):
        raise ValueError("private provider error")
    process(setup.store, board_id, refuse)
    failed = setup.api.get(f"{API}/{board_id}", headers=account.headers)
    assert failed.json()["status"] == "failed" and "private provider error" not in failed.text
    for _ in range(2):
        assert setup.api.post(f"{API}/{board_id}/retry", headers=account.headers).json()["status"] == "queued"
    process(setup.store, board_id, fixture_generator)
    assert setup.store.get(account.id, board_id)["status"] == "ready"
    assert len(setup.store.list(account.id)) == 1


def test_sb07_stale_edit_returns_conflict_preserving_newer_scene(setup, account):
    board_id = setup.store.create(account.id, Submission(**payload()))["id"]
    process(setup.store, board_id, fixture_generator)
    scene = sample_story("en")["scenes"][0]
    url = f"{API}/{board_id}/scenes/1"
    saved = setup.api.put(url, headers=account.headers, json={"scene": {**scene, "title": "Amber"}, "revision": 1})
    stale = setup.api.put(url, headers=account.headers, json={"scene": {**scene, "title": "Purple"}, "revision": 1})
    assert saved.is_success and stale.status_code == 409
    assert setup.store.get(account.id, board_id)["scenes"][0]["title"] == "Amber"


def test_sb08_account_boundaries_on_history_detail_edit_and_retry(setup, account):
    board_id = setup.store.create(account.id, Submission(**payload()))["id"]
    other = {"Authorization": "Bearer " + setup.token("other-" + str(uuid4()))}
    assert setup.api.get(API, headers=other).json() == []
    private = f"{API}/{board_id}"
    edit = {"revision": 1, "scene": sample_story("en")["scenes"][0]}
    for res in (setup.api.get(private, headers=other), setup.api.post(private + "/retry", headers=other),
                setup.api.put(private + "/scenes/2", headers=other, json=edit)):
        assert res.status_code == 404 and res.headers["cache-control"] == "private, no-store"


@pytest.mark.parametrize("body", [{"note": "  "}, {"language": "fr"}, {"note": "x" * 8001}, {"submission_id": "bad"}])
def test_sb09_invalid_inputs_cannot_enqueue(setup, account, body):
    res = setup.api.post(API, headers=account.headers, json={**payload(), **body})
    assert res.status_code == 422 and res.json() == {"detail": "invalid_input"}
    assert setup.store.list(account.id) == []


def test_sb10_guest_expired_or_wrong_origin_token_cannot_create(setup, account):
    for token in ("", "bad", setup.token(account.id, exp=2), setup.token(account.id, azp="https://other.invalid")):
        res = setup.api.post(API, json=payload(), headers={"Authorization": "Bearer " + token})
        assert res.status_code == 401
    assert setup.store.list(account.id) == []


def test_sb11_invalid_scene_and_provider_output_rejected():
    scene = sample_story("en")["scenes"][0]
    for change in ({"seconds": 0}, {"seconds": 61}, {"visual": " "}, {"title": "x" * 101}, {"seconds": "10"}):
        with pytest.raises(ValidationError):
            Scene(**{**scene, **change})
    with pytest.raises(ValidationError):
        Storyboard(scenes=[])
    with pytest.raises(ValidationError):
        Edit(revision=0, scene=scene)


def test_sb12_idempotent_database_setup(setup, account):
    board = setup.store.create(account.id, Submission(**payload()))
    migrate(setup.dsn)
    assert setup.store.get(account.id, board["id"])["note"] == SAMPLES["input"]["en"]


@pytest.mark.skipif(not (os.getenv("OPENAI_API_KEY") and os.getenv("STORYBOARD_LIVE_OPENAI") == "1"),
                    reason="Live provider sample requires OPENAI_API_KEY and STORYBOARD_LIVE_OPENAI=1")
@pytest.mark.parametrize("locale", ["kk","ru","en"])
def test_sb13_live_provider_on_approved_sample(locale):
    board = generate_with_openai(SAMPLES["input"][locale], locale)
    words = {"kk": ("кітап",), "ru": ("книг", "библиот"), "en": ("book", "library")}[locale]
    text = " ".join(s.title + " " + s.visual + " " + s.narration for s in board.scenes).lower()
    assert len(board.scenes) == 3 and any(w in text for w in words)
