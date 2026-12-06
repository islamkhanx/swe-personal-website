# Requirements and release scope

**Owner interview, 6 December 2026 · Requirements checkpoint**

The owner is building a personal website for people who know them or are curious about their work. A visitor can get to know the person behind the projects and see what each service does through a public demonstration. Signing in unlocks two tools on the site. Video Presentation Generator turns a note into an editable storyboard. Interview Platform conducts a short voice interview and assesses the visitor’s answers. The course assessor starts from the demo file to review the KBTU requirements and engineering evidence. The teacher’s requirements review is pending.

The attached course brief defines the mandatory baseline. The owner chose the two services, the public demos, sign-in for live use, saved outputs and working support for Kazakh, Russian and English in both tools. The story register below records the agreed paths. Open decisions are listed before the backlog. [Course brief and checkpoints](https://linear.app/islamkhanx/project/swe-personal-website-1be25c688f77) · [Scope interview](https://linear.app/islamkhanx/issue/ISL-5/define-the-website-audience-user-goals-and-release-scope) · [Requirements and stories](https://linear.app/islamkhanx/issue/ISL-6/turn-the-agreed-scope-into-testable-requirements-and-stories)

## Audience and user goals

| Reader | What a successful visit or review looks like |
| --- | --- |
| People who know the owner or are curious about their work, primary audience | Get to know the person behind the projects, see a public demonstration of either service and choose whether to try it. |
| Signed-in visitor trying a service | Bring a note and leave with a storyboard they can edit and preview, or answer several interview questions aloud and receive feedback based on their answers. |
| Course assessor | From the submitted demo file, open the student’s public profile, locate every required topic and match the submission to the released revision. Sign in to see their own profile and a private profile shared with their account. |
| Signed-in member | Open their own profile and find private profiles shared with them. Another member’s private information is visible only when that member grants access. |
| Site owner and student | Approve public facts and assets, review the three translations and explain a requirement from the original decision through design, implementation and testing. |

## First-release boundaries

| Area | Included in the release | Boundary |
| --- | --- | --- |
| Public profile | Home and introduction, KBTU education and major, previous high school, selected completed subjects with accurate descriptions, interests, achievements, extracurricular activities, projects or evidence of skills, and future plans. | Publish only the owner-approved facts and assets. The brief defines the topics. Page count and layout are design decisions. |
| Side-project services | Show a public demo of each service. Give signed-in visitors the storyboard editor and scene preview, or the voice interview and assessment, directly on the website. | The launch scope covers these two workflows. Full video export, the full interview-authoring studio and other upstream features are outside this baseline. |
| Contact and privacy | A clear contact method or professional link and a short privacy statement in all three languages. | The specific public destination needs the owner’s approval. A contact form is an open product choice. |
| Member profiles | OAuth sign-in opens the member area. Each account has its own profile. Profiles support visibility settings and private sharing with specific accounts. | Public readers can see the student’s profile and any other public information. Private profile content and its assets stay outside the public build, repository and evidence. |
| Assessment evidence | A versioned trail from requirements to release. The assessor receives a report, source link, AI evidence PDF and demo file. | Personal details, private material and real credentials stay out of the public evidence. Any required test credentials go through the private course submission. |
| Editorial scope | The required interests, experience and skills can be covered by the profile. | The owner excluded a blog from the first release. Animation is an elective enhancement in the brief and has no committed work item. |

**Publication exclusions.** Omit private identifiers, home address, phone number, grades and personal documents from public output. Third-party information or photos require permission. Reused assets require a recorded source, owner and license. Apply the same publication review to GitHub, screenshots, example data and the website. The mandatory KBTU coursework topics apply to the student’s public site.

### Launch services

| Service | What the project does | First-release interaction |
| --- | --- | --- |
| Video Presentation Generator | Turns research material into scenes for a narrated video. | Enter a note in Kazakh, Russian or English, generate a storyboard in the chosen language, edit a scene and see the change in its preview. The editable storyboard is saved to the visitor’s account. |
| Interview Platform | Supports interview practice and preparation. | Choose Kazakh, Russian or English, answer several spoken questions in that language and receive an assessment based on those answers in the same language. The final assessment is saved to the visitor’s account. |

Anyone can open the public profile, service descriptions and demonstrations. Each demo shows an example input and the corresponding result through a short recording or an equivalent walkthrough. Use approved sample content. Only an authenticated visitor may start a real storyboard generation or voice interview. The execution boundary applies to direct service requests as well as the buttons on the page. The website can call separate backends while the visitor completes both tasks and sees the results on this site. Keep service source in its private repository and credentials in the runtime environment.

Saved storyboards and assessments belong to the account that created them. A profile share grants access to that profile only. Use interview audio to process the spoken answers, then discard the raw audio, including temporary copies. Public demos use separate, approved example material.

### User stories and acceptance criteria

| Story | Given / When / Then acceptance criteria |
| --- | --- |
| US-01 · As someone curious about the owner’s work, I want to see what the two tools do before signing in. | **AC-01** Given a signed-out visitor, when they open either service from home and select the demo, then they can see an example input and its result without an account. **AC-02** Given a signed-out visitor, when they try to start a live feature, then the site offers sign-in and starts no generation or interview. |
| US-02 · As a signed-in visitor, I want to turn my own note into a storyboard I can revise. | **AC-03** Given a signed-in visitor with a note, when they generate a storyboard, then its scenes reflect that note and can be previewed on the site. **AC-04** Given a generated storyboard, when the visitor edits a scene and opens its preview, then the preview reflects the edit. |
| US-03 · As a signed-in visitor, I want to practice answering questions aloud and understand how I did. | **AC-05** Given a signed-in visitor who enables the microphone, when they start an interview, then they can answer at least two questions by voice on the site. **AC-06** Given a completed interview, when the assessment appears, then it gives feedback tied to the visitor’s answers from that interview. |
| US-04 · As a returning member, I want my work waiting for me and my interview audio discarded. | **AC-07** Given a saved storyboard and final assessment, when their owner returns in a new session, then they can reopen and edit the storyboard and read the assessment. **AC-08** Given that processing of interview audio has ended, when stored artifacts and temporary media are inspected, then no raw recording remains. |
| US-05 · As a Kazakh-, Russian- or English-speaking visitor, I want to use the tools in my language. | **AC-09** Given each of the three languages, when a visitor supplies a note in that language, then they can generate, edit and preview the storyboard in it. **AC-10** Given each language, when the visitor completes a voice interview, then the questions, spoken-answer processing and assessment work in that language. |
| US-06 · As a course assessor, I want to locate the required topics and verify the release. | **AC-11** Given the demo file, when the assessor opens the public website, then they can locate the introduction, education, subjects, interests, achievements, activities, projects or skills, future plans, safe contact method and privacy statement. **AC-12** Given the submitted commit, when the assessor follows the evidence, then it identifies the tested Render revision and recorded results. |
| US-07 · As a member, I want private profile sharing to respect the people I have chosen. | **AC-13** Given a private profile shared with one account, when the owner, recipient, unrelated member and guest visit, then only the owner and recipient can read it. **AC-14** Given that same share, when the recipient requests the owner’s saved storyboard or assessment, then access is denied. |

### Who can read a profile

| Reader and relationship to the profile | Public information | Account area and own profile | Someone else’s private information |
| --- | --- | --- | --- |
| Signed-out visitor | Read | Sign-in required | Denied |
| Signed-in member without a share from the other person | Read | Read own profile | Denied |
| Signed-in member with a share from the other person | Read | Read own profile | Read the content covered by that share |

The assessor uses the same account rules as every other member. A share grants access to its named recipient. The person testing the demo should be able to try the same private URL with an unrelated account and see access denied.

## Delivery constraints

- The owner set the entire release and submission for **6 December 2026, Almaty time**. The exact hour is unspecified. AI build-token capacity is ample. Render spending should stay low, and the owner has specified no numeric hosting budget.
- Support Kazakh, Russian and English across essential content, navigation, controls, messages and metadata. The owner reviews translations. The deployed site must work on desktop and mobile and open over HTTPS.
- Use GitHub for versioned artifacts, Linear for the Agile backlog and teacher checkpoints, and Render for deployment. Preserve the source and tie the final hosted release to a specific commit.
- Define at least 8 functional requirements, 6 non-functional requirements and 6 user stories. Give each story Given/When/Then acceptance criteria and stable IDs. Plan at least two iterations and record changes from each of the five teacher checkpoints.
- During design, produce the sitemap, desktop and mobile wireframes, two editable UML diagrams of the specified types and at least two design decisions with trade-offs. During implementation, preserve the first build prompt and first usable output.
- Keep at least six meaningful AI exchanges. Verify review findings and explain at least three accepted suggestions, one corrected suggestion and one rejected suggestion. Map each acceptance criterion to a test and result. Execute at least 12 tests and involve at least one other person in manual testing.
- The final package includes a 400–600 word reflection, a tagged or archived release, launch evidence and known limitations. Teacher decisions and participant feedback require actual review.

## Functional requirements

These IDs cover the course requirements and the owner’s choices for the personal site, services and member profiles.

| ID | Requirement | Observable check |
| --- | --- | --- |
| FR-01 | Introduce the owner on the home page and provide entry points to the profile, featured services and language selector. | A first-time visitor can identify whose site this is, find a service and reach the required profile topics from home. |
| FR-02 | Present KBTU, the major, previous high school and selected completed subjects or learning portfolio. | The assessor finds an approved, accurate description for the education and coursework material. |
| FR-03 | Present interests, achievements and extracurricular activities. | The assessor can locate an approved example or description for each topic. |
| FR-04 | Present projects or evidence of skills, with safe links where the owner approves them. | The assessor can identify a skill and the work that demonstrates it. |
| FR-05 | Present future study or career plans. | A visitor can identify an owner-approved future goal. |
| FR-06 | Provide an approved contact route and a short privacy statement. | A visitor can find and use the contact route and read the statement in their selected language. |
| FR-07 | Offer language switching from every main page. | Switching among Kazakh, Russian and English keeps the visitor at the equivalent page or topic. |
| FR-08 | Localize essential content, labels, buttons, validation messages and page metadata. | Complete the public, sign-in and service journeys in each language, including a validation error. |
| FR-09 | Let visitors sign in through OAuth, enter the member area and sign out. | On Render, the assessor enters their own member area. A fresh request following sign-out cannot retrieve private content. |
| FR-10 | Make public profile information readable without an account, including the student’s project profile. | A signed-out visitor opening the student’s profile sees the required topics. A private profile URL reveals no private content. |
| FR-11 | Give every signed-in member their own profile and support changes to profile visibility. | Two independent test accounts open their respective profiles. A visibility change alters what an unrelated reader can retrieve. |
| FR-12 | Restrict a private profile to its owner and the accounts explicitly granted access. | For the same private profile, the owner and intended recipient can read it. A signed-out visitor and an unrelated signed-in member cannot. |
| FR-13 | Show the signed-in member their own profile and the private profiles shared with them. | A recipient can find a shared profile from their signed-in area without needing its direct URL. An unrelated member sees no entry for it. |
| FR-14 | Let a signed-in visitor turn a note into an editable storyboard and preview its scenes within the website. | Generate scenes from a note, edit one scene and verify that its preview reflects the change. See AC-03 and AC-04. |
| FR-15 | Let a signed-in visitor complete a short multi-question voice interview and receive an assessment within the website. | Answer at least two questions aloud and verify that the feedback refers to the answers given. See AC-05 and AC-06. |
| FR-16 | Show a public demonstration of each service and require sign-in to execute either live workflow. | In a signed-out browser, view both demos and try starting each live workflow. No generation or interview starts before sign-in. See AC-01 and AC-02. |
| FR-17 | Save editable storyboards and final interview assessments to the account that created them. | Reopen both after signing out and back in, edit the saved storyboard and check that a different account cannot read either item. See AC-07 and AC-14. |
| FR-18 | Support Kazakh, Russian and English throughout both live tools, including storyboard generation and spoken interviewing. | Complete one note-to-preview workflow and one voice interview with assessment in each language. See AC-09 and AC-10. |

## Non-functional requirements

| ID | Quality | How it will be checked |
| --- | --- | --- |
| NFR-01 | Responsiveness | Run the public and private journeys on mobile and desktop. Check for clipped content, horizontal scrolling and inaccessible controls, including long translated labels. |
| NFR-02 | Usability | Give a first-time visitor a task that one featured service solves. Observe whether they choose the service and reach the promised result. Also test finding the required topics, switching language, finding contact information and opening a shared profile. Record difficulties and fixes. |
| NFR-03 | Accessibility | Verify page titles, headings, keyboard navigation, visible focus, labels, text alternatives and the correct page language. For a recorded service demo, supply captions or an equivalent text walkthrough. Include a manual pass. |
| NFR-04 | Privacy and rights | Check every published personal fact, asset and evidence capture against the content inventory, approval and any required license or consent. |
| NFR-05 | Security | Require HTTPS and a threat model. Enforce profile ownership and sharing permissions on protected reads and writes. Require an active session to run either service. Test as the owner, recipient, unrelated member and guest, including after sign-out. Check validation and secret handling. |
| NFR-06 | Performance | Under a repeatable mobile profile, measure home-page and sign-in loading, time from note submission to the first editable preview, the wait between interview turns and the wait for the final assessment. Record the device, network and service state. Agree pass thresholds with the owner. |
| NFR-07 | Maintainability | Keep content and presentation separate where practical, document setup and commands, and keep editable design sources. Verify a clean checkout can follow the documented build and test steps. |
| NFR-08 | Language quality | Use UTF-8 and declare the active language. Review terminology and factual parity across translations. Check the descriptions, controls, progress and error messages for both services in all three languages and inspect Kazakh and Cyrillic characters on the hosted site. |
| NFR-09 | Data durability | Recheck saved profiles, visibility, recipient grants, editable storyboards and final assessments after a service restart or redeploy. Each account must retain the same access to its saved data. |
| NFR-10 | Interview audio retention | Discard raw interview audio after processing. Verify cleanup of temporary media in the website and service, including failed or abandoned runs, and check that logs and storage contain no raw audio. See AC-08. |

NFR-05 applies to direct requests for protected files as well as to the page that links to them. [OWASP authorization guidance](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html)

## Risks and responses

| Risk | Response and evidence |
| --- | --- |
| One service looks usable but only opens another app or plays a fixed example. | Run both advertised features from the published website with visitor-supplied input. Verify the resulting output on that site and record the tested revision. |
| A note, recording or interview assessment is exposed through a public demonstration or profile share. | Use approved sample material in demos. Verify that only the creator can reopen saved results and that interview processing discards raw audio. |
| Running the services could exceed the website’s small hosting budget. | Estimate the runtime cost of one storyboard and one voice interview, including generation and speech. Use those costs to choose hosting and capacity during design. |
| A service can display a translation while its speech processing or generated output fails in that language. | Validate the toolchain with Kazakh, Russian and English speech and notes during design. Run and record both complete workflows in every language on the release candidate. |
| The assessor misses required content or cannot connect it to evidence. | Use the required topics as a review checklist. Ask the manual tester to find them from the demo entry point. Link stories and test results to the release commit. |
| A private note, asset or password appears in the public repository, a client bundle or a screenshot. | Review the content inventory before committing. Inspect the public build and release evidence. Test direct requests with a fresh browser and after sign-out. |
| One member can see or alter another member’s private information without permission. | Build a permission test table for the profile owner, named recipient, unrelated account and guest. Check both the signed-in list and direct resource requests. |
| The assessor has no shared profile to review on demo day. | Arrange a consented demonstration profile and a share for the assessor’s account. Supply private demo instructions and verify the full recipient journey on Render. |
| Generated biographies or translations introduce false claims, bias or omissions. | Build the three versions from owner-approved facts, then have the owner compare meaning and terminology. Track approval for each item and locale. |
| A reused asset lacks permission. | Record authorship, source, license and any required consent. Omit the item from public output while permission is unresolved. |
| Same-day delivery leaves too little time for an independent tester or a teacher checkpoint. | Prioritize a complete visitor-to-service journey and a reviewable assessor path in the first iteration. Reserve the second for tests, fixes and release. Keep unobserved feedback and unrun tests visibly pending. |
| The hosted demo differs from the reviewed build or is slow to open. | Exercise the public and private journeys on the candidate Render revision, then recheck the final URL and commit. If a free web service is used, measure a first visit after idle separately. |

Render documents idle shutdown for free web services and loss of local filesystem changes on restart. Include durable storage for profiles and grants in the design and record any cost before selecting a hosting plan. [Render hosting limits](https://render.com/docs/free)

## Decisions awaiting the owner

| Decision | Why it matters | Where it will be resolved |
| --- | --- | --- |
| Who may edit each profile, visibility granularity and initial visibility | Determines the mutation permissions and what a first-time account publishes. | Scope interview |
| Which OAuth provider and how an owner selects or removes a recipient | Determines the sign-in and sharing paths to demonstrate. | Scope interview |
| Which public contact destination, biographical facts and assets may be used | Required subjects can be specified now. The owner supplies or approves their actual content. | Requirements and content inventory |
| Pass thresholds for page load, storyboard generation, interview turns and the final assessment | Defines how long a visitor should wait at each step. | Non-functional requirements |

## Two-iteration backlog

Work is listed in dependency order within each iteration. Linear holds live status and review outcomes. The owner interview and the teacher’s requirements approval are separate events.

| Iteration | Priority order and intended outcome | Checkpoints |
| --- | --- | --- |
| 1 · Scope and design | Record the [scope decisions (ISL-5)](https://linear.app/islamkhanx/issue/ISL-5/define-the-website-audience-user-goals-and-release-scope), refine [requirements and criteria (ISL-6)](https://linear.app/islamkhanx/issue/ISL-6/turn-the-agreed-scope-into-testable-requirements-and-stories) and review the [content, access model and design (ISL-7)](https://linear.app/islamkhanx/issue/ISL-7/review-the-content-inventory-access-model-and-website-design). | Requirements and design |
| 1 · Reviewable prototype | Build the [personal site, demos and profiles (ISL-8)](https://linear.app/islamkhanx/issue/ISL-8/build-the-personal-website-with-two-live-services-and-member-profiles). Its two service tasks cover the [editable storyboard (ISL-11)](https://linear.app/islamkhanx/issue/ISL-11/turn-a-note-into-a-saved-editable-storyboard-with-scene-previews) and [voice interview and assessment (ISL-12)](https://linear.app/islamkhanx/issue/ISL-12/run-a-short-voice-interview-and-save-the-visitors-assessment). | Prototype |
| 2 · Verified release | [Test the Render candidate (ISL-9)](https://linear.app/islamkhanx/issue/ISL-9/test-the-personal-site-live-services-and-assessor-journey), collect feedback and fix defects. [Recheck, tag and submit the release (ISL-10)](https://linear.app/islamkhanx/issue/ISL-10/release-on-render-and-assemble-the-assessor-submission). | Quality and launch |
