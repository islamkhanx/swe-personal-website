from typing import Literal
from uuid import UUID

import anyio
import psycopg
from fastapi import APIRouter, Depends, HTTPException, Request
from fastapi.routing import APIRoute
from pydantic import BaseModel, ConfigDict

from .auth import current_owner
from .speech import MAX_BYTES, pcm_samples, transcribe
from .store import InterviewStore, needs_answer
from .role_practice import Role


class PrivateRoute(APIRoute):
    def get_route_handler(self):
        handler = super().get_route_handler()

        async def serve(request):
            try:
                response = await handler(request)
            except HTTPException as exc:
                exc.headers = {**(exc.headers or {}), "Cache-Control": "private, no-store"}
                raise
            except psycopg.Error:
                raise HTTPException(503, "service_unavailable", headers={"Cache-Control": "no-store"}) from None
            response.headers["Cache-Control"] = "private, no-store"
            return response
        return serve


class NewInterview(BaseModel):
    model_config = ConfigDict(extra="forbid")
    session_id: UUID
    language: Literal["kk", "ru", "en"]
    role: Role | None = None


async def read_audio(request):
    if request.headers.get("content-type", "").split(";")[0].strip().lower() != "audio/wav":
        raise HTTPException(415, "invalid_audio")
    raw = bytearray()
    async for chunk in request.stream():
        if len(raw) + len(chunk) > MAX_BYTES:
            raise HTTPException(413, "too_long")
        raw.extend(chunk)
    return pcm_samples(raw)


def create_router(dsn, owner_dependency=current_owner, recognizer=transcribe):
    router = APIRouter(prefix="/api/voice/interviews", route_class=PrivateRoute, tags=["voice interviews"])
    store = InterviewStore(dsn)
    # Bound buffered turns separately from CPU work so two candidates can submit together.
    capacity = anyio.CapacityLimiter(4)
    inference = anyio.CapacityLimiter(1)

    @router.post("")
    async def create(data: NewInterview, owner: str = Depends(owner_dependency)):
        return await store.create(owner, data.session_id, data.language, data.role)

    @router.get("")
    async def history(owner: str = Depends(owner_dependency)):
        return await store.history(owner)

    @router.get("/{session_id}")
    async def get(session_id: UUID, owner: str = Depends(owner_dependency)):
        return await store.get(owner, session_id)

    @router.put("/{session_id}/turns/{number}")
    async def answer(session_id: UUID, number: int, request: Request, owner: str = Depends(owner_dependency)):
        state = await store.get(owner, session_id)
        if not needs_answer(state, number):
            return state
        try:
            capacity.acquire_nowait()
        except anyio.WouldBlock:
            raise HTTPException(429, "busy", headers={"Retry-After": "2"}) from None
        try:
            with anyio.fail_after(30):
                samples = await read_audio(request)
            try:
                text = (await anyio.to_thread.run_sync(recognizer, samples, state["language"], limiter=inference)).strip()
            except Exception:
                raise HTTPException(503, "speech_unavailable") from None
            finally:
                del samples
            if not text:
                raise HTTPException(422, "no_speech")
            if len(text) > 12_000:
                raise HTTPException(422, "too_long")
            return await store.commit(owner, session_id, number, text)
        except TimeoutError:
            raise HTTPException(408, "upload_timeout") from None
        finally:
            capacity.release()

    return router
