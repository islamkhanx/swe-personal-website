# Requirements and release scope

**Owner interview, 6 December 2026 · Requirements baseline with design-stage stack decision**

My website introduces me through the things I build. Alongside my portfolio, visitors will be able to plan a video from notes or practice an interview aloud. Both tools will support Kazakh, Russian and English.

[Scope interview](https://linear.app/islamkhanx/issue/ISL-5/define-the-website-audience-user-goals-and-release-scope) · [Requirements and stories](https://linear.app/islamkhanx/issue/ISL-6/turn-the-agreed-scope-into-testable-requirements-and-stories) · [Course brief and checkpoints](https://linear.app/islamkhanx/project/swe-personal-website-1be25c688f77)

## Audience and user goals

| Audience | Why they visit | What they can do |
| --- | --- | --- |
| **Portfolio visitors** (primary) | They know me or have come across my work and want to learn more. | Explore my background and interests, watch a project demo or find a way to get in touch. |
| **Video creators** | They have notes for a video and want to plan the scenes. | Turn a note into a storyboard, edit a scene and preview the change. |
| **Interview candidates** | They want to rehearse before an interview and see where their answers could improve. | Answer several questions aloud and get feedback based on what they said. |

[Design, build and release checks for each audience](acceptance-tests.md)

## First-release boundaries

| Area | Included in the release | Boundary |
| --- | --- | --- |
| Public profile | Home and introduction, KBTU education and major, previous high school, selected completed subjects with accurate descriptions, interests, achievements, extracurricular activities, projects or evidence of skills, and future plans. | Publish only the owner-approved facts and assets. The brief defines the topics. Page count and layout are design decisions. |
| Side-project services | Portfolio visitors can watch both demos. Video creators can turn a note into an editable storyboard. Interview candidates can practice aloud and receive feedback on their answers. | Both live tools run through the site after sign-in. Full video export and the full interview-authoring studio are outside the first release. |
| Contact and privacy | A clear contact method or professional link and a short privacy statement in all three languages. | The specific public destination needs the owner’s approval. A contact form is an open product choice. |
| Member profiles | OAuth sign-in opens the member area. Each account has its own profile. Profiles support visibility settings and private sharing with specific accounts. | Portfolio visitors can read the owner’s portfolio and other public profiles. Keep private profile content and its assets outside the public build, repository and evidence. |
| Assessment evidence | A versioned trail from requirements to release. The assessor receives a report, source link, AI evidence PDF and demo file. | Personal details, private material and real credentials stay out of the public evidence. Any required test credentials go through the private course submission. |
| Editorial scope | The required interests, experience and skills can be covered by the profile. | The owner excluded a blog from the first release. Animation is an elective enhancement in the brief and has no committed work item. |

**Publication exclusions.** Omit private identifiers, home address, phone number, grades and personal documents from public output. Third-party information or photos require permission. Reused assets require a recorded source, owner and license. Apply the same publication review to GitHub, screenshots, example data and the website. The mandatory KBTU coursework topics apply to the student’s public site.

### Launch services

| Service | Audience | First-release interaction |
| --- | --- | --- |
| Video Presentation Generator | Video creators | Enter a note in Kazakh, Russian or English, generate a storyboard in the chosen language, edit a scene and see the change in its preview. Reopen the saved storyboard in a later session. |
| Interview Platform | Interview candidates | Choose Kazakh, Russian or English, answer several questions aloud and receive feedback in that language. Return later to read the questions, completed answers and final assessment together. |

Anyone can open the public profile, service descriptions and demonstrations. Each demo shows an example input and the corresponding result through a short recording or an equivalent walkthrough. Use approved sample content. Only an authenticated visitor may start a real storyboard generation or voice interview. The execution boundary applies to direct service requests as well as the buttons on the page. The website can call separate backends while the visitor completes both tasks and sees the results on this site. Keep service source in its private repository and credentials in the runtime environment.

Only the creator can reopen a saved storyboard. Only the candidate can reopen their interview dialogue and assessment. Sharing a profile grants access to that profile alone. Public demos use separate, approved examples.

**Storyboard retries.** The client supplies a stable submission identifier with the note, so it can retry even if the initial response is lost. The service maps that identifier and owner to a durable job ID. An overlapping retry or reconnect returns the same job and, once complete, the same saved storyboard. A new intentional submission can produce its own job.

**Interview recovery and history.** Detect when the candidate finishes speaking. Save each completed question and answer as text, in order. After a disconnect, restore the completed turns once and ask the candidate to repeat only an interrupted answer. When the interview ends, keep the dialogue with its final assessment in the candidate’s private history.

**Recordings.** Encrypt any temporary audio written during processing. Delete each turn’s audio as soon as it is transcribed. After a worker crash, remove any leftover audio within 15 minutes.

### Service latency targets

The [QA timing check](acceptance-tests.md#service-response-times) gives the agreed reference times for generating a storyboard, previewing an edit, hearing the next question and opening the saved assessment.

### User stories and acceptance criteria

| Story | Given / When / Then acceptance criteria |
| --- | --- |
| US-01 · As a portfolio visitor, I want to get to know the person behind the projects, see their work and find a way to get in touch. | **AC-01** Given a portfolio visitor browsing without an account, when they open either service from home and select its demo, then they can see an example input and its result. **AC-02** Given that the visitor is signed out, when they try either live tool, then the site offers sign-in and starts no generation or interview. **AC-15** Given a first-time portfolio visitor on the home page, when they explore the public profile and projects, then they can find the owner’s background and interests and identify a project that demonstrates a stated skill. **AC-16** Given a portfolio visitor browsing without an account, when they look for contact information in their selected language, then they can find the approved contact route and read the privacy statement. |
| US-02 · As a video creator, I want to turn my notes into scenes I can revise before making the video. | **AC-03** Given a video creator who is signed in and has a note ready, when they generate a storyboard, then its scenes reflect that note and can be previewed on the site. **AC-04** Given a generated storyboard, when the creator edits a scene and opens its preview, then the preview reflects the edit. **AC-17** Given a submitted note, when the creator reconnects or retries the same submission after an ambiguous response, then they recover the same durable job ID and at most one saved storyboard. A successfully completed job yields exactly one saved storyboard. |
| US-03 · As an interview candidate, I want to rehearse answers aloud and get feedback on what I said. | **AC-05** Given an interview candidate who has signed in and enabled the microphone, when they start an interview, then they can answer at least two questions by voice on the site. **AC-06** Given a completed interview, when the candidate opens the assessment, then the feedback refers to answers they gave in that interview. **AC-18** Given an interview with completed turns, when the candidate disconnects and reconnects, then the server restores all committed turns exactly once. The candidate repeats only an interrupted, uncommitted answer. |
| US-04 · When I return, I want to keep editing my storyboard or read what I was asked, how I answered and what feedback I received. I want my recording deleted after transcription. | **AC-07** Given a saved storyboard and a finished interview, when their owner signs in again, then they can edit the saved storyboard and reopen the interview’s text questions, completed answers in order and final assessment together. **AC-08** Given a spoken answer, when transcription finishes, then its temporary audio has been deleted. Any temporary audio written during processing is encrypted. If a worker crashes, its leftover audio is removed within 15 minutes of the crash. |
| US-05 · When I plan a video or practice for an interview, I want to work in Kazakh, Russian or English. | **AC-09** Given each of the three languages, when a video creator supplies a note in that language, then they can generate, edit and preview the storyboard in it. **AC-10** Given each language, when an interview candidate completes a voice interview, then the questions, spoken-answer processing and assessment work in that language. |
| US-07 · When I share my profile, I want to choose who can read it and keep my saved work private. | **AC-13** Given a private profile shared with one account, when the owner, recipient, unrelated member and guest visit, then only the owner and recipient can read it. **AC-14** Given that same share, when the recipient requests the owner’s saved storyboard, interview dialogue or final assessment, then access is denied for each item. |

[US-06 and its acceptance criteria are part of the coursework review.](#coursework-review)

### Who can read a profile

| Reader and relationship to the profile | Public information | Account area and own profile | Someone else’s private information |
| --- | --- | --- | --- |
| Signed-out visitor | Read | Sign-in required | Denied |
| Signed-in member without a share from the other person | Read | Read own profile | Denied |
| Signed-in member with a share from the other person | Read | Read own profile | Read the content covered by that share |

A share grants access to its named recipient. A direct request to the same private URL from an unrelated account must be denied.

## Delivery constraints

- The owner set the entire release and submission for **6 December 2026, Almaty time**. The exact hour is unspecified. AI build-token capacity is ample. Render spending should stay low, and the owner has specified no numeric hosting budget.
- Support Kazakh, Russian and English across essential content, navigation, controls, messages and metadata. The owner reviews translations. The deployed site must work on desktop and mobile and open over HTTPS.
- Use GitHub for versioned artifacts, Linear for the Agile backlog and teacher checkpoints, and Render for deployment. Preserve the source and tie the final hosted release to a specific commit.
- Define at least 8 functional requirements, 6 non-functional requirements and 6 user stories. Give each story Given/When/Then acceptance criteria and stable IDs. Plan at least two iterations and record changes from each of the five teacher checkpoints.
- During design, produce the sitemap, desktop and mobile wireframes, two editable UML diagrams of the specified types and at least two design decisions with trade-offs. During implementation, preserve the first build prompt and first usable output.
- Keep at least six meaningful AI exchanges. Verify review findings and explain at least three accepted suggestions, one corrected suggestion and one rejected suggestion. Map each acceptance criterion to a test and result. Execute at least 12 tests and involve at least one other person in manual testing.
- The final package includes a 400–600 word reflection, a tagged or archived release, launch evidence and known limitations. Teacher decisions and participant feedback require actual review.

### Coursework review

The assessor starts from the submitted demo file, checks the public content, tests private sharing with a recipient account and traces the hosted release to its evidence. The student approves the public material, reviews all three translations and explains the engineering decisions. The teacher’s requirements review is pending.

| Coursework story | Given / When / Then acceptance criteria |
| --- | --- |
| US-06 · As a course assessor, I want to locate the required topics and verify the release. | **AC-11** Given the demo file, when the assessor opens the public website, then they can locate the introduction, education, subjects, interests, achievements, activities, projects or skills, future plans, safe contact method and privacy statement. **AC-12** Given the submitted commit, when the assessor follows the evidence, then it identifies the tested Render revision and recorded results. |

## Functional requirements

These IDs cover the course requirements and the owner’s choices for the personal site, services and member profiles.

| ID | Requirement | Observable check |
| --- | --- | --- |
| FR-01 | Introduce the owner on the home page and provide entry points to the profile, featured services and language selector. | A portfolio visitor can identify whose site this is, find a project demo and reach the profile from home. See AC-01 and AC-15. |
| FR-02 | Present KBTU, the major, previous high school and selected completed subjects or learning portfolio. | A portfolio visitor can find the owner’s education and read accurate descriptions of selected subjects. |
| FR-03 | Present interests, achievements and extracurricular activities. | A portfolio visitor can find an approved example or description for each topic. |
| FR-04 | Present projects or evidence of skills, with safe links where the owner approves them. | A portfolio visitor can identify a skill and the project that demonstrates it. |
| FR-05 | Present future study or career plans. | A portfolio visitor can identify an owner-approved future goal. |
| FR-06 | Provide an approved contact route and a short privacy statement. | A portfolio visitor can reach the contact destination and read the statement in their selected language without signing in. See AC-16. |
| FR-07 | Offer language switching from every main page. | Switching among Kazakh, Russian and English keeps the visitor at the equivalent page or topic. |
| FR-08 | Localize essential content, labels, buttons, validation messages and page metadata. | Complete the public, sign-in and service journeys in each language, including a validation error. |
| FR-09 | Let visitors sign in through OAuth, enter the member area and sign out. | On Render, a visitor can sign in and open their own profile. A fresh request following sign-out cannot retrieve private content. |
| FR-10 | Make public profile information readable without an account, including the owner’s portfolio. | A portfolio visitor can open the owner’s public profile in a fresh browser. A direct request for a private profile reveals no private content. |
| FR-11 | Give every signed-in member their own profile and support changes to profile visibility. | Two independent test accounts open their respective profiles. A visibility change alters what an unrelated reader can retrieve. |
| FR-12 | Restrict a private profile to its owner and the accounts explicitly granted access. | For the same private profile, the owner and intended recipient can read it. A signed-out visitor and an unrelated signed-in member cannot. |
| FR-13 | Show the signed-in member their own profile and the private profiles shared with them. | A recipient can find a shared profile from their signed-in area without needing its direct URL. An unrelated member sees no entry for it. |
| FR-14 | Let video creators turn notes into editable storyboards, recover the same generation job after retry or reconnect, and preview edited scenes on the website after signing in. | Generate scenes, edit and preview one, then retry a single submission after a lost response. Verify one job ID and one saved result for a completed job. See AC-03, AC-04 and AC-17. |
| FR-15 | Let interview candidates practice aloud using end-of-speech detection, resume after the last committed turn and receive an assessment after signing in. | Complete at least two spoken turns. Interrupt one answer, reconnect, complete it and verify that the feedback reflects the candidate’s answers. See AC-05, AC-06 and AC-18. |
| FR-16 | Show a public demonstration of each service and require sign-in to execute either live workflow. | In a signed-out browser, view both demos and try starting each live workflow. No generation or interview starts before sign-in. See AC-01 and AC-02. |
| FR-17 | Save editable storyboards to the creator’s account. Save each finished interview’s text questions, completed answers and final assessment together in the candidate’s private history. | Sign out and back in. Edit the saved storyboard and reopen the dialogue and assessment. Check that another account, including a profile-share recipient, cannot read any of them. See AC-07 and AC-14. |
| FR-18 | Support Kazakh, Russian and English throughout both live tools, including storyboard generation and spoken interviewing. | Complete one note-to-preview workflow and one voice interview with assessment in each language. See AC-09 and AC-10. |

## Non-functional requirements

Each row names the features it protects and the [checks that will verify it](acceptance-tests.md#quality-checks).

| ID | Quality | System requirement | Functions | QA evidence |
| --- | --- | --- | --- | --- |
| NFR-01 | Responsive layout | The public portfolio, editor, interview and shared profiles must be usable on a phone and desktop in all three languages. Controls and translated labels must fit and remain reachable. | FR-01, FR-06, FR-07, FR-13, FR-14, FR-15, FR-16 | Complete each path on both screen sizes. TC-17 |
| NFR-02 | Usability | Visitors can find a demo and the contact route, creators can preview an edit, candidates can find their own feedback, and a recipient can find a shared profile. | FR-01, FR-06, FR-13, FR-14, FR-15, FR-16 | Ask an independent tester to complete these tasks without coaching. Record where they needed help and retest blocked steps. TC-13, TC-18 |
| NFR-03 | Accessibility | Use labelled, keyboard-operable controls with visible focus, meaningful titles and headings, and text alternatives for informative images. Provide captions or a text walkthrough for each recorded demo. | FR-01, FR-06, FR-07, FR-14, FR-15, FR-16 | Complete the controls by keyboard and inspect both demos. TC-01, TC-19 |
| NFR-04 | Privacy and rights | Publish approved portfolio facts, licensed or consented assets and approved demo material. Keep real interview dialogues, assessments, private storyboards and credentials out of public assets and release evidence. | FR-02, FR-03, FR-04, FR-06, FR-10, FR-16, FR-17 | Reconcile the published items with the content inventory. TC-14, TC-20 |
| NFR-05 | Access control | Use OAuth sessions over HTTPS. Check the account and its permissions on every protected request. A profile share allows its recipient to read that profile. Saved storyboards, text dialogues and assessments belong to their creator. Signing out ends protected access. | FR-09, FR-10, FR-11, FR-12, FR-13, FR-16, FR-17 | Exercise guest, owner, recipient, unrelated account and sign-out cases, including direct requests. TC-02, TC-13, TC-14 |
| NFR-06 | Service responsiveness | Return a durable job ID when the note is accepted so the creator can leave the editor while generation runs. Scene previews reflect edits as the creator works. Each spoken answer advances to the next question or the final assessment. | FR-14, FR-15, FR-17, FR-18 | Time generation, preview updates, the next spoken question and the saved assessment in a [normal session](acceptance-tests.md#service-response-times). TC-04, TC-05, TC-21, TC-24 |
| NFR-07 | Maintainability | Keep setup, configuration, build and test commands in the README. Version the editable design sources. Separate content and translations from presentation where practical. | FR-01 through FR-18 | Build and run the documented tests from a clean checkout without manual fixes. TC-12, TC-22 |
| NFR-08 | Language quality | Carry the selected language through the UI, storyboard generation, spoken interview and final feedback. Switching languages preserves the current topic. Use UTF-8 and the correct page language. | FR-07, FR-08, FR-14, FR-15, FR-18 | Use one approved note and one scripted interview per language. Check a source detail in the storyboard, a real answer in the feedback, and the language of both outputs. TC-09, TC-10, TC-23 |
| NFR-09 | Durable storage and recovery | Interview sessions, text questions and completed answers, final assessments, storyboard jobs and results, profiles and sharing grants must survive a service restart or redeploy. Reconnecting restores completed turns in order. Retrying a storyboard submission reuses its job and result. PostgreSQL is the selected database; Redis holds transient state and queues. Recoverable records must not depend on Redis as their only copy. | FR-09, FR-11, FR-12, FR-13, FR-14, FR-15, FR-17 | Reopen the candidate’s dialogue with its assessment after a new sign-in, restart and redeploy. Interrupt both tools and check for missing or duplicate work. TC-07, TC-13, TC-24, TC-25 |
| NFR-10 | Raw interview audio | Encrypt any temporary audio written during processing. Delete it as soon as the turn is transcribed, or when processing stops for an abandoned or failed answer. Remove leftovers within 15 minutes of a worker crash. Keep raw audio out of logs and account history. | FR-15, FR-17 | Inspect temporary storage and logs after transcription, an interruption and a controlled crash. Record timestamps and item counts without retaining speech. TC-08 |

The access-control threat model covers protected reads and writes, input validation and secret handling. [OWASP authorization guidance](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html)

## Risks and responses

| Risk | Response and evidence |
| --- | --- |
| A portfolio visitor sees the tools but misses who built them or how to get in touch. | Start from the public home page and check that a first-time visitor can find the background, work and approved contact route. Record any navigation difficulty in AC-15 and AC-16 test results. |
| A creator’s scene preview stays fixed or a candidate gets generic feedback. | Change one storyboard scene and inspect its preview. Answer a practice question with a distinctive detail and check whether the assessment addresses the actual response. Run both checks on the hosted revision. |
| A note, recording, interview dialogue or assessment is exposed through a public demo or profile share. | Use approved samples in demos. Test private history access from the recipient account and check recording deletion after transcription and after a crash. |
| Running the services could exceed the website’s small hosting budget. | Estimate the runtime cost of one storyboard and one voice interview, including generation and speech. Use those costs to choose hosting and capacity during design. |
| A service can display a translation while its speech processing or generated output fails in that language. | Validate the toolchain with Kazakh, Russian and English speech and notes during design. Run and record both complete workflows in every language on the release candidate. |
| The assessor misses required content or cannot connect it to evidence. | Use the required topics as a review checklist. Ask the manual tester to find them from the demo entry point. Link stories and test results to the release commit. |
| A private note, asset or password appears in the public repository, a client bundle or a screenshot. | Review the content inventory before committing. Inspect the public build and release evidence. Test direct requests with a fresh browser and after sign-out. |
| One member can see or alter another member’s private information without permission. | Build a permission test table for the profile owner, named recipient, unrelated account and guest. Check both the signed-in list and direct resource requests. |
| The assessor has no shared profile to review on demo day. | Arrange a consented demonstration profile and a share for the assessor’s account. Supply private demo instructions and verify the full recipient journey on Render. |
| Generated biographies or translations introduce false claims, bias or omissions. | Build the three versions from owner-approved facts, then have the owner compare meaning and terminology. Track approval for each item and locale. |
| A reused asset lacks permission. | Record authorship, source, license and any required consent. Omit the item from public output while permission is unresolved. |
| Same-day delivery leaves too little time for an independent tester or a teacher checkpoint. | Demonstrate the public portfolio, storyboard edit and interview feedback in iteration one. Use iteration two for independent testing, fixes, release and coursework evidence. Keep unobserved feedback and unrun tests visibly pending. |
| The hosted demo differs from the reviewed build or is slow to open. | Exercise the public and private journeys on the candidate Render revision. Record any observed startup delay and recheck the final URL and commit. |

PostgreSQL was selected at the start of design. Record the PostgreSQL, Redis, API and worker hosting cost before selecting a Render plan. [Render hosting limits](https://render.com/docs/free)

## Design-stage technical baseline

On 6 December 2026 the owner selected **PostgreSQL for the database, Redis for state and queues, a static Vue frontend, and FastAPI with FastMCP for agent access**. This supersedes the earlier decision to leave the database engine open. The functional scope and existing acceptance IDs remain unchanged.

The [design draft and decision queue](design.md) distinguishes these accepted technologies from proposed architecture details. OAuth provider, profile policy, MCP audience and capabilities, service integration, visual direction and hosting configuration remain design decisions. Selecting FastMCP does not authorize agents to bypass account permissions or read another account’s saved work.

## Open decisions

| Decision | Why it matters | Where it will be resolved |
| --- | --- | --- |
| Who may edit each profile, visibility granularity and initial visibility | Determines the mutation permissions and what a first-time account publishes. | Scope interview |
| Which OAuth provider and how an owner selects or removes a recipient | Determines the sign-in and sharing paths to demonstrate. | Scope interview |
| Which public contact destination, biographical facts and assets may be used | Required subjects can be specified now. The owner supplies or approves their actual content. | Requirements and content inventory |
| How agents authenticate and which operations MCP exposes | FastMCP is selected. The audience, credentials and allowed tools determine the agent access boundary. | Design Q&A |
| How the selected stack is deployed and connects to the existing services | PostgreSQL, Redis, static Vue and FastAPI/FastMCP are selected. Service adapters, worker arrangement, browser origin, hosting plans and monthly cost need a concrete design. | Design review |

## Two-iteration backlog

Linear holds issue status and checkpoint outcomes. The [acceptance test register](acceptance-tests.md) connects each audience to its design and implementation tasks, tests and release evidence.

| Iteration | Priority order and intended outcome | Checkpoints |
| --- | --- | --- |
| 1 · Scope and design | Record the [scope decisions (ISL-5)](https://linear.app/islamkhanx/issue/ISL-5/define-the-website-audience-user-goals-and-release-scope), refine [requirements and criteria (ISL-6)](https://linear.app/islamkhanx/issue/ISL-6/turn-the-agreed-scope-into-testable-requirements-and-stories) and review the [content, access model and design (ISL-7)](https://linear.app/islamkhanx/issue/ISL-7/review-the-content-inventory-access-model-and-website-design). | Requirements and design |
| 1 · Reviewable prototype | [Integrate the personal site and member profiles (ISL-8)](https://linear.app/islamkhanx/issue/ISL-8/build-the-personal-website-with-two-live-services-and-member-profiles). Its three audience tasks cover [public discovery, demos and contact (ISL-13)](https://linear.app/islamkhanx/issue/ISL-13/build-the-public-portfolio-project-demos-and-contact-route), the [editable storyboard (ISL-11)](https://linear.app/islamkhanx/issue/ISL-11/turn-a-note-into-a-saved-editable-storyboard-with-scene-previews) and the [practice interview and assessment (ISL-12)](https://linear.app/islamkhanx/issue/ISL-12/run-a-practice-interview-and-save-the-candidates-assessment). | Prototype |
| 2 · Verified release | [Test the three audience journeys on the Render candidate (ISL-9)](https://linear.app/islamkhanx/issue/ISL-9/test-portfolio-discovery-storyboard-creation-and-interview-practice), collect feedback and fix defects. [Recheck the public site and both tools, tag the release and submit the coursework (ISL-10)](https://linear.app/islamkhanx/issue/ISL-10/release-the-portfolio-and-both-tools-on-render). | Quality and launch |

