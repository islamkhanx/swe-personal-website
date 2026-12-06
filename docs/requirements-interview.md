# Requirements interview · 6 December 2026

The owner asked to begin with the audience, user goals, scope, constraints, risks and exclusions. The coursework brief sets the mandatory requirements. Additional features and quality requirements are shaped through Q&A, documented and then implemented. GitHub holds versioned artifacts, Linear tracks Agile work and Render hosts the eventual release.

## Interview record

The questions below are condensed for readability. Quoted answers preserve the owner’s wording, including corrections. Later answers govern where a decision changed.

### 1. Audience, scope and deadline

| Question | Owner’s answer |
| --- | --- |
| Who should the site primarily serve, and what should they accomplish? | “The course assessor is the primary reader and should be able to find every required item easily.” |
| What should the first release include or exclude beyond the required profile and safe contact method? | “Include a genuinely private section behind sign-in. Leave a blog out.” |
| What deadline, spending limit or publication boundary should shape the plan? | “today all” |
| Who gets access to the private section at launch? | “only me, but then we will do oauth, every signed person can access 'after sign only' side, without sign in all 'public' info can be seen, including my profile. profiles can be adjusted with visibility” |
| What should the assessor see after signing in? | “his own profile, and profiles of other people that are private but shared with him” |
| What cutoff and spending limit apply to a live site and submission due on 6 December, Almaty time? | “i have near unlimited budget for tokens to build, and not a lot for render services,” |

The target was recorded as 6 December 2026 in Almaty. The exact hour and numeric Render budget were unspecified.

### 2. A personal website with working services

The owner redirected the product with “now i prefer this to be geniinely my website with some services that i have as side projects”.

| Question | Owner’s answer |
| --- | --- |
| Which projects should people find first? | “Video Presentation Generator and Interview Platform” |
| What should someone be able to do on day one? | “Use a working feature directly on my website.” |
| Who should visit and what makes the visit successful? | “People who know me or are curious about my work should get to know me and explore my projects.” |
| What should a video creator make? | “Turn a note into an editable storyboard and preview the scenes.” |
| What should an interview candidate do? | “Complete a short multi-question voice interview and receive an assessment.” |
| Who may run the tools? | “Reuire sign in, but have some video or smth demo to show what it can do” |
| What should the account keep? | “Save their editable storyboards and final interview assessments. Discard raw interview audio after processing.” |
| Which languages must the tools themselves support alongside the trilingual interface? | “Both tools should work in all three languages from launch.” |

The owner requested clearer audience names “with product side of things not 'signed in' or assessor or smth”, then asked to “update in cascade”. The resulting audiences are **portfolio visitors** (primary), **video creators** and **interview candidates**. Sign-in governs access. The assessor’s ability to locate every coursework item remains a submission criterion. The interface, storyboard workflow and spoken interview support Kazakh, Russian and English. A public recording or equivalent walkthrough shows an approved example input and result for each tool. Live work happens on the website after sign-in. Full video export and the full interview-authoring studio are outside this release.

### 3. Quality requirements and the benchmark correction

The owner found the non-functional requirements “too vague” and asked for Q&A about how they support the functional requirements.

| Question | Owner’s answer |
| --- | --- |
| How quickly should the portfolio intro and navigation become usable on a phone over 4G, and how easily should visitors find contact or demos? | “bad non technical, irrelevant” |
| How long from a roughly 300-word note to an editable storyboard, and from an edit to its preview? | “20 seconds to the editable storyboard, 2 seconds for an edit to appear.” |
| How long from the end of an answer to hearing the next question, and from interview completion to seeing the saved assessment? | “3 seconds between turns, 10 seconds for the assessment.” |
| At what load should the four timings hold, including queue time and measured separately per language? | “p95 with 2 storyboard generations and 2 active voice sessions running concurrently.” |
| What should happen if storyboard submission times out and the browser retries or reconnects? | “Return a durable job ID. Retrying the same submission reuses the job and produces one saved storyboard.” |
| How should the voice service detect a completed answer, and what survives a disconnect? | “Use end-of-speech detection per turn. Keep previously completed turns and let the candidate repeat only the interrupted answer.” |
| How should the p95 acceptance benchmark run on Render, including sample counts per metric and language? | “remove this from non functional reqs, as they are now tooo technical and become unmeasurable. i think 'posgres for sessions' kinda things or 'persistence of dialogues' is better fit” |
| What standard should judge multilingual output quality? | “i dont know” |
| When must raw voice data disappear, including after a crash? | “Allow temporary encrypted audio during processing. Delete it after transcription and remove crash leftovers within 15 minutes.” |

