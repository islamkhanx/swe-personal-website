# Acceptance tests by audience

Use this register to follow a product goal from design to the check on the hosted release. The [requirements](requirements.md#user-stories-and-acceptance-criteria) define the stories and acceptance criteria. Each row below has a stable test ID. When a check runs, record the result, revision, language, device or browser, and a link to the observed evidence. For a failure, link the defect and its retest.

## Portfolio visitors

A portfolio visitor starts at home to learn about the owner, explore the work or get in touch. The design and prototype cover the paths from home to the profile, demos and contact. [Design (ISL-7)](https://linear.app/islamkhanx/issue/ISL-7/review-the-content-inventory-access-model-and-website-design) · [Public portfolio (ISL-13)](https://linear.app/islamkhanx/issue/ISL-13/build-the-public-portfolio-project-demos-and-contact-route)

| Test | Requirement | Story and criterion | Check on the hosted site | Result |
| --- | --- | --- | --- | --- |
| TC-15 | FR-01, FR-02, FR-03, FR-04, FR-05, FR-10 | US-01 / AC-15 | Start at home in a fresh browser. Find the owner’s background, interests and future plans. Choose a project and identify the skill it demonstrates. These paths open without an account. | Planned |
| TC-01 | FR-01, FR-16, NFR-03 | US-01 / AC-01 | Open both project demos from home without signing in. Each shows a sample input and the corresponding result. A recording has captions or a text walkthrough. | Planned |
| TC-16 | FR-06, FR-07, FR-08, NFR-04 | US-01 / AC-16 | In each language, follow the public contact route and read the privacy statement. Verify the owner-approved destination. If a form is selected, use controlled test data. | Planned |
| TC-02 | FR-09, FR-16, NFR-05 | US-01 / AC-02 | From each public demo, try the live action while signed out. The site offers sign-in and starts no job or interview. A direct service request without a session also leaves the operation unstarted. | Planned |

## Video creators

A video creator brings notes, makes editorial choices and checks how a changed scene looks. Design the note input, editable scene and preview together. The prototype is ready for this audience when a creator can see the effect of an edit and reopen the saved storyboard. [Design (ISL-7)](https://linear.app/islamkhanx/issue/ISL-7/review-the-content-inventory-access-model-and-website-design) · [Storyboard (ISL-11)](https://linear.app/islamkhanx/issue/ISL-11/turn-a-note-into-a-saved-editable-storyboard-with-scene-previews)

| Test | Requirement | Story and criterion | Check on the hosted site | Result |
| --- | --- | --- | --- | --- |
| TC-03 | FR-14 | US-02 / AC-03 | Sign in and enter a note with a recognizable subject and detail. Generate a storyboard and open a scene preview. Confirm that the scenes reflect the note. | Planned |
| TC-04 | FR-14 | US-02 / AC-04 | Edit a specific detail in a generated scene. Open its preview and compare the rendered change with the edit. | Planned |
| TC-09 | FR-14, FR-18, NFR-08 | US-05 / AC-09 | Run the note, edit and preview flow once in Kazakh, once in Russian and once in English. Check the generated content and the edited preview in each language. | Planned |

## Interview candidates

An interview candidate wants speaking practice and feedback they can use. Design the path from the public example through microphone access, spoken questions, answers and the final assessment. The prototype must process the candidate’s answers in their chosen language. [Design (ISL-7)](https://linear.app/islamkhanx/issue/ISL-7/review-the-content-inventory-access-model-and-website-design) · [Voice interview (ISL-12)](https://linear.app/islamkhanx/issue/ISL-12/run-a-practice-interview-and-save-the-candidates-assessment)

| Test | Requirement | Story and criterion | Check on the hosted site | Result |
| --- | --- | --- | --- | --- |
| TC-05 | FR-15 | US-03 / AC-05 | Sign in, allow microphone access and start a practice interview. Answer at least two spoken questions aloud and complete the interview on the site. | Planned |
| TC-06 | FR-15 | US-03 / AC-06 | Use an approved sample answer with a distinctive detail. Open the final assessment and verify that its feedback addresses what the candidate actually said. | Planned |
| TC-10 | FR-15, FR-18, NFR-08 | US-05 / AC-10 | Complete a spoken interview in each of Kazakh, Russian and English. Verify the language of the spoken questions, the system’s understanding of the answers, and the language and relevance of the feedback. | Planned |
| TC-08 | NFR-04, NFR-10 | US-04 / AC-08 | With approved test speech, check completed, failed and interrupted runs. After processing or cleanup finishes, inspect service storage, temporary media and logs for residual raw audio. Record the cleanup evidence without retaining the audio. | Planned |

## Shared profiles and saved work

Ownership, sign-in state and named-recipient sharing determine access. Exercise these conditions across the portfolio and both tools. [Prototype (ISL-8)](https://linear.app/islamkhanx/issue/ISL-8/build-the-personal-website-with-two-live-services-and-member-profiles)

| Test | Requirement | Story and criterion | Check on the hosted site | Result |
| --- | --- | --- | --- | --- |
| TC-07 | FR-09, FR-17, NFR-09 | US-04 / AC-07 | Save a storyboard with a recognizable edit and an assessment from the test interview. Capture the expected scene, feedback and owning account. Compare those values after a fresh sign-in, a service restart and a candidate redeploy. Reopen and edit the saved scene. Report any lost or changed value. | Planned |
| TC-13 | FR-10, FR-11, FR-12, FR-13, NFR-05, NFR-09 | US-07 / AC-13 | Share a private test profile with one account. Only the owner and named recipient may read the profile and its private assets. Check the unrelated account, guest, and former recipient session after sign-out for zero private data. A denied write must change zero visibility or grant records. Compare owner, profile, visibility and grant before and after a candidate restart and redeploy. | Planned |
| TC-14 | FR-12, FR-17, NFR-05 | US-07 / AC-14 | Open the shared profile as its recipient. Then request the owner’s saved storyboard and assessment from the same account. Both requests must deny access. | Planned |

## Coursework review

The course submission has its own verification story. [Coursework criteria](requirements.md#coursework-review)

| Test | Requirement | Story and criterion | Check on the hosted release or submission | Result |
| --- | --- | --- | --- | --- |
| TC-11 | FR-01, FR-02, FR-03, FR-04, FR-05, FR-06 | US-06 / AC-11 | Start from the submitted demo file. Locate every required content topic, the safe contact method and the privacy statement against the approved inventory. | Planned |
| TC-12 | Course release evidence, NFR-07 | US-06 / AC-12 | Match the public HTTPS URL and tested Render revision to the submitted commit and tag or archive. Follow a requirement through design, implementation, test result and release evidence. | Planned |

## Conditions for the quality and launch reviews

Run the checks against the identified Render candidate. For launch, recheck portfolio discovery, both live tools, language coverage and access rules at the final public URL and attach evidence for that deployed commit. Use approved sample material and redact credentials and private outputs. [Quality review (ISL-9)](https://linear.app/islamkhanx/issue/ISL-9/test-portfolio-discovery-storyboard-creation-and-interview-practice) · [Render release (ISL-10)](https://linear.app/islamkhanx/issue/ISL-10/release-the-portfolio-and-both-tools-on-render)

## Quality checks

The [non-functional requirements](requirements.md#non-functional-requirements) state what must pass. TC-01 through TC-16 already exercise the access, persistence, language and audio rules while performing the product tasks. Record these additional checks on the same revision.

| Test | Requirement | Procedure and evidence | Result |
| --- | --- | --- | --- |
| TC-17 | NFR-01 | Record the browser, viewport in CSS pixels and locale. On mobile and desktop, follow home → demo/contact, note → edit → preview, interview → feedback and the shared-profile path. Inspect the longest translated labels. Identify any clipped control, unintended page-wide horizontal scroll or step that cannot be completed. | Planned |
| TC-18 | NFR-02 | Give at least one other person a goal from each audience and an account with a shared test profile. Ask them to find a public demo and contact route, preview their scene edit, locate interview feedback and open the share. Observe without coaching. Record each task as independent, assisted or incomplete, with the defect and retest where needed. | Planned |
| TC-19 | NFR-03 | Use the keyboard for navigation, language switching, editing, interview start/stop and opening saved results. Record unreachable controls, missing visible focus, unnamed controls or errors that cannot be identified. Check titles, headings, informative images and a captioned or equivalent text version of each recorded demo. | Planned |
| TC-20 | NFR-04 | Reconcile every published personal fact, image, demo and evidence capture with its inventory entry, approval and any required rights or consent. Inspect the public build, public repository and release evidence for excluded personal data, credentials and private service results. Record counts and disposition without copying sensitive material. | Planned |
| TC-21 | NFR-06 | Use the four client-side intervals in the [service latency targets](requirements.md#service-latency-targets). Run a roughly 300-word note, a visible scene edit, a spoken turn and a completed interview in each language. Verify the assessment opens in a fresh session. Keep per-run timings and errors with workload, service state, network, locale and deployed commit. Report timeout and failure counts alongside latency. | Planned |
| TC-22 | NFR-07 | Start from a fresh checkout of the candidate commit. Using only the README’s declared prerequisites, configuration and commands, build the website and run its documented tests. Record commands, exit status, missing steps and the location of the editable design sources. | Planned |
| TC-23 | NFR-08 | On every main page, switch among Kazakh, Russian and English. Verify the equivalent topic, declared language, page title, essential controls and metadata. Trigger an invalid input, denied microphone permission and an unavailable service. Check the resulting messages and compare all three versions with approved content. Pair this with TC-09 and TC-10 for generated and spoken output. | Planned |
