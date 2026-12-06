# Website design and decision Q&A

**6 December 2026 · ISL-7 · Work-first profile, warm off-white background and large visual project panels selected**

[Requirements](requirements.md) · [Acceptance tests](acceptance-tests.md) · [Decision history](requirements-interview.md) · [Design task](https://linear.app/islamkhanx/issue/ISL-7)

## Accepted direction and current status

The site presents **one fixed, authored profile belonging to the owner**, organised as **one longer profile page with separate project and tool pages**. Its approved public portion is readable by anyone; **more detailed background and future plans** are the selected categories available after sign-in. Exact facts and copy still need approval. Accounts exist for authentication and private saved work. The profile has no runtime editor, CMS or MCP interface. Member profiles, a directory and named-recipient profile sharing are superseded.

The owner selected a dedicated **Clerk development application with Google as the only sign-in method**, for both the website and connected agents. The frontend remains static Vue; the backend remains FastAPI with FastMCP.

The owner prefers **PostgreSQL alone if it can cover state and queues**, and accepts Valkey as an alternative. The design review finds PostgreSQL suitable for this first-release workload, so the selected architecture has **one application datastore: PostgreSQL**. This is a reasoned design choice supported by the queue and database documentation, not a measured throughput claim.

| ID | Decision | Status |
| --- | --- | --- |
| D-01 | PostgreSQL is the durable database. | Accepted |
| D-02 | Use PostgreSQL for application state and durable queues; omit Redis/Valkey from the first deployment. | Selected under the owner's explicit conditional authorization; supersedes initial Redis choice |
| D-03 | Statically deployed Vue frontend. | Accepted |
| D-04 | FastAPI backend with FastMCP agent access. | Accepted |
| D-05 | Clerk development application dedicated to PWS; Google-only sign-in. | Accepted |
| D-06 | Agents authenticate through Clerk/Google and act with the same account boundaries as website users. | Accepted |
| D-07 | One static, authored owner profile, with public and signed-in sections. | Accepted; replaces member-profile/sharing subsystem |
| D-08 | Shared application services behind browser API and MCP. | Engineering recommendation |
| D-09 | Procrastinate with psycopg for PostgreSQL jobs, in a separately supervised worker. | Engineering recommendation |
| D-10 | Pre-render approved public pages; fetch protected content through APIs. | Engineering recommendation |
| D-11 | Stateless Streamable HTTP MCP with explicit workflow IDs. | Engineering recommendation |
| D-12 | Maintain the fixed profile as approved authored content; no profile editor or CMS. | Resolved by the owner's clarification |
| D-13 | One longer profile page, with separate project and tool pages. | Accepted |
| D-14 | Sign-in unlocks more detailed background and future plans. | Accepted categories; exact content remains to be approved |
| D-15 | MCP serves side-project services only; the profile is not exposed through MCP tools or resources. | Accepted scope; exact service tool catalogue remains open |
| D-16 | Use option B: a brief introduction with the selected projects higher on the profile page. | Accepted by the owner; applies to desktop and mobile |
| D-17 | Warm off-white is the background direction for the first styled version. | Accepted by the owner; no theme-switching feature implied |
| D-18 | Present the two featured projects as large visual panels with prominent imagery and minimal text. | Accepted by the owner; supersedes the proposed product-preview card treatment |

**Scope clarification Q-16 resolved.** The owner clarified: “1.st profile doesn’t need mcp, 2nd profile is single and static, it is my profile”. This selects one fixed owner profile and excludes profile read, edit, publication and visibility operations from MCP. It does not cancel the previously accepted live storyboard and interview workflows. Exact service MCP operations remain an open design choice.

This is the design stage. Clerk provisioning, MCP endpoint registration, implementation, live testing and teacher design approval have not occurred.

## Architecture

```mermaid
flowchart TD
    Browser["Static Vue frontend"] --> API["FastAPI"]
    Agent["Connected agent"] --> MCP["FastMCP"]
    Browser -. "Google sign-in" .-> Clerk["Clerk"]
    Agent -. "OAuth consent" .-> Clerk
    API --> App["Application services and permissions"]
    MCP --> App
    App --> PG[("PostgreSQL data, state and jobs")]
    Worker["Procrastinate worker"] --> PG
    Worker --> Engines["Private project adapters"]
```

Clerk establishes identity. FastAPI and FastMCP validate the appropriate credentials and pass a verified actor into shared side-project application services, which enforce private-work ownership and operation-specific permissions. Public profile content is part of the static frontend. Fixed protected profile content is returned through an authenticated HTTP route; it is not exposed through MCP.

A modular backend contains identity integration, fixed protected-content delivery, storyboards, interviews and job/recovery modules. Process roles can be supervised separately without turning them into separate product microservices. Existing video/interview source remains private; inspect those engines before finalizing adapters, storage ownership and runtime placement.

### Where state lives

| Need | Design |
| --- | --- |
| Authentication sessions, Google login and agent OAuth grants | Clerk |
| Stable application account identity | PostgreSQL mapping to Clerk user ID |
| Fixed owner profile | Approved public content in the static build; protected authored content in a private server-side source, delivered only after authentication |
| Storyboard requests, scenes, revisions and jobs | PostgreSQL |
| Interview sessions, ordered completed text turns and assessments | PostgreSQL |
| Background queue, retry schedule and worker recovery metadata | Procrastinate's PostgreSQL schema |
| Small expiring application records | Typed PostgreSQL tables with `expires_at`; a small JSONB KV table only where useful |
| Modest usage counters | Atomic PostgreSQL updates |
| Current microphone/audio stream and connection-local buffers | Bounded process memory |
| Progress seen by the browser | Read durable job state through HTTP polling; back off when idle |

Do not duplicate Clerk's login-session system in PostgreSQL. Do not persist every audio frame, generated token or VAD event. Use meaningful checkpoints and coarse progress changes.

An expired application record is invalid at read time, even before the cleanup job removes it. Index expiry/due-job lookups and delete old rows in bounded batches. Bound API and worker connection pools separately; keep worker concurrency configurable.

`LISTEN/NOTIFY` may wake a worker, but the durable table and periodic polling determine pending work. Notifications carry opaque IDs or hints, never private text. If transaction pooling is later introduced, use an appropriate dedicated listening connection or disable notifications.

### Why PostgreSQL alone is sufficient here

PostgreSQL documents `SKIP LOCKED` as suitable for competing queue consumers. Procrastinate supplies the surrounding Python worker, retry and scheduling behavior. Its external-connection support allows queue insertion and application writes in one transaction.

Removing the separate broker reduces service count and avoids the previous PostgreSQL-to-Redis dispatch gap. The cost is that queue traffic and business queries share database capacity. Monitor queue age, connection use, database load and table growth. Add Valkey only if measured workload or a concrete feature justifies independent transient storage.

### Trade-offs

| Decision | Alternative | Consequence |
| --- | --- | --- |
| PostgreSQL + Procrastinate | PostgreSQL + Redis/Valkey queue | Fewer services and atomic enqueue; queue traffic shares database resources. |
| Shared services for REST and MCP | Separate business logic for each interface | One permission and recovery model; each adapter must provide a verified actor. |
| Separate worker role | Slow model calls inside web requests | Better process isolation and restart handling; adds worker supervision and possibly hosting cost. |
| Static public pre-rendering | Runtime frontend rendering | Static hosting and readable initial HTML; public content changes need a rebuild. |
| Clerk as OAuth authorization server | Website-operated OAuth proxy/server | Clerk owns login, consent and grants; Python token verification and MCP discovery still need integration testing. |

## Identity and access

### Website

Use the Vue Clerk integration for Google sign-in. Configure Google as the only enabled authentication strategy. The FastAPI backend verifies Clerk credentials before returning protected profile sections or accepting live-tool work. The application maps a validated Clerk user ID to account-owned records; it never trusts a client-provided owner ID.

The owner chose the development instance for this PWS release. Clerk provides shared Google development credentials. Keep the selected environment visible in setup and release notes. Its documented development limitations are not evidence of production authentication validation; this choice does not waive HTTPS, token checks or data isolation.

### Remote MCP

Use Clerk's OAuth authorization server, with the deployed full MCP endpoint registered as the protected resource. A compatible agent discovers authentication, opens Clerk's Google sign-in and consent flow, then calls the server with an OAuth access token.

Browser session credentials and agent OAuth tokens are different credential types. They resolve to the same Clerk account and application permissions. Do not accept a Google token directly as website/MCP authorization or assume a browser session token is an MCP access token.

FastMCP's remote-auth mechanism can publish discovery metadata and delegate token validation. The implementation must validate the actual Clerk token format, issuer/active status, expiry, resource audience and granted scopes. Opaque OAuth tokens need supported Clerk verification/introspection; they cannot be validated merely by attempting JWT decoding. Use the verified token subject for account lookup.

Public OAuth discovery routes remain reachable so an unauthenticated client can start sign-in. Protected operations require authentication. Configure the exact resource URL consistently in Clerk, metadata and token validation. Test against actual intended clients; an HTTP discovery check alone does not prove a completed OAuth connection.

Keep FastMCP stateless at the transport layer and use explicit application job/session IDs. Combine MCP and application lifespans, keep mount paths consistent, and apply API/MCP middleware at the correct sub-application boundary.

### Access matrix

| Resource or action | Guest | Any signed-in visitor | Website owner |
| --- | --- | --- | --- |
| Approved public owner profile and demos | Read | Read | Read |
| Designated additional owner information | Denied | Read | Read |
| Start either live tool | Sign-in required | Allowed within chosen usage limits | Same |
| Saved storyboard or interview | Denied | Own records only | Own records only |
| Maintain the fixed owner profile | — | — | Update approved content sources and redeploy; no runtime editor |

Authenticated agents can access only approved side-project tools and resources under the corresponding account and granted scopes. The profile is not in the MCP catalogue. Website ownership does not grant implicit access to other people's private work.

Mandatory coursework topics remain discoverable in the public portion. The selected extra categories are more detailed background and future plans; their exact facts and copy still need approval. Keep protected data and assets out of the public repository, build and demonstrations; hiding a frontend element is not access control. Protected responses require a private/no-store cache policy and server-side checks on asset downloads.

No new public member profile, member directory, recipient grant or sharing UI is required. Clerk's account controls are authentication settings, not a public website profile.

### Candidate MCP tools

The exact side-project catalogue is an open product choice. The fixed profile has no MCP tools or resources:

| Tool family | Proposed behavior |
| --- | --- |
| Create storyboard | Note + language + stable submission ID → durable job ID |
| Read job / saved storyboard | Only caller-owned work |
| Edit scene | Only caller-owned scene, with expected revision |
| Read interview history | Only caller-owned committed dialogue and assessment |

Service deletion and interview control through MCP require explicit capability decisions. Profile read/edit/publication/visibility operations are excluded. Do not expose all HTTP routes automatically.

## Durable workflows

### Storyboard

Create a stable client submission ID before the first request. In one PostgreSQL transaction, create or retrieve the application job and enqueue its Procrastinate task using the same supported database connection.

Enforce uniqueness on account, operation and submission ID. Store the input hash: an identical retry returns the existing job; reusing an ID with different input returns a conflict. The worker uses a guarded attempt transition and commits at most one saved storyboard per job. Keep database transactions short and release locks while calling external services.

Retries can repeat external provider calls after ambiguous failures. Application constraints guarantee one saved successful result, not exactly-once remote execution.

### Draft UML sequence

```mermaid
sequenceDiagram
    participant C as Browser or agent
    participant A as API or MCP service
    participant P as PostgreSQL
    participant W as Worker
    C->>A: Submit note and stable ID
    A->>P: One transaction: application job and queued task
    P-->>A: Commit job ID
    A-->>C: Return durable job ID
    W->>P: Claim eligible task and current attempt
    P-->>W: Committed claim
    W->>W: Generate through private adapter
    W->>P: Commit unique result if attempt is current
    W->>P: Complete queue task
    C->>A: Retry or query status
    A->>P: Read caller-owned job and result
    P-->>A: Same job and saved result
    A-->>C: Restore state
```

Configure bounded retries/backoff and periodic stalled-worker recovery. Procrastinate documents that abrupt worker termination can leave jobs stalled unless recovery is configured. Heartbeats and attempt versions distinguish a lost worker from a slow active operation. A recovered task whose application result already exists returns that result safely.

### Interview

Persist session language, stable question/turn IDs, committed text answers and the current dialogue revision. A turn is complete only after its answer text commits; the browser receives its “saved” acknowledgment afterwards. Unique turn constraints and conditional attempt updates prevent duplicate answers or stale-worker overwrites.

On reconnect, read the completed sequence from PostgreSQL and repeat only the interrupted, uncommitted answer. Commit the final assessment against the dialogue revision and return the dialogue and assessment together on later visits.

Prefer a turn-taking voice session with automatic end-of-speech detection. Exact preparation controls and interruption behavior remain open; adding a “finish answer” control would supplement automatic detection.

### Draft UML class model

This is a logical model, not the final SQL schema.

```mermaid
classDiagram
    direction TB
    class Account {
        UUID id
        string clerk_user_id
    }
    class StoryboardJob {
        UUID id
        string submission_id
        string request_hash
        string status
        int attempt_version
    }
    class Storyboard {
        UUID id
        int revision
    }
    class InterviewSession {
        UUID id
        string language
        string status
        int revision
    }
    class InterviewTurn {
        UUID id
        int sequence
        string question_text
        string answer_text
        string client_turn_id
    }
    class Assessment {
        UUID id
        int dialogue_revision
        string feedback
    }
    Account "1" --> "0..*" StoryboardJob : owns
    StoryboardJob "1" --> "0..1" Storyboard : produces
    Account "1" --> "0..*" InterviewSession : owns
    InterviewSession "1" --> "0..*" InterviewTurn : commits
    InterviewSession "1" --> "0..1" Assessment : retains
```

The owner profile uses fixed authored content and translations, with public content separated from protected content at the source/build boundary. It needs no profile table, CRUD API, publication controls or per-account profile record. Protected content stays in a private server-side source and is returned through authenticated HTTP. The queue library owns its queue tables; application history remains independent of completed-job pruning.

### Audio deletion

Prefer bounded in-memory audio processing. Ensure the selected browser-upload and server path does not silently spool plaintext audio to disk. Commit completed text and release audio buffers; after a lost connection/process, the candidate repeats only the uncommitted answer.

If an engine requires written audio, preserve the accepted rule: encrypt before writing, delete after transcription or abandoned processing, and independently clean crash leftovers within 15 minutes. Do not store raw audio in PostgreSQL queue arguments, backups or logs. Verify speech-provider retention separately. TC-08 needs an actual controlled-crash check.

## Sitemap and wireframe brief

Use equivalent `kk`, `ru` and `en` routes. Changing UI language preserves the current page/work item; it does not regenerate saved content.

| Route family | Purpose | Access |
| --- | --- | --- |
| `/:locale/` | One long owner-profile page: introduction, background/education, interests, achievements, activities, selected work, public future-plans summary and contact | Public sections plus protected detail fetched after sign-in |
| `/:locale/#background-details`, `/:locale/#future-plans-details` | More detailed background and future plans on the same profile page | Signed-in; actual anchors are proposed |
| `/:locale/projects` | Projects and evidence of skills | Public |
| `/:locale/projects/storyboard`, `/:locale/projects/interview` | Approved example input/result and live-tool entry | Public demo; protected execution |
| `/:locale/contact`, `/:locale/privacy` | Approved contact and privacy information | Public |
| `/:locale/app` | Own saved storyboards and interviews | Authenticated |
| `/:locale/app/storyboards/:id` | Note, job state, editable scenes and preview | Creator only |
| `/:locale/app/interviews/:id` | Voice practice, recovery, dialogue and assessment | Candidate only |
| `/:locale/connect` | Agent connection instructions and available capabilities | Instructions may be public; tool execution authenticated |

The owner chose one longer profile page. Do not create a separate About page. Use section navigation on the profile and separate pages for projects/tools. Preserve the current section when switching language or returning from sign-in. Exact section labels remain a layout/content choice. Profile maintenance uses approved authored sources. The live-tool requirements remain unchanged by the profile clarification.

| Surface | Desktop direction | Mobile direction |
| --- | --- | --- |
| Portfolio | Long profile page with section navigation, background, selected projects and contact | Same ordered sections in one column with compact section navigation |
| Storyboard | Scene list, editor and adjacent preview | Scene list with editor/preview tabs |
| Interview | Current question and explicit microphone/processing state | One primary turn action and legible status |
| Saved work | Separate storyboard and interview entries | Compact resume/open cards |
| Protected owner information | More detailed background and future plans unlock in the same profile after Clerk sign-in | Return to the selected detail section after sign-in |

### Profile layout options

**Selected: B · Work first.** The owner answered “B · Brief introduction, projects higher”. Use this opening hierarchy on desktop and mobile. Both editable wireframes remain available as design evidence; A is the unselected alternative. The selection approves the layout direction. The later decisions in the styled-profile section select the warm off-white background and large visual panel treatment; placeholder copy, final imagery, implementation and teacher design feedback are not approved by these choices.

| Option | Opening and order | Trade-off | Editable source and preview |
| --- | --- | --- | --- |
| A · Introduction first — unselected | A personal introduction leads, followed by selected work and background; the long page continues through the required public topics, future plans and contact. | Gives the introduction more space and places the project showcase farther down. Retained as an explored alternative. | [SVG](wireframes/profile-intro-first.svg) · [PNG](wireframes/profile-intro-first.png) |
| B · Work first — selected | A compact identity block leads directly into the project showcase; background and the other profile sections follow. | Prioritizes project discovery while retaining a concise personal introduction and the complete long profile. | [SVG](wireframes/profile-work-first.svg) · [PNG](wireframes/profile-work-first.png) |

The selected page order is:

1. Header with owner identity, project/tool navigation, language selection and Google sign-in.
2. Brief introduction: name and one concise statement.
3. Selected projects: two large visual panels for the Video Presentation Generator and Interview Platform, each linking to its project page and live-tool entry.
4. Education and public background.
5. Interests, achievements and activities.
6. Public future-plans summary and the entry to additional background/plans after sign-in.
7. Contact route and privacy/footer information.

On desktop and mobile, the two large visual project panels follow the brief introduction; detailed background follows both projects. The styled draft uses broad stacked panels on desktop and a fitted single-column treatment on mobile. Keep the project context/demo path usable without sign-in and require Google sign-in when a visitor starts a live tool. Preserve the selected section when changing language or returning from sign-in.

Both wireframes preserve separate project/tool pages and fixed additional background/future-plan sections. They contain no profile-editing controls. Any signed-in content shown in a design state is sample text only.

Other service wireframes remain to be produced. Include empty, loading, invalid-input, denied-access, microphone-waiting/denied, listening, transcribing, speaking, disconnect/resume and failed-generation states.

### Styled profile direction

The owner selected **“Warm off-white — recommended”** and **“Large visual panels — prominent imagery, minimal text”**. Apply these decisions to the work-first layout. The background and panel treatment are settled; exact colour tokens, type scale and illustration composition below are design choices expressed in this first draft.

The [styled desktop/mobile mockup](wireframes/profile-work-first-styled.png) and its [editable SVG source](wireframes/profile-work-first-styled.svg) show the proposed result. The earlier A/B files remain low-fidelity design history. Sample profile text and artwork labelled **Concept preview** are placeholders, not approved biography, actual product screenshots or proof of implemented features.

| Element | Proposed treatment | Purpose |
| --- | --- | --- |
| Page | Warm off-white `#F6F2EA` | Calm base behind colourful project imagery |
| Primary text | Dark ink `#222521` | Clear headings, titles and body copy |
| Secondary text | Muted `#62655E` | Readable supporting copy |
| Actions | Muted olive `#435641`, white label | A restrained accent for the main action and keyboard focus |
| Separators | `#DAD6CE` | Decorative separation; not the sole control boundary or focus indicator |
| Typography | Clear sans-serif with a system fallback; final font must render Kazakh, Russian and English | Consistent legibility across languages |
| Project artwork | Two broad, individually visible panels with generous image area | Makes both projects the primary visual feature |

Each panel contains the project title, at most a short purpose statement, a project/detail link and the live-tool entry. Detailed descriptions belong on the separate project page. Put titles and controls on a solid surface outside the artwork; do not bake essential text or actions into images. The concept uses a storyboard/timeline composition for the video tool and a dialogue/waveform composition for interview practice, without fabricated performance metrics or personal data.

On narrow screens, preserve the subject with a deliberate crop or simplified composition and move all essential copy below the visual. Do not shrink an entire desktop product screen until its text is unreadable. Both projects stay in ordinary page flow before detailed background; no carousel, autoplay or hover-only discovery is required by this choice. Any later motion remains optional and must respect reduced-motion preferences.

Palette calculation for solid colours gives 13.88:1 for primary text/page, 5.31:1 for secondary text/page, 7.94:1 for white/action and 7.11:1 for accent/page. The decorative border/page ratio is only 1.30:1. These calculations validate the proposed pairs; actual focus, image crops, translated content and rendered controls still need implementation checks. They are not a completed accessibility audit.

Keep the existing three-language navigation, Google-only sign-in, fixed protected sections and separate project/tool pages. Nothing in these styling decisions changes the service permissions or introduces profile editing.

## Q&A record and next decisions

| Question ID | Outcome |
| --- | --- |
| Q-01 · Profile visibility granularity | Resolved by scope change: only owner profile, public plus signed-in information |
| Q-02 · Sign-in providers | Resolved: Clerk development app, Google only |
| Q-03 · Agent audience/authentication | Resolved: Clerk/Google-authenticated connections acting under the same account/access model |
| Q-04 · Member-profile editing/defaults | Retired: member profiles removed; the one owner profile is static authored content |
| Q-05 · Named-recipient sharing | Retired: signed-in owner sections replace recipient grants |
| Q-06 · Exact MCP operations | Open for side-project services only; profile tools and resources are excluded |
| Q-07 · Editable storyboard scene fields | Exact fields remain open under the accepted editable-storyboard requirement; Q-16 clarified the fixed profile, not scene controls |
| Q-08 · Interview preparation and interaction | Open |
| Q-09 · Visual direction and navigation | Resolved direction: work-first B, warm off-white background and large visual project panels. Review/refine the styled draft and approve final content/assets |
| Q-10 · Exact public/protected facts, assets and contact destination | Protected categories selected: more detailed background and future plans. Exact content and public contact/assets remain open |
| Q-11 · Existing engine contracts and deployment readiness | Inspect before selecting adapters |
| Q-12 · Deployment arrangement and concrete monthly cost | Open; PostgreSQL-only topology selected |
| Q-13 · Queue/state feasibility | Resolved at design level: PostgreSQL + Procrastinate; runtime validation pending |
| Q-14 · Public profile page structure | Resolved: one longer profile page with separate project and tool pages |
| Q-15 · How the owner updates content | Retired as a product question: fixed authored content, no runtime profile editor or CMS |
| Q-16 · Target of “Nothing only my profile read” | Resolved: one static owner profile; no profile MCP interface |

The work-first layout, warm off-white background and large visual project panels are selected. The styled draft now makes those choices reviewable. Next approve the actual profile content and project imagery, and design the remaining project/tool screens. Profile ownership, static authoring, the absence of profile MCP, additional-content categories and the long-page structure are settled. Exact facts/assets still require approval for their audience; selecting a category does not approve publishing personal material from conversation history.

Then resolve storyboard/interview interaction details, side-project MCP operations, engine integration and priced deployment. No answer is inferred from silence.

## Traceability and review

| Area | Requirements / checks |
| --- | --- |
| Public site and owner content | FR-01–08, FR-10–13, FR-16; TC-01, TC-13, TC-15–16, TC-20, TC-23 |
| Identity and private-work isolation | FR-09, FR-12–13, FR-17, NFR-05; TC-02, TC-07, TC-13–14 |
| Storyboard recovery and preview | FR-14, FR-17–18; TC-03–04, TC-07, TC-09, TC-21, TC-24 |
| Voice recovery and assessment | FR-15, FR-17–18; TC-05–07, TC-10, TC-25 |
| Audio deletion | NFR-10; TC-08 |
| Clerk-authenticated side-project MCP, excluding profile tools | FR-19 / US-08 / AC-19; TC-26 |
| Desktop/mobile, keyboard and languages | NFR-01–03, NFR-08; TC-17–19, TC-23 |
| Editable sources and documented build | NFR-07; TC-12, TC-22 |

The existing IDs remain stable; the owner-profile access criteria replace named-sharing criteria in this revision. The MCP interface adds FR-19, US-08, AC-19 and TC-26. All runtime results remain planned.

Ordinary QA references remain 20 seconds for a storyboard, 2 seconds for a preview edit, 3 seconds to the next spoken question and 10 seconds for a saved assessment. No percentile/concurrency release benchmark is reinstated.

Finish design with the answered decision record, approved content inventory, actual desktop/mobile wireframes, reviewed UML sequence and class diagrams, reviewed trade-offs, service feasibility checks in all three languages and actual teacher feedback. The selected Clerk development instance and actual hosting cost belong in the release notes.

## Primary technical references

Checked on 6 December 2026. Library capabilities support the design; performance and deployment behavior still need measurement.

- [Procrastinate: transactional enqueue](https://procrastinate.readthedocs.io/en/stable/howto/production/external_connection.html)
- [Procrastinate: stalled-job recovery](https://procrastinate.readthedocs.io/en/stable/howto/production/retry_stalled_jobs.html)
- [Procrastinate: worker and retry API](https://procrastinate.readthedocs.io/en/stable/reference.html)
- [PostgreSQL: SELECT and SKIP LOCKED](https://www.postgresql.org/docs/current/sql-select.html)
- [PostgreSQL: LISTEN/NOTIFY behavior](https://www.postgresql.org/docs/current/sql-notify.html)
- [Clerk: Google development sign-in](https://clerk.com/docs/guides/configure/auth-strategies/social-connections/google)
- [Clerk: MCP OAuth resource registration and verification](https://clerk.com/docs/expressjs/guides/ai/mcp/build-mcp-server) — protocol/configuration reference; the website remains Python/FastAPI.
- [Clerk: development environments](https://clerk.com/docs/guides/development/managing-environments)
- [FastMCP: remote OAuth](https://gofastmcp.com/docs/servers/auth/remote-oauth)
- [FastMCP: FastAPI integration](https://gofastmcp.com/docs/integrations/fastapi) and [HTTP deployment](https://gofastmcp.com/docs/deployment/http)
- [Vue: static site generation](https://vuejs.org/guide/scaling-up/ssr.html)

