import asyncio
import os

import procrastinate
import psycopg
from openai import OpenAIError

from .provider import generate_with_openai
from .store import Boards

QUEUE = "video_generation"
app = procrastinate.App(connector=procrastinate.PsycopgConnector(
    conninfo=os.getenv("DATABASE_URL", ""), min_size=1, max_size=4,
    kwargs={"prepare_threshold": None},
))


def enqueue(conn, board_id):
    build.configure(connection=conn).defer(board_id=board_id)


def store():
    dsn = os.getenv("DATABASE_URL")
    if not dsn:
        raise psycopg.OperationalError("Database is not configured")
    return Boards(dsn, enqueue)


def process(boards, board_id, generator=generate_with_openai):
    claimed = boards.claim(board_id)
    if claimed is None:
        return
    try:
        result = generator(claimed["note"], claimed["language"])
    except (OpenAIError, ValueError):
        # Provider errors and invalid output can contain user content. Persist only status.
        result = None
    boards.finish(board_id, claimed["attempt"], result)


@app.task(name="video_generation.build", queue=QUEUE, retry=True)
async def build(board_id: str):
    await asyncio.to_thread(process, store(), board_id)


@app.periodic(cron="* * * * *")
@app.task(name="video_generation.recover", queue=QUEUE, queueing_lock="video_generation.recover")
async def recover(timestamp: int):
    stalled = await app.job_manager.get_stalled_jobs(queue=QUEUE, task_name=build.name)
    for job in stalled:
        await app.job_manager.retry_job(job)
