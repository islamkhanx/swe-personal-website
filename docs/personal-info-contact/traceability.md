# Personal profile and contact traceability

The [About Me owner review](about-me-review.md) links 16 timestamped observations to recording frames. The [implementation and verification record](about-me-implementation.md) maps each observation to the revised profile and its checks. Earlier results below retain their original scope.

**26 distinct local cases passed.** Sixteen browser cases ran in each of Chromium, Firefox and Safari. Ten API and rendered-content cases ran once, giving **58 passing executions**. Hosted PC-22 is pending by owner decision. The [run record](evidence.md) identifies the tested code, fixtures, limitations and local capture details.

## Site acceptance criteria

All 19 baseline criteria retain their original story and test IDs. The results below describe this workstream. Full-product and hosted results belong in the [site acceptance register](../acceptance-tests.md). Service execution, storage, audio and MCP have separate owners. Their site tests remain linked even when this suite contributes no evidence.

| AC | Story | Requirements | Site test | Acceptance target and verification | Profile result |
| --- | --- | --- | --- | --- | --- |
| AC-01 | US-01 | FR-01, FR-16, NFR-03 | TC-01 | PC-02, PC-26 and local walkthroughs from the profile to both public input/result examples | Passed locally with both peer apps running |
| AC-02 | US-01 | FR-09, FR-16, NFR-05 | TC-02 | PC-02, PC-26 and guest entry into both app sign-in screens | Entry passed locally. Direct job authorization belongs to each service |
| AC-03 | US-02 | FR-14 | TC-03 | Generate relevant scenes from a note and open a preview | Covered by the storyboard suite. No profile result |
| AC-04 | US-02 | FR-14, NFR-06 | TC-04 | Edit a scene and compare its updated preview | Covered by the storyboard suite. No profile result |
| AC-05 | US-03 | FR-15, NFR-06 | TC-05 | Complete two spoken interview turns | Covered by the voice suite. No profile result |
| AC-06 | US-03 | FR-15 | TC-06 | Assessment refers to answers actually given | Covered by the voice suite. No profile result |
| AC-07 | US-04 | FR-09, FR-17, NFR-09 | TC-07 | Reopen saved work with the correct account | Covered by workspace and service tests. No profile result |
| AC-08 | US-04 | FR-15, FR-17, NFR-10 | TC-08 | Audio cleanup after transcription, failure and crash | Covered by the voice suite. No profile result |
| AC-09 | US-05 | FR-14, FR-18, NFR-08 | TC-09 | Generate, edit and preview in each language | Covered by the storyboard suite. No profile result |
| AC-10 | US-05 | FR-15, FR-17, FR-18, NFR-08 | TC-10 | Spoken interview and feedback in each language | Covered by the voice suite. No profile result |
| AC-11 | US-06 | FR-01–06, NFR-04 | TC-11 | PC-01, 04, 05, 20, 21 and 25 locate the required biography, subjects, work, activities, contact and privacy | Public topic checks passed locally. Coursework submission and the brief’s grade-disclosure conflict remain open |
| AC-12 | US-06 | NFR-07 | TC-12 | PC-22 compares the HTTPS service revision to the full submitted Git SHA, then exercises each localized public journey | Pending. Owner deferred hosted testing |
| AC-13 | US-07 | FR-09–13, NFR-04, NFR-05, NFR-09 | TC-13 | PC-12–19, 23, 24 and 27 cover guest denial, two signed test identities, empty sections, sign-out and private-source handling | Passed with disposable signed sessions and fictional text. Live Clerk/Google accounts and protected assets were not exercised. The owner selected no protected assets or copy |
| AC-14 | US-07 | FR-12, FR-13, FR-17, NFR-04, NFR-05 | TC-14 | Keep saved storyboards and interview histories isolated per account | Covered by workspace and service tests. No profile result |
| AC-15 | US-01 | FR-01–05, FR-10 | TC-15 | PC-01–04, 06, 21, 25 and 26 cover both projects before the background, the skills they demonstrate, interests and section navigation | Passed locally |
| AC-16 | US-01 | FR-06–08, NFR-04 | TC-16 | PC-03, 05, 07, 09, 11, 21 and 25 cover the approved GitHub link and accessible, localized privacy copy | Passed locally in kk, ru and en. The privacy page identifies site-wide provider/retention details as draft |
| AC-17 | US-02 | FR-14, FR-17, NFR-09 | TC-24 | Recover one accepted generation and result after retry | Covered by the storyboard suite. No profile result |
| AC-18 | US-03 | FR-15, FR-17, NFR-09 | TC-25 | Restore committed interview turns exactly once | Covered by the voice suite. No profile result |
| AC-19 | US-08 | FR-09, FR-17, FR-19, NFR-05 | TC-26 | Compare MCP and HTTP access permissions and inspect the service catalogue | Profile exports a read-only HTTP router. Full catalogue, delegation and account tests belong to shared identity/MCP |

