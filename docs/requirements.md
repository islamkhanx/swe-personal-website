# Requirements and release scope

ISL-11 implements the [video generation workstream](video-generation/README.md). Its [local traceability matrix](video-generation/traceability.md) covers all 19 existing criteria and records the scope of each result.

ISL-12 is the first implementation workstream. The [voice interview contract](voice-interview/README.md) assigns separate frontend, backend and verification paths for parallel development. The [traceability matrix](voice-interview/traceability.md) tracks the original 19 acceptance criteria. Iteration 2 adds AC-20 to the video creator story.

**Owner interview, 6 December 2026 · Static work-first profile; structured product-interface redesign; profile excluded from MCP**

My website introduces me through the things I build. Alongside my portfolio, visitors will be able to plan a video from notes or practice an interview aloud. Both tools will support Kazakh, Russian and English.

[Scope interview](https://linear.app/islamkhanx/issue/ISL-5/define-the-website-audience-user-goals-and-release-scope) · [Requirements and stories](https://linear.app/islamkhanx/issue/ISL-6/turn-the-agreed-scope-into-testable-requirements-and-stories) · [Course brief and checkpoints](https://linear.app/islamkhanx/project/swe-personal-website-1be25c688f77)

## Audience and user goals

| Audience | Why they visit | What they can do |
| --- | --- | --- |
| **Portfolio visitors** (primary) | They know me or have come across my work and want to learn more. | Explore my background and interests, watch a project demo or find a way to get in touch. |
| **Video creators** | They have notes for a video and want to plan the scenes. | Turn a note into a storyboard, edit a scene and preview the change. |
| **Interview candidates** | They want to rehearse before an interview and see where their answers could improve. | Answer several questions aloud and get feedback based on what they said. |

[Design, build and release checks for each audience](acceptance-tests.md)

## Latest design answers

The owner selected **more detailed background and future plans** as the additional information unlocked after sign-in, and **one longer profile page with separate project and tool pages**. The public profile retains the mandatory coursework topics and a concise public account of future plans. The owner selected **B: a brief introduction with projects higher**, on desktop and mobile; detailed background follows the project showcase. The later redesign request replaces the warm off-white treatment with **Palantir/Bloomberg-inspired product interfaces and Linear-like restraint**. Retain large project modules and concise copy; use Profile / Projects / Contact navigation with distinct View project and Open app actions. Exact protected facts, copy and final imagery still require approval.

The owner clarified: “1.st profile doesn’t need mcp, 2nd profile is single and static, it is my profile”. The profile is fixed authored content, with no runtime editor, CMS or profile MCP tools/resources. Fixed protected sections are served through authenticated HTTP after sign-in. The accepted live storyboard and interview workflows remain in scope; MCP is for side-project services only. [Design Q-16](design.md#qa-record-and-next-decisions) is resolved.

## Personal profile and contact implementation

The [ISL-13 feature contract](personal-info-contact/README.md) assigns separate Vue, FastAPI, content and test paths. The owner approved running and swimming, the GitHub contact destination and the selected education chart, table and PP2 anecdote on the website. Both authenticated sections stay empty until the owner supplies copy. The [local matrix](personal-info-contact/traceability.md) maps all 19 ACs. Render verification is deferred at the owner’s request.

## Content baseline — work section

The owner supplied work-history content for T2 on 6 December 2026 and confirmed April 2024 for the first Kaspi.kz role. The [content inventory](content-inventory.md) records all five Kaspi roles with the supplied responsibilities/results and Avito training/projects, with Kazakh, Russian and English drafts, stable content/source IDs and public/private/omitted classifications. [Readable copy](content/work-experience.md) · [Structured content](../content/profile/work.json) · [Privacy and ethical risk assessment](privacy-and-ethics.md).

This fills existing profile and skills requirements without changing their IDs or the access model. The owner confirmed that the 15–25% automation improvement is relative growth and identified the capacity measure as FTE. Outcome claims remain owner-reported; exact measurement windows were not supplied. Education is covered below; owner review of translations, remaining personal sections, protected facts, contact and final assets remain open. The raw screenshot is source evidence, not a public asset. Site-wide T2 and hosted acceptance checks are not complete.

## Content baseline — education section

The [education copy](content/education.md) and [structured education content](../content/profile/education.json) supply the KBTU education history in Kazakh, Russian and English for existing **FR-02**. The owner studied Data Science at the International School of Economics for the first three years, 2021–2024, and has continued in Information Systems at the School of Information Technology and Engineering since autumn 2024. Studies are ongoing; no graduation or formal expulsion is asserted. Three selected subjects are verified as completed in spring of academic year 2021–2022: **Introductory Calculus II, Introductory Statistics II and Principles of Macroeconomics**. Their individual grades are not published. Other mathematical and analytical foundations are described as subjects studied, without claiming that every course was passed. A general physics-focused school description is now supplied in the profile handoff; its exact name and city remain unclear.

The owner requested a self-authored joke about receiving two Fs in Programming Principles II while already working as an ML engineer. The two Fs are owner-reported; the supplied course listings show repeated study in spring and autumn 2025, while final-result columns are off-screen. The text identifies the owner as the source of the anecdote and does not present the cropped listings as independent verification of those grades.

The [GPA chart](content/education-gpa.png) and [data table](content/education-gpa.csv) cover ten finalized semester GPAs from autumn 2021 through spring 2026. The owner explicitly confirmed the final spring 2026 value of **0.00**. Autumn 2026 is unreported and excluded, not converted to zero. The two five-semester unweighted means are **3.616** and **1.226** (displayed as **3.62** and **1.23**), a difference of **2.39 GPA points**; cumulative GPA **2.60** is a separate reported measure. The second group begins with spring 2024, which overlaps the April 2024 Kaspi.kz start. This comparison describes timing and does not establish that employment caused the decline.

**Selected grade disclosure and assessment conflict.** The owner explicitly authorized the selected GPA values and Programming Principles II anecdote. That consent is limited to these authored disclosures; it does not authorize raw transcripts, unrelated grades or private identifiers. The original course brief's instruction not to publish grades remains recorded below. No teacher waiver has been supplied, so compliance with that assessment condition is unresolved. TC-11 must record the actual resolution rather than treating owner consent as a teacher waiver. This content pass proceeds under the owner's disclosure choice and makes no claim of coursework compliance.

The [inventory](content-inventory.md) and [privacy assessment](privacy-and-ethics.md) trace the education sources and disclosure scope to **NFR-04**; equivalent wording, course status, numerical qualifications and accessible chart text trace to **NFR-08** and **NFR-03**. TC-11, TC-20 and TC-23 cover those checks. The local profile renders the localized chart, its data table and the owner’s anecdote. [ISL-13 results](personal-info-contact/traceability.md) record local checks. Hosted acceptance remains pending. The later content pass below supplies a school summary, training camps and public goals; exact school identity, translation review and final release assets remain open. Running and swimming are approved interests, GitHub is the selected contact, and both protected fields stay empty by owner choice.

## Content baseline — profile and site-wide T2 records

The owner supplied **“VP, Ironman, father”** as public future goals and then instructed **“it is not so sensitive so push”**. [Profile copy](content/profile-overview.md) and [structured profile content](../content/profile/overview.json) provide an introduction from existing facts, a physics-focused school description, training-camp participation and those three aspirations. VP is a future role; Ironman is a future finish; fatherhood is a personal goal. The school’s exact name/city and the IELTS/olympiad figures were unclear in the transcribed account and are not invented. This fulfills supplied portions of existing FR-01–03 and FR-05 without changing their IDs.

[Project copy and fictional examples](content/projects.md) provide text for the two accepted services in kk/ru/en; integration remains planned, and the examples are labelled illustrative. [The visitor privacy notice](content/privacy-notice.md) is a development-state draft for FR-06, with retention and provider settings awaiting launch review. The public contact flow is covered by the local ISL-13 tests.

The [site-wide inventory](content-inventory.md), [asset/license register](content/assets-and-licenses.md) and [risk assessment](privacy-and-ethics.md) now provide all four T2 documentation areas. Publication is authorized. The owner selected running, swimming and GitHub contact for ISL-13, and chose to keep both protected fields empty. Final language review and hosted checks remain open. [D-22](design.md#accepted-direction-and-current-status) records this content decision. The content-only checks are in the [T2 review](evidence/t2-content-review-2026-12-06.md).

## First-release boundaries

| Area | Included in the release | Boundary |
| --- | --- | --- |
| Public profile | Home and introduction, KBTU education and major, previous high school, selected completed subjects with accurate descriptions, interests, achievements, extracurricular activities, projects or evidence of skills, and future plans. | Publish only the owner-approved facts and assets. The brief defines the topics. The owner selected one longer profile page with separate project and tool pages. |
| Side-project services | Portfolio visitors can watch both demos. Video creators can turn a note into an editable storyboard. Interview candidates can practice aloud and receive feedback on their answers. | Both live tools run through the site after sign-in. The first release ended at scene preview. In iteration 2, creators can make a narrated MP4 from their saved storyboard. The full interview-authoring studio remains outside scope. |
| Contact and privacy | A clear contact method or professional link and a short privacy statement in all three languages. | The owner selected an external GitHub profile link. No contact form or message collection is required. |
| Owner profile and reader accounts | Only the website owner has a visible profile. Everyone can read its approved public portion; Google sign-in through the dedicated PWS Clerk development application unlocks the designated additional information. Reader accounts keep their own private saved work. | No reader profiles, member directory or named-recipient sharing. Keep signed-in-only profile content and its protected assets outside the public build, repository and evidence. Mandatory coursework topics remain public. |
| Agent access | External agents connect to FastMCP through Clerk OAuth with Google sign-in, acting under the connected person’s account and access rules. | Authentication does not grant access to another account’s saved work. The exact MCP tool catalogue, including write operations, remains a design decision. |
| Assessment evidence | A versioned trail from requirements to release. The assessor receives a report, source link, AI evidence PDF and demo file. | Personal details, private material and real credentials stay out of the public evidence. Any required test credentials go through the private course submission. |
| Editorial scope | The required interests, experience and skills can be covered by the profile. | The owner excluded a blog from the first release. Animation is an elective enhancement in the brief and has no committed work item. |

**Original course-brief publication exclusions.** The brief requires omitting private identifiers, home address, phone number, grades and personal documents from public output. The owner-selected grade exception above records a narrower disclosure choice and an unresolved assessment conflict; it does not erase the original restriction or establish a teacher waiver. Other exclusions remain unchanged. Third-party information or photos require permission. Reused assets require a recorded source, owner and license. Apply the same publication review to GitHub, screenshots, example data and the website. The mandatory KBTU coursework topics apply to the student’s public site.

### Launch services

| Service | Audience | First-release interaction |
| --- | --- | --- |
| Video Presentation Generator | Video creators | Enter a note in Kazakh, Russian or English, generate a storyboard in the chosen language, edit a scene and see the change in its preview. Reopen the saved storyboard in a later session. |
| Interview Platform | Interview candidates | Choose Kazakh, Russian or English, answer several questions aloud and receive feedback in that language. Return later to read the questions, completed answers and final assessment together. |

Anyone can open the public profile, service descriptions and demonstrations. Each demo shows an example input and the corresponding result through a short recording or an equivalent walkthrough. Use approved sample content. Only an authenticated visitor may start a real storyboard generation or voice interview. The execution boundary applies to direct service requests as well as the buttons on the page. The website can call separate backends while the visitor completes both tasks and sees the results on this site. Keep service source in its private repository and credentials in the runtime environment.

Only the creator can reopen a saved storyboard. Only the candidate can reopen their interview dialogue and assessment. Access to the owner’s signed-in-only profile information does not grant access to anyone else’s saved work. Public demos use separate, approved examples.

**Storyboard retries.** The client supplies a stable submission identifier with the note, so it can retry even if the initial response is lost. The service maps that identifier and owner to a durable job ID. An overlapping retry or reconnect returns the same job and, once complete, the same saved storyboard. A new intentional submission can produce its own job.

**Interview recovery and history.** Detect when the candidate finishes speaking. Save each completed question and answer as text, in order. After a disconnect, restore the completed turns once and ask the candidate to repeat only an interrupted answer. When the interview ends, keep the dialogue with its final assessment in the candidate’s private history.

**Recordings.** Encrypt any temporary audio written during processing. Delete each turn’s audio as soon as it is transcribed. After a worker crash, remove any leftover audio within 15 minutes.

### Service latency targets

The [QA timing check](acceptance-tests.md#service-response-times) gives the agreed reference times for generating a storyboard, previewing an edit, hearing the next question and opening the saved assessment.

### User stories and acceptance criteria

| Story | Given / When / Then acceptance criteria |
| --- | --- |
| US-01 · As a portfolio visitor, I want to get to know the person behind the projects, see their work and find a way to get in touch. | **AC-01** Given a portfolio visitor browsing without an account, when they open either service from home and select its demo, then they can see an example input and its result. **AC-02** Given that the visitor is signed out, when they try either live tool, then the site offers sign-in and starts no generation or interview. **AC-15** Given a first-time portfolio visitor on the home page, when they explore the public profile and projects, then they can find the owner’s background and interests and identify a project that demonstrates a stated skill. **AC-16** Given a portfolio visitor browsing without an account, when they look for contact information in their selected language, then they can find the approved contact route and read the privacy statement. |
| US-02 · As a video creator, I want to turn my notes into scenes I can revise before making the video. | **AC-03** Given a video creator who is signed in and has a note ready, when they generate a storyboard, then its scenes reflect that note and can be previewed on the site. **AC-04** Given a generated storyboard, when the creator edits a scene and opens its preview, then the preview reflects the edit. **AC-17** Given a submitted note, when the creator reconnects or retries the same submission after an ambiguous response, then they recover the same durable job ID and at most one saved storyboard. A successfully completed job yields exactly one saved storyboard. **AC-20** Given a saved storyboard, when its creator selects Create video, then the MP4 plays the saved scenes in order with their current narration. |
| US-03 · As an interview candidate, I want to rehearse answers aloud and get feedback on what I said. | **AC-05** Given an interview candidate who has signed in and enabled the microphone, when they start an interview, then they can answer at least two questions by voice on the site. **AC-06** Given a completed interview, when the candidate opens the assessment, then the feedback refers to answers they gave in that interview. **AC-18** Given an interview with completed turns, when the candidate disconnects and reconnects, then the server restores all committed turns exactly once. The candidate repeats only an interrupted, uncommitted answer. |
| US-04 · When I return, I want to keep editing my storyboard or read what I was asked, how I answered and what feedback I received. I want my recording deleted after transcription. | **AC-07** Given a saved storyboard and a finished interview, when their owner signs in again, then they can edit the saved storyboard and reopen the interview’s text questions, completed answers in order and final assessment together. **AC-08** Given a spoken answer, when transcription finishes, then its temporary audio has been deleted. Any temporary audio written during processing is encrypted. If a worker crashes, its leftover audio is removed within 15 minutes of the crash. |
| US-05 · When I plan a video or practice for an interview, I want to work in Kazakh, Russian or English. | **AC-09** Given each of the three languages, when a video creator supplies a note in that language, then they can generate, edit and preview the storyboard in it. **AC-10** Given each language, when an interview candidate completes a voice interview, then the questions, spoken-answer processing and assessment work in that language. |
| US-07 · As a portfolio visitor, I want sign-in to unlock the owner’s additional profile information while keeping each person’s saved work private. | **AC-13** Given approved public and signed-in-only sections of the owner’s profile, when a guest and two independently authenticated readers visit, then everyone can read the public sections, both authenticated readers can read the additional sections and their protected assets, and the guest cannot. After browser sign-out, fresh protected browser requests are denied. **AC-14** Given two accounts with saved work, when either requests the other account’s storyboard, interview dialogue or final assessment, then none is listed or returned. Access to the owner’s additional profile information grants no access to another account’s saved work. |
| US-08 · When I connect an agent, I want it to use my account through the approved side-project tools with the same saved-work boundaries as the website. | **AC-19** Given a supported MCP client and the dedicated PWS Clerk application, when the person connects through Clerk OAuth using Google sign-in, then FastMCP associates the connection with that person’s application account. Approved service tools enforce the same operation and saved-work permissions as the API. No profile tools or resources are exposed, and unauthenticated or invalid credentials do not authorize protected operations. |

[US-06 and its acceptance criteria are part of the coursework review.](#coursework-review)

### Who can read profile information and saved work

| Reader | Owner’s public profile | Owner’s signed-in-only information | Their own saved work | Another account’s saved work |
| --- | --- | --- | --- | --- |
| Signed-out visitor | Read | Sign-in required | Sign-in required | Denied |
| Reader authenticated through PWS Clerk and Google | Read | Read | Read and perform permitted owner actions | Denied |
| Agent connected through PWS Clerk OAuth and Google | Not exposed through MCP | Not exposed through MCP | Only approved service tools for the connected account | Denied |

Only the website owner has a visible profile. All authenticated readers receive the same designated additional profile information; there are no named sharing grants. The website owner has no implicit right to read another account’s private outputs. The profile is fixed authored content maintained through approved source updates, with no runtime editor, CMS or MCP interface.

The latest owner decision supersedes member-profile and sharing behavior. FR-10–13, US-07, AC-13–14 and TC-13–14 retain their IDs with the revised meanings above; [the decision history](requirements-interview.md#6-owner-only-profile-clerk-and-postgresql-only-storage) records the change. FR-19, US-08, AC-19 and TC-26 add explicit authenticated agent access.

## Delivery constraints

- The owner set the entire release and submission for **6 December 2026, Almaty time**. The exact hour is unspecified. AI build-token capacity is ample. Render spending should stay low, and the owner has specified no numeric hosting budget.
- Support Kazakh, Russian and English across essential content, navigation, controls, messages and metadata. The owner reviews translations. The deployed site must work on desktop and mobile and open over HTTPS.
- Use GitHub for versioned artifacts, Linear for the Agile backlog and teacher checkpoints, and Render for deployment. Preserve the source and tie the final hosted release to a specific commit.
- Define at least 8 functional requirements, 6 non-functional requirements and 6 user stories. Give each story Given/When/Then acceptance criteria and stable IDs. Record at least two completed iterations and changes following the teacher supervision checkpoints. The owner-confirmed iteration history and outstanding checkpoint evidence are tracked separately below.
- During design, produce the sitemap, desktop and mobile wireframes, two editable UML diagrams of the specified types and at least two design decisions with trade-offs. During implementation, preserve the first build prompt and first usable output.
- Keep at least six meaningful AI exchanges. Verify review findings and explain at least three accepted suggestions, one corrected suggestion and one rejected suggestion. Map each acceptance criterion to a test and result. Execute at least 12 tests and involve at least one other person in manual testing.
- The final package includes a 400–600 word reflection, a tagged or archived release, launch evidence and known limitations. Teacher decisions and participant feedback require actual review.

### Coursework review

The [design evidence index](evidence/README.md) links the owner's design dialogue, recommendation overrides and visual iterations to their original commits. The record distinguishes exact quotes from summaries and positive owner feedback from teacher review. It is source material for the eventual AI evidence PDF; complete response capture, the first implementation prompt/output, verified application code review and actual test/release evidence remain pending.

The assessor starts from the submitted demo file, checks the mandatory public content, signs in through Google to inspect the owner’s additional information, verifies account isolation and traces the hosted release to its evidence. Member profiles and named sharing were owner-selected features that the latest decision removed. The student approves content for its intended audience, reviews all three translations and explains the engineering decisions. The teacher’s requirements review is pending.

| Coursework story | Given / When / Then acceptance criteria |
| --- | --- |
| US-06 · As a course assessor, I want to locate the required topics and verify the release. | **AC-11** Given the demo file, when the assessor opens the public website, then they can locate the introduction, education, subjects, interests, achievements, activities, projects or skills, future plans, safe contact method and privacy statement. **AC-12** Given the submitted commit, when the assessor follows the evidence, then it identifies the tested Render revision and recorded results. |

## Functional requirements

These IDs cover the course requirements and the owner’s choices for the personal site, private workspaces and connected agents.

| ID | Requirement | Observable check |
| --- | --- | --- |
| FR-01 | Present one longer owner-profile page with a brief introduction followed by selected projects before detailed background, with section navigation, a language selector and separate public project/application pages. Use the selected structured product-interface direction with clear hierarchy and concise text. Primary navigation is Profile / Projects / Contact; project actions are View project and Open app. | On desktop and mobile, a portfolio visitor can identify whose site this is, find both project modules before detailed background, navigate the profile sections and distinguish a public project/demo page from the sign-in-protected app. Essential titles and actions remain readable independently of the imagery. See AC-01 and AC-15. |
| FR-02 | Present KBTU, the major, previous high school and selected completed subjects or learning portfolio. | A portfolio visitor can find the owner’s ongoing education and programme history, distinguish the three verified completed subjects from other subjects studied, and read accurate subject descriptions. The owner supplies a physics-focused school description. Its precise name and city remain unspecified. See TC-11, TC-20 and TC-23. |
| FR-03 | Present interests, achievements and extracurricular activities. | A portfolio visitor can find an approved example or description for each topic. |
| FR-04 | Present projects or evidence of skills, with safe links where the owner approves them. | A portfolio visitor can identify a skill and the project that demonstrates it. |
| FR-05 | Present future study or career plans. | A portfolio visitor can identify an owner-approved future goal. |
| FR-06 | Provide an approved contact route and a short privacy statement. | A portfolio visitor can reach the contact destination and read the statement in their selected language without signing in. See AC-16. |
| FR-07 | Offer language switching from every main page. | Switching among Kazakh, Russian and English keeps the visitor at the equivalent page or topic. |
| FR-08 | Localize essential content, labels, buttons, validation messages and page metadata. | Complete the public, sign-in and service journeys in each language, including a validation error. |
| FR-09 | Let visitors sign in through the dedicated PWS Clerk development application using Google only, enter their private workspace and sign out. | A Google sign-in opens the workspace. Other sign-in methods are absent. Fresh protected browser requests following sign-out are denied. |
| FR-10 | Make the approved public portion of the website owner’s profile readable without an account. | A fresh browser can find the mandatory coursework topics, projects, demos, contact route and privacy statement. |
| FR-11 | Publish one static, authored profile belonging to the website owner. Reader accounts do not create visible profiles or a member directory; no runtime profile editor is required. | Signing in with two independent accounts gives each access to its own workspace without exposing a profile for either reader. The owner profile has fixed content and no editing controls. |
| FR-12 | Restrict the selected additional information—more detailed background and future plans—and its protected assets to authenticated PWS Clerk accounts using Google sign-in. | Two independent authenticated readers can retrieve the same designated additional information. Guests and signed-out browser sessions cannot retrieve it through pages, APIs or asset URLs. |
| FR-13 | Give authenticated visitors a clear route to the owner’s additional information and their own saved storyboards and interviews. | Each reader can find the additional profile content and their own saved work. Neither account sees the other’s private work. |
| FR-14 | Let video creators turn notes into editable storyboards, recover the same generation job after retry or reconnect, preview edited scenes with duration estimated from narration, and make a narrated MP4 from the saved scenes after signing in. | Generate scenes, edit and preview one, then retry a single submission after a lost response. Verify one job ID and one saved result for a completed job. Play the MP4 and check the saved edit and scene order. See AC-03, AC-04, AC-17 and AC-20. |
| FR-15 | Let interview candidates practice aloud using end-of-speech detection, resume after the last committed turn and receive an assessment after signing in. | Complete at least two spoken turns. Interrupt one answer, reconnect, complete it and verify that the feedback reflects the candidate’s answers. See AC-05, AC-06 and AC-18. |
| FR-16 | Show a public demonstration of each service and require sign-in to execute either live workflow. | In a signed-out browser, view both demos and try starting each live workflow. No generation or interview starts before sign-in. See AC-01 and AC-02. |
| FR-17 | Save editable storyboards to the creator’s account. Save each finished interview’s text questions, completed answers and final assessment together in the candidate’s private history. | Sign out and back in. Edit the saved storyboard and reopen the dialogue and assessment. Check that another account cannot list or read any of them, even though it can read the owner’s signed-in-only information. See AC-07 and AC-14. |
| FR-18 | Support Kazakh, Russian and English throughout both live tools, including storyboard generation and spoken interviewing. | Complete one note-to-preview workflow and one voice interview with assessment in each language. See AC-09 and AC-10. |
| FR-19 | Expose the approved side-project FastMCP tool catalogue to external agents authenticated through Clerk OAuth with Google sign-in. Apply the connected account’s permissions through the same service layer as the API. Exclude the owner profile from MCP tools and resources. | Connect a supported MCP client through the PWS Clerk application, verify the account identity and compare service operations and saved-work access through API and MCP. Verify that profile read/edit/publication/visibility tools are absent. Missing or invalid credentials cannot authorize protected operations. See AC-19 and TC-26. The exact service catalogue remains open. |

## Non-functional requirements

Each row names the features it protects and the [checks that will verify it](acceptance-tests.md#quality-checks).

| ID | Quality | System requirement | Functions | QA evidence |
| --- | --- | --- | --- | --- |
| NFR-01 | Responsive layout | The public portfolio, signed-in-only owner information, editor and interview must be usable on a phone and desktop in all three languages. Controls and translated labels must fit and remain reachable. | FR-01, FR-06, FR-07, FR-13, FR-14, FR-15, FR-16 | Complete each path on both screen sizes. TC-17 |
| NFR-02 | Usability | Visitors can find a demo and the contact route, creators can preview an edit, candidates can find their own feedback, and an authenticated reader can find the owner’s additional information. | FR-01, FR-06, FR-13, FR-14, FR-15, FR-16 | Ask an independent tester to complete these tasks without coaching. Record where they needed help and retest blocked steps. TC-13, TC-18 |
| NFR-03 | Accessibility | Use labelled, keyboard-operable controls with visible focus, meaningful titles and headings, and text alternatives for informative images. Provide captions or a text walkthrough for each recorded demo. | FR-01, FR-02, FR-06, FR-07, FR-14, FR-15, FR-16 | Complete the controls by keyboard and inspect both demos. Education charts have equivalent localized text and a readable data table. TC-01, TC-19, TC-23 |
| NFR-04 | Privacy and rights | Publish approved portfolio facts, licensed or consented assets and approved demo material. Keep signed-in-only profile content, real interview dialogues, assessments, private storyboards and credentials out of public assets and release evidence. | FR-02, FR-03, FR-04, FR-06, FR-10, FR-12, FR-16, FR-17 | Reconcile published items with the inventory and the owner's precise disclosure scope. Record the selected-grade conflict against the original brief without inventing a teacher waiver. TC-11, TC-13, TC-14, TC-20 |
| NFR-05 | Access control | Use the dedicated PWS Clerk development application with Google-only sign-in over HTTPS. Clerk manages authentication sessions and agent OAuth. Check the account and its permissions on every protected API, asset and MCP request. Every authenticated reader may read the designated additional owner information; saved work belongs only to its creator. Browser sign-out ends protected browser access. Agent credentials have their own validity and revocation lifecycle. | FR-09, FR-10, FR-11, FR-12, FR-13, FR-16, FR-17, FR-19 | Exercise guest, two independent accounts, browser sign-out and connected-agent cases, including direct requests. TC-02, TC-13, TC-14, TC-26 |
| NFR-06 | Service responsiveness | Return a durable job ID when the note is accepted so the creator can leave the editor while generation runs. Scene previews reflect edits as the creator works. Each spoken answer advances to the next question or the final assessment. | FR-14, FR-15, FR-17, FR-18 | Time generation, preview updates, the next spoken question and the saved assessment in a [normal session](acceptance-tests.md#service-response-times). TC-04, TC-05, TC-21, TC-24 |
| NFR-07 | Maintainability | Keep setup, configuration, build and test commands in the README. Version the editable design sources. Separate content and translations from presentation where practical. | FR-01 through FR-19 | Build and run the documented tests from a clean checkout without manual fixes. TC-12, TC-22 |
| NFR-08 | Language quality | Carry the selected language through the UI, storyboard generation, spoken interview and final feedback. Switching languages preserves the current topic. Use UTF-8 and the correct page language. | FR-02, FR-07, FR-08, FR-14, FR-15, FR-18 | Compare work and education facts, qualifications, course status and chart interpretation across all three locales. Use one approved note and one scripted interview per language; check a source detail in the storyboard, a real answer in the feedback and the language of both outputs. TC-09, TC-10, TC-23 |
| NFR-09 | Durable storage and recovery | Interview sessions, text questions and completed answers, final assessments, storyboard jobs and results, application account mappings and the separation of public/protected authored profile content must survive a service restart or redeploy. Reconnecting restores completed turns in order. Retrying a storyboard submission reuses its job and result. PostgreSQL holds application records, queued jobs and expiring application state; expiry checks and cleanup are explicit. Clerk owns authentication sessions. | FR-09, FR-11, FR-12, FR-13, FR-14, FR-15, FR-17, FR-19 | Reopen the candidate’s dialogue with its assessment after a new sign-in, restart and redeploy. Interrupt both tools and check for missing or duplicate work. Verify stalled-job recovery and that expired application state is rejected. TC-07, TC-13, TC-24, TC-25, TC-26 |
| NFR-10 | Raw interview audio | Encrypt any temporary audio written during processing. Delete it as soon as the turn is transcribed, or when processing stops for an abandoned or failed answer. Remove leftovers within 15 minutes of a worker crash. Keep raw audio out of logs and account history. | FR-15, FR-17 | Inspect temporary storage and logs after transcription, an interruption and a controlled crash. Record timestamps and item counts without retaining speech. TC-08 |

The access-control threat model covers protected reads and writes, input validation and secret handling. [OWASP authorization guidance](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html)

## Risks and responses

| Risk | Response and evidence |
| --- | --- |
| A portfolio visitor sees the tools but misses who built them or how to get in touch. | Start from the public home page and check that a first-time visitor can find the background, work and approved contact route. Record any navigation difficulty in AC-15 and AC-16 test results. |
| A creator’s scene preview stays fixed or a candidate gets generic feedback. | Change one storyboard scene and inspect its preview. Answer a practice question with a distinctive detail and check whether the assessment addresses the actual response. Run both checks on the hosted revision. |
| A note, recording, interview dialogue or assessment is exposed through a demo or mistaken profile-access permission. | Use approved samples in demos. Test cross-account history access through API and MCP, and check recording deletion after transcription and after a crash. |
| Running the services could exceed the website’s small hosting budget. | Estimate the runtime cost of one storyboard and one voice interview, including generation and speech. Use those costs to choose hosting and capacity during design. |
| A service can display a translation while its speech processing or generated output fails in that language. | Validate the toolchain with Kazakh, Russian and English speech and notes during design. Run and record both complete workflows in every language on the release candidate. |
| The assessor misses required content or cannot connect it to evidence. | Use the required topics as a review checklist. Ask the manual tester to find them from the demo entry point. Link stories and test results to the release commit. |
| A private note, asset or password appears in the public repository, a client bundle or a screenshot. | Review the content inventory before committing. Inspect the public build and release evidence. Test direct requests with a fresh browser and after sign-out. |
| One account can see or alter another account’s private work without permission. | Build a permission test table for two independent accounts, a guest and their connected agents. Check lists, direct resource requests and approved MCP tools. Reading the owner’s additional information must not expand saved-work permissions. |
| The assessor cannot complete Google sign-in or find the owner’s additional information on demo day. | Verify the dedicated PWS Clerk configuration and provide a clear route from the public profile to the signed-in-only material. Exercise the actual sign-in journey on Render without inventing teacher feedback. |
| Generated biographies or translations introduce false claims, bias or omissions. | Build the three versions from owner-approved facts, then have the owner compare meaning and terminology. Track approval for each item and locale. |
| The owner's selected grade disclosure is mistaken for compliance with the course brief's no-grades rule. | Retain the original restriction and the narrow owner-authorized exception separately. Record any actual teacher waiver or content revision in TC-11; until then the assessment conflict remains unresolved. Exclude raw transcripts and unrelated grades. |
| A reused asset lacks permission. | Record authorship, source, license and any required consent. Omit the item from public output while permission is unresolved. |
| Same-day delivery leaves too little time for an independent tester or a teacher checkpoint. | Demonstrate the public portfolio, storyboard edit and interview feedback in the prototype stage. Use the verification/release stage for independent testing, fixes, release and coursework evidence. Keep unobserved feedback and unrun tests visibly pending. |
| The hosted demo differs from the reviewed build or is slow to open. | Exercise the public and private journeys on the candidate Render revision. Record any observed startup delay and recheck the final URL and commit. |

PostgreSQL is the selected application storage and queue baseline. Record the PostgreSQL, API and worker hosting cost before selecting a Render plan. Valkey is an accepted fallback if a concrete KV or queue need cannot be met adequately by the chosen PostgreSQL design; it is not a baseline service. [Render hosting limits](https://render.com/docs/free)

## Design-stage technical baseline

The current baseline is **PostgreSQL for application data, jobs and expiring state; a static Vue frontend; FastAPI with FastMCP; and a dedicated PWS Clerk development application using Google-only sign-in**. External agents connect through Clerk OAuth using Google and act on the same account under the same access rules. Clerk manages authentication; PostgreSQL does not implement a second sign-in/session system.

The owner conditionally preferred PostgreSQL alone if it can cover KV and queue work, and accepted Valkey as a fallback. The engineering resolution is to proceed with PostgreSQL-backed jobs and expiry-aware state, with explicit worker recovery and cleanup. This supersedes the initial Redis selection; it does not claim that the implementation or service timings have been verified. A concrete failure to meet a required behavior would reopen the storage trade-off.

The [design draft and decision queue](design.md) records the resulting architecture. Only the owner’s fixed, authored profile is visible, split into public and signed-in-only content; reader profiles, named sharing, a profile editor and profile MCP operations are excluded. Existing IDs remain stable, and the service agent interface has its own FR/US/AC/TC IDs. Exact service MCP tools, service integration, approved content, visual direction and hosting configuration remain design decisions. Authentication does not authorize agents to bypass account permissions or read another account’s saved work.

## Open decisions

The single static owner profile, its exclusion from MCP, the long-page structure and the protected-content categories are settled. The owner selected the work-first wireframe (B): brief introduction, then projects. The latest Palantir/Bloomberg/Linear redesign supersedes the warm background; large project modules and the work-first order remain. Final content/imagery, refinement of the styled draft and the detailed service interactions remain open.

| Decision | Why it matters | Where it will be resolved |
| --- | --- | --- |
| Which exact additional background and future-plan facts require sign-in | The categories are selected. Approve the actual fixed content for its audience and keep required public coursework summaries available to everyone. | Content inventory |
| Which biographical details and final assets remain open | The public school description, training camps, running, swimming, future goals and GitHub contact are selected. Exact school name/city, final service assets and owner translation review remain open. | Requirements and content inventory |
| How the selected grade disclosure is treated in the course assessment | The owner authorized the selected GPA history and anecdote; the original brief excludes grades. No teacher waiver is recorded. Preserve the unresolved conflict until actual assessment guidance or a content revision resolves it. | Course review and TC-11 |
| Which side-project operations MCP exposes | Clerk OAuth and Google sign-in are selected. The exact service tool catalogue, write capabilities and delegated permissions remain to be defined; the profile is excluded. | Design Q&A |
| Which final imagery, content and service controls to use | The work-first opening, large project modules and revised product-interface direction are selected. Approve actual imagery/copy, refine the current mockup and specify meaningful storyboard/interview controls. | Styled design review, content inventory and service Q&A |
| How the selected stack is deployed and connects to the existing services | PostgreSQL-only application storage/queues, Clerk, static Vue and FastAPI/FastMCP are selected. Service adapters, worker arrangement, browser origin, hosting plans and monthly cost need a concrete design. | Design review |

<a id="two-iteration-backlog"></a>

## Iteration history and remaining backlog

The owner confirmed two completed product, requirements and design iterations: **I-01, the general personal-website concept**, and **I-02, the focused personal website with services and the current design**. The [iteration evidence](evidence/design-iterations-2026-12-06.md#two-completed-project-iterations) links their scope changes and artifacts; [EX-10](evidence/design-dialogue-2026-12-06.md#ex-10) preserves the correction to the audit.

The earlier numbered backlog mixed iteration history with future prototype and release stages. The table below now records the remaining delivery work. Completed iterations do not mark unfinished application tasks as complete. Actual teacher feedback and the changes following each checkpoint need their own recorded evidence.

### Remaining delivery work

Linear holds issue status and checkpoint outcomes. The [acceptance test register](acceptance-tests.md) connects each audience to its design and implementation tasks, tests and release evidence.

| Delivery stage | Priority order and intended outcome | Checkpoints |
| --- | --- | --- |
| Content and design completion | Finish the actual content/rights inventory and remaining service flows in [design (ISL-7)](https://linear.app/islamkhanx/issue/ISL-7); keep [scope (ISL-5)](https://linear.app/islamkhanx/issue/ISL-5) and [requirements (ISL-6)](https://linear.app/islamkhanx/issue/ISL-6) aligned. Record the teacher's actual feedback and resulting changes. | Requirements and design |
| Reviewable prototype | [Integrate the owner profile, private workspaces and authenticated agents (ISL-8)](https://linear.app/islamkhanx/issue/ISL-8). Its audience tasks cover [public discovery, demos and contact (ISL-13)](https://linear.app/islamkhanx/issue/ISL-13), the [editable storyboard (ISL-11)](https://linear.app/islamkhanx/issue/ISL-11) and [practice interview and assessment (ISL-12)](https://linear.app/islamkhanx/issue/ISL-12). | Prototype |
| Verified release | [Test the three audience journeys on the Render candidate (ISL-9)](https://linear.app/islamkhanx/issue/ISL-9), collect feedback and fix defects. [Recheck the public site and both tools, tag the release and submit the coursework (ISL-10)](https://linear.app/islamkhanx/issue/ISL-10). | Quality and launch |


