"""Verify each MCP bearer with the dedicated Clerk instance, including revocation."""
import os
import time
from contextlib import asynccontextmanager
from typing import Literal

import httpx
from fastmcp.server.auth import AccessToken, TokenVerificationError, TokenVerifier
from pydantic import AwareDatetime, BaseModel, Field, StrictBool, ValidationError


class VerifiedGrant(BaseModel):
    object: Literal["clerk_idp_oauth_access_token"]
    subject: str = Field(pattern=r"^user_\S+$")
    client_id: str = Field(min_length=1)
    aud: list[str]
    scopes: list[str]
    revoked: StrictBool
    expired: StrictBool
    expiration: AwareDatetime | None


class ClerkOAuthVerifier(TokenVerifier):
    def __init__(self, resource, *, transport=None):
        super().__init__()
        self.resource = resource
        self.transport = transport

    @asynccontextmanager
    async def lifespan(self, server):
        async with httpx.AsyncClient(timeout=5, trust_env=False, transport=self.transport) as self.client:
            yield

    async def verify_token(self, token: str) -> AccessToken | None:
        key = os.getenv("CLERK_SECRET_KEY")
        if not key:
            raise TokenVerificationError("Clerk verification unavailable")
        # This endpoint verifies only Clerk-issued OAuth access tokens for the key's instance.
        try:
            response = await self.client.post(
                "https://api.clerk.com/v1/oauth_applications/access_tokens/verify",
                headers={"Authorization": f"Bearer {key}"},
                json={"access_token": token},
            )
        except httpx.RequestError:
            raise TokenVerificationError("Clerk verification unavailable") from None
        if response.status_code in (400, 404, 422):
            return None
        if response.status_code != 200:
            raise TokenVerificationError("Clerk verification unavailable")
        try:
            grant = VerifiedGrant.model_validate_json(response.content)
        except ValidationError:
            # Includes Clerk's {"active": false} response and grants without an audience.
            return None
        expires_at = int(grant.expiration.timestamp()) if grant.expiration is not None else None
        if grant.revoked or grant.expired or self.resource not in grant.aud:
            return None
        if expires_at is not None and expires_at <= time.time():
            return None
        return AccessToken(token=token, subject=grant.subject, client_id=grant.client_id,
                           scopes=grant.scopes, resource=self.resource, expires_at=expires_at)