The owner withdrew the percentile/concurrency release benchmark. The four response times remain ordinary QA references. The phone/4G timing and tap-count proposal was dropped. As a practical QA choice, use an approved note and a scripted interview in each language. Trace a detail into a scene and check whether the assessment addresses an actual answer. The owner did not choose a numerical language-quality threshold.

### 4. Storage and private history

| Question | Owner’s answer |
| --- | --- |
| Should this release commit to PostgreSQL, and what should live there? | “PostgreSQL was an example. Require durable storage and leave the database choice open.” |
| What should persisting a dialogue mean once an interview finishes? | “Keep the text questions and completed answers with the private final assessment so the candidate can reopen both.” |

The candidate can reopen the questions, completed answers in order and final assessment together after signing back in or after redeployment. Completed turns survive interruption exactly once. A creator who retries the same note submission recovers the same job and a single saved storyboard on success. At this checkpoint, profile sharing granted its recipient access to that profile alone; section 6 subsequently removes the sharing feature. Each turn’s temporary audio must be encrypted if written, deleted after transcription and cleared within 15 minutes of a worker crash.

### 5. Design-stage stack decision

At the start of the design stage, the owner said: “Ok let’s proceed to design stage of website, make qa of that I ipen questions and decisions to apply. As baseline - PG for db, redis for state and queues, static vue app for front end, fastapi for backend with fastmcp for agents to use”.

At this checkpoint, PostgreSQL was selected for the database and Redis for state and queues; the frontend was a static Vue application and the backend FastAPI with FastMCP for agents. This instruction superseded the earlier open-database answer in section 4. Section 6 subsequently replaces the Redis baseline with the owner-authorized PostgreSQL-only resolution. The [design draft](design.md) records the architecture and staged Q&A. Starting design did not record a completed teacher review.

### 6. Owner-only profile, Clerk and PostgreSQL-only storage

The owner answered the initial design questions and the infrastructure choice together. The following answer is preserved verbatim:

> Only my profile will be visible, but not full. Some info after sign in. Sign is only clerk, it will have dev project, it is easy to set up and go, also it’s only for pws so ok. Connection for agents is same, use clerk to have authernticated mcp servers which can be connected through google. Clerk is used with google only sign in. Valkey is ok, though if we can make all kv and queue work through Postgres then go with just pg

The current decisions are:

- Only the website owner has a visible profile. Its approved public portion is available to everyone; designated additional information is available to any reader authenticated through PWS Clerk and Google. Mandatory public coursework topics remain public. Actual facts and assets still require approval for their intended audience.
- Reader profiles, a member directory and named-recipient sharing are removed. Reader accounts continue to own their private saved storyboards, interview dialogue and assessments. Access to the owner’s additional information grants no access to another account’s saved work.
- Use a dedicated PWS Clerk development application with Google as the only sign-in provider. Clerk manages authentication sessions. An external agent connects through Clerk OAuth with Google sign-in and acts under the same account and resource permissions as the website. The exact tool catalogue, including write capabilities, remains open.
- The owner accepted Valkey as a fallback and expressly preferred PostgreSQL alone if KV and queue work can be covered. The engineering resolution is to proceed with PostgreSQL-backed application records, jobs and expiring state, with explicit expiry checks, cleanup and stalled-job recovery. This is an application architecture choice authorized by that condition, not a measured performance or implementation claim. Clerk authentication sessions remain Clerk’s responsibility; raw interview audio remains outside the database and follows the existing deletion rule. A concrete unmet requirement would reopen the storage trade-off.
- Static Vue, FastAPI and FastMCP remain selected. No owner content editor, publishing workflow or additional agent write capability is implied by these choices.

This supersedes the member-profile/sharing choices from section 1, the sharing interpretation in section 4 and the Redis baseline from section 5. FR-10–13, US-07, AC-13–14 and TC-13–14 keep their IDs with revised owner-profile and account-isolation meanings. FR-19, US-08, AC-19 and TC-26 record authenticated MCP access. The four ordinary QA timing references remain unchanged; the withdrawn percentile/concurrency gate stays withdrawn. Tests and teacher checkpoints remain pending.

### 7. Profile content and page structure

| Question | Owner’s answer |
| --- | --- |
| Which additional information should Google sign-in unlock on your profile? Select categories; we’ll approve the actual content separately. | “More detailed background and future plans” |
| How should your public profile be organised? | “One longer profile page, with separate project and tool pages” |
| Which parts of a storyboard scene must users be able to edit directly in the first release? | “Nothing only my profile read” |

The first two answers select the protected-content categories and a single long profile page, with separate project and tool pages. Mandatory coursework topics, including a concise future-plans summary, remain public. Exact protected facts and copy require approval.

At this point, the third answer was recorded as Q-16 because it named profile reading in response to scene editing. No cancellation of the live tools or approval of agent write operations was inferred. Section 8 records the clarification that resolves this ambiguity.

