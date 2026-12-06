"""Authenticated agent reads over stateless Streamable HTTP."""
from typing import Annotated
from urllib.parse import urlsplit
from uuid import UUID

from fastapi import HTTPException
from fastmcp import FastMCP
from fastmcp.exceptions import ToolError
from fastmcp.server.auth import RemoteAuthProvider, TokenVerificationError, require_scopes
from fastmcp.server.auth.middleware import RequireAuthMiddleware
from fastmcp.server.dependencies import get_access_token
from pydantic import AnyHttpUrl, TypeAdapter, UrlConstraints
from starlette.datastructures import MutableHeaders
from starlette.responses import JSONResponse, Response
from starlette.routing import Route

from ..video_generation.store import MissingBoard
from ..video_generation.worker import store as storyboard_store
from ..voice_interview.store import InterviewStore
from .oauth import ClerkOAuthVerifier

STORYBOARDS = "storyboards:read"
INTERVIEWS = "interviews:read"
READ_ONLY = {"readOnlyHint": True, "destructiveHint": False, "openWorldHint": False}


class PrivateResponses:
    def __init__(self, app):
        self.app = app

    async def __call__(self, scope, receive, send):
        if scope["type"] != "http" or scope["path"] != "/mcp":
            return await self.app(scope, receive, send)

        async def private_send(message):
            if message["type"] == "http.response.start":
                MutableHeaders(scope=message)["Cache-Control"] = "private, no-store"
            await send(message)

        try:
            await self.app(scope, receive, private_send)
        except TokenVerificationError:
            error = JSONResponse({"error": "temporarily_unavailable"}, status_code=503)
            await error(scope, receive, private_send)


def owner() -> str:
    token = get_access_token()
    if token is None or not token.subject:
        raise ToolError("sign_in")
    return token.subject


def create_agent_app(issuer, public_origin, dsn, *, clerk_transport=None):
    origin = str(AnyHttpUrl(public_origin)).rstrip("/")
    verifier = ClerkOAuthVerifier(f"{origin}/mcp", transport=clerk_transport)
    issuer_url = TypeAdapter(Annotated[AnyHttpUrl, UrlConstraints(preserve_empty_path=True)]).validate_python(issuer)
    auth = RemoteAuthProvider(token_verifier=verifier, authorization_servers=[issuer_url],
                              base_url=origin, scopes_supported=[STORYBOARDS, INTERVIEWS])
    server = FastMCP("SWE Personal Website", auth=auth, lifespan=verifier.lifespan,
                     mask_error_details=True, strict_input_validation=True)
    interviews = InterviewStore(dsn)

    @server.tool(auth=require_scopes(STORYBOARDS), annotations=READ_ONLY)
    def list_storyboards() -> list[dict]:
        """List the connected account's saved storyboards."""
        return storyboard_store().list(owner())

    @server.tool(auth=require_scopes(STORYBOARDS), annotations=READ_ONLY)
    def get_storyboard(board_id: UUID) -> dict:
        """Read a saved storyboard, including its note, generation status and scenes."""
        try:
            return storyboard_store().get(owner(), board_id)
        except MissingBoard:
            raise ToolError("not_found") from None

    @server.tool(auth=require_scopes(INTERVIEWS), annotations=READ_ONLY)
    async def list_interviews() -> list[dict]:
        """List the connected account's practice interviews and their progress."""
        return await interviews.history(owner())

    @server.tool(auth=require_scopes(INTERVIEWS), annotations=READ_ONLY)
    async def get_interview(session_id: UUID) -> dict:
        """Read saved interview questions, committed text answers and available feedback."""
        try:
            result = await interviews.get(owner(), session_id)
        except HTTPException as exc:
            if exc.status_code == 404:
                raise ToolError("not_found") from None
            raise
        questions = [{"number": q["number"], "text": q["text"]} for q in result["questions"]]
        return {**result, "questions": questions}

    app = server.http_app(path="/mcp", stateless_http=True, json_response=True, host_origin_protection=True,
                          allowed_hosts=[urlsplit(origin).netloc], allowed_origins=[origin])
    # Discovery probes using GET/HEAD need a challenge even on this POST-only transport.
    metadata_url = AnyHttpUrl(f"{origin}/.well-known/oauth-protected-resource/mcp")
    no_stream = Response(status_code=405, headers={"Allow": "POST, DELETE"})
    app.routes.append(Route("/mcp", RequireAuthMiddleware(no_stream, [], metadata_url), methods=["GET", "HEAD"]))
    app.add_middleware(PrivateResponses)
    return app
