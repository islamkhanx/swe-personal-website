# Voice interview implementation contract

[ISL-12](https://linear.app/islamkhanx/issue/ISL-12) owns the candidate journey from the public interview example to a saved practice session. The portfolio, storyboard and shared platform can be built in parallel.

| Owner | Files and integration points |
| --- | --- |
| Voice frontend | `frontend/voice-interview/`. Mount the public demo at `/:locale/projects/interview`, the start/history screen at `/:locale/app/interviews`, and a session at `/:locale/app/interviews/:id`. Accept the shell's current Clerk session and preserve the session ID across UI language changes. |
| Voice backend | `backend/voice_interview/`. Mount its FastAPI router at `/api/voice/interviews`. The host supplies its verified account dependency and PostgreSQL connection configuration. Voice owns the `voice_interview` database schema, speech recognition, questions, turn commits and assessments. |
| Voice verification | `tests/voice-interview/` and `docs/voice-interview/`. Use VI test IDs for feature checks and keep the coursework AC/TC identifiers. |
| Shared platform | The site shell, Google-only Clerk configuration, account workspace, MCP registry, shared infrastructure and release deployment. Link directly to the voice routes and mount the router once. |
| Portfolio and storyboard | The homepage, contact and project index, fixed profile content and all storyboard code. The public interview example reads the approved CNT-DEMO-02 record from the shared content inventory. |

The feature can run on its own origin during development. Its standalone entry points exercise the same feature code the site shell mounts. Authentication is required for session creation, history, audio submission and answers. The public entry shows a fictional example before sign-in. Select a practice language before starting. Speak one answer per question, pause for automatic end-of-speech detection, or finish the answer with the keyboard. Reopen a session to recover the committed turns and assessment.

| HTTP operation | Contract |
| --- | --- |
| POST /api/voice/interviews | Supply a supported language and stable client-generated session UUID. Repeating the creation request recovers the caller's session. |
| GET /api/voice/interviews | List the caller's sessions with language, progress and status. |
| GET /api/voice/interviews/{id} | Return ordered questions, completed text answers, the current turn and final feedback if complete. |
| PUT /api/voice/interviews/{id}/turns/{number} | Send a bounded, mono 16 kHz PCM WAV body for the displayed turn. Authorize before reading speech. Acknowledge after the text commits. Replaying an acknowledged turn returns the current state. |
| Question playback | Authored questions have matching recorded synthetic prompts in kk, ru and en. The text beside the playback control is the accessible alternative. |

Keep the interview language fixed once a session exists. Speech processing uses memory, and PostgreSQL holds text and progress. A disconnect or failed transcription leaves the current turn available to repeat. A competing commit can only advance the current turn once. The public demo, private history and production speech engine have separate verification cases. The [traceability matrix](traceability.md) records the full site's ACs and the voice evidence each contributes.

## Run and integrate

Use Node 22+, Python 3.12, a UTF-8 PostgreSQL database and `psql`. From the repository root:

```sh
python3.12 -m venv backend/voice_interview/.venv
. backend/voice_interview/.venv/bin/activate
python -m pip install -r backend/voice_interview/requirements.txt
npm ci --prefix frontend/voice-interview
npm --prefix frontend/voice-interview run build
psql "$DATABASE_URL" -v ON_ERROR_STOP=1 -f backend/voice_interview/schema.sql
uvicorn backend.voice_interview.app:app --host 127.0.0.1 --port 8012
```

Open [the English example](http://127.0.0.1:8012/en/projects/interview), [the Kazakh example](http://127.0.0.1:8012/kk/projects/interview) or [the Russian example](http://127.0.0.1:8012/ru/projects/interview). The public example works without account configuration. The live standalone room uses `DATABASE_URL`, the dedicated PWS application's `CLERK_PUBLISHABLE_KEY` and `CLERK_ISSUER`, and an explicit comma-separated `CLERK_AUTHORIZED_PARTIES` list of browser origins. Configure Google as the only provider in the shared Clerk application. The verifier reads the instance JWKS or an optional pinned PEM public key in `CLERK_JWT_KEY`. No Clerk secret or speech API key is required. The first model load downloads weights unless `VOICE_WHISPER_MODEL` points to a prepared local directory. Provision the model before serving candidates.

| Integration | What to mount |
| --- | --- |
| FastAPI | `app.include_router(create_router(dsn, owner_dependency=verified_owner))` from `backend.voice_interview.api`. The dependency returns an immutable, verified account subject. Use one namespace per issuer. Run the schema migration before serving requests. |
| Vue | Import `VoiceInterview.vue` and `matchVoiceRoute` from `frontend/voice-interview/src`. Supply `route` and `auth`. The reactive `auth.state` has `status` (loading, guest, member or unavailable) and `user` (stable ID or null). Supply `token()`, `signIn()`, `signOut()` and `load()`. |
| Static assets | Serve `frontend/voice-interview/public/voice-assets/` at `/voice-assets/`; keep versioned question files available to older sessions. The standalone build includes these assets. The feature CSS is scoped to its surface. |
| Private workspace | Use the authenticated list endpoint for candidate-owned entries. Use `/:locale/app/interviews/:id` for resume/review. History and direct reads use the same verified owner. |
| Audio and feedback | The browser records 16 kHz mono WAV in memory and stops after a speech pause or manual completion. The backend recognizes speech locally and commits text before acknowledging. Two authored questions have pre-rendered speech in each language. Coaching selects excerpts from each answer and offers a localized next step based on actions, measurements or observations. [Speech assets and credits](assets.md) |
| Release | The actual Google sign-in, production PostgreSQL and Render deployment belong to the shared release workstream. The decision on 6 December was to keep deployment pending and run this implementation locally. |
