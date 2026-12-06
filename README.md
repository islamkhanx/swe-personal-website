# My personal website

[Render deployment and verification](docs/deployment.md) covers the static site, integrated FastAPI service, PostgreSQL, Clerk and the hosted speech and storyboard configuration.

The [personal profile and contact workstream](docs/personal-info-contact/README.md) implements the three-language portfolio and public contact route. Its [acceptance matrix](docs/personal-info-contact/traceability.md) records 58 local test executions.

The [video generation workstream](docs/video-generation/README.md) implements the OpenAI note-to-storyboard flow with its own Vue frontend, FastAPI router, PostgreSQL queue and [local test results](docs/video-generation/traceability.md). The feature guide includes build, run, worker and test commands.

The [voice interview workstream](docs/voice-interview/README.md) owns its frontend, backend, database schema and tests. The [acceptance matrix](docs/voice-interview/traceability.md) connects its results to the site-wide criteria.

I’m building this site for **portfolio visitors** who already know me or are discovering my work. They can explore my background and watch a demo of either side project.

| Side project | Who it’s for | What they can do |
| --- | --- | --- |
| Video Presentation Generator | Video creators | Turn a note into an editable storyboard, revise a scene and preview it. |
| Interview Platform | Interview candidates | Practice answering questions aloud and get feedback based on their answers. |

Both tools will work in Kazakh, Russian and English. Running either tool requires sign-in. Creators can return to the same storyboard after a retry. Candidates can resume an interrupted interview and later reopen its text questions, completed answers and final assessment in their private history. Any temporary audio must be encrypted and deleted after transcription. Cleanup after a worker crash must finish within 15 minutes.

