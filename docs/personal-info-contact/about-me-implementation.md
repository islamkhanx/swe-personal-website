# About Me changes from the owner walkthrough

The [recorded review](about-me-review.md) contains 16 timestamped findings from the 5 min 55.68 s Safari recording. Its screenshots show the site as the owner saw it. The decisions below describe the revision in response. Each AM identifier links to the timestamp, the owner's words or paraphrase, and a frame from the recording.

## Owner decisions

On 6 December 2026 the owner requested “about me page review. screenshots, statemtns from this video must be later passed to evidence”. After the review, the owner instructed “ok now do all tasks, fast!” and selected **Publish the changes and review evidence**, authorizing publication of the revision and the 16 review frames, including the selected GPA material. Six frames have opaque covers over work achievements or goal values that the revised site reserves for signed-in readers. The original recording and unmasked packet are retained separately.

The owner approved a **47-minute 10K** and **600 m in a swim session**. The owner supplied a fuller public account of attending the **Kazakh-Turkish Lyceum, Kyzylorda**. In grade 9 he won the national physics olympiad and in grade 10 he joined the national physics team. He earned bronze at IJSO and the Zhautykov Olympiad, silver at Tuymaada, and did not qualify for IPhO. In grade 10 he earned a perfect SAT Subject Test score and IELTS 7. In grade 11 he earned an SAT superscore of 1510 over three attempts and Duolingo 140. The owner identified the school and city in a follow-up. The SAT Subject Test subject was unspecified. The 1510 figure is a superscore across attempts.

## From feedback to implementation

