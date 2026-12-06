import base64
import os
import signal
import socket
import subprocess
import sys
import time
from pathlib import Path
from uuid import uuid4

import httpx
import jwt
import psycopg
import pytest
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric import rsa

ROOT = Path(__file__).resolve().parents[2]


class LocalSite:
    def __init__(self, database, directory, stub=False):
        self.directory = directory
        self.temp = directory / "audio-temp"
        self.temp.mkdir()
        self.controls = directory / "controls"
        self.controls.mkdir()
        self.logs = directory / "web.log"
        self.stub = stub
        self.key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
        with socket.socket() as sock:
            sock.bind(("127.0.0.1", 0))
            self.port = sock.getsockname()[1]
        self.url = f"http://127.0.0.1:{self.port}"
        self.issuer = "https://voice-qa.invalid"
        self.env = dict(os.environ, DATABASE_URL=database, TMPDIR=str(self.temp),
                        CLERK_ISSUER=self.issuer, CLERK_AUTHORIZED_PARTIES=self.url,
                        CLERK_PUBLISHABLE_KEY="pk_test_" + base64.b64encode(b"voice-qa.invalid$").decode(),
                        CLERK_JWT_KEY=self.key.public_key().public_bytes(serialization.Encoding.PEM,
                                      serialization.PublicFormat.SubjectPublicKeyInfo).decode(),
                        VOICE_QA_CONTROLS=str(self.controls), PYTHONDONTWRITEBYTECODE="1")
        self.process = None
        self.database = database

    def start(self):
        module = "qa_host:app" if self.stub else "backend.voice_interview.app:app"
        args = [sys.executable, "-m", "uvicorn", module, "--host", "127.0.0.1", "--port", str(self.port)]
        if self.stub:
            args.extend(["--app-dir", str(Path(__file__).parent)])
        with self.logs.open("a") as log:
            self.process = subprocess.Popen(args, env=self.env, cwd=ROOT, stdout=log, stderr=log)
        deadline = time.monotonic() + 30
        while time.monotonic() < deadline:
            if self.process.poll() is not None:
                raise RuntimeError(self.logs.read_text()[-1800:])
            try:
                if httpx.get(self.url + "/api/voice/config", timeout=1).is_success:
                    return
            except httpx.TransportError:
                pass
            time.sleep(.1)
        raise RuntimeError("QA host did not start")

    def stop(self, crash=False):
        if self.process and self.process.poll() is None:
            self.process.send_signal(signal.SIGKILL if crash else signal.SIGTERM)
            try:
                self.process.wait(timeout=10)
            except subprocess.TimeoutExpired:
                self.process.kill()
                self.process.wait()

    def token(self, owner="voice-qa-a", **claims):
        now = int(time.time())
        payload = {"iss": self.issuer, "sub": owner, "sid": "sess_synthetic", "azp": self.url,
                   "iat": now, "nbf": now-2, "exp": now+1800, **claims}
        return jwt.encode(payload, self.key, algorithm="RS256")

    def http(self, method, route="", owner="voice-qa-a", **kwargs):
        headers = {"Authorization": "Bearer " + self.token(owner), **kwargs.pop("headers", {})}
        return httpx.request(method, self.url + "/api/voice/interviews" + route, headers=headers, timeout=90, **kwargs)

    def create(self, language="en", owner="voice-qa-a"):
        reply = self.http("POST", owner=owner, json={"session_id": str(uuid4()), "language": language})
        assert reply.status_code == 200, reply.text
        return reply.json()["id"]


@pytest.fixture(scope="session")
def database():
    dsn = os.environ.get("VOICE_TEST_DATABASE_URL")
    if not dsn:
        pytest.skip("Set VOICE_TEST_DATABASE_URL to a dedicated local QA database")
    with psycopg.connect(dsn, autocommit=True) as db:
        db.execute((ROOT / "backend/voice_interview/schema.sql").read_text())
    return dsn


@pytest.fixture(scope="session")
def site(database, tmp_path_factory):
    host = LocalSite(database, tmp_path_factory.mktemp("voice-real"))
    try:
        host.start()
        yield host
    finally:
        host.stop()


@pytest.fixture(scope="session", autouse=True)
def public_suite_target(request):
    # Existing black-box checks can also point independently at an already-running origin.
    if os.getenv("VOICE_BASE_URL") or not os.getenv("VOICE_TEST_DATABASE_URL"):
        yield
        return
    host = request.getfixturevalue("site")
    with pytest.MonkeyPatch.context() as env:
        env.setenv("VOICE_BASE_URL", host.url)
        env.setenv("VOICE_TEST_TOKEN", host.token())
        yield


@pytest.fixture(scope="session")
def fast_site(database, tmp_path_factory):
    host = LocalSite(database, tmp_path_factory.mktemp("voice-stub"), stub=True)
    try:
        host.start()
        yield host
    finally:
        host.stop()


@pytest.fixture(scope="session")
def audio_dir():
    directory = os.getenv("VOICE_TEST_AUDIO_DIR")
    if not directory:
        pytest.skip("Set VOICE_TEST_AUDIO_DIR to the six generated fictional answer recordings")
    return Path(directory)