[T2 inventory and sources](docs/content-inventory.md) · [Profile, school and goals](docs/content/profile-overview.md) · [Projects and examples](docs/content/projects.md) · [Assets and licenses](docs/content/assets-and-licenses.md) · [Visitor privacy draft](docs/content/privacy-notice.md) · [Work content: kk / ru / en](docs/content/work-experience.md) · [Education content: kk / ru / en](docs/content/education.md) · [Privacy and ethics](docs/privacy-and-ethics.md) · [Requirements and scope](docs/requirements.md) · [Design draft and Q&A](docs/design.md) · [Design dialogue and iteration evidence](docs/evidence/README.md) · [Acceptance tests by audience](docs/acceptance-tests.md) · [Agile backlog](https://linear.app/islamkhanx/project/swe-personal-website-1be25c688f77) · [Repository instructions](AGENTS.md)

## Personal content

The work-content pass supplies all five Kaspi.kz roles, their supplied responsibilities and outcomes, and Avito professional training/projects in Kazakh, Russian and English. The owner confirmed April 2024 for the first Kaspi role and clarified that the 15–25% automation gain is relative growth. [Structured work content](content/profile/work.json) keeps stable item IDs and equivalent locale fields; the [readable copy](docs/content/work-experience.md) supports review.

The [education copy](docs/content/education.md) and [structured education content](content/profile/education.json) cover KBTU studies from 2021 to the present: Data Science at the International School of Economics during the first three years, followed by Information Systems at the School of Information Technology and Engineering from autumn 2024. Three selected completed subjects are distinguished from the broader subjects studied. The education material also records the owner's requested Programming Principles II anecdote and selected GPA history, with a [chart](docs/content/education-gpa.png) and [data table](docs/content/education-gpa.csv). No graduation or formal expulsion is asserted.

The owner explicitly authorized the selected grade disclosure. The original course brief excludes grades; that assessment conflict remains unresolved, and no teacher waiver is recorded. This exception does not authorize publishing raw transcripts or other private academic information. See the [education baseline](docs/requirements.md#content-baseline--education-section) and TC-11 in the [acceptance register](docs/acceptance-tests.md#coursework-review).

The [profile copy](docs/content/profile-overview.md) adds an introduction, a physics-focused school description, training-camp participation and three public aspirations: grow into a VP role, finish an Ironman and become a father. Unclear school names and IELTS/olympiad figures are not guessed. The [project handoff](docs/content/projects.md) supplies both descriptions and original fictional examples in all three languages, clearly distinguished from live demonstrations.

The [site-wide T2 inventory](docs/content-inventory.md), [24-record asset/license register](docs/content/assets-and-licenses.md) and [19-risk privacy/ethics assessment](docs/privacy-and-ethics.md) cover all four requested documentation areas. The [visitor notice](docs/content/privacy-notice.md) links the current hosted copy and preserves the original T2 draft. The owner explicitly authorized pushing these records. The later ISL-13 decisions approve running, swimming and GitHub contact, and keep the protected fields empty. Exact school identity, final translation review and release-specific settings remain open. All 26 hosted checks were planned at the content handoff and remain pending. See the [local voice results](docs/voice-interview/test-results.md) for the subsequent implementation checks. The [editorial review](docs/evidence/t2-content-review-2026-12-06.md) records only the checks actually performed on these files.

### Regenerate the education figures

From the repository root, with Python 3 and Matplotlib available:

```bash
python scripts/render-education-gpa.py
```

Matplotlib is needed only to regenerate the education documentation figures. The command is not an application build or runtime test. The [figure source](scripts/render-education-gpa.py) produces the English, Russian and Kazakh chart variants from the selected GPA data; the [education handoff](docs/content/education.md) supplies the accompanying interpretation and accessible text.

## Technical baseline

The selected design uses **PostgreSQL for data, application state and durable jobs**, a **static Vue frontend**, and **FastAPI with FastMCP**. Procrastinate is the recommended PostgreSQL worker library. Redis/Valkey is not required for the first release; this follows the owner's preference for PostgreSQL alone where feasible.

Use a dedicated **Clerk development application with Google-only sign-in** for the website and authenticated agent connections. The profile is one static, authored profile belonging to the owner: approved public sections plus fixed additional background and future-plan information fetched after sign-in. It has no runtime editor or MCP interface. MCP is reserved for the side-project services. Visitors have accounts for their own private saved work; there are no public member profiles or named-recipient profile shares. The [service design](docs/service-design.md) contains editable storyboard and interview wireframes and the four read-only operations selected for MCP. The owner selected the **work-first layout (B)**: a brief introduction, selected projects immediately below, then detailed background and the rest of the long profile. The latest redesign uses **Palantir/Bloomberg-inspired interface structure with Linear-like restraint**: graphite surfaces, restrained amber, readable typography and large native interface previews. Public navigation is **Profile / Projects / Contact**, with **View project** and **Open app** actions. The [visual system](docs/visual-system.md) and current editable desktop/mobile mockup supersede the warm illustrated draft; personal content within the mockups and their interface previews remain clearly identified as placeholders; the separate work and education files now contain owner-supplied personal content. Each feature guide documents its own build and test commands. See [personal profile](docs/personal-info-contact/README.md), [storyboard](docs/video-generation/README.md#run-locally) and [voice interview](docs/voice-interview/README.md#run-and-integrate).

Connect an agent to the [MCP endpoint](docs/deployment.md#connect-an-mcp-client) to read its user's saved storyboards or interviews. The [TC-26 permission checks](docs/agent-access/TC-26.md) include the test command and execution results.

## Run the personal profile and contact pages

From the repository root, use Node 22 and Python 3.11 or newer.

```sh
npm ci --prefix frontend/personal-info-contact
npm --prefix frontend/personal-info-contact run build
python3 -m venv backend/personal_info_contact/.venv
backend/personal_info_contact/.venv/bin/python -m pip install -r backend/personal_info_contact/requirements.txt
backend/personal_info_contact/.venv/bin/python -m uvicorn backend.personal_info_contact.app:app --host 127.0.0.1 --port 8433
```

Open [the profile](http://127.0.0.1:8433/en/) or [contact](http://127.0.0.1:8433/en/contact). To connect the neighboring local apps, set `PROFILE_STORYBOARD_ORIGIN` and `PROFILE_INTERVIEW_ORIGIN` before starting the server. The [feature runbook](docs/personal-info-contact/README.md) documents authentication, browser and API test commands. The [matrix](docs/personal-info-contact/traceability.md) records results against the existing acceptance criteria.

## How the project is delivered

| Tool | What belongs there |
| --- | --- |
| GitHub | Version the approved scope, requirements, design sources, implementation and public-safe test and release evidence. Link each substantive change to its Linear issue. |
| Linear | Track the two completed product/design iterations, remaining delivery work, issue status, dependencies and the five teacher checkpoints. Record actual feedback and the change it prompted. |
| Render | Deploy the reviewed GitHub revision over HTTPS. Verify that portfolio visitors can explore the work and find contact details, video creators can preview an edit, and interview candidates can get feedback on their answers. Record the deployed commit, URL, date and limitations. |

The course brief is attached to the Linear project as `pasted.md`. Its requirements apply throughout delivery. The owner decides additional features and publication boundaries through Q&A. Record each decision in the requirements document before implementing it.

## Review and handoff

The owner confirmed two completed iterations: the general personal-website concept and the focused personal website with services/current design. The [iteration history](docs/evidence/design-iterations-2026-12-06.md#two-completed-project-iterations) records their changes. Remaining prototype and release work is tracked as delivery stages; teacher checkpoint evidence is recorded separately.

The [evidence index](docs/evidence/README.md) covers the graphite redesign, the work and education content passes, and video generation. The [storyboard dialogue](docs/evidence/design-dialogue-2026-12-06.md#video-generation-dialogue) preserves the owner's scope and deployment decisions. The [iteration record](docs/evidence/design-iterations-2026-12-06.md#video-generation-iteration) links the voice tests written first, the first usable storyboard, the retry correction and the local test results. The [first voice implementation](docs/voice-interview/implementation-evidence.md) and [executed voice tests](docs/voice-interview/test-results.md) extend that record. The [Render runbook](docs/deployment.md) records hosted verification and its coverage. The final AI evidence PDF, full coursework code review and teacher feedback remain pending.

The site also serves as my KBTU software engineering submission. The assessor starts with the demo file, locates the required topics on my public profile, signs in through Clerk/Google to inspect the additional owner information and private workspace, and traces the release to its evidence. The submission includes the report, source link, AI evidence PDF and demo text file. Use the private submission channel for any dedicated test credentials required by the course. This GitHub repository is public.


