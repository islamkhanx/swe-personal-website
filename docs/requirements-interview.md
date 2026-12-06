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

The candidate can reopen the questions, completed answers in order and final assessment together after signing back in or after redeployment. Completed turns survive interruption exactly once. A creator who retries the same note submission recovers the same job and a single saved storyboard on success. Sharing a profile grants its recipient access to that profile alone. Each turn’s temporary audio must be encrypted if written, deleted after transcription and cleared within 15 minutes of a worker crash.

### 5. Design-stage stack decision

At the start of the design stage, the owner said: “Ok let’s proceed to design stage of website, make qa of that I ipen questions and decisions to apply. As baseline - PG for db, redis for state and queues, static vue app for front end, fastapi for backend with fastmcp for agents to use”.

PostgreSQL is now selected. Redis is selected for state and queues; the frontend is a static Vue application; the backend is FastAPI with FastMCP for agents. This later instruction supersedes the earlier open-database answer in section 4. The [design draft](design.md) records the initial architecture, proposed decisions and staged Q&A. The remaining architecture details are proposals until resolved; starting design does not record a completed teacher review.

## Handoff and open decisions

The baseline contains 18 functional requirements, 10 non-functional requirements and seven stories. Each of the 18 acceptance criteria maps to a planned test. Seven additional quality checks bring the register to 25. AC-17 / TC-24 covers a lost storyboard acknowledgment and retry. AC-18 / TC-25 covers an interrupted interview and reconnect. The website tests and teacher checkpoints await execution and review.

Still open are who may edit each profile, visibility granularity and defaults, the OAuth provider, how a member selects or removes a sharing recipient, the approved contact destination, and publishable biographical facts and assets. The database engine is now PostgreSQL. The design Q&A also covers agent access, service integration, page structure, visual direction and deployment details. The coursework privacy and publication boundaries apply to both demos and release evidence.

The project plan has two iterations and five checkpoints covering requirements, design, prototype, quality and launch. The requirements document carries the risks, exclusions and mandatory coursework deliverables. Linear tracks scope (ISL-5), requirements (ISL-6), design (ISL-7), integration (ISL-8), QA (ISL-9), release (ISL-10), storyboard (ISL-11), interview (ISL-12) and public portfolio (ISL-13).

[Requirements and risk register](https://github.com/islamkhanx/swe-personal-website/blob/main/docs/requirements.md) · [Acceptance tests](https://github.com/islamkhanx/swe-personal-website/blob/main/docs/acceptance-tests.md) · [Linear requirements task](https://linear.app/islamkhanx/issue/ISL-6)

