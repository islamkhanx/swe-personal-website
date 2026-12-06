# Video Presentation Generator

[ISL-11](https://linear.app/islamkhanx/issue/ISL-11) covers a creator's path from a note to three editable scenes in Kazakh, Russian or English. The public project page shows the library-book example from CNT-DEMO-01. A signed-in creator can generate a storyboard, edit the title, visual direction and narration, preview each scene, and turn the saved storyboard into a narrated MP4. The editor estimates duration from the narration. [Iteration 2 review](iteration-2-review/README.md)

| Ownership | Mount or files |
| --- | --- |
| Video frontend | `frontend/video-generation/` owns the Vue public demo at `/:locale/projects/storyboard`, the workspace at `/:locale/app/storyboards` and an individual storyboard at `/:locale/app/storyboards/:id`. |
| Video backend | `backend/video_generation/` owns the FastAPI router under `/api/video/storyboards`, the PostgreSQL schema `video_generation`, the Procrastinate queue `video_generation` and the OpenAI adapter. |
| Video verification | `tests/video-generation/` and this directory. [Traceability and execution results](traceability.md) |
| Voice verification | The independent public voice checks written first for this request live in `tests/voice-interview/test_public_contract.py`. The [voice workstream](../voice-interview/README.md) owns its implementation and additional tests. |
| Site integration | The shell owns navigation, Google-only Clerk sign-in, account identity, the common workspace, approved MCP operations and Render deployment. Import the video router and Vue component at the routes above. |

One OpenAI Responses request sends the note and language with `store=false`. It generates three scenes grounded in the note. PostgreSQL stores the creator’s scenes and edits. Each scene’s estimated duration uses 150 words per minute. Older scenes retain their saved duration until their narration changes.

**Create video** takes the saved revision and sends each scene’s narration to OpenAI for speech synthesis. The API draws a 1280 × 720 slide from the saved title, narration and visual direction, then uses FFmpeg to combine the slides, voice and captions. A scene stays on screen long enough for its spoken line. The browser offers playback and an MP4 download. The API removes its temporary render files when the request finishes. [Acceptance register](../acceptance-tests.md#video-creators)

## HTTP contract

| Method and path relative to `/api/video/storyboards` | Operation |
| --- | --- |
| POST / | Supply `submission_id` (a fresh UUID per intended submission), `language` and `note`. A repeated request with the same input returns the same job and URL. Changing the input under that ID returns 409. |
| GET / | List the current account's jobs and saved storyboards. |
| GET /{id} | Read the current state and, once ready, the editable scenes and revision. |
| PUT /{id}/scenes/{number} | Replace one 1-based scene with its expected board revision. Stale edits return 409. |
| POST /{id}/video?revision=N | Render the creator’s saved revision. Returns a private MP4 and scene durations. A stale revision returns 409. A busy renderer returns 429 and a retry interval. |
| POST /{id}/retry | Requeue a failed generation on the same job. Retrying an active or completed request returns its current state. |

The browser authenticates using a current Clerk session token. Every operation filters by verified account. The service commits the submission and its Procrastinate task together. The worker calls OpenAI outside the transaction. A replacement worker claims a fresh attempt token. Only the holder of the current token can write the result. A successful job has exactly one editable scenes array.

## Run locally

Use Python 3.12+, Node 22 with npm, and FFmpeg with the H.264 and AAC encoders on the API host. The standalone host and the integrated Vue/FastAPI site use the same components. Run the following from the repository root.

```sh
python3 -m venv backend/video_generation/.venv
. backend/video_generation/.venv/bin/activate
python -m pip install -r backend/video_generation/requirements.txt
npm ci --prefix frontend/video-generation
npm --prefix frontend/video-generation run build
python -m uvicorn backend.video_generation.standalone:app --host 127.0.0.1 --port 8711
```

Open [the English demo](http://127.0.0.1:8711/en/projects/storyboard). The same path accepts `kk` or `ru`. The public walkthrough works with just the frontend build. For live generation, configure the following in the environment of the indicated process.

| Setting | Used by | Value |
| --- | --- | --- |
| `VITE_CLERK_PUBLISHABLE_KEY` | Standalone frontend build | Publishable key for the site's Google-only Clerk application. Set it before `npm run build`. The integrated shell may pass its existing Clerk instance. |
| `CLERK_ISSUER`, `CLERK_JWT_KEY`, `CLERK_AUTHORIZED_PARTIES` | Standalone HTTP host | The site's issuer URL, session verification public PEM and comma-separated allowed web origins. Include the exact local origin for development. The integrated router takes the shared identity dependency. |
| `DATABASE_URL` | HTTP host, migration and worker | Same PostgreSQL database. The migration creates the feature tables and installs the initial Procrastinate schema if needed. An existing queue needs the schema matching Procrastinate 3.12. |
| `OPENAI_API_KEY` | Worker and API | The worker generates storyboards and the API synthesizes the saved narration when the creator requests a video. |
| `STORYBOARD_TTS_MODEL` | API, optional | Defaults to `gpt-4o-mini-tts` with the Alloy voice. |
| `STORYBOARD_MODEL` | Worker, optional | Defaults to `gpt-4.1-mini`. The model must support structured outputs through the Responses API. |

After configuring PostgreSQL, run the migration once. Then start the worker in another terminal using the same virtual environment and the worker settings above.

```sh
python -m backend.video_generation.migrate
python -m procrastinate -a backend.video_generation.worker.app worker -q video_generation -c 2
```

## Mount in the shared site

The router expects a dependency that returns the stable authenticated account ID as a string. Build the Vue feature with the shell's bundler or serve the standalone build, including its `/video-assets/` directory.

```python
from backend.video_generation.api import build_router

app.include_router(build_router(require_account))
```

Import `frontend/video-generation/src/StoryboardApp.vue` for the three routes in the ownership table. Pass `locale`, `demo` (true on the public detail route), `boardId` (individual job route) and a reactive `identity` with `ready`, `account`, `token()`, `signIn()` and `signOut()`. An initialized Clerk instance can be wrapped with `clerkIdentity(clerk)` from `src/identity.js`. Dispose its listener when the shell unmounts it. Links to canonical locale URLs work with the site router or ordinary page navigation.

## Run the tests

The database tests create synthetic accounts and jobs. Set `STORYBOARD_TEST_DSN` to a disposable PostgreSQL database and `STORYBOARD_WORKER_TEST_DSN` to a disposable worker database. The worker suite starts two subprocesses and kills its own first worker during a local provider request. The ordinary test run uses signed test identities and a fixture Responses endpoint.

```sh
python -m pip install -r tests/video-generation/requirements.txt
python -m playwright install chromium firefox webkit
python -m pytest -q tests/video-generation
```

Set `STORYBOARD_SECOND_CHROMIUM` to a second installed headless-shell executable for the cross-version case. Set `STORYBOARD_LIVE_OPENAI=1` and `OPENAI_API_KEY` to enable the three opt-in model samples. The later HTTPS smoke reads `STORYBOARD_RELEASE_URL`. The voice contract suite reads `VOICE_BASE_URL`, an optional signed `VOICE_TEST_TOKEN` for its form check and `VOICE_SECOND_CHROMIUM` for its second browser build. Its hosted smoke requires both `VOICE_RELEASE_URL` and the full expected commit in `VOICE_RELEASE_SHA`.

```sh
python -m pytest -q tests/voice-interview/test_public_contract.py
```

[Execution matrix](traceability.md) · [First prompt, output and review](implementation-evidence.md) · [OpenAI structured outputs](https://developers.openai.com/api/docs/guides/structured-outputs) · [Transactional queue integration](https://procrastinate.readthedocs.io/en/stable/howto/production/external_connection.html)
