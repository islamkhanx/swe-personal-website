"""Feature host for local development and isolated verification."""
import os
from pathlib import Path
from typing import Literal
from uuid import UUID

import jwt
from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from .api import build_router

DIST = Path(__file__).resolve().parents[2] / "frontend/video-generation/dist"


def clerk_account(request: Request) -> str:
    authorization = request.headers.get("authorization", "")
    scheme, _, token = authorization.partition(" ")
    if scheme.lower() != "bearer" or not token:
        raise HTTPException(401, "sign_in_required", headers={"WWW-Authenticate": "Bearer"})
    public_key = os.getenv("CLERK_JWT_KEY", "").replace("\\n", "\n")
    issuer = os.getenv("CLERK_ISSUER")
    origins = {v.strip() for v in os.getenv("CLERK_AUTHORIZED_PARTIES", "").split(",") if v.strip()}
    if not all((public_key, issuer, origins)):
        raise HTTPException(503, "identity_unavailable")
    try:
        claims = jwt.decode(token, public_key, algorithms=["RS256"], issuer=issuer,
                            options={"require": ["exp", "nbf", "iss", "sub", "azp", "sid"]})
    except jwt.InvalidTokenError:
        raise HTTPException(401, "sign_in_required") from None
    if claims["azp"] not in origins or not claims["sub"] or not claims["sid"] or claims.get("sts") == "pending":
        raise HTTPException(401, "sign_in_required")
    return claims["sub"]


def create_app(require_account=clerk_account, *, dist=DIST, get_boards=None):
    app = FastAPI(title="Video Presentation Generator", docs_url=None, redoc_url=None)
    router = build_router(require_account) if get_boards is None else build_router(require_account, get_boards)
    app.include_router(router)
    if (dist / "video-assets").is_dir():
        app.mount("/video-assets", StaticFiles(directory=dist / "video-assets"), name="video-assets")

    @app.get("/{locale}/projects/storyboard")
    @app.get("/{locale}/app/storyboards")
    @app.get("/{locale}/app/storyboards/{board_id}")
    def page(locale: Literal["kk", "ru", "en"], board_id: UUID | None = None):
        if not (dist / "index.html").is_file():
            raise HTTPException(503, "Build frontend/video-generation first")
        return FileResponse(dist / "index.html", headers={"Cache-Control": "no-cache"})

    return app


app = create_app()
