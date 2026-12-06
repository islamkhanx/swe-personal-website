# Website design and decision Q&A

**6 December 2026 · ISL-7 · Draft for owner Q&A**

[Requirements](requirements.md) · [Acceptance tests](acceptance-tests.md) · [Decision history](requirements-interview.md) · [Design task](https://linear.app/islamkhanx/issue/ISL-7)

## Decision status

The owner has authorized the design stage and selected the technologies below. The architecture, screen arrangements and defaults in this document are proposals unless explicitly marked **accepted**. No teacher design approval, implementation, runtime verification or hosting purchase is recorded here.

| ID | Decision | Status |
| --- | --- | --- |
| D-01 | PostgreSQL is the database. | Accepted by owner |
| D-02 | Redis is used for state and queues. | Accepted by owner |
| D-03 | The frontend is a statically deployed Vue application. | Accepted by owner |
| D-04 | The backend uses FastAPI and exposes FastMCP for agents. | Accepted by owner |
| D-05 | Durable product records live in PostgreSQL; Redis state is transient and recoverable. | Design interpretation of D-01/D-02 and NFR-09 |
| D-06 | Browser API and MCP share application services and authorization. | Proposed |
| D-07 | Use a modular backend and a separately supervised worker; retain private adapters to the existing project engines. | Proposed; inspect engine contracts before finalizing runtime boundaries |
| D-08 | Pre-render approved owner portfolio and demo pages at build time; load account data through protected APIs. | Proposed |
| D-09 | Use stateless Streamable HTTP for MCP and explicit durable workflow IDs. | Proposed |
| D-10 | New member profiles start private, owners edit their own profiles, and recipients receive read access. | Proposed; requires owner answer |
| D-11 | Use Google sign-in initially. | Proposed; provider question remains open |
| D-12 | Initially allow only the owner's external agents, with account-scoped access. | Proposed; MCP audience question remains open |

D-01 supersedes the earlier open-database decision. The selected technologies do not change the three audiences, language support, owner-only saved work, profile-sharing boundary or existing FR/AC/TC identifiers.

## Architecture proposal

Use one application layer with modules for identity, profiles/shares, storyboards, interviews and job recovery. FastAPI and FastMCP are entry points into that layer. A worker handles slow operations. Separate process roles do not require independently designed microservices.

```mermaid
flowchart TD
    Browser["Static Vue frontend"] --> API["FastAPI"]
    Agent["Authorized agent"] --> MCP["FastMCP"]
    API --> App["Application services and permissions"]
    MCP --> App
    App --> PG[("PostgreSQL")]
    App --> Redis[("Redis state and queues")]
    Redis --> Worker["Background worker"]
    Worker --> PG
    Worker --> Engines["Private project adapters"]
```

The browser receives approved public assets and application code. It obtains private profiles and saved work from the API after authorization. Neither browser nor agent connects directly to PostgreSQL or Redis. The agent's authenticated identity determines whose work it can access.

The website provides orchestration, identity, permissions and account history. Before implementing adapters, inspect the existing video and interview engines for their request schemas, authentication, idempotency, streaming, cancellation, storage ownership and deployment readiness. Their source stays in the designated private repositories.

### PostgreSQL and Redis responsibilities

| PostgreSQL: authoritative records | Redis: transient state and delivery |
| --- | --- |
| Account identity and provider/subject mapping | Expiring browser sessions and OAuth handshake state |
| Profiles, visibility policies and named-recipient grants | Short-lived activity/connection state |
| Storyboard jobs, original requests, submission IDs and results | Queue messages carrying job IDs |
| Saved scenes and edit revisions | Progress notifications |
| Interview sessions, questions, committed text answers and assessments | Coordination leases and rate-limit counters |
| Dispatch/outbox records and attempt/version metadata needed for recovery | Bounded caches where invalidation is safe |

Losing Redis may interrupt an active request or require sign-in again. It must not erase saved work, completed interview turns or accepted storyboard jobs. Reconstruct queue work from PostgreSQL, and fail closed when authentication state cannot be verified. A Redis lease alone never authorizes a write or makes duplicate processing safe.

Use bounded TTLs for transient keys. If state and queues share one Redis instance, its memory policy must protect queued work; key prefixes do not create independent eviction policies. Select a maintained Python queue implementation after inspecting the existing engines, rather than inventing a queue protocol during implementation.

### Design decisions and trade-offs

| Proposal | Alternative considered | Reason and cost |
| --- | --- | --- |
| Shared services behind API and MCP | Duplicate endpoint/tool business logic | One permission and idempotency model is easier to verify. Both transports must carry an explicit authenticated actor. |
| PostgreSQL job and outbox transaction | Write the job and publish to Redis independently | Prevents a committed job from being stranded by a queue outage between writes. Adds a dispatcher and reconciliation process. |
| Separate worker process | Perform generation inside API request handlers | Keeps slow tasks independent from interactive requests. Adds supervision and potentially another hosting service. |
| Static Vue with public pre-rendering | Runtime server rendering or only an empty SPA shell | Keeps static deployment while making approved public pages available as HTML. Public content updates require rebuilding. |
| Stateless remote MCP transport | Process-local MCP transport sessions | Fits durable explicit job IDs and multiple backend processes. Stateful server-initiated MCP interactions would need a separate justification. |

These are proposed engineering choices, not additional owner-approved product features.

## Recovery and persistence design

### Storyboard submission

The browser creates a stable submission ID before sending the note. The backend derives the owner from authentication and atomically creates a job and its outbox entry. Enforce a unique key on owner, operation and submission ID; store an input hash. An identical retry returns the existing job. Reusing the ID for different input returns a conflict.

A dispatcher publishes the job ID to Redis. A worker claims the job using a guarded database transition, calls the project adapter and commits one saved storyboard. A unique job-to-storyboard relationship prevents duplicate saved results. A reconciler examines nonterminal or stale jobs and republishes recoverable work after queue loss or worker failure.

This yields one durable application result for a successful submission. It does not promise that an external AI provider is called only once after an ambiguous network failure. Reuse provider idempotency where supported and record attempt/cost information.

### Draft UML sequence: accepted submission and recovery

The API participant also represents its supervised outbox-dispatch process role. The diagram describes application behavior; it is not a deployed topology.

```mermaid
sequenceDiagram
    participant C as Client
    participant A as API and dispatcher
    participant P as PostgreSQL
    participant Q as Redis queue
    participant W as Worker
    C->>A: Submit note and submission ID
    A->>P: Transaction: get or create job and outbox
    P-->>A: Committed job ID
    A-->>C: Return durable job ID
    loop Dispatch pending durable work
        A->>P: Read eligible outbox records
        A->>Q: Publish job ID
    end
    W->>Q: Claim delivery
    W->>P: Claim current job attempt
    W->>W: Generate through private adapter
    W->>P: Commit one result if attempt is current
    W->>Q: Acknowledge delivery
    C->>A: Retry submission or query job
    A->>P: Read owner-authorized job and result
    P-->>A: Same job and saved result
    A-->>C: Restore current state
```

The implementation must mark successfully dispatched outbox entries, reclaim abandoned deliveries, bound retries and reconcile durable jobs. Duplicate deliveries must be harmless. It must also distinguish retryable failures from failures requiring a new user action.

### Interview turns

Persist the session, language, question identity and ordered completed answers in PostgreSQL. Give each answer attempt a stable identifier and enforce uniqueness for committed turns. A conditional update or attempt version prevents a stale worker from overwriting a later attempt.

A turn becomes complete only when its text answer has committed. The UI displays “saved” after that acknowledgment. After reconnect, the server returns the committed question/answer sequence and the current incomplete question. A lost acknowledgment cannot create a second committed answer. Only the interrupted, uncommitted answer is repeated.

Generate and save the final assessment against the committed dialogue revision. Reopening an interview returns that dialogue and its assessment together.

### Draft UML class model: private work

This is a logical model for recoverable work, not a final SQL schema. Identity, profile and grant details remain subject to Q&A.

```mermaid
classDiagram
    direction TB
    class Account {
        UUID id
    }
    class StoryboardJob {
        UUID id
        UUID owner_id
        string submission_id
        string request_hash
        string status
        int attempt_version
    }
    class Storyboard {
        UUID id
        UUID job_id
        int revision
    }
    class InterviewSession {
        UUID id
        UUID owner_id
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

### Audio lifecycle

Prefer bounded in-memory streaming where the existing engine supports it. If audio must be written, encrypt it before storage and register its expiry. Delete each turn's raw audio after transcription, and clean up abandoned or failed attempts when processing stops.

A cleanup task inside the transcription worker is insufficient for a worker crash. Use an independently supervised sweeper with timing and storage access that can meet the existing 15-minute maximum. Document the worst-case cleanup delay, including a stuck worker and abandoned upload. Do not retain raw audio in Redis persistence, database backups, request logs or account history.

Speech-provider retention and deletion behavior must be verified before selecting a provider. The website's local cleanup alone cannot establish deletion by a third party. TC-08 remains planned until an actual controlled-crash check passes.

## API and MCP boundary

Browser HTTP endpoints and MCP tools call the same application services with a server-derived actor. An agent-supplied account ID is a resource selector at most, never proof of access. Site ownership does not automatically authorize reading other members' private outputs.

Candidate MCP capabilities, all subject to audience and scope decisions:

| Capability | Proposed contract |
| --- | --- |
| Read profile | Return only content the authenticated actor may read |
| Submit storyboard | Accept note, language and stable submission ID; return durable job ID |
| Read job / saved storyboard | Require ownership and return the current durable state |
| Edit owned scene | Require ownership and expected revision to detect conflicting edits |
| Read own interview history | Return only the actor's committed dialogue and assessment if this tool is approved |

Changing visibility, sharing, deleting content and publishing are separate capability decisions. Do not auto-expose every REST endpoint. Voice-session control through MCP is also uncommitted; selecting FastMCP does not require an agent voice interface.

Use Streamable HTTP, explicit workflow IDs and a curated tool schema. Proposed stateless transport keeps MCP protocol sessions separate from durable application sessions. Mount FastMCP with its lifespan combined with database/Redis startup and shutdown. Verify the actual mount URL, authentication, discovery routes and HTTP behavior. Where separate CORS configuration is needed, isolate the API and MCP middleware according to the FastMCP integration documentation.

Browser session credentials and agent credentials need separate issuance flows but a common account/permission model. Choose the provider and MCP audience before committing to delegated OAuth or another supported agent credential flow. Keep secrets out of the static bundle.

## Access policy proposal

Existing read boundaries remain binding. Editing and initial visibility defaults below remain proposed.

| Resource | Owner | Named profile recipient | Other account / guest |
| --- | --- | --- | --- |
| Approved public profile | Read | Read | Read |
| Private profile | Read | Read content granted to that recipient | Denied |
| Storyboard, interview dialogue, assessment | Read; applicable owner edits | Denied | Denied |
| Profile editing and grant changes | Owner only, proposed | No edit, proposed | Denied |
| New profile visibility | Private until owner publishes, proposed | No automatic grant | No automatic publication |

Sharing identifies a real account, not an unverified email string. The recipient-selection UI, invitation support and revocation behavior need answers. Do not add a public member directory by assumption.

Apply permission checks to lists, direct URLs, downloads, stream connections and MCP calls. Protected responses use an appropriate private/no-store cache policy. Revocation must deny subsequent protected reads; material already received cannot be made unseen. Do not bake dynamic member profiles into the static build, because private-state changes must not leave previously generated public artifacts accessible.

## Sitemap proposal

Use explicit locale routes with equivalent paths in `kk`, `ru` and `en`. The UI language and a saved work item's language are separate: changing navigation language must not silently translate or regenerate a saved item.

| Route family | Purpose | Access |
| --- | --- | --- |
| `/:locale/` | Introduce the owner, show selected work, offer demos and contact | Public |
| `/:locale/about` | Education, subjects, interests, achievements, activities and future plans | Approved public content |
| `/:locale/projects` | Explain projects and the skills they demonstrate | Public |
| `/:locale/projects/storyboard`, `/:locale/projects/interview` | Approved sample input/result, explanation and live-tool entry | Public demos; sign-in to execute |
| `/:locale/contact`, `/:locale/privacy` | Approved contact route and privacy information | Public |
| `/:locale/app` | Return to own saved work and profiles shared with the account | Authenticated |
| `/:locale/app/storyboards/:id` | Note, generation status, editable scenes and preview | Owner only |
| `/:locale/app/interviews/:id` | Voice practice, recovery, completed dialogue and assessment | Candidate only |
| `/:locale/app/profile` | Edit own profile, visibility and recipients | Owner; editing scope proposed |
| `/:locale/profiles/:id` | Public or explicitly shared member profile | Server checks profile policy |

Page count, labels, root-language choice and final route names remain design proposals. A navigation guard improves the experience; the backend still enforces access.

### Layout brief for the wireframe round

| Surface | Desktop proposal | Mobile proposal |
| --- | --- | --- |
| Portfolio | Short introduction, selected projects, clear background/contact links | Same priorities in a single column; reachable language control |
| Storyboard | Scene list, editable content and adjacent preview | Scene selection followed by editor/preview tabs |
| Interview | Current question, microphone state, answer progress and completion action | One primary turn action; clear listening/processing/speaking state |
| History | Storyboard list and interview dialogue/assessment entry points | Compact cards with explicit resume/open actions |
| Profile sharing | Visibility control and named-recipient list with revoke action | Same controls in a linear form |

This table is a layout brief, not a completed wireframe deliverable. Produce actual editable desktop/mobile wireframes after the first access questions and visual-direction round.

Required UI states include loading, empty history, invalid input, access denied, microphone permission waiting/denied, listening, transcribing, next-question playback, disconnected, resumed, generation failure and unsaved scene changes. Preserve the public-demo path when a live service is unavailable.

## Open decision queue

Ask no more than three concrete questions at a time. Record answers under their IDs and propagate accepted changes to requirements, affected tests and Linear tasks.

| ID | Decision to resolve | Proposed starting point | Why it affects design |
| --- | --- | --- | --- |
| Q-01 | Whole-profile visibility or separate visibility per section? | Whole profile for the first release | Policy schema, edit screen and shared-profile preview |
| Q-02 | Which sign-in accounts are accepted? | Google initially | OAuth configuration, identity model and onboarding |
| Q-03 | Who can connect agents to FastMCP? | Owner's external agents initially | Delegated access, credential flow, consent and scopes |
| Q-04 | Who can edit a profile and what is its initial visibility? | Owner edits; new profiles private | Mutation policy and first-account experience |
| Q-05 | How are recipients selected and removed? Are invitations required? | Exact identifier of an existing account; explicit revoke | Grant model, account lookup and share-management screens |
| Q-06 | Which operations may an agent perform? | Owned private work plus authorized reads; publication/sharing separate | Tool schema and consequential actions |
| Q-07 | Which scene details can a creator edit and see in the preview? | Text, order and a bounded visual layout | Scene schema and what the 2-second preview check measures |
| Q-08 | What choices precede an interview, and is interruption/barge-in needed? | Short turn-taking practice with automatic end-of-speech | Voice state machine, controls and transport |
| Q-09 | Which visual direction and navigation best represent the owner? | Compare two concrete portfolio-first directions | Desktop/mobile wireframes, typography and composition |
| Q-10 | Which facts, assets, samples and contact destination may be published? | Owner-approved inventory | Actual public content and three-language review |
| Q-11 | How do the existing private engines integrate? | Inspect contracts before asking for a runtime choice | Adapter boundary, data ownership and service availability |
| Q-12 | Which deployment arrangement and monthly cost are acceptable? | Present a priced Render configuration after inspection | Worker count, origins, database/queue plans and domain setup |

Q-01, Q-02 and Q-03 form the first round. No answer is inferred from silence or from a preselected option.

### Deployment details to resolve

The known platform is Render. No hosting plan has been selected or provisioned. Review PostgreSQL backups/recovery, queue capacity, worker cost and the browser/API domain arrangement together.

Render currently provisions new Key Value instances using **Valkey 8**, which is Redis-compatible. The owner's selected baseline remains **Redis**. Do not substitute the managed product without an explicit decision. Render's queue guidance uses `noeviction`; its free Key Value offering has no persistence. PostgreSQL recovery remains necessary even with queue persistence.

A static frontend may be hosted separately from FastAPI. Verify cookies, OAuth callbacks, CORS, WebSockets/streaming and route behavior on the actual chosen origin arrangement. Do not assume a static-site rewrite supports every API transport.

## Traceability and design review

| Design area | Existing requirements / tests |
| --- | --- |
| Public sitemap, content and demos | FR-01–08, FR-10, FR-16; TC-01, TC-15, TC-16, TC-20, TC-23 |
| Identity, profile policy and grants | FR-09–13, NFR-05; TC-02, TC-13, TC-14 |
| Storyboard state and preview | FR-14, FR-17–18, NFR-06, NFR-09; TC-03, TC-04, TC-07, TC-09, TC-21, TC-24 |
| Voice dialogue, recovery and assessment | FR-15, FR-17–18, NFR-09; TC-05, TC-06, TC-07, TC-10, TC-25 |
| Audio deletion | NFR-10; TC-08 |
| Desktop/mobile, keyboard and translations | NFR-01–03, NFR-08; TC-17, TC-18, TC-19, TC-23 |
| Design sources and clean setup | NFR-07; TC-12, TC-22 |

The ordinary QA reference times remain 20 seconds for a storyboard, 2 seconds for a preview edit, 3 seconds to the next spoken question and 10 seconds to a saved assessment. The withdrawn percentile/concurrency benchmark is not reinstated.

MCP checks to add after Q-03/Q-06: reject missing/invalid credentials, enforce ownership through tools, deny profile-recipient access to saved work, apply the same submission-id retry behavior, verify revoked credentials, and exercise mounted HTTP startup/routing. These are proposed checks, not completed tests.

Design checkpoint completion still needs the answered decision record, approved content inventory, actual desktop/mobile wireframes, reviewed UML sequence and class diagrams, at least two reviewed trade-off decisions, service feasibility checks in all three languages and actual teacher feedback. ISL-7 specifies one use-case or sequence diagram and one component or class diagram; the editable drafts above cover the sequence/class choices but remain unreviewed.

## Technical sources checked on 6 December 2026

These sources support library and platform behavior. The architecture and product defaults are recommendations derived from the requirements.

- [Vue: server rendering and static site generation](https://vuejs.org/guide/scaling-up/ssr.html) — pre-rendering produces static HTML; content updates require a new build.
- [FastMCP: FastAPI integration](https://gofastmcp.com/docs/integrations/fastapi) — mount lifecycle, combined lifespans, middleware boundaries and focused tools.
- [FastMCP: HTTP deployment](https://gofastmcp.com/docs/deployment/http) — process-local transport sessions and stateless deployment.
- [Redis Streams](https://redis.io/docs/latest/develop/data-types/streams/) — acknowledgments, recovery and repeated processing after failures.
- [Render Key Value](https://render.com/docs/key-value) — current Valkey implementation, queue memory policy and persistence.
- [Render static sites](https://render.com/docs/static-sites) and [rewrites](https://render.com/docs/redirects-rewrites) — static delivery and client-side routing configuration.

