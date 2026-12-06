"""Exercise the shipped worker in a separate process with a loopback OpenAI endpoint."""
import json
import os
import subprocess
import sys
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from uuid import uuid4

import pytest

from backend.video_generation.migrate import migrate
from backend.video_generation.models import Submission
from backend.video_generation.store import Boards
from backend.video_generation.worker import enqueue
from conftest import ROOT, SAMPLES, provider_response


def test_sb25_worker_crash_recovery_and_exactly_one_saved_board(tmp_path):
    dsn = os.getenv("STORYBOARD_WORKER_TEST_DSN")
    if not dsn:
        pytest.skip("Requires a disposable worker database containing only QA jobs")
    migrate(dsn)
    boards = Boards(dsn, enqueue)
    started, release = threading.Event(), threading.Event()
    calls = []
    note = SAMPLES["input"]["en"] + " Take " + str(uuid4())

    class LocalOpenAI(BaseHTTPRequestHandler):
        def do_POST(self):
            body = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
            if body["input"] == note:
                calls.append((self.path, body["input"], body["store"], body["text"]["format"]["type"]))
                if len(calls) == 1:
                    started.set()
                    release.wait(timeout=30)
            data = json.dumps(provider_response("en")).encode()
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            try:
                self.wfile.write(data)
            except (BrokenPipeError, ConnectionResetError):
                pass  # The first worker was intentionally killed.
        def log_message(self, *args):
            pass

    server = ThreadingHTTPServer(("127.0.0.1", 0), LocalOpenAI)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    env = dict(os.environ, DATABASE_URL=dsn, OPENAI_API_KEY="local-fixture",
               OPENAI_BASE_URL=f"http://127.0.0.1:{server.server_port}/v1", PYTHONDONTWRITEBYTECODE="1")
    command = [sys.executable, "-m", "procrastinate", "-a", "backend.video_generation.worker.app",
               "worker", "-q", "video_generation", "-c", "2", "--no-listen-notify", "-p", ".2"]
    owner = "worker-qa-" + str(uuid4())
    sub = Submission(submission_id=uuid4(), note=note, language="en")
    job = boards.create(owner, sub)
    worker = None
    try:
        with (tmp_path / "worker.log").open("w") as log:
            worker = subprocess.Popen(command, env=env, cwd=ROOT, stdout=log, stderr=log)
            assert started.wait(20), "Worker did not reach the OpenAI fixture"
            assert boards.create(owner, sub)["id"] == job["id"]
            worker.kill()
            worker.wait(timeout=5)
            release.set()
            worker = subprocess.Popen(command, env=env, cwd=ROOT, stdout=log, stderr=log)
            # The normal one-minute maintenance task discovers a missing 30-second heartbeat.
            deadline = time.monotonic() + 125
            while time.monotonic() < deadline:
                if boards.get(owner, job["id"])["status"] == "ready":
                    break
                assert worker.poll() is None, "Replacement worker exited"
                time.sleep(.4)
            recovered = boards.create(owner, sub)
            assert recovered["id"] == job["id"] and recovered["status"] == "ready"
            assert recovered["revision"] == 1 and len(recovered["scenes"]) == 3
            assert len(boards.list(owner)) == 1
            assert calls == [("/v1/responses", sub.note, False, "json_schema")] * 2
    finally:
        release.set()
        if worker and worker.poll() is None:
            worker.terminate()
            try:
                worker.wait(timeout=6)
            except subprocess.TimeoutExpired:
                worker.kill()
                worker.wait()
        server.shutdown()
        server.server_close()
        thread.join(timeout=2)