| Finding and original frame | Implementation decision | Acceptance coverage |
| --- | --- | --- |
| [AM-01 · Biography opening](about-me-review.md#am-01) | Open with the introduction, then professional experience. Reach the two projects from the header. | FR-01, TC-15, PC-02 |
| [AM-02 · Distinct project cards](about-me-review.md#am-02) | On Projects, group each preview with its own name, description, View project and Open app actions. | FR-01, FR-04, TC-01, PC-02 |
| [AM-03 · Work before education](about-me-review.md#am-03) | Put the Kaspi career progression immediately after the introduction, before KBTU. | FR-01, TC-15, PC-02 |
| [AM-04 · Career timeline](about-me-review.md#am-04) | Expose each role, date range and a short summary together. Keep professional training distinct from employment. | FR-03, TC-15, TC-23, PC-04 |
| [AM-05 · Running and swimming](about-me-review.md#am-05) | Give each sport its own panel with the owner-approved result and the appropriate units. | FR-03, TC-20, PC-21 |
| [AM-06 · One place for goals](about-me-review.md#am-06) | Guests see the topic and sign-in action. Signed-in readers can read the goals in one place. | FR-05, FR-12, TC-11, TC-13, PC-12, PC-23 |
| [AM-07 · Work details for readers](about-me-review.md#am-07) | Keep roles, dates and summaries public. Select the previous detailed role achievements as the reader section. | FR-03, FR-12, TC-13, PC-12, PC-23 |
| [AM-08 · Completed subjects](about-me-review.md#am-08) | Retain the three verified completed subjects in a compact list, separate from other coursework. | FR-02, TC-11, TC-23, PC-04 |
| [AM-09 · Native GPA chart](about-me-review.md#am-09) | Put the data-driven chart immediately after the KBTU introduction, available before interaction. | FR-02, NFR-03, TC-20, TC-23, PC-20 |
| [AM-10 · Chart and PP2 copy](about-me-review.md#am-10) | Keep one short interpretation and the owner’s PP2 anecdote. Offer exact terms and values in a labelled data table. | FR-02, NFR-03, TC-20, TC-23, PC-20 |
| [AM-11 · GitHub contact](about-me-review.md#am-11) | Preserve the GitHub destination, Contact screen and public privacy link the owner endorsed. | FR-06, TC-16, PC-05 |
| [AM-12 · Stable account label](about-me-review.md#am-12) | Avoid an incorrect account action during session initialization and across real document navigation. | FR-09, TC-13, PC-28 |
| [AM-13 · Signed-in difference](about-me-review.md#am-13) | The invitation identifies the available topics. Authentication reveals actual goals and work detail. Sign-out clears reader content, including after delayed responses. | FR-12, FR-13, TC-13, PC-12, PC-23, PC-24 |
| [AM-14 · Translations](about-me-review.md#am-14) | Preserve equivalent routes, controls and content across Kazakh, Russian and English. The owner’s initial positive reaction concerned the captured session. Final linguistic review of all three locales remains open. | FR-07, FR-08, TC-23, PC-04, PC-09 |
| [AM-15 · School after university](about-me-review.md#am-15) | Interpret “after that thing” as after the KBTU chart, PP2 and coursework. Use the owner's subsequent school results and preserve their grade-level qualifications. | FR-02, TC-11, TC-20, PC-04, PC-20 |
| [AM-16 · Remove the sidebar](about-me-review.md#am-16) | Remove the profile’s section navigation. Retain the main header and ordered section headings on desktop and mobile. | FR-01, TC-15, PC-01, PC-02 |

The reader payload comes from the backend-only `PROFILE_READER_CONTENT_JSON` environment variable. The [feature guide](README.md#authenticated-reader) describes the source format, public-build boundary and optional private text override.

## Revised site screenshots

The local in-app browser captured the revised English pages. Dimensions refer to the saved images. The mobile capture shows the signed-out view and the message that Google sign-in was unavailable in that local session.

| Screen | Image dimensions |
| --- | --- |
| [Profile opening and public career timeline on desktop](evidence/about-me-after/profile-desktop.jpg) | 1280 × 720 |
| [Both desktop project cards, previews and action pairs](evidence/about-me-after/projects-desktop.jpg) | 1280 × 1316 |
| [KBTU introduction and native semester GPA chart on desktop](evidence/about-me-after/education-chart.jpg) | 1280 × 720 |
| [Two sport panels and the signed-out reader invitation on mobile](evidence/about-me-after/interests-mobile.jpg) | 390 × 844 |

## Verification

All **12 backend profile tests passed**. Two independently signed fixture identities retrieved the same expected reader content in each of the three locales (six identity/locale combinations). Guest and fresh signed-out requests were denied. The static-build audit found none of the protected strings checked in public assets. The [backend test suite](../../tests/personal-info-contact/test_backend.py) defines the fixture data, rejection cases and asset checks.

An independent AI inspection of the [Projects screenshot](evidence/about-me-after/projects-desktop.jpg) identified both cards, correctly associated each title with its own preview, and found both **View project** and **Open app** on each card. It observed that the smallest preview captions looked faint. This was a screenshot review, with no external participant involved.

The PC IDs above identify coverage for this revision. The [earlier feature matrix](traceability.md) and [release evidence](../deployment.md) retain their original results. The source recording documents the owner's walkthrough of an unverified Git revision.

### Hosted verification

All 69 checks passed on the hosted English, Kazakh and Russian pages for [the implementation release](https://github.com/islamkhanx/swe-personal-website/commit/4401992ea9f01e81377caf1bc82ef5b95b792122). Each language passed 16 Profile checks and seven Projects checks. They covered the school name and results, both sports figures, semester data, guest visibility, section order and both project cards with their action links. The verifier read the deployed frontend revision before and after checking the pages. [Per-page test results](evidence/about-me-after/hosted-checks.json)

The shared API and worker integration test also passed locally against a disposable database with two authenticated fixture identities. A current production account session was outside this test run. Earlier coursework records and Git history can retain previously public material.

The shared deployment verifier passed on `18bbcfeb5fe426dc33e7da8fdd441be943137d22`, a subsequent release containing this implementation. The static site and API both reported that revision. It passed the 30 localized routes, audio assets, Clerk configuration, private API and CORS checks, worker readiness and PostgreSQL readiness. Direct guest requests to the English, Russian and Kazakh profile details endpoints each returned HTTP 401 with private, no-store caching.
