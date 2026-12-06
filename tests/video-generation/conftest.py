"""Use a disposable database and fictional inputs. Every owner ID is unique per run."""
import json
import os
import socket
import threading
import time
from pathlib import Path
from types import SimpleNamespace
from uuid import uuid4

import httpx
import jwt
import pytest
import uvicorn
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric import rsa
from fastapi.testclient import TestClient
from openai import OpenAI
from playwright.sync_api import sync_playwright

from backend.video_generation.migrate import migrate
from backend.video_generation.provider import generate
from backend.video_generation.standalone import create_app, DIST
from backend.video_generation.store import Boards
from backend.video_generation.worker import enqueue

ROOT = Path(__file__).resolve().parents[2]
SAMPLES = next(p for p in json.loads((ROOT / "content/site/projects.json").read_text())["projects"]
               if p["demo"]["id"] == "CNT-DEMO-01")["demo"]


def sample_script(lang):
    scenes = []
    for item in SAMPLES["scenes"]:
        title, visual = item["text"][lang].split(". ", 1)
        scenes.append(dict(title=title, visual=visual, narration=item["text"][lang]))
    return {"scenes": scenes}


def sample_story(lang):
    timings = {"en": (5, 4, 5), "ru": (4, 3, 4), "kk": (4, 2, 5)}
    script = sample_script(lang)
    for scene, seconds in zip(script["scenes"], timings[lang], strict=True):
        scene["seconds"] = seconds
    return script


def provider_response(lang):
    """An OpenAI Responses API fixture consumed by the real SDK/parser."""
    return {"id": "resp_fixture", "object": "response", "created_at": 1, "model": "fixture",
            "status": "completed", "output": [{"id": "msg_fixture", "type": "message",
            "role": "assistant", "status": "completed", "content": [{"type": "output_text",
            "text": json.dumps(sample_script(lang), ensure_ascii=False), "annotations": []}]}]}


def fixture_generator(note, lang):
    def reply(req):
        body = json.loads(req.content)
        assert req.url.path == "/v1/responses" and body["input"] == note and body["store"] is False
        assert body["text"]["format"]["type"] == "json_schema" and body["text"]["format"]["strict"] is True
        assert {"kk": "Kazakh", "ru": "Russian", "en": "English"}[lang] in body["instructions"]
        return httpx.Response(200, json=provider_response(lang))
    with OpenAI(api_key="local-fixture", http_client=httpx.Client(transport=httpx.MockTransport(reply))) as ai:
        return generate(note, lang, ai, "fixture")


@pytest.fixture(scope="session")
def setup():
    dsn = os.getenv("STORYBOARD_TEST_DSN")
    if not dsn:
        pytest.skip("Set STORYBOARD_TEST_DSN to a disposable PostgreSQL database")
    migrate(dsn)
    if not (DIST / "index.html").exists():
        pytest.fail("Run npm --prefix frontend/video-generation run build first")
    boards = Boards(dsn, enqueue)
    private = rsa.generate_private_key(public_exponent=65537, key_size=2048)
    pem = private.public_key().public_bytes(serialization.Encoding.PEM,
                                            serialization.PublicFormat.SubjectPublicKeyInfo).decode()
    sock = socket.socket()
    sock.bind(("127.0.0.1", 0))
    base = "http://127.0.0.1:" + str(sock.getsockname()[1])
    issuer = "https://identity.fixture.invalid"
    with pytest.MonkeyPatch.context() as env:
        env.setenv("CLERK_JWT_KEY", pem)
        env.setenv("CLERK_ISSUER", issuer)
        env.setenv("CLERK_AUTHORIZED_PARTIES", base)
        app = create_app(get_boards=lambda: boards)
        server = uvicorn.Server(uvicorn.Config(app, log_level="error", access_log=False))
        thread = threading.Thread(target=server.run, kwargs={"sockets": [sock]}, daemon=True)
        thread.start()
        for _ in range(200):
            if server.started:
                break
            time.sleep(.02)
        assert server.started

        def token(owner, **changes):
            now = int(time.time())
            claims = dict(iss=issuer, azp=base, sub=owner, sid="session-fixture", nbf=now-5, exp=now+2400)
            return jwt.encode({**claims, **changes}, private, algorithm="RS256")

        with TestClient(app) as client:
            yield SimpleNamespace(store=boards, api=client, base=base, token=token, dsn=dsn)
        server.should_exit = True
        thread.join(5)
        sock.close()


@pytest.fixture
def account(setup):
    owner = "storyboard-qa-" + str(uuid4())
    return SimpleNamespace(id=owner, headers={"Authorization": "Bearer " + setup.token(owner)})


@pytest.fixture(scope="session")
def engines():
    with sync_playwright() as pw:
        yield pw


def launch(pw, executable=None):
    # Single-process mode is supported by the headless shell on restricted macOS runners.
    return pw.chromium.launch(executable_path=executable,
                              args=["--single-process", "--in-process-gpu", "--disable-gpu", "--disable-breakpad"])


@pytest.fixture
def browser_tab(engines):
    browser = launch(engines)
    try:
        yield browser.new_page()
    finally:
        browser.close()


def sign_in(tab, setup, owner):
    # Stand-in for Clerk's UI only. The actual HTTP boundary still verifies a signed JWT.
    session = {"id": owner, "token": setup.token(owner)}
    tab.add_init_script("""const local = """ + json.dumps(session) + """;
      const signOutKey = 'fixture-signed-out:' + local.id;
      const signedIn = !sessionStorage.getItem(signOutKey);
      window.Clerk = { loaded: true, user: signedIn ? {id: local.id} : null,
        session: signedIn ? { getToken: async () => local.token } : null,
        addListener: fn => { window.qaSessionChanged = fn; return () => {} },
        openSignIn: () => {}, signOut: async () => {
          sessionStorage.setItem(signOutKey, '1');
          window.Clerk.user = null;
          window.Clerk.session = null;
          window.qaSessionChanged({user: null});
        } };""")
