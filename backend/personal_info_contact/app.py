"""Standalone production-build host. Shared deployments mount the feature router and static pages."""
import os
from pathlib import Path
from urllib.parse import urlsplit

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse, JSONResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles

from .api import LOCALES, create_router

BUILD = Path(__file__).resolve().parents[2] / "frontend" / "personal-info-contact" / "dist"
PUBLIC_PAGES = {"", "projects", "contact", "privacy"}


# The shared site owns routing to the peer services. Only the standalone host
# needs these redirects when the two feature teams run on separate origins.
PEERS = {"projects/storyboard": "STORYBOARD", "app/storyboards": "STORYBOARD",
         "projects/interview": "INTERVIEW", "app/interviews": "INTERVIEW"}


def peer_origin(name: str) -> str:
    configured = os.getenv(f"PROFILE_{name}_ORIGIN", "").rstrip("/")
    if not configured:
        return ""
    origin = urlsplit(configured)
    local_http = origin.scheme == "http" and origin.hostname in ("localhost", "127.0.0.1", "::1")
    if ((origin.scheme != "https" and not local_http) or not origin.hostname or origin.username
            or origin.password or origin.path or origin.query or origin.fragment):
        raise ValueError(f"PROFILE_{name}_ORIGIN must be an HTTPS origin or a local HTTP origin")
    return configured


def create_app() -> FastAPI:
    private_file = os.getenv("PROFILE_DETAILS_FILE")
    if private_file and Path(private_file).resolve().is_relative_to(BUILD.resolve()):
        raise ValueError("PROFILE_DETAILS_FILE must be outside the public build")
    app = FastAPI(title="Personal profile and contact", docs_url=None, redoc_url=None, openapi_url=None)
    app.include_router(create_router())
    peers = {route: peer_origin(name) for route, name in PEERS.items()}

    @app.get("/api/profile/revision")
    def revision():
        return JSONResponse({"revision": os.getenv("RENDER_GIT_COMMIT") or None}, headers={"Cache-Control": "no-store"})

    @app.get("/")
    def landing():
        return RedirectResponse("/en/", status_code=302)

    app.mount("/_profile", StaticFiles(directory=BUILD / "_profile", check_dir=False), name="profile-assets")

    @app.get("/{path:path}", include_in_schema=False)
    def public_page(path: str):
        locale, _, suffix = path.partition("/")
        page = suffix.rstrip("/")
        found = locale in LOCALES and page in PUBLIC_PAGES
        lang = locale if locale in LOCALES else "en"
        status = 200 if found else 404
        template = page if found else "404"
        if locale in LOCALES and page in peers:
            if origin := peers[page]:
                return RedirectResponse(f"{origin}/{lang}/{page}", status_code=307)
            template, status = "unavailable", 503
        target = BUILD / lang / template / "index.html"
        if not target.is_file():
            raise HTTPException(503, "Build the profile frontend before starting the host")
        return FileResponse(target, media_type="text/html", status_code=status,
                            headers={"Content-Language": lang, "Cache-Control": "no-cache"})

    return app


app = create_app()