## Feature test results

**Three engines** means Chromium 158, Firefox 141 and Safari 18.5, each against a locally served production build. The [browser results](evidence/browser-results.json) record each case and engine. The [backend suite](../../tests/personal-info-contact/test_backend.py) uses the real router, token verification and file reader. PC-22 is defined in the [hosted test](../../tests/personal-info-contact/hosted.spec.mjs).

| Case | Check | Site test | Execution | Result |
| --- | --- | --- | --- | --- |
| PC-01 | Root landing, identity, primary navigation, project directory and contact | TC-15, TC-16 | Three engines | Pass |
| PC-02 | Work-first order and distinct public demo and app links | TC-01, TC-02, TC-15 | Three engines | Pass |
| PC-03 | Change languages while preserving the current profile topic | TC-16, TC-23 | Three engines plus contact/privacy switches also checked interactively | Pass |
| PC-04 | Localized subjects, roles, training, activities and goals | TC-11, TC-15, TC-23 | Three engines. Exact text also covered by PC-25 | Pass |
| PC-05 | GitHub destination, privacy and return path in each language; no form | TC-16, TC-23 | Three engines | Pass |
| PC-06 | Four public pages in three locales at 320, 768 and 1440 CSS pixels with 120% root text | TC-17 | Three engines | Pass |
| PC-07 | Skip link targets the main landmark; visible focus and keyboard activation | TC-19 | Focus and activation in three engines. Physical Tab/Return path in Chromium | Pass |
| PC-08 | axe WCAG A/AA checks on profile, contact, privacy and projects | TC-19 | Three engines, four pages each | Pass, zero reported violations |
| PC-09 | Localized titles, metadata, one H1, three language alternates | TC-19, TC-23 | Three engines | Pass |
| PC-10 | Unknown route returns 404 and a localized way home | TC-23 | Three engines | Pass |
| PC-11 | Public profile → contact → privacy with scripts disabled | TC-15, TC-16 | Three engines | Pass |
| PC-12 | Guest gets readable public profile and HTTP 401/no-store for details | TC-13, TC-20 | Three engines | Pass |
| PC-13 | Fresh guest and signed-out requests denied; authenticated read succeeds | TC-13 | API | Pass |
| PC-14 | Two separately signed test identities read identical fixed details in three locales | TC-13, TC-23 | API | Pass |
| PC-15 | Bad, expired, wrong-issuer/origin or incomplete session rejected | TC-13 | API | Pass |
| PC-16 | Unsupported locale rejected and write method returns 405 | TC-13, TC-23 | API | Pass |
| PC-17 | Unpublished details return null; invalid private file returns a safe, retryable error | TC-13, TC-23 | API | Pass |
| PC-18 | Missing authentication configuration denies bearer reads without disclosure | TC-13, TC-20 | API | Pass |
| PC-19 | Raw editorial sources and private fixture absent from public routes/bundles | TC-13, TC-20 | API and build | Pass |
| PC-20 | Correct chart in each language, readable term table, anecdote and alternatives | TC-11, TC-19, TC-23 | Three engines. Exact qualifications in PC-25 | Pass |
| PC-21 | Owner-selected interests, working section anchors and GitHub contact | TC-15, TC-16, TC-20 | Three engines | Pass |
| PC-22 | Deployed HTTPS revision, guest access, contact and privacy | TC-12, TC-16 | Render | Pending by owner decision |
| PC-23 | Reader fetch error, retry, displayed details and sign-out clearing | TC-13, TC-23 | Three engines, browser identity/network fixtures | Pass |
| PC-24 | Late response cannot restore reader text after sign-out | TC-13 | Three engines, delayed browser fixture | Pass |
| PC-25 | Rendered public facts, grade qualifications and all privacy sections match source translations | TC-11, TC-20, TC-23 | API and built HTML | Pass |
| PC-26 | Configured peer handoff, locale, unsupported origin and missing-peer recovery | TC-01, TC-02, TC-23 | API | Pass |
| PC-27 | Public build directory rejected as a private-content source | TC-13, TC-20 | API | Pass |

The [runbook](README.md) reproduces the build and tests for TC-22. TC-18 needs an independent usability participant. Translation sign-off and live provider testing are separate review tasks. Contact uses a link, so validation applies to the reader API, locale and configured service origins. No contact form collects visitor data.
