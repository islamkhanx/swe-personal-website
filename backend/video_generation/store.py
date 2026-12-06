from hashlib import sha256
from uuid import UUID, uuid4

import psycopg
from psycopg import sql
from psycopg.rows import dict_row
from psycopg.types.json import Jsonb

from .models import Edit, Storyboard, Submission, estimate_seconds

DETAIL = sql.SQL("id, language, note, status, revision, scenes, created_at")


class MissingBoard(Exception):
    pass


class Conflict(Exception):
    pass


class Boards:
    def __init__(self, dsn, enqueue):
        self.dsn = dsn
        self.enqueue = enqueue

    def connection(self):
        return psycopg.connect(self.dsn, row_factory=dict_row, connect_timeout=5)

    def create(self, owner: str, submission: Submission):
        digest = sha256((submission.language + "\n" + submission.note).encode()).hexdigest()
        board_id = uuid4()
        with self.connection() as conn:
            created = conn.execute(sql.SQL("""
                INSERT INTO video_generation.storyboards
                    (id, owner_id, submission_id, input_hash, language, note, status)
                VALUES (%s, %s, %s, %s, %s, %s, 'queued')
                ON CONFLICT (owner_id, submission_id) DO NOTHING RETURNING {}
            """).format(DETAIL), (board_id, owner, submission.submission_id, digest,
                                  submission.language, submission.note)).fetchone()
            if created:
                self.enqueue(conn, str(board_id))
                return created
            previous = conn.execute(sql.SQL("""
                SELECT {}, input_hash FROM video_generation.storyboards
                WHERE owner_id = %s AND submission_id = %s
            """).format(DETAIL), (owner, submission.submission_id)).fetchone()
            if previous.pop("input_hash") != digest:
                raise Conflict("submission_conflict")
            return previous

    def list(self, owner: str):
        with self.connection() as conn:
            return conn.execute("""
                SELECT id, language, status, revision, created_at,
                       coalesce(scenes->0->>'title', left(note, 90)) AS title
                FROM video_generation.storyboards WHERE owner_id = %s
                ORDER BY created_at DESC, id DESC
            """, (owner,)).fetchall()

    @staticmethod
    def owned(conn, owner: str, board_id: UUID, *, lock=False):
        query = sql.SQL("SELECT {} FROM video_generation.storyboards WHERE owner_id = %s AND id = %s").format(DETAIL)
        if lock:
            query += sql.SQL(" FOR UPDATE")
        row = conn.execute(query, (owner, board_id)).fetchone()
        if row is None:
            raise MissingBoard
        return row

    def get(self, owner: str, board_id: UUID):
        with self.connection() as conn:
            return self.owned(conn, owner, board_id)

    def edit(self, owner: str, board_id: UUID, number: int, edit: Edit):
        with self.connection() as conn:
            board = self.owned(conn, owner, board_id, lock=True)
            if board["status"] != "ready" or edit.revision != board["revision"]:
                raise Conflict("edit_conflict")
            if not 1 <= number <= len(board["scenes"]):
                raise MissingBoard
            previous = board["scenes"][number - 1]
            scene = edit.scene.model_dump()
            # Keep the saved timing of older boards until their narration changes.
            scene["seconds"] = (previous["seconds"] if scene["narration"] == previous["narration"]
                                else estimate_seconds(scene["narration"]))
            board["scenes"][number - 1] = scene
            return conn.execute(sql.SQL("""
                UPDATE video_generation.storyboards SET scenes = %s, revision = revision + 1
                WHERE owner_id = %s AND id = %s RETURNING {}
            """).format(DETAIL), (Jsonb(board["scenes"]), owner, board_id)).fetchone()

    def retry(self, owner: str, board_id: UUID):
        with self.connection() as conn:
            board = self.owned(conn, owner, board_id, lock=True)
            if board["status"] == "failed":
                conn.execute("UPDATE video_generation.storyboards SET status = 'queued' WHERE id = %s",
                             (board_id,))
                self.enqueue(conn, str(board_id))
                board["status"] = "queued"
            return board

    def claim(self, board_id: str):
        # Only the private worker calls this on delivery from the durable queue.
        # A re-delivered task replaces the token of a stalled worker.
        with self.connection() as conn:
            return conn.execute("""
                UPDATE video_generation.storyboards SET status = 'running', attempt = %s
                WHERE id = %s AND status IN ('queued', 'running')
                RETURNING attempt, note, language
            """, (uuid4(), board_id)).fetchone()

    def finish(self, board_id: str, attempt: UUID, result: Storyboard | None):
        with self.connection() as conn:
            scenes = Jsonb(result.model_dump()["scenes"]) if result else None
            return conn.execute("""
                UPDATE video_generation.storyboards
                SET status = %s, scenes = %s, revision = %s, attempt = NULL
                WHERE id = %s AND status = 'running' AND attempt = %s
            """, ("ready" if result else "failed", scenes, 1 if result else 0,
                  board_id, attempt)).rowcount == 1
