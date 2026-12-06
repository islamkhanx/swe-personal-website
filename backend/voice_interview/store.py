from fastapi import HTTPException
from psycopg import AsyncConnection
from psycopg.rows import dict_row
from psycopg.types.json import Jsonb

from .practice import assess, questions
from .role_practice import grade, role_questions


class InterviewStore:
    def __init__(self, dsn):
        self.dsn = dsn

    async def connect(self):
        if not self.dsn:
            raise HTTPException(503, "service_unavailable")
        return await AsyncConnection.connect(self.dsn, row_factory=dict_row, connect_timeout=5)

    async def snapshot(self, db, owner, session_id):
        row = await (await db.execute("""
            SELECT s.id, s.language, s.questions, s.assessment, s.updated_at,
                   ARRAY(SELECT answer FROM voice_interview.turns t
                         WHERE t.session_id=s.id ORDER BY number) AS answers
            FROM voice_interview.sessions s WHERE id=%s AND owner_sub=%s
        """, (session_id, owner))).fetchone()
        if row is None:
            raise HTTPException(404, "not_found")
        return row

    async def get(self, owner, session_id):
        async with await self.connect() as db:
            return session_response(await self.snapshot(db, owner, session_id))

    async def create(self, owner, session_id, language, role=None):
        prompts = role_questions(role, language) if role else questions(language)
        async with await self.connect() as db:
            await db.execute("""
                INSERT INTO voice_interview.sessions(id, owner_sub, language, questions)
                VALUES (%s, %s, %s, %s) ON CONFLICT (id) DO NOTHING
            """, (session_id, owner, language, Jsonb(prompts)))
            state = await self.snapshot(db, owner, session_id)
            if state["language"] != language:
                raise HTTPException(409, "language_conflict")
            if state["questions"][0].get("role") != role:
                raise HTTPException(409, "role_conflict")
            return session_response(state)

    async def history(self, owner):
        async with await self.connect() as db:
            return await (await db.execute("""
                SELECT s.id, s.language, s.questions->0->>'role' AS role,
                       s.updated_at, s.assessment IS NOT NULL AS complete,
                       (SELECT count(*) FROM voice_interview.turns t WHERE t.session_id=s.id) AS completed
                FROM voice_interview.sessions s WHERE owner_sub=%s ORDER BY updated_at DESC, id
            """, (owner,))).fetchall()

    async def commit(self, owner, session_id, number, answer):
        async with await self.connect() as db:
            await db.execute("SELECT id FROM voice_interview.sessions WHERE id=%s AND owner_sub=%s FOR UPDATE",
                             (session_id, owner))
            state = await self.snapshot(db, owner, session_id)
            if not needs_answer(state, number):
                return session_response(state)
            await db.execute("INSERT INTO voice_interview.turns(session_id, number, answer) VALUES (%s,%s,%s)",
                             (session_id, number, answer))
            answers = [*state["answers"], answer]
            assessment = None
            if len(answers) == len(state["questions"]):
                prompts = state["questions"]
                if "grading" in prompts[0]:
                    assessment = Jsonb(grade(state["language"], prompts, answers))
                else:
                    assessment = Jsonb(assess(state["language"], answers))
            await db.execute("UPDATE voice_interview.sessions SET assessment=%s, updated_at=now() WHERE id=%s",
                             (assessment, session_id))
            return session_response(await self.snapshot(db, owner, session_id))


def session_response(state):
    """Expose the stored prompts and scores while keeping the answer key out of active sessions."""
    prompts = state["questions"]
    assessment = state["assessment"]
    scored = isinstance(assessment, dict)
    return {
        **state,
        "role": prompts[0].get("role"),
        "questions": [{key: prompt[key] for key in ("number", "text", "audio")} for prompt in prompts],
        "result": assessment["result"] if scored else None,
        "assessment": assessment["items"] if scored else assessment,
    }


def needs_answer(state, number):
    if not 1 <= number <= len(state["questions"]) or number > len(state["answers"]) + 1:
        raise HTTPException(409, "out_of_order")
    return number > len(state["answers"])
