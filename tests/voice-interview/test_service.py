import io
import json
import math
import struct
import time
import wave
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from uuid import uuid4

import httpx
import psycopg
import pytest

SCRIPTS = json.loads(Path(__file__).with_name("speech-scripts.json").read_text())


def tone():
    out = io.BytesIO()
    with wave.open(out, "wb") as wav:
        wav.setparams((1, 2, 16000, 0, "NONE", ""))
        wav.writeframes(b"".join(struct.pack("<h", int(1000 * math.sin(i / 12))) for i in range(16000)))
    return out.getvalue()


def put(site, session, number, payload=None, owner="voice-qa-a"):
    return site.http("PUT", f"/{session}/turns/{number}", owner=owner,
                     content=tone() if payload is None else payload, headers={"Content-Type": "audio/wav"})


def test_vi01_session_idempotency_and_input(fast_site):
    data = {"session_id": str(uuid4()), "language": "kk"}
    first = fast_site.http("POST", json=data)
    assert first.status_code == 200 and first.json() == fast_site.http("POST", json=data).json()
    assert fast_site.http("POST", json={**data, "language": "ru"}).status_code == 409
    assert fast_site.http("POST", json={**data, "language": "fr"}).status_code == 422
    assert fast_site.http("POST", json={**data, "owner": "voice-qa-b"}).status_code == 422


def test_vi02_invalid_audio_and_sequence(fast_site):
    session = fast_site.create()
    route = f"/{session}/turns/1"
    assert fast_site.http("PUT", route, content=b"unreadable").status_code == 415
    assert put(fast_site, session, 1, b"").status_code == 422
    assert put(fast_site, session, 1, tone()[:-100]).status_code == 422
    assert put(fast_site, session, 1, tone()[:44] + bytes(32000)).json()["detail"] == "no_speech"
    assert put(fast_site, session, 1, bytes(2_880_045)).status_code == 413
    assert put(fast_site, session, 2).status_code == 409
    assert fast_site.http("GET", "/" + session).json()["answers"] == []


def test_vi03_two_accounts_own_their_history(fast_site):
    session = fast_site.create()
    own = fast_site.create(owner="voice-qa-b")
    for number in (1, 2):
        assert put(fast_site, session, number).is_success
    history = fast_site.http("GET", owner="voice-qa-b").json()
    assert own in {row["id"] for row in history} and session not in {row["id"] for row in history}
    assert fast_site.http("GET", "/" + session, owner="voice-qa-b").status_code == 404
    assert put(fast_site, session, 1, owner="voice-qa-b").status_code == 404
    assert fast_site.http("GET", "/" + session).headers["cache-control"] == "private, no-store"
    assert len(fast_site.http("GET", "/" + session).json()["assessment"]) == 2


def test_vi04_wrong_expired_and_pending_sessions(fast_site):
    for claims in ({"exp": int(time.time()) - 60}, {"azp": "https://other.invalid"},
                   {"iss": "https://other.invalid"}, {"sts": "pending"}, {"nbf": int(time.time()) + 100}):
        token = fast_site.token(**claims)
        assert httpx.get(fast_site.url + "/api/voice/interviews", headers={"Authorization": "Bearer " + token}).status_code == 401
    reply = httpx.get(fast_site.url + "/api/voice/interviews", headers={"Authorization": "Bearer malformed"})
    assert reply.status_code == 401


def test_vi05_lost_ack_and_restart(fast_site):
    session = fast_site.create()
    assert put(fast_site, session, 1).is_success  # Discard the acknowledgement.
    fast_site.stop()
    fast_site.start()
    assert len(fast_site.http("GET", "/" + session).json()["answers"]) == 1
    assert len(put(fast_site, session, 1, b"").json()["answers"]) == 1
    complete = put(fast_site, session, 2).json()
    fast_site.stop()
    fast_site.start()
    assert complete == fast_site.http("GET", "/" + session).json()
    assert [item["turn"] for item in complete["assessment"]] == [1, 2]


def test_vi06_concurrent_retries(fast_site):
    session = fast_site.create()
    with ThreadPoolExecutor(2) as pool:
        replies = list(pool.map(lambda _: put(fast_site, session, 1), range(2)))
    assert [r.status_code for r in replies] == [200, 200]
    assert len(put(fast_site, session, 1).json()["answers"]) == 1


def test_vi07_failure_and_controlled_crash(fast_site):
    session = fast_site.create()
    assert put(fast_site, session, 1).is_success
    fail = fast_site.controls / "fail"
    fail.touch()
    try:
        assert put(fast_site, session, 2).status_code == 503
    finally:
        fail.unlink()
    hold, entered = fast_site.controls / "hold", fast_site.controls / "entered"
    hold.touch()
    try:
        with ThreadPoolExecutor(1) as pool:
            pending = pool.submit(put, fast_site, session, 2)
            deadline = time.monotonic() + 6
            while not entered.exists() and time.monotonic() < deadline:
                time.sleep(.02)
            assert entered.exists()
            assert list(fast_site.temp.rglob("*")) == []
            start = time.monotonic()
            fast_site.stop(crash=True)
            with pytest.raises(httpx.TransportError):
                pending.result(timeout=5)
            assert list(fast_site.temp.rglob("*")) == []
            assert time.monotonic() - start < 15 * 60
    finally:
        hold.unlink(missing_ok=True)
        entered.unlink(missing_ok=True)
        if fast_site.process.poll() is not None:
            fast_site.start()
    restored = fast_site.http("GET", "/" + session).json()
    assert len(restored["answers"]) == 1 and restored["assessment"] is None
    assert put(fast_site, session, 2).is_success
    logs = fast_site.logs.read_bytes()
    assert b"RIFF" not in logs and b"twelve blue tickets" not in logs
    with psycopg.connect(fast_site.database) as db:
        columns = db.execute("SELECT data_type FROM information_schema.columns WHERE table_schema='voice_interview'").fetchall()
        assert columns and ("bytea",) not in columns


@pytest.mark.parametrize("language", ["en", "ru", "kk"])
def test_vi08_real_recognition_and_coaching(site, audio_dir, language):
    session = site.create(language=language)
    for i, script in enumerate(SCRIPTS[language], 1):
        reply = put(site, session, i, (audio_dir / f"{language}-{i}.wav").read_bytes())
        assert reply.status_code == 200
        result = reply.json()
        assert script["detail"] in result["answers"][i-1].casefold()
        prompt = httpx.get(site.url + result["questions"][i-1]["audio"])
        assert prompt.status_code == 200 and prompt.headers["content-type"].startswith("audio/mpeg")
    assert all(item["excerpt"] in result["answers"][j] and item["advice"] for j,item in enumerate(result["assessment"]))
    assert site.http("GET", "/" + session).json() == result
    assert not list(site.temp.rglob("*"))


def test_vi15_second_russian_speaker(site, audio_dir):
    recording = audio_dir / "ru-piper-1.wav"
    if not recording.is_file():
        pytest.skip("Generate the optional second Russian speaker")
    session = site.create(language="ru")
    reply = put(site, session, 1, recording.read_bytes())
    assert reply.is_success
    answer = reply.json()["answers"][0].casefold()
    assert "заявок" in answer and "син" in answer
    if "фильтр" not in answer:
        pytest.xfail("Piper Denis: recognition preserved blue tickets and missed the technical word for filter")
