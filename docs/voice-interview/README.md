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
