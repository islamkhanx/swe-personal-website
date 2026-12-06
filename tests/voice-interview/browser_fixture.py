"""Loopback-only fixture for checking the production bundle in an installed GUI browser."""
import base64
import json
import os
from pathlib import Path
from tempfile import TemporaryDirectory

import psycopg
import uvicorn
from fastapi import Request
from fastapi.responses import FileResponse, HTMLResponse, Response
from starlette.middleware.trustedhost import TrustedHostMiddleware

from conftest import LocalSite, ROOT
from backend.voice_interview.app import DIST, create_app

PORT = 8712
if __name__ == "__main__":
    dsn = os.environ["VOICE_TEST_DATABASE_URL"]
    if psycopg.conninfo.conninfo_to_dict(dsn).get("host", "") not in {"127.0.0.1", "localhost", "::1"} and not psycopg.conninfo.conninfo_to_dict(dsn).get("host", "").startswith("/"):
        raise ValueError("Use a disposable local test database")
    with TemporaryDirectory() as directory:
        identity = LocalSite(dsn, Path(directory))
        identity.url = f"http://127.0.0.1:{PORT}"
        os.environ.update(CLERK_JWT_KEY=identity.env["CLERK_JWT_KEY"], CLERK_ISSUER=identity.issuer,
                          CLERK_AUTHORIZED_PARTIES=identity.url)
        with psycopg.connect(dsn, autocommit=True) as db:
            db.execute((ROOT / "backend/voice_interview/schema.sql").read_text())
        app = create_app(dsn)
        app.add_middleware(TrustedHostMiddleware, allowed_hosts=["127.0.0.1"])
        recordings = [base64.b64encode((Path(os.environ["VOICE_TEST_AUDIO_DIR"]) / f"en-{i}.wav").read_bytes()).decode() for i in (1, 2)]

        @app.middleware("http")
        async def fixture(request: Request, call_next):
            if request.headers.get("sec-fetch-site") == "cross-site":
                return Response(status_code=403)
            response = await call_next(request)
            if response.status_code == 200 and response.headers.get("content-type", "").startswith("text/html"):
                page = (DIST / "index.html").read_text().replace("<head>", '<head><script src="/fixture/device.js"></script>')
                return HTMLResponse(page, headers={"Cache-Control": "no-store", "Cross-Origin-Resource-Policy": "same-origin"})
            response.headers["Cross-Origin-Resource-Policy"] = "same-origin"
            return response

        @app.get("/fixture/device.js")
        def device():
            token = json.dumps(identity.token("synthetic-browser"))
            script = Path(__file__).with_name("browser_device.js").read_text()
            return Response(script.replace("__QA_TOKEN__", token).replace("__QA_RECORDINGS__", json.dumps(recordings)),
                            media_type="text/javascript", headers={"Cache-Control": "no-store"})

        @app.get("/fixture/axe.js")
        def axe():
            return FileResponse(ROOT / "frontend/voice-interview/node_modules/axe-core/axe.min.js")

        @app.get("/fixture/audit.js")
        def audit():
            return FileResponse(Path(__file__).with_name("browser_audit.js"), media_type="text/javascript")

        uvicorn.run(app, host="127.0.0.1", port=PORT)
