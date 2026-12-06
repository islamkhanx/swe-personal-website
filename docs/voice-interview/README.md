# Voice interview implementation contract

[ISL-12](https://linear.app/islamkhanx/issue/ISL-12) owns the candidate journey from the public interview example to a saved practice session. The portfolio, storyboard and shared platform can be built in parallel.

| Owner | Files and integration points |
| --- | --- |
| Voice frontend | `frontend/voice-interview/`. Mount the public demo at `/:locale/projects/interview`, the start/history screen at `/:locale/app/interviews`, and a session at `/:locale/app/interviews/:id`. Accept the shell's current Clerk session and preserve the session ID across UI language changes. |
| Voice backend | `backend/voice_interview/`. Mount its FastAPI router at `/api/voice/interviews`. The host supplies its verified account dependency and PostgreSQL connection configuration. Voice owns the `voice_interview` database schema, speech recognition, questions, turn commits and assessments. |
| Voice verification | `tests/voice-interview/` and `docs/voice-interview/`. Use VI test IDs for feature checks and keep the coursework AC/TC identifiers. |
| Shared platform | The site shell, Google-only Clerk configuration, account workspace, MCP registry, shared infrastructure and release deployment. Link directly to the voice routes and mount the router once. |
| Portfolio and storyboard | The homepage, contact and project index, fixed profile content and all storyboard code. The public interview example reads the approved CNT-DEMO-02 record from the shared content inventory. |

The feature can run on its own origin during development. Its standalone entry points exercise the same feature code the site shell mounts. Authentication is required for session creation, history, audio submission and answers. The public entry shows a fictional example before sign-in. Choose a junior role and a practice language independently. Java candidates trace the contents of a set, data analysts compare two SQL counts, and machine-learning candidates calculate precision before and after a new prediction. Speak one answer per question, pause for automatic end-of-speech detection, or finish the answer with the keyboard. Reopen a session to recover the committed turns and assessment.

| HTTP operation | Contract |
| --- | --- |
| POST /api/voice/interviews | Send a stable client-generated session UUID, a language (kk, ru or en) and a role (java, data or ml). Repeating the same request recovers the session. Clients from the original release can still omit the role for the original coaching interview. |
| GET /api/voice/interviews | List the caller's sessions with language, progress and status. |
| GET /api/voice/interviews/{id} | Return ordered questions, completed text answers, the current turn and final feedback if complete. |
| PUT /api/voice/interviews/{id}/turns/{number} | Send a bounded, mono 16 kHz PCM WAV body for the displayed turn. Authorize before reading speech. Acknowledge after the text commits. Replaying an acknowledged turn returns the current state. |
| Question playback | Authored questions have matching recorded synthetic prompts in kk, ru and en. The text beside the playback control is the accessible alternative. |

Keep the interview language fixed once a session exists. Speech processing uses memory, and PostgreSQL holds text and progress. A disconnect or failed transcription leaves the current turn available to repeat. A competing commit can only advance the current turn once. The public demo, private history and production speech engine have separate verification cases. The [traceability matrix](traceability.md) records the full site's ACs and the voice evidence each contributes.

The [owner review](owner-review-2026-12-06/README.md) includes the original screenshots and transcript. The [dialogue](owner-review-2026-12-06/dialogue.md) and [retest results](owner-review-2026-12-06/retests.md) trace the five fixes through release and owner acceptance.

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

Open [the English example](http://127.0.0.1:8012/en/projects/interview), [the Kazakh example](http://127.0.0.1:8012/kk/projects/interview) or [the Russian example](http://127.0.0.1:8012/ru/projects/interview). The public example works without account configuration. The live standalone room uses `DATABASE_URL`, the dedicated PWS application's `CLERK_PUBLISHABLE_KEY` and `CLERK_ISSUER`, and an explicit comma-separated `CLERK_AUTHORIZED_PARTIES` list of browser origins. Configure Google as the only provider in the shared Clerk application. The verifier reads the instance JWKS or an optional pinned PEM public key in `CLERK_JWT_KEY`. No Clerk secret or speech API key is required. English and Kazakh use the Vosk models `vosk-model-small-en-us-0.15` and `vosk-model-small-kz-0.42`. Russian uses Whisper large-v3-turbo INT8. The engines can download their models on first use. For offline operation set `VOICE_EN_MODEL`, `VOICE_KK_MODEL` and `VOICE_WHISPER_MODEL` to the respective extracted directories. Provision all three before serving candidates.

| Integration | What to mount |
| --- | --- |
| FastAPI | `app.include_router(create_router(dsn, owner_dependency=verified_owner))` from `backend.voice_interview.api`. The dependency returns an immutable, verified account subject. Use one namespace per issuer. Run the schema migration before serving requests. |
| Vue | Import `VoiceInterview.vue` and `matchVoiceRoute` from `frontend/voice-interview/src`. Supply `route` and `auth`. The reactive `auth.state` has `status` (loading, guest, member or unavailable) and `user` (stable ID or null). Supply `token()`, `signIn()`, `signOut()` and `load()`. |
| Static assets | Serve `frontend/voice-interview/public/voice-assets/` at `/voice-assets/`; keep versioned question files available to older sessions. The standalone build includes these assets. The feature CSS is scoped to its surface. |
| Private workspace | Use the authenticated list endpoint for candidate-owned entries. Use `/:locale/app/interviews/:id` for resume/review. History and direct reads use the same verified owner. |
| Audio and feedback | The browser records 16 kHz mono WAV in memory and stops after a speech pause or manual completion. Render transcribes the recording with OpenAI. The standalone runtime can use local recognition. Each role has two linked, prerecorded questions per language. Each correct answer earns one point. A score of 1/2 or 2/2 passes the practice exercise. The saved result pairs each question with its answer, mark and explanation. Earlier interviews retain their original dialogue and coaching. [Speech assets and credits](assets.md) |
| Release | The integrated site uses Google sign-in and PostgreSQL on Render. [Recorded owner review](owner-review-2026-12-06/README.md) · [Role, scoring and navigation retests](owner-review-2026-12-06/retests.md) |

## Run the checks

From the repository root and the activated Python environment, install the test dependencies and the browser engines. The suite creates synthetic accounts with ephemeral signed tokens and starts its own loopback API. Use a dedicated disposable test database. The production app never imports the fixtures.

```sh
python -m pip install -r tests/voice-interview/requirements.txt
python -m playwright install chromium firefox webkit
node --test tests/voice-interview/routes.test.mjs
export VOICE_TEST_DATABASE_URL='postgresql://localhost/voice_interview_qa'
python -m pytest tests/voice-interview -v
```

To include speech QA, put the Piper 1.9.0 model and config for each [credited voice](assets.md) in a temporary directory as `en.onnx`, `en.onnx.json`, `ru.onnx`, `ru.onnx.json`, `kk.onnx` and `kk.onnx.json`. With FFmpeg on the path:

```sh
python -m pip install piper-tts==1.9.0
export VOICE_TEST_AUDIO_DIR=/tmp/pws-fictional-answers
python tests/voice-interview/generate_speech.py answers /path/to/piper-voices "$VOICE_TEST_AUDIO_DIR"
python -m pytest tests/voice-interview -v
```

On macOS, append `--ru-system-voice Milena` to the generator command to test a second Russian speaker. English and Kazakh use the same generated scripts on both platforms. `VOICE_SINGLE_PROCESS_CHROMIUM=1` selects in-process Chromium for hosts that restrict child renderers. Set `VOICE_SECOND_CHROMIUM` to a second Chromium executable to run VC-13. The optional installed-browser fixture serves the production build with a synthetic microphone and ephemeral identity at `http://127.0.0.1:8712/en/app/interviews`:

```sh
PYTHONPATH=. python tests/voice-interview/browser_fixture.py
```

Use `?denied` on a fixture session URL to exercise microphone denial. The fixture's accessibility/audio button audits the rendered feature and decodes all six prompts. Use normal browser controls to start, speak through the synthetic device and reopen the completed session. The production entry serves only the public example or an authenticated workspace.

For the deferred release smoke, set `VOICE_RELEASE_URL` to the public HTTPS origin and `VOICE_RELEASE_SHA` to its reviewed 40-character Git commit. The release API reads Render's `RENDER_GIT_COMMIT`. Run `python -m pytest tests/voice-interview/test_public_contract.py -k vc12` to verify the revision, all three public demos, app links, question audio and private API boundary. [Execution results](test-results.md) · [Acceptance matrix](traceability.md)
