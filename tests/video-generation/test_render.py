import json
import math
import struct
import subprocess
from uuid import uuid4

import httpx
import pytest
from fastapi import FastAPI, HTTPException, Request
from fastapi.testclient import TestClient
from openai import OpenAI
from PIL import Image, ImageChops, ImageStat

from backend.video_generation import render
from backend.video_generation.api import build_router
from backend.video_generation.store import MissingBoard


@pytest.fixture
def studio():
    board = {
        "id": uuid4(), "status": "ready", "revision": 2,
        "scenes": [
            {"title": "Phase one", "visual": "Show a timeline.", "narration": "The first scene has an edited line.", "seconds": 1},
            {"title": "Сравнение", "visual": "Сравните результаты.", "narration": "Вторая сцена содержит сравнение.", "seconds": 1},
            {"title": "Қорытынды", "visual": "Келесі қадамдарды көрсет.", "narration": "Үшінші көріністің соңғы сөзі.", "seconds": 2},
        ],
    }

    def require_owner(request: Request):
        owner = request.headers.get("x-test-owner")
        if not owner:
            raise HTTPException(401)
        return owner

    class SavedBoards:
        def get(self, owner, board_id):
            if owner != "creator" or board_id != board["id"]:
                raise MissingBoard
            return board

    app = FastAPI()
    app.include_router(build_router(require_owner, get_boards=SavedBoards))
    with TestClient(app) as client:
        yield client, board, f"/api/video/storyboards/{board['id']}/video"


def test_video_saved_revision_plays_in_order_with_audio_and_captions(studio, tmp_path, monkeypatch):
    client, board, url = studio
    # The first spoken line runs longer than its estimate. Do not cut it off.
    tone = b"".join(struct.pack("<h", round(5000 * math.sin(i * 2*math.pi / 48))) for i in range(48))
    monkeypatch.setattr(render, "narrate", lambda scene: tone * (625 if scene == board["scenes"][0] else 500))
    result = client.post(url, params={"revision": 2}, headers={"x-test-owner": "creator"})
    assert result.status_code == 200
    assert result.headers["content-type"] == "video/mp4"
    assert result.headers["cache-control"] == "private, no-store"
    assert result.headers["x-scene-durations"] == "1.250000,1.000000,2.000000"
    movie = tmp_path / "review.mp4"
    movie.write_bytes(result.content)
    probe = json.loads(subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_streams", "-of", "json", movie]
    ))
    tracks = {s["codec_name"]: s for s in probe["streams"]}
    assert set(tracks) == {"h264", "aac", "mov_text"}
    assert 4.25 <= float(tracks["h264"]["duration"]) <= 4.32
    assert float(tracks["aac"]["duration"]) == pytest.approx(4.25, abs=0.02)
    text = subprocess.check_output(["ffmpeg", "-loglevel", "error", "-i", movie, "-map", "0:s", "-f", "srt", "-"]).decode()
    assert [text.index(s["narration"]) for s in board["scenes"]] == sorted(text.index(s["narration"]) for s in board["scenes"])

    # Compare the actual decoded frames with the slides built from the saved
    # revision. This also verifies that each scene appears in the right order.
    subprocess.run(["ffmpeg", "-loglevel", "error", "-i", movie, "-map", "0:v", "-fps_mode", "passthrough",
                    str(tmp_path / "decoded-%d.png")], check=True)
    for i, scene in enumerate(board["scenes"]):
        path = tmp_path / "source.png"
        render.slide(scene, i, len(board["scenes"]), path)
        with Image.open(path) as source, Image.open(tmp_path / f"decoded-{i+1}.png") as decoded:
            difference = ImageStat.Stat(ImageChops.difference(source, decoded.convert("RGB")))
            assert max(difference.mean) < 5


def test_video_rejects_guests_other_owners_stale_and_unfinished_boards(studio, monkeypatch):
    client, board, url = studio
    monkeypatch.setattr(render, "narrate", lambda scene: pytest.fail("Speech called for inaccessible board"))
    cases = [({}, 2, 401), ({"x-test-owner": "other"}, 2, 404), ({"x-test-owner": "creator"}, 1, 409)]
    for headers, revision, status in cases:
        result = client.post(url, params={"revision": revision}, headers=headers)
        assert result.status_code == status
        assert result.headers["cache-control"] == "private, no-store"
    board["status"] = "running"
    assert client.post(url, params={"revision": 2}, headers={"x-test-owner": "creator"}).status_code == 409


def test_video_failure_releases_slot_and_cleans_up(studio, monkeypatch, tmp_path):
    client, _, url = studio
    monkeypatch.setattr("tempfile.tempdir", str(tmp_path))
    def failed_speech(scene):
        raise render.RenderFailed("private content in exception")
    monkeypatch.setattr(render, "narrate", failed_speech)
    for _ in range(2):
        res = client.post(url, params={"revision": 2}, headers={"x-test-owner": "creator"})
        assert res.status_code == 503 and res.json() == {"detail": "render_unavailable"}
    assert not list(tmp_path.iterdir())
    with render.RENDER_SLOT:
        busy = client.post(url, params={"revision": 2}, headers={"x-test-owner": "creator"})
        assert busy.status_code == 429 and busy.headers["retry-after"] == "5"


def test_tts_uses_only_saved_narration_and_returns_pcm(monkeypatch):
    sample = b"\x11\x22" * 24
    def response(request):
        assert request.url.path == "/v1/audio/speech"
        body = json.loads(request.content)
        assert body == {"model": "gpt-4o-mini-tts", "voice": "alloy", "input": "Сәлем", "response_format": "pcm"}
        return httpx.Response(200, content=sample)
    monkeypatch.delenv("STORYBOARD_TTS_MODEL", raising=False)
    monkeypatch.setattr(render, "OpenAI", lambda **kw: OpenAI(api_key="fixture", **kw,
                        http_client=httpx.Client(transport=httpx.MockTransport(response))))
    assert render.narrate({"narration": "Сәлем", "visual": "Private direction"}) == sample
