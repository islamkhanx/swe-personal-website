# Acceptance tests by audience

Use this register to follow a product goal from design to the check on the hosted release. The [requirements](requirements.md#user-stories-and-acceptance-criteria) define the stories and acceptance criteria. Each row below has a stable test ID. When a check runs, record the result, revision, language, device or browser, and a link to the observed evidence. For a failure, link the defect and its retest.

The [design draft](design.md) maps the PostgreSQL-only application storage/queue baseline, static Vue, FastAPI/FastMCP and dedicated PWS Clerk development application to these checks. Google is the only sign-in provider. TC-13 and TC-14 retain their IDs with the owner’s revised profile-access meaning; TC-26 adds the authenticated MCP connection and permission check. No change records a test as passed. The exact write-tool catalogue remains open.

The profile is one static, authored page belonging to the owner. Q-16 is resolved: the profile has no MCP interface or runtime editor. TC-13 covers the fixed public/protected content boundary; TC-26 covers side-project MCP permissions and the absence of profile tools/resources. The accepted live-tool tests remain planned. No test is marked passed by this revision.

## Portfolio visitors

A portfolio visitor starts at home to learn about the owner, explore the work or get in touch. The design and prototype cover the paths from home to the profile, demos and contact. [Design (ISL-7)](https://linear.app/islamkhanx/issue/ISL-7/review-the-content-inventory-access-model-and-website-design) · [Public portfolio (ISL-13)](https://linear.app/islamkhanx/issue/ISL-13/build-the-public-portfolio-project-demos-and-contact-route)

| Test | Requirement | Story and criterion | Check on the hosted site | Result |
| --- | --- | --- | --- | --- |
| TC-15 | FR-01, FR-02, FR-03, FR-04, FR-05, FR-10 | US-01 / AC-15 | Start on the single long profile page in a fresh browser. On desktop and mobile, verify the selected structured interface direction with a brief introduction followed by both large project modules before detailed background. Primary navigation is Profile / Projects / Contact. Both projects are discoverable in ordinary page flow; each has a readable title, View project and Open app action independent of its imagery. Navigate its sections to find the owner’s public background, interests and future-plans summary. Choose a project and identify the skill it demonstrates. These paths open without an account. | Planned |
| TC-01 | FR-01, FR-16, NFR-03 | US-01 / AC-01 | Use View project from each home-page project module to reach its public detail/demo page without signing in. Each shows a sample input and the corresponding result. A recording has captions or a text walkthrough. | Planned |
| TC-16 | FR-06, FR-07, FR-08, NFR-04 | US-01 / AC-16 | In each language, follow the public contact route and read the privacy statement. Verify the owner-approved destination. If a form is selected, use controlled test data. | Planned |
| TC-02 | FR-09, FR-16, NFR-05 | US-01 / AC-02 | From each project module or public demo, choose Open app while signed out. The site offers Google-only sign-in through the PWS Clerk application and starts no job or interview. A direct service request without valid authentication also leaves the operation unstarted. | Planned |

## Video creators

A video creator brings notes, makes editorial choices and checks how a changed scene looks. Design the note input, editable scene and preview together. The prototype is ready for this audience when a creator can see the effect of an edit and reopen the saved storyboard. [Design (ISL-7)](https://linear.app/islamkhanx/issue/ISL-7/review-the-content-inventory-access-model-and-website-design) · [Storyboard (ISL-11)](https://linear.app/islamkhanx/issue/ISL-11/turn-a-note-into-a-saved-editable-storyboard-with-scene-previews)

| Test | Requirement | Story and criterion | Check on the hosted site | Result |
| --- | --- | --- | --- | --- |
| TC-03 | FR-14 | US-02 / AC-03 | Sign in and enter a note with a recognizable subject and detail. Generate a storyboard and open a scene preview. Confirm that the scenes reflect the note. | Planned |
| TC-04 | FR-14, NFR-06 | US-02 / AC-04 | Edit a specific detail in a generated scene. Open its preview and compare the rendered change with the edit. | Planned |
| TC-09 | FR-14, FR-18, NFR-08 | US-05 / AC-09 | Use an approved note in each of Kazakh, Russian and English. Pick one detail from the note and find it in a generated scene. Edit the detail and verify the preview reflects it in the selected language. | Planned |
| TC-24 | FR-14, FR-17, NFR-06, NFR-09 | US-02 / AC-17 | Submit a note. Drop the first response after acceptance, then retry with the same submission identifier while the job is running. Reconnect after a service restart and retry again after completion. Stop a worker after it claims a PostgreSQL-backed job; verify that stale-attempt recovery makes the accepted job runnable and that an expired attempt cannot commit over its replacement. Every retry must return the same job ID. The creator must be able to open exactly one saved storyboard for the completed job. | Planned |

## Interview candidates

An interview candidate wants speaking practice and feedback they can use. Design the path from the public example through microphone access and spoken questions to the private history where the candidate can revisit the dialogue and assessment. Run the interview in the candidate’s chosen language. [Design (ISL-7)](https://linear.app/islamkhanx/issue/ISL-7/review-the-content-inventory-access-model-and-website-design) · [Voice interview (ISL-12)](https://linear.app/islamkhanx/issue/ISL-12/run-a-practice-interview-and-save-the-candidates-assessment)

| Test | Requirement | Story and criterion | Check on the hosted site | Result |
| --- | --- | --- | --- | --- |
| TC-05 | FR-15, NFR-06 | US-03 / AC-05 | Sign in, enable the microphone and answer at least two questions aloud. After the candidate stops speaking, verify that the service detects the end of the answer and advances the interview. | Planned |
| TC-06 | FR-15 | US-03 / AC-06 | Use an approved sample answer with a distinctive detail. Open the final assessment and verify that its feedback addresses what the candidate actually said. | Planned |
| TC-10 | FR-15, FR-17, FR-18, NFR-08 | US-05 / AC-10 | Run one scripted voice interview in each of Kazakh, Russian and English. Include a distinctive detail in an answer. Check that a question is spoken in the chosen language, the saved answer preserves that detail and the feedback addresses an actual answer in the same language. | Planned |
| TC-08 | FR-15, FR-17, NFR-04, NFR-10 | US-04 / AC-08 | Use approved test speech. Verify that any temporary audio is encrypted and gone as soon as the turn is transcribed. Interrupt an answer and simulate a failed transcription. Check deletion when processing stops. In a separate run, stop a worker while it is handling audio. Any crash leftovers must be gone within 15 minutes of the crash. Inspect storage and logs. Record timestamps and item counts without retaining recordings. | Planned |
| TC-25 | FR-15, FR-17, NFR-09 | US-03 / AC-18 | Complete a turn, then disconnect during the next answer. Restart the service, reconnect and repeat only the interrupted answer. Also disconnect after a turn is saved but before the browser receives confirmation. Finish and reopen the interview. Each completed question and answer must appear once, in order, with the final assessment. | Planned |

## Owner profile access and private saved work

Only the website owner has a visible profile, maintained as fixed authored content. Its designated additional information is available to every reader authenticated through PWS Clerk and Google. Saved work remains private to its creator. Reader profiles, directories and named-recipient grants are outside the current scope. [Prototype (ISL-8)](https://linear.app/islamkhanx/issue/ISL-8)

| Test | Requirement | Story and criterion | Check on the hosted site | Result |
| --- | --- | --- | --- | --- |
| TC-07 | FR-09, FR-17, NFR-09 | US-04 / AC-07 | Save an edited storyboard and finish a test interview. Sign out and back in, then repeat the check after a service restart and after redeployment. The creator can reopen and edit the saved scene. The candidate can open the text of every question and completed answer in order, together with the same final assessment. | Planned |
| TC-13 | FR-09, FR-10, FR-11, FR-12, FR-13, NFR-04, NFR-05, NFR-09 | US-07 / AC-13 | Use approved public and signed-in-only owner-profile fixtures, including a protected asset. The gated fixtures represent more detailed background and future plans on the same long profile page. A fresh guest sees the public content only. Two independent Google accounts in the PWS Clerk application can both find and read the additional information. Neither reader acquires a visible profile, and the owner profile presents no editing controls. After browser sign-out, direct protected page/API/asset requests are denied. Inspect public HTML, bundles, repository content and evidence for zero protected payloads. Verify that the fixed content and its public/protected separation remain correct after restart and redeploy. | Planned |
| TC-14 | FR-12, FR-13, FR-17, NFR-04, NFR-05 | US-07 / AC-14 | Create independent storyboards and completed interviews under accounts A and B. Each can reopen its own work and read the owner’s additional profile information. From each account, check lists and direct requests for the other’s storyboard, text dialogue and final assessment: none may be listed or returned. Repeat unauthenticated. Site ownership must not grant automatic access to another account’s saved work. Pair with TC-26 for MCP access. | Planned |

## Connected agents

An external agent connects through Clerk OAuth with Google sign-in and acts on the connected person’s application account. The approved API and MCP operations share authorization rules. The exact write-tool catalogue is still a design decision; record the tested catalogue and credentials lifecycle without exposing secrets.

| Test | Requirement | Story and criterion | Check on the hosted site | Result |
| --- | --- | --- | --- | --- |
| TC-26 | FR-09, FR-17, FR-19, NFR-05, NFR-09 | US-08 / AC-19 | Connect a supported MCP client through the dedicated PWS Clerk development application using Google sign-in. Verify that the connected identity maps to the same application account used by the website. Inspect the approved service catalogue: no profile tools or resources may be exposed. Compare API/MCP access to permitted service operations, own saved work and the other account’s saved work. Both transports must enforce the same service permissions; an account ID supplied as an argument cannot grant access. Reject missing, invalid or expired credentials. Exercise the documented agent-authorization revocation path separately from browser sign-out, and record its observed enforcement. Verify that the account mapping survives a service restart. | Planned |

## Coursework review

The course submission has its own verification story. [Coursework criteria](requirements.md#coursework-review)

| Test | Requirement | Story and criterion | Check on the hosted release or submission | Result |
| --- | --- | --- | --- | --- |
| TC-11 | FR-01, FR-02, FR-03, FR-04, FR-05, FR-06 | US-06 / AC-11 | Start from the submitted demo file. Locate every required content topic, the safe contact method and the privacy statement against the approved inventory. | Planned |
| TC-12 | Course release evidence, NFR-07 | US-06 / AC-12 | Match the public HTTPS URL and tested Render revision to the submitted commit and tag or archive. Follow a requirement through design, implementation, test result and release evidence. | Planned |

## Conditions for the quality and launch reviews

Run the checks against the identified Render candidate. For launch, recheck portfolio discovery, both live tools, language coverage, Google sign-in, the authenticated MCP connection and access rules at the final public URL and attach evidence for that deployed commit. Use approved sample material and redact credentials and private outputs. [Quality review (ISL-9)](https://linear.app/islamkhanx/issue/ISL-9/test-portfolio-discovery-storyboard-creation-and-interview-practice) · [Render release (ISL-10)](https://linear.app/islamkhanx/issue/ISL-10/release-the-portfolio-and-both-tools-on-render)

## Quality checks

The [non-functional requirements](requirements.md#non-functional-requirements) state what must pass. The audience tests also supply evidence about access, persistence, languages and audio. TC-24 and TC-25 exercise retry and reconnect behavior. Record the following quality checks on the same revision.

| Test | Requirement | Procedure and evidence | Result |
| --- | --- | --- | --- |
| TC-17 | NFR-01 | Record the browser, viewport in CSS pixels and locale. On mobile and desktop, follow home → demo/contact, note → edit → preview, interview → feedback and public profile → Google sign-in → additional owner information. Inspect the longest translated labels and the interface previews at narrow widths. Essential text/actions must remain readable outside the imagery. Reflow or simplify the sample panes without shrinking task-relevant text into an illegible desktop miniature; both projects must stay reachable. Identify any clipped control, unintended page-wide horizontal scroll or step that cannot be completed. | Planned |
| TC-18 | NFR-02 | Give at least one other person a goal from each audience and access through their own Google sign-in. Ask them to find a public demo and contact route, preview their scene edit, locate their interview feedback and find the owner’s additional information after signing in. Observe without coaching. Record each task as independent, assisted or incomplete, with the defect and retest where needed. | Planned |
| TC-19 | NFR-03 | Use the keyboard for navigation, language switching, editing, interview start/stop and opening saved results. Record unreachable controls, missing visible focus, unnamed controls or errors that cannot be identified. Check titles, headings, informative images and a captioned or equivalent text version of each recorded demo. Check contrast of rendered text and essential control/focus boundaries, including on the graphite surfaces and filled amber buttons. Amber buttons use dark labels. Quiet structural borders must not be the sole means of identifying a control or keyboard focus. Project imagery must have an appropriate text alternative, and essential titles/actions must remain live text. | Planned |
| TC-20 | NFR-04 | Reconcile every published personal fact, image, demo and evidence capture with its [inventory entry](content-inventory.md), approval and any required rights or consent. For work content, match the public CNT-WORK items to their source records, use April 2024 for the first Kaspi role, retain Avito's training context, distinguish relative automation growth from percentage points, describe FTE as capacity and exclude the source screenshot. Inspect the public build, public repository and release evidence for excluded personal data, credentials and private service results. Record counts and disposition without copying sensitive material. Verify the source and approval of the large project imagery. Label Interface concept previews accurately; do not present them as real product screenshots, measured results or completed functionality. Verify that decorative live statuses, performance scores or fabricated activity have not been added. | Planned |
| TC-21 | NFR-06 | Time the four actions listed under [Service response times](#service-response-times) during the ordinary storyboard and interview checks. Record the observed waits and any missing result. | Planned |
| TC-22 | NFR-07 | Start from a fresh checkout of the candidate commit. Using only the README’s declared prerequisites, configuration and commands, build the website and run its documented tests. Record commands, exit status, missing steps and the location of the editable design sources. | Planned |
| TC-23 | NFR-08 | On every main page, switch among Kazakh, Russian and English. Verify the equivalent topic, declared language, page title, essential controls and metadata. Trigger an invalid input, denied microphone permission and an unavailable service. Check the resulting messages and compare all three versions with approved content. Pair this with TC-09 and TC-10 for generated and spoken output. Check the full project titles, concise descriptions and actions in each language; essential translated labels must not be baked into project artwork. For the work section, compare all locales against the inventory: roles/dates, training context, five coursework subjects, six training-project descriptions, metric names/values, approximation words, FTE capacity meaning and the planned A/B experiment must remain equivalent. | Planned |

### Service response times

Use these owner-selected times as QA references when running TC-21 on the hosted build. Start after sign-in and measure from the person’s action to the result they can see or hear. Record the language, revision, observed wait and any delay worth investigating.

| Action | Start timing | Stop timing | Reference |
| --- | --- | --- | --- |
| Generate a storyboard | Creator submits a note of about 300 words | Generated scenes are visible and editable | 20 seconds |
| Preview a scene edit | Creator applies an edit | The preview shows the changed detail | 2 seconds |
| Continue a voice interview | Candidate finishes speaking | First audible speech of the next question | 3 seconds |
| Finish a voice interview | Candidate finishes the interview | The saved final assessment is visible | 10 seconds |


