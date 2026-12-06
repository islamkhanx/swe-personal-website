BEGIN;
SELECT pg_advisory_xact_lock(hashtext('pws.voice_interview.schema'));
CREATE SCHEMA IF NOT EXISTS voice_interview;
CREATE TABLE IF NOT EXISTS voice_interview.sessions (
    id uuid PRIMARY KEY,
    owner_sub text NOT NULL,
    language text NOT NULL CHECK (language IN ('kk', 'ru', 'en')),
    questions jsonb NOT NULL,
    assessment jsonb,
    updated_at timestamptz NOT NULL DEFAULT now()
);
CREATE INDEX IF NOT EXISTS voice_sessions_owner_time
    ON voice_interview.sessions(owner_sub, updated_at DESC);
CREATE TABLE IF NOT EXISTS voice_interview.turns (
    session_id uuid REFERENCES voice_interview.sessions(id) ON DELETE CASCADE,
    number smallint NOT NULL CHECK (number > 0),
    answer text NOT NULL CHECK (length(answer) BETWEEN 1 AND 12000),
    PRIMARY KEY (session_id, number)
);
COMMIT;
