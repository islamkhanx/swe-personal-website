CREATE SCHEMA IF NOT EXISTS video_generation;

CREATE TABLE IF NOT EXISTS video_generation.storyboards (
    id uuid PRIMARY KEY,
    owner_id text NOT NULL,
    submission_id uuid NOT NULL,
    input_hash text NOT NULL,
    language text NOT NULL CHECK (language IN ('kk', 'ru', 'en')),
    note text NOT NULL CHECK (char_length(note) BETWEEN 1 AND 8000),
    status text NOT NULL CHECK (status IN ('queued', 'running', 'ready', 'failed')),
    attempt uuid,
    revision integer NOT NULL DEFAULT 0,
    scenes jsonb,
    created_at timestamptz NOT NULL DEFAULT now(),
    UNIQUE (owner_id, submission_id),
    CHECK ((status = 'running') = (attempt IS NOT NULL)),
    CHECK ((status = 'ready') = (scenes IS NOT NULL)),
    CHECK (scenes IS NULL OR (jsonb_typeof(scenes) = 'array' AND jsonb_array_length(scenes) = 3))
);

CREATE INDEX IF NOT EXISTS video_generation_owner_history
    ON video_generation.storyboards (owner_id, created_at DESC, id DESC);
