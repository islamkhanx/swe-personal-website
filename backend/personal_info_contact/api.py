"""Mount create_router(shared_verified_reader) in the site's FastAPI host."""
import os
from functools import lru_cache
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


class RoleDetail(BaseModel):
    id: str
    title: str
    highlights: list[str]


class ReaderDetails(ReaderSections):
    goals: list[str]
    work: list[RoleDetail]


PRIVATE_SOURCE = TypeAdapter(dict[str, ReaderSections])


class Translations(BaseModel):
    model_config = ConfigDict(strict=True, str_strip_whitespace=True, str_min_length=1)
    en: str
    ru: str
    kk: str


class LocalizedItem(BaseModel):
    text: Translations


class LocalizedRole(BaseModel):
    model_config = ConfigDict(strict=True, str_min_length=1)
    id: str
    title: str
    highlights: list[LocalizedItem]


class ReaderContent(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)
    goals: list[LocalizedItem]
    work: list[LocalizedRole]


@lru_cache(maxsize=1)
def load_reader_content(config: str) -> ReaderContent:
    return ReaderContent.model_validate_json(config)


def reader_content(locale: str) -> tuple[list[str], list[RoleDetail]]:
    config = os.getenv("PROFILE_READER_CONTENT_JSON")
    if config is None:
        return [], []
    source = load_reader_content(config)
    goals = [getattr(goal.text, locale) for goal in source.goals]
    work = [
        RoleDetail(id=role.id, title=role.title,
                   highlights=[getattr(item.text, locale) for item in role.highlights])
        for role in source.work
    ]
    return goals, work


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

    @router.get("/{locale}/details", response_model=ReaderDetails)
    def read_details(locale: str, response: Response, _reader=Depends(require_reader)):
        if locale not in LOCALES:
            deny(404, "Unsupported language")
        response.headers.update(PRIVATE)
        response.headers["Content-Language"] = locale
        location = os.getenv("PROFILE_DETAILS_FILE")
        try:
            extra = ReaderSections(background=None, futurePlans=None)
            if location:
                source = PRIVATE_SOURCE.validate_json(Path(location).read_bytes())
                if set(source) != set(LOCALES):
                    raise ValueError("incomplete locale set")
                extra = source[locale]
            goals, work = reader_content(locale)
            return ReaderDetails(**extra.model_dump(), goals=goals, work=work)
        except (OSError, KeyError, ValueError):
            deny(503, "Profile details are unavailable")

    return router
