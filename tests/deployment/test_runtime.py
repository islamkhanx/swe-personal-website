"""Run this integration check in its own pytest process against an empty test database."""
import io
import json
import os
import time
import wave
from uuid import uuid4

import httpx
import jwt
import pytest
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric import rsa
from fastapi.testclient import TestClient
from openai import OpenAI


def test_shared_api_worker_and_transcription(monkeypatch):
    dsn = os.getenv("RELEASE_TEST_DATABASE_URL")
    if not dsn:
        pytest.skip("Supply a disposable RELEASE_TEST_DATABASE_URL")
    origin, issuer = "https://site.example.test", "https://identity.example.test"
    key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
    reader_goal = {"en": "Fixture goal", "ru": "Тестовая цель", "kk": "Сынақ мақсаты"}
    monkeypatch.setenv("PROFILE_READER_CONTENT_JSON", json.dumps({"goals": [{"text": reader_goal}], "work": []}))
    monkeypatch.delenv("PROFILE_DETAILS_FILE", raising=False)
    monkeypatch.setenv("DATABASE_URL", dsn)
    monkeypatch.setenv("CLERK_AUTHORIZED_PARTIES", origin)
    monkeypatch.setenv("CLERK_ISSUER", issuer)
    monkeypatch.setenv("MCP_PUBLIC_ORIGIN", "https://api.example.test")
    monkeypatch.setenv("CLERK_JWT_KEY", key.public_key().public_bytes(
        serialization.Encoding.PEM, serialization.PublicFormat.SubjectPublicKeyInfo).decode())

    from backend.app import app
    from backend.video_generation import provider
    from backend.voice_interview import openai_speech

    calls = []
    def provider_reply(request):
        calls.append(request.url.path)
        if request.url.path == "/v1/audio/transcriptions":
            assert b"RIFF" in request.content and b"answer.wav" in request.content
            return httpx.Response(200, json={"text": "I measured the change."})
        assert request.url.path == "/v1/responses"
        prompt = json.loads(request.content)
        assert prompt["store"] is False and prompt["input"] == "Three views of a library."
        scenes = [{"title": str(i), "visual": "A book", "narration": "Reading"} for i in range(3)]
        return httpx.Response(200, json={
            "id": "resp_test", "object": "response", "created_at": 1, "model": "fixture", "status": "completed",
            "output": [{"id": "msg_test", "type": "message", "role": "assistant", "status": "completed",
                        "content": [{"type": "output_text", "text": json.dumps({"scenes": scenes}), "annotations": []}]}],
        })

    def client(**options):
        return OpenAI(api_key="local-test", http_client=httpx.Client(transport=httpx.MockTransport(provider_reply)),
                      **options)

    monkeypatch.setattr(provider, "OpenAI", client)
    monkeypatch.setattr(openai_speech, "OpenAI", client)
    def identity(subject):
        now = int(time.time())
        token = jwt.encode({"sub": subject, "sid": "local-session", "azp": origin, "iss": issuer,
                            "nbf": now - 1, "exp": now + 120}, key, algorithm="RS256")
        return {"Authorization": "Bearer " + token, "Origin": origin}

    owner, other = identity(str(uuid4())), identity(str(uuid4()))
    with TestClient(app, base_url="https://api.example.test") as api:
        metadata = api.get("/.well-known/oauth-protected-resource/mcp").json()
        assert metadata["resource"] == "https://api.example.test/mcp"
        assert metadata["authorization_servers"] == [issuer]
        assert api.get("/mcp").status_code == 401
        for _ in range(50):
            readiness = api.get("/healthz")
            if readiness.is_success:
                break
            time.sleep(.1)
        assert readiness.json()["status"] == "ok"
        for path in ["/api/profile/en/details", "/api/video/storyboards", "/api/voice/interviews"]:
            guest = api.get(path, headers={"Origin": origin})
            assert guest.status_code == 401 and "no-store" in guest.headers["Cache-Control"]
            assert guest.headers["Access-Control-Allow-Origin"] == origin
        for reader in (owner, other):
            assert api.get("/api/profile/kk/details", headers=reader).json() == {
                "background": None, "futurePlans": None, "goals": [reader_goal["kk"]], "work": [],
            }
        root = "/api/video/storyboards"
        submission = {"submission_id": str(uuid4()), "note": "Three views of a library.", "language": "en"}
        created = api.post(root, headers=owner, json=submission)
        assert created.status_code == 202, created.text
        board_url = root + "/" + created.json()["id"]
        for _ in range(100):
            board = api.get(board_url, headers=owner).json()
            if board["status"] in ("ready", "failed"):
                break
            time.sleep(.1)
        assert board["status"] == "ready" and len(board["scenes"]) == 3
        assert [scene["seconds"] for scene in board["scenes"]] == [1, 1, 1]
        assert api.post(root, headers=owner, json=submission).json()["id"] == board["id"]
        assert api.get(board_url, headers=other).status_code == 404

        session = str(uuid4())
        root = "/api/voice/interviews"
        assert api.post(root, headers=owner, json={"session_id": session, "language": "kk"}).status_code == 200
        output = io.BytesIO()
        with wave.open(output, "wb") as wav:
            wav.setparams((1, 2, 16000, 0, "NONE", ""))
            wav.writeframes(b"\x00\x30\x00\xd0" * 4000)
        room = root + "/" + session
        for turn in (1, 2):
            reply = api.put(f"{room}/turns/{turn}", content=output.getvalue(),
                            headers={**owner, "Content-Type": "audio/wav"})
            assert reply.status_code == 200 and len(reply.json()["answers"]) == turn
        assert api.get(room, headers=owner).json()["assessment"]
        assert api.get(room, headers=other).status_code == 404
    assert calls == ["/v1/responses", "/v1/audio/transcriptions", "/v1/audio/transcriptions"]
