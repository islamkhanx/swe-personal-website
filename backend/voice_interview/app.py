"""Run with uvicorn backend.voice_interview.app:app from the repository root."""
import os
from pathlib import Path
from typing import Literal
from uuid import UUID

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles

from .api import create_router

ROOT = Path(__file__).resolve().parents[2]
DIST = ROOT / "frontend/voice-interview/dist"
Locale = Literal["en", "ru", "kk"]


def create_app(dsn=None, **router_dependencies):
    app = FastAPI(title="Interview practice", docs_url=None, redoc_url=None)
    app.include_router(create_router(dsn or os.getenv("DATABASE_URL"), **router_dependencies))

    @app.get("/api/voice/config")
    def public_config():
        return {"publishable_key": os.getenv("CLERK_PUBLISHABLE_KEY"),
                "revision": os.getenv("RENDER_GIT_COMMIT")}

    @app.get("/", include_in_schema=False)
    def home():
        return RedirectResponse("/en/projects/interview")

    def entry():
        if not (DIST / "index.html").is_file():
            raise HTTPException(503, "Build frontend/voice-interview first")
        return FileResponse(DIST / "index.html", headers={"Cache-Control": "no-cache"})

    @app.get("/{locale}/projects/interview", include_in_schema=False)
    @app.get("/{locale}/app/interviews", include_in_schema=False)
    def landing(locale: Locale):
        return entry()

    @app.get("/{locale}/app/interviews/{session_id}", include_in_schema=False)
    def room(locale: Locale, session_id: UUID):
        return entry()

    if (DIST / "voice-assets").is_dir():
        app.mount("/voice-assets", StaticFiles(directory=DIST / "voice-assets"), name="voice-assets")
    return app


app = create_app()
