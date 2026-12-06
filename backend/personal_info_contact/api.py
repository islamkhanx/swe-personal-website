"""Mount create_router(shared_verified_reader) in the site's FastAPI host."""
import os
from pathlib import Path

from clerk_backend_api.security.authenticaterequest import authenticate_request
from clerk_backend_api.security.types import AuthenticateRequestOptions
from fastapi import APIRouter, Depends, HTTPException, Request, Response
from pydantic import BaseModel, ConfigDict, TypeAdapter

LOCALES = ("en", "ru", "kk")
PRIVATE = {"Cache-Control": "private, no-store", "Vary": "Authorization, Cookie"}


class ReaderSections(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)
    background: str | None
    futurePlans: str | None


PRIVATE_SOURCE = TypeAdapter(dict[str, ReaderSections])


def deny(status: int, message: str):
    raise HTTPException(status, message, headers=PRIVATE)


def verified_reader(request: Request) -> str:
    if not request.headers.get("authorization", "").startswith("Bearer "):
        deny(401, "Sign-in required")
    key = os.getenv("CLERK_JWT_KEY")
    issuer = os.getenv("PROFILE_CLERK_ISSUER")
    parties = [p.strip() for p in os.getenv("PROFILE_AUTHORIZED_PARTIES", "").split(",") if p.strip()]
    if not (key and issuer and parties):
        deny(503, "Sign-in is unavailable")

    options = AuthenticateRequestOptions(jwt_key=key, authorized_parties=parties, accepts_token=["session_token"])
    state = authenticate_request(request, options)
    claims = state.payload or {}
    if (not state.is_signed_in or claims.get("iss") != issuer or not claims.get("sid")
            or not claims.get("sub") or not claims.get("exp") or claims.get("sts") == "pending"):
        deny(401, "Sign-in required")
    return claims["sub"]


def create_router(require_reader=verified_reader) -> APIRouter:
    router = APIRouter(prefix="/api/profile", tags=["personal profile"])

    @router.get("/{locale}/details", response_model=ReaderSections)
    def read_details(locale: str, response: Response, _reader=Depends(require_reader)):
        if locale not in LOCALES:
            deny(404, "Unsupported language")
        response.headers.update(PRIVATE)
        response.headers["Content-Language"] = locale
        location = os.getenv("PROFILE_DETAILS_FILE")
        if not location:
            return ReaderSections(background=None, futurePlans=None)
        try:
            source = PRIVATE_SOURCE.validate_json(Path(location).read_bytes())
            if set(source) != set(LOCALES):
                raise ValueError("incomplete locale set")
            return source[locale]
        except (OSError, ValueError):
            deny(503, "Profile details are unavailable")

    return router
