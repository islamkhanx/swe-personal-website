# Acceptance criteria and local results

**6 December 2026, Almaty.** The storyboard implementation was tested at local revision `faf6a02`. Its code and test files match the [published implementation](https://github.com/islamkhanx/swe-personal-website/commit/e1f030f784ce4469aa30c68bfc9f65ecfc8091b1). The [site register](../acceptance-tests.md) defines the hosted TC procedures. The owner requested local verification and deferred deployment. Every hosted criterion below remains pending, including the release-revision check. Local passes apply only to the paths and dependencies named in each row.

A clean checkout produced **33 storyboard passes** and four skips (three live provider samples and one deployed smoke). The public voice contract produced **17 passes**, two browser-startup failures and one deferred deployed smoke. The [JUnit results](local-test-results.xml) contain one entry for each of these 57 cases. The native Safari check, cross-feature navigation and additional voice service/room checks are recorded separately below.

| Criterion | Story | Site test | Local evidence | Local result |
| --- | --- | --- | --- | --- |
| AC-01 · View both public samples | US-01 | TC-01 | SB-14/15/21/28 and VC-01/03/04/13 | Passed locally from the portfolio homepage through both public demos in all three languages. The storyboard scene selector changed its preview. |
| AC-02 · Sign in before execution | US-01 | TC-02 | SB-10/14/28 and VC-02/09/10 | Both live entry links reached their signed-out pages from the local portfolio. The guest APIs denied private work. The signed-out storyboard demo started no job. Real Google/Clerk sign-in awaits configured credentials. |
| AC-03 · Turn notes into previewable scenes | US-02 | TC-03 | SB-01/19/25, live check SB-13 | The full local flow passed with the real OpenAI SDK and fixture output. Actual model relevance is pending. |
| AC-04 · Edit a scene and preview the result | US-02 | TC-04 | SB-01/07/19 | Passed. The edited direction appeared in the preview and persisted on reopening. A stale edit returned 409. |
| AC-05 · Answer two spoken questions | US-03 | TC-05 | VI-08 and VI-12 | The service accepted two recorded answers per language. The browser turn-detection check did not reach the listening state on this runner. |
| AC-06 · Feedback refers to actual answers | US-03 | TC-06 | VI-08 in en/ru/kk | Passed at the API. Two real transcriptions per language had corresponding assessment excerpts. The Russian case passed on retest with the revised synthetic recording. |
| AC-07 · Reopen saved work | US-04 | TC-07 | SB-01/19/24 and VI-05/08 | Saved scene edits reopened in a new app instance. Sign-out cleared the open storyboard. Interview answers and feedback survived the service restart check. Hosted reauthentication/redeployment is pending. |
| AC-08 · Clean up raw audio | US-04 | TC-08 | VI-07 | Passed in the instrumented local process. The test observed an empty temporary directory after failure and forced termination, and inspected database columns and logs. |
| AC-09 · Generate, edit and preview in all three languages | US-05 | TC-09 | SB-01/15/19, live check SB-13 | All three fixture-backed workflows passed. Changing interface language preserved the board and scene language. Real model output is pending. |
| AC-10 · Spoken questions, answers and feedback in all three languages | US-05 | TC-10 | VI-08/11/13 | All three speech-to-assessment API samples passed after the Russian retest. The room's language switch and playback/asset check passed. Automatic capture remains open under VI-12. |
| AC-11 · Find assigned profile content and submission materials | US-06 | TC-11 | Portfolio and coursework owner's submission walkthrough | Pending in this run. |
| AC-12 · Trace the deployed revision | US-06 | TC-12 | SB-23 and VC-12 HTTPS smoke tests, then match the Render revision to the submission | Pending by owner instruction. |
| AC-13 · Separate public and protected profile sections | US-07 | TC-13 | Shared identity/profile owner's two-reader and guest test | Pending in this run. |
| AC-14 · Isolate each account's work | US-07 | TC-14 | SB-08/10/24 and VI-03/04 | Passed for direct storyboard and interview APIs with distinct signed test identities. The shared profile access path awaits site integration. |
| AC-15 · Discover the owner's background and projects | US-01 | TC-15 | Portfolio owner's home-to-project navigation test | Pending in this run. |
| AC-16 · Reach contact and privacy in each language | US-01 | TC-16 | Portfolio owner's multilingual contact/notice check | Pending in this run. |
| AC-17 · Recover one storyboard after a retry | US-02 | TC-24 | SB-02–07/20/25 | Passed. Concurrent requests, a lost HTTP response and a killed worker recovered one job and one saved result. The superseded attempt could not overwrite it. |
| AC-18 · Restore committed interview turns once | US-03 | TC-25 | VI-05/06/07/14 | The API replay, concurrency and restart checks passed. The browser lost-response check did not reach the expected interruption message on this runner. |
| AC-19 · Apply the same permissions over MCP and HTTP | US-08 | TC-26 | Shared platform's Clerk OAuth/permission-parity test | Pending in this run. The feature router exposes the verified account and ownership checks for integration. |

## Storyboard case register

[Backend tests](../../tests/video-generation/test_backend.py) · [Browser tests](../../tests/video-generation/test_browser.py) · [Worker process test](../../tests/video-generation/test_worker.py)

| Case | Procedure | Result |
| --- | --- | --- |
| SB-01 | Create from the authored sample, verify the structured SDK request, edit and reopen through a fresh API instance | Passed in kk, ru and en with fixture responses |
| SB-02 | Submit three concurrent copies of one request and replay it after completion | Passed, one queue record and one board |
| SB-03 | Change a note while reusing a submission ID | Passed, 409 |
| SB-04 | Fail the queue write during creation | Passed, no orphan submission |
| SB-05 | Claim a replacement attempt and deliver stale success/failure | Passed, only the replacement committed |
| SB-06 | Fail the provider and request retry twice | Passed, the same board completed |
| SB-07 | Save two edits based on the same revision | Passed, the stale edit preserved the newer scene |
| SB-08 | Try another account's list, detail, edit and retry | Passed |
| SB-09 | Submit blank/oversized notes, an unsupported language and a malformed UUID | Four passed |
| SB-10 | Submit as guest, or with malformed, expired or wrong-origin credentials | Passed |
| SB-11 | Supply invalid scene text, duration, list size and revision | Passed |
| SB-12 | Rerun the database migration after saving a job | Passed |
| SB-13 | Call the real OpenAI model with the approved sample in each language | Three pending. No OpenAI key was configured |
| SB-14 | Open the public demo, choose a scene and follow Open app signed out | Passed |
| SB-15 | Switch the demo through all three languages and check content, title and metadata | Passed |
| SB-16 | Read and operate the Kazakh demo at 320, 390 and 1280 CSS pixels | Three passed without page-wide horizontal scrolling |
| SB-17 | Inspect landmarks/names and activate the visible-focus Open app link by keyboard | Passed |
| SB-18 | Submit an invalid note, then simulate an unavailable service | Passed, localized error and retained input |
| SB-19 | Generate, edit, preview, change UI language and reopen from history | Three passed, including the mobile editor |
| SB-20 | Drop the first creation response, reload and resubmit | Passed, same submission UUID and one board |
| SB-21 | Select a scene and navigate to the gate using a second Chromium build | Passed |
| SB-22 | Open an unavailable private board in Kazakh | Passed, localized error |
| SB-23 | Inspect the public production demo and private API over HTTPS | Pending by owner instruction |
| SB-24 | Sign out while a private scene is visible | Passed, local identity fixture |
| SB-25 | Kill the real worker during its first provider request and start its replacement | Passed using the normal heartbeat/recovery schedule and a loopback OpenAI fixture. Two provider attempts yielded one saved board |
| SB-26 | Scan the Kazakh demo, Russian form and English editor with axe WCAG A/AA rules | Passed |
| SB-27 | Open the real Safari app, select the second scene and switch to Kazakh | Passed manually in Safari 18.5. The reservation confirmation and Kazakh sample appeared |
| SB-28 | From a local portfolio build, follow View project and Open app for both projects | Six locale/project combinations passed, at 1280 px (en), 390 px (ru) and 320 px (kk). The portfolio used its two documented service-origin settings to link to the actual local hosts |

## Voice case register

These observations describe the local implementation handoff. The voice workstream subsequently revised its browser capture, recognition and release-revision checks. Follow its own matrix for later executions. [Subsequent voice revision](https://github.com/islamkhanx/swe-personal-website/commit/434f7fd1190fcd0d8556df3fec19cb827539dfff) · [Voice acceptance matrix](../voice-interview/traceability.md)

The [voice checks written first](../../tests/voice-interview/test_public_contract.py) run against an external voice origin. The concurrent voice workstream supplied the local HTTP host and the VI service and room suites. Its local implementation was committed as `d81b05e`. The [first public version of the voice tests](https://github.com/islamkhanx/swe-personal-website/blob/8fc8afde7055f88ab008c74f7278067e504306e9/tests/voice-interview/test_public_contract.py) matches the file from the storyboard workstream's tests-first commit. The observations below include reruns after the voice workstream updated its language labels and Russian recording. VC is this change's black-box suite. VI identifiers refer to the [voice workstream](../voice-interview/README.md).

| Cases | Observation | Local result |
| --- | --- | --- |
| VC-01/02 | Read the fictional question, answer and feedback, then open the signed-out practice room | Two passed |
| VC-03/04 | Verify localized titles and equivalent sample text, and switch from English to Russian | Four passed |
| VC-05 | Read and operate the Kazakh demo at 320, 390 and 1280 CSS pixels | Three passed |
| VC-06/07 | Reach the practice room by keyboard and verify the main landmark and named actions | Two passed |
| VC-08 | Run public route navigation in the Playwright Firefox and WebKit executables | Both runner launches aborted before page load (SIGABRT). Application compatibility on these runners is unverified |
| VC-09/10/11 | Attempt guest list/create/read/audio and submit an unsupported language with a signed test token | Five passed |
| VC-12 | Verify the deployed public demo and private API over HTTPS | Pending by owner instruction |
| VC-13 | Render the Russian example and open its practice room on Chromium 151 | Passed |
| VI-01–07 | Input, audio validation, two accounts, token rejection, restart/replay, concurrent turns and raw-audio failure/crash cleanup | Seven passed |
| VI-08 | Transcribe two synthetic answers, retrieve the spoken prompts and match feedback to the transcriptions | English and Kazakh passed initially. Russian originally missed “фильтр” and passed with the voice workstream's revised Russian fixture |
| VI-09 | Keyboard path and axe scan on the voice demo | Passed on retest. The initial scan reported three mismatches on the language links. After the visible language codes were included in their accessible names, the keyboard and axe checks passed. |
| VI-10/11/13 | Denied microphone, language switching on a session and question playback/assets | Three passed |
| VI-12/14 | Automatic voice turns and browser recovery after a lost acknowledgement | The headless run remained at “Waiting for microphone access…” with both the synthetic Web Audio device and Chromium’s file-backed test device. The listening and interruption assertions remain open. The backend recovery tests passed |

## Quality check coverage

| Requested coverage | Cases |
| --- | --- |
| Navigation and links | SB-14/19/21/28, VC-02/06/13 |
| Language switching and completeness | SB-01/15/19/28, VC-01/03/04, VI-08/11 |
| Responsive layouts | SB-16/19/28, VC-05 (TC-17) |
| Forms and input validation | SB-09/11/18, VC-11, VI-01/02 |
| Accessibility | SB-17/26, VC-06/07, VI-09 (TC-19) |
| Browser compatibility | SB-14/21/27, VC-08/13 |
| Error handling | SB-03–08/18/20/22/25, VI-02/04/07/10/14 |
| Deployed functionality | SB-23, VC-12 and TC-12, deferred by the owner |

## Execution environment

The local runner used macOS 15.5 on arm64, Python 3.13 for the video suite, Node 22.16, Chromium headless-shell 140.0.7339.16 and 151.0.7922.34, and native Safari 18.5. Viewports refer to CSS pixels. The feature build includes Vue and its locally authored styles. All AI responses in the regular storyboard tests are fixtures exercised through the OpenAI Python SDK. Only SB-13 uses the live provider.

Database checks used psycopg against the PostgreSQL 19 engine packaged as PGlite 0.6.1 over its local wire-protocol adapter. It multiplexes connections onto a single engine. Concurrency and crash results describe this local configuration. Hosted PostgreSQL performance and concurrency await release verification. The queue crash case ran two actual Procrastinate processes, killed the first one and allowed the normal periodic job to recover its claim.

The voice service used a local signing key, approved synthetic recordings and a local multilingual recognizer for VI-08. Instrumented recognition supplied controlled failure and interruption points in VI-01–07. Native microphones, interactive Google sign-in, an independent participant and the Render release were outside this local execution.

## Iteration 2 verification

[Final test results and hosted release evidence](iteration-2-review/release-retest.md) · [Browser JUnit report](iteration-2-review/browser-results.xml)

The [owner review](iteration-2-review/README.md) records the original screens and comments. These checks cover the fixes in the integrated site. The backend, rendering and worker tests passed 30 cases locally, including crash recovery. Two additional slide-layout tests and the integrated API/worker regression passed. Four opt-in live model cases were skipped locally. The release check exercises OpenAI separately.

| Issue | Verification |
| --- | --- |
| [ISL-14 · Language picker](https://linear.app/islamkhanx/issue/ISL-14) | Keyboard selection and form submission in all three languages. [Browser tests](../../tests/video-generation/test_browser.py) |
| [ISL-15 · Scene narration](https://linear.app/islamkhanx/issue/ISL-15) | The structured response contains scene text. Tests exercise the request instructions and three-language response processing. The release provider check uses a three-paragraph fictional note, checks coverage of its subjects and reports narration length. [Narration tests](../../tests/video-generation/test_narration.py) · [Provider check](../../scripts/check_openai.py) |
| [ISL-16 · Duration estimate](https://linear.app/islamkhanx/issue/ISL-16) | Tests cover live edits, omitted seconds, older saved timings and reopening the edit. [Timing tests](../../tests/video-generation/test_narration.py) · [Browser tests](../../tests/video-generation/test_browser.py) |
| [ISL-17 · Create video](https://linear.app/islamkhanx/issue/ISL-17) · AC-20 / TC-27 | FFmpeg decodes the MP4. The test compares each frame to its saved scene, checks audio length and caption order, and rejects stale revisions or another account’s requests. Separate tests cover slide layouts and Kazakh characters. [Render tests](../../tests/video-generation/test_render.py) · [Slide tests](../../tests/video-generation/test_slides.py) |
| [ISL-18 · Signed-in navigation](https://linear.app/islamkhanx/issue/ISL-18) | The browser follows workspace → public demo → workspace with one test identity and signs out from the demo. [Browser tests](../../tests/video-generation/test_browser.py) |
