"""Standalone account dependency. The integrated router can use the shell's equivalent."""
import os
from functools import lru_cache

import jwt
from fastapi import Header, HTTPException


@lru_cache(maxsize=4)
def jwks(issuer):
    return jwt.PyJWKClient(f"{issuer}/.well-known/jwks.json", timeout=4)


def rejection(status, detail):
    return HTTPException(status, detail, headers={"Cache-Control": "private, no-store", "Vary": "Authorization"})


def current_owner(authorization: str | None = Header(default=None)):
    if not authorization or not authorization.startswith("Bearer "):
        raise rejection(401, "sign_in")
    issuer = os.getenv("CLERK_ISSUER", "").rstrip("/")
    origins = {o.strip() for o in os.getenv("CLERK_AUTHORIZED_PARTIES", "").split(",") if o.strip()}
    if not issuer.startswith("https://") or not origins:
        raise rejection(503, "service_unavailable")
    token = authorization[7:]
    try:
        # A pinned public key is also supported for offline verification.
        key = os.getenv("CLERK_JWT_KEY") or jwks(issuer).get_signing_key_from_jwt(token).key
        claims = jwt.decode(token, key, algorithms=["RS256"], issuer=issuer,
                            options={"require": ["iss", "sub", "sid", "exp", "nbf", "azp"]})
        if claims["azp"] not in origins or claims.get("sts") == "pending" or not claims.get("sid") or not claims.get("sub"):
            raise jwt.InvalidTokenError
        return claims["sub"]
    except jwt.PyJWKClientConnectionError:
        raise rejection(503, "service_unavailable") from None
    except jwt.PyJWTError:
        raise rejection(401, "sign_in") from None
