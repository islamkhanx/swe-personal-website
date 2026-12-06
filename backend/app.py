"""One web process hosts the feature APIs and the PostgreSQL storyboard worker."""
import asyncio
import os
from contextlib import AsyncExitStack, asynccontextmanager, suppress
from pathlib import Path

import psycopg
from fastapi import FastAPI, HTTPException, Response
from fastapi.middleware.cors import CORSMiddleware
from procrastinate.exceptions import ConnectorException

from .agent_access.server import create_agent_app
from .personal_info_contact.api import create_router as profile_routes
from .video_generation.api import build_router as storyboard_routes
from .video_generation.migrate import migrate as migrate_storyboards
from .video_generation.worker import QUEUE, app as queue
from .voice_interview.api import create_router as interview_routes
from .voice_interview.auth import current_owner
from .voice_interview.openai_speech import transcribe


issuer = os.getenv("CLERK_ISSUER")
agent_app = create_agent_app(
    issuer,
    os.getenv("MCP_PUBLIC_ORIGIN") or os.getenv("RENDER_EXTERNAL_URL") or "http://localhost:8000",
    os.getenv("DATABASE_URL"),
) if issuer else None


def migrate(dsn):
    migrate_storyboards(dsn)
    schema = Path(__file__).with_name("voice_interview") / "schema.sql"
    with psycopg.connect(dsn, autocommit=True) as db:
        db.execute(schema.read_text())


@asynccontextmanager
async def lifespan(app):
    await asyncio.to_thread(migrate, os.environ["DATABASE_URL"])
    async with AsyncExitStack() as stack:
        await stack.enter_async_context(queue.open_async())
        if agent_app is not None:
            await stack.enter_async_context(agent_app.lifespan(app))
        worker = asyncio.create_task(queue.run_worker_async(
            queues=[QUEUE], concurrency=1, install_signal_handlers=False,
            shutdown_graceful_timeout=20, delete_jobs="successful",
        ))
        app.state.worker = worker
        try:
            yield
        finally:
            worker.cancel()
            with suppress(asyncio.CancelledError):
                await worker


app = FastAPI(title="SWE Personal Website", lifespan=lifespan,
              docs_url=None, redoc_url=None, openapi_url=None)
app.add_middleware(
    CORSMiddleware,
    allow_origins=[s.strip() for s in os.getenv("CLERK_AUTHORIZED_PARTIES", "").split(",") if s.strip()],
    allow_methods=["GET", "POST", "PUT"],
    expose_headers=["X-Scene-Durations"],
    allow_headers=["Authorization", "Content-Type", "Cache-Control", "Pragma"],
)
app.include_router(profile_routes(current_owner))
app.include_router(storyboard_routes(current_owner))
app.include_router(interview_routes(os.getenv("DATABASE_URL"), current_owner, transcribe))


@app.get("/healthz")
async def readiness(response: Response):
    headers = {"Cache-Control": "no-store"}
    if app.state.worker.done():
        raise HTTPException(503, "Worker unavailable", headers=headers)
    try:
        async with asyncio.timeout(3):
            state = await queue.connector.execute_query_one_async("""
                SELECT to_regclass('video_generation.storyboards') IS NOT NULL
                   AND to_regclass('voice_interview.sessions') IS NOT NULL
                   AND to_regclass('voice_interview.turns') IS NOT NULL
                   AND to_regclass('procrastinate_jobs') IS NOT NULL
                   AND EXISTS (SELECT 1 FROM procrastinate_workers
                               WHERE last_heartbeat > now() - interval '45 seconds') AS ready
            """)
    except (psycopg.Error, ConnectorException, TimeoutError):
        raise HTTPException(503, "Database unavailable", headers=headers) from None
    if not state["ready"]:
        raise HTTPException(503, "Waiting for database schema or worker heartbeat", headers=headers)
    response.headers.update(headers)
    return {"status": "ok", "revision": os.getenv("RENDER_GIT_COMMIT")}


@app.get("/api/profile/revision")
def revision(response: Response):
    response.headers["Cache-Control"] = "no-store"
    return {"revision": os.getenv("RENDER_GIT_COMMIT")}


@app.get("/api/voice/config")
def voice_config(response: Response):
    response.headers["Cache-Control"] = "no-store"
    return {"publishable_key": os.getenv("CLERK_PUBLISHABLE_KEY"),
            "revision": os.getenv("RENDER_GIT_COMMIT"), "speech_provider": "openai"}


# The MCP app serves /mcp and its root-level OAuth discovery route at their canonical URLs.
if agent_app is not None:
    app.mount("/", agent_app)