### 8. Single static owner profile, outside MCP

The owner clarified:

> 1.st profile doesn’t need mcp, 2nd profile is single and static, it is my profile

Record one fixed, authored profile belonging to the owner. There is no profile CRUD subsystem, runtime editor, CMS, member profile or profile MCP interface. MCP is for side-project services only; it exposes no profile read, edit, publication or visibility operations. Q-16 is resolved, and Q-15 is retired as a product question because approved content can be maintained through source updates.

The previously selected additional background and future-plan sections remain fixed content delivered through authenticated HTTP after Clerk/Google sign-in. Static authoring does not put protected text in the public bundle or repository. The clarification does not cancel the accepted editable-storyboard or voice-interview workflows. Their exact interaction controls and service MCP catalogue remain design choices.

Two editable desktop/mobile profile wireframe options—introduction first and work first—were prepared for the next visual choice, resolved in section 9. All personal facts are placeholders; producing a layout does not approve content or record teacher design feedback.

### 9. Work-first profile opening

| Question | Owner answer |
| --- | --- |
| Which opening layout should we develop for your profile? | “B · Brief introduction, projects higher” |

The assistant recommended option A, introduction first; the owner selected B instead. [EX-04–EX-05](evidence/design-dialogue-2026-12-06.md#ex-04) preserves that recommendation and override.

Use option B on desktop and mobile: a concise introduction followed directly by the selected project showcase, with education/background and the remaining profile sections below. On mobile, stack the project cards before the detailed background. Retain A as an unselected design alternative and B as the selected editable wireframe. Record D-16 and resolve the opening-hierarchy part of Q-09.

At this checkpoint, the page hierarchy was approved and visual styling remained open. Section 10 records the later background and project-panel choices. Actual content, detailed service interactions and teacher design review remain open.

### 10. Warm off-white and large visual project panels

| Question | Owner answer |
| --- | --- |
| Which background should guide the first styled version? | “Warm off-white — recommended” |
| How should the two featured projects be presented? | “Large visual panels — prominent imagery, minimal text” |

The assistant recommended warm off-white and product-preview cards. The owner accepted the background and chose large visual panels instead of the recommended cards. [EX-05–EX-06](evidence/design-dialogue-2026-12-06.md#ex-05) preserves the distinction.

At this checkpoint, the selected background and prominent visual panels were applied to work-first layout B on desktop and mobile as D-17 and D-18. Section 11 subsequently supersedes the warm visual treatment. Use the styled editable mockup to review palette, typography and imagery, keeping each panel's title and actions readable outside the image. The first draft uses broad stacked panels, dark text and a muted olive accent; these are concrete design choices, not additional user answers.

The artwork is labelled concept imagery, with no claim that it is a screenshot of an implemented service. The choices do not approve biographical facts, private information, final artwork, autoplay or a theme-switching feature. Final content/assets and actual teacher review remain pending.

### 11. Product-interface redesign and clearer navigation

The owner asked:

> What is difference between project and tools??

The assistant's explanation separated the public project/detail/demo page from the interactive application and recommended one Projects navigation entry, with View project and Open app actions. The specific navigation labels were an assistant recommendation applied in the redo, not a verbatim owner instruction.

The owner then requested:

> Redo please. The ui must look like palantir / Bloomberg and be as tasteful as linear

Record D-19: replace the warm illustrated treatment with a structured product-interface direction informed by these references. The concrete draft uses graphite surfaces, restrained amber, clear typography, aligned interface modules and quieter navigation. D-17 is superseded; D-18's prominent project modules and D-16's brief introduction/projects-first hierarchy remain.

Record D-20: apply the preceding navigation simplification in the redo—Profile / Projects / Contact, public View project and authenticated Open app. The word Tools no longer labels a separate public navigation section. Separate project and application routes remain.

The [current desktop/mobile concept](wireframes/profile-work-first-terminal.png) uses editable native UI compositions labelled Interface concept. It does not claim to show running services or live data. The [visual system](visual-system.md) records the design interpretation and source references. Personal content, final screenshots, complete service interaction design and teacher feedback remain pending.

### 12. Positive feedback and design-evidence publication

The owner responded to the graphite redesign:

> Nice push also dialogue and iteration in this conversation to respective evidence docs

Record positive owner feedback on the visual direction and the explicit instruction to publish this conversation's project dialogue and iterations. The [design dialogue](evidence/design-dialogue-2026-12-06.md) contains nine ordered exchanges, distinguishing exact owner wording, assistant excerpts and condensed summaries. The [iteration record](evidence/design-iterations-2026-12-06.md) preserves the A/B alternatives, B selection, warm concept, projects/tools clarification and graphite redo with immutable source, preview and commit links. The [evidence index](evidence/README.md) tracks what remains for the final coursework package.

This is owner feedback, not a teacher checkpoint. Personal facts, protected copy, final imagery and remaining service decisions are not approved by this message. Complete assistant responses for the final AI evidence PDF, the first implementation prompt/output, verified code-review findings and runtime test results remain to be captured. Design disposition examples do not count as application code-review findings.

### 13. Two completed iterations: owner correction to the audit

After the T1–T3 review marked iteration completion Pending, the owner corrected that assessment:

> actually done, first iteration was general coma like blogs, now it is else

Record **I-01, the general personal-website concept**, and **I-02, the focused owner profile with services and the current design**, as completed product, requirements and design iterations, confirmed by the owner. The “like blogs” description characterizes the initial concept; the earlier instruction to leave a blog out remains intact.

The [iteration record](evidence/design-iterations-2026-12-06.md#two-completed-project-iterations) links the earlier baseline, service-focused revision and subsequent scope/design artifacts. [EX-10](evidence/design-dialogue-2026-12-06.md#ex-10) preserves the audit correction. The two iterations are no longer marked pending. Actual teacher checkpoint feedback and the changes it prompted remain a separate evidence item; remaining implementation, runtime tests and release tasks retain their actual statuses.

## Handoff and open decisions

The current baseline contains 19 functional requirements, 10 non-functional requirements and eight stories. Each of the 19 acceptance criteria maps to a planned test. Seven additional quality checks bring the register to 26. AC-17 / TC-24 covers a lost storyboard acknowledgment and retry, including recovery of stalled PostgreSQL-backed jobs. AC-18 / TC-25 covers an interrupted interview and reconnect. AC-19 / TC-26 covers Clerk/Google connection of an external MCP client, service API/MCP permission equivalence and the absence of profile tools/resources. The website tests and teacher checkpoints await execution and review.

The protected categories are more detailed background and future plans; the structure is one longer profile page with separate project and tool pages. The owner confirmed that the profile is single, static and outside MCP; Q-16 is resolved and no profile-editor decision remains. The owner selected B, the work-first wireframe, with a brief introduction and projects higher on the page. The later redesign request supersedes the warm background with Palantir/Bloomberg-inspired interfaces and Linear-like restraint. The later [service design](service-design.md) resolves the delegated tool catalogue and supplies the two editable service wireframes. The current graphite/amber mockup retains prominent project modules and simplifies navigation to Profile / Projects / Contact with View project and Open app actions. Final imagery and content remain to be approved. Still open are the exact additional owner-profile content, approved contact destination, facts, assets and demo samples; service integration; storyboard and interview controls; refinement of the styled draft and deployment details. The provider is Clerk with Google only. Reader-profile and sharing decisions are superseded rather than pending. The application storage and queue baseline is PostgreSQL alone, with Valkey only an accepted fallback if required. The coursework privacy and publication boundaries apply to both demos and release evidence.

The owner confirmed two completed product/requirements/design iterations; the remaining prototype and release work is tracked as delivery stages. Five teacher checkpoints cover requirements, design, prototype, quality and launch, with actual feedback still to be recorded. The requirements document carries the risks, exclusions and mandatory coursework deliverables. Linear tracks scope (ISL-5), requirements (ISL-6), design (ISL-7), integration (ISL-8), QA (ISL-9), release (ISL-10), storyboard (ISL-11), interview (ISL-12) and public portfolio (ISL-13).

[Requirements and risk register](https://github.com/islamkhanx/swe-personal-website/blob/main/docs/requirements.md) · [Acceptance tests](https://github.com/islamkhanx/swe-personal-website/blob/main/docs/acceptance-tests.md) · [Linear requirements task](https://linear.app/islamkhanx/issue/ISL-6)



## T2 content and publication follow-up — 6 December 2026

The owner supplied the public future goals **“VP, Ironman, father”**. The next school account clearly describes a physics-focused school and participation in training camps. Its proper names and IELTS/olympiad numbers were ambiguous in the received transcription, so the public copy includes only those clear facts. No medal, international result, exact band or school name is inferred.

The owner then said **“it is not so sensitive so push”**. This authorizes publication of the prepared T2 records to the established public project repository without another permission question. [D-22](design.md#accepted-direction-and-current-status) and SRC-SITE-01/05/06 in the [inventory](content-inventory.md) record the decision. The existing selected-education approval remains in force.

The update adds the three-language introduction, school/camp account, goals, project descriptions/fictional examples and development privacy notice, plus a complete register of current visual materials and site-wide risk assessment. It does not claim unknown details, a deployed service, completed security tests or teacher approval. Additional interests, exact school details and a public contact destination are factual follow-ups; implementation and final provider/retention settings are delivery follow-ups.
