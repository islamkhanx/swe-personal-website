# Design iterations · 6 December 2026

**SWE Personal Website · ISL-7 · Design evidence, Almaty date**

[Evidence index](README.md) · [Dialogue record](design-dialogue-2026-12-06.md) · [Current design](../design.md) · [Visual system](../visual-system.md) · [Acceptance register](../acceptance-tests.md)

This record connects the conversation to two completed product, requirements and design iterations, confirmed by the owner, and to their versioned decisions and artifacts. Three visual stages document refinements within the second iteration. Application/runtime evidence and teacher checkpoint records are tracked separately.

The current direction is the graphite interface concept in VI-03. Owner feedback supports continuing with that visual direction and preserving the evidence. Personal facts, final imagery, complete service interactions, implementation and teacher review remain separate work.

## Two completed project iterations

The owner corrected the T1 audit on 6 December 2026:

> actually done, first iteration was general coma like blogs, now it is else

Record two completed product, requirements and design iterations. The owner's description of the first as “like blogs” characterizes the initial general website concept. The earliest saved scope already excludes a blog; no blog implementation or deployment is asserted.

| Iteration | Starting direction and completed outcome | Evidence |
| --- | --- | --- |
| I-01 · General personal-website concept | Established the initial general website scope, required profile topics, audience assumptions and access model. The early saved baseline focused on coursework review and included member profiles/sharing. Completed, as confirmed by the owner. | [Initial requirements baseline](https://github.com/islamkhanx/swe-personal-website/blob/76de240c9e7355ab189dbf11dfddd93109cc619a/docs/requirements.md) · [Interview sections 1–2](../requirements-interview.md#1-audience-scope-and-deadline) |
| I-02 · Focused personal website with services | Revised the general concept into the owner's portfolio with public demos and real storyboard/interview workflows. Subsequent feedback established one static owner profile, Google-only Clerk, PostgreSQL-only application state/jobs, no profile MCP, a work-first hierarchy and the graphite interface. Completed, as confirmed by the owner; remaining tasks continue in the delivery backlog. | [Service-focused scope revision](https://github.com/islamkhanx/swe-personal-website/commit/07a905baa8605107f9c69ec991a3762e91e96c31) · [Owner-profile/storage revision](https://github.com/islamkhanx/swe-personal-website/commit/521bab4fcf66bb8e0bb2fd5c65089767afcdc373) · [Static-profile clarification](https://github.com/islamkhanx/swe-personal-website/commit/19ba94a7ee6dc241a7f0bbab739d09ce3da970cb) · [Graphite design](https://github.com/islamkhanx/swe-personal-website/commit/5bf6439c780a1cbf24770cce6dca53416689df66) |

The changes between I-01 and I-02 are evidenced by the versioned scope, stories, access model, architecture and visual artifacts. The A/B layout exploration, warm treatment and graphite redo below are visual revisions within I-02.

The corrected T1 status separates two facts: **the two iterations are completed and owner-confirmed; the link from actual teacher checkpoint feedback to resulting changes is not yet recorded.** Owner feedback remains attributed to the owner. A completed iteration can leave content, implementation, testing and release tasks outstanding; those tasks keep their actual status.

[Owner correction in the dialogue](design-dialogue-2026-12-06.md#ex-10) · [Remaining delivery backlog](../requirements.md#remaining-delivery-work)

## Architecture and scope milestones

| Milestone | Conversation and resulting decision | Versioned evidence |
| --- | --- | --- |
| Initial design baseline | [EX-01](design-dialogue-2026-12-06.md#ex-01): the owner selected PostgreSQL, Redis for state/queues, static Vue and FastAPI with FastMCP. The first design draft separated these choices from proposed architecture, access defaults and open questions. | [Initial design commit](https://github.com/islamkhanx/swe-personal-website/commit/0e45d94da306a663d3e5f97438a3120c8a23eee3) · [Design snapshot](https://github.com/islamkhanx/swe-personal-website/blob/0e45d94da306a663d3e5f97438a3120c8a23eee3/docs/design.md) |
| Owner profile, Clerk and PostgreSQL alone | [EX-02](design-dialogue-2026-12-06.md#ex-02): visible reader profiles and named sharing were removed. The owner selected a dedicated PWS Clerk development application with Google-only sign-in for readers and connected agents. PostgreSQL alone was preferred if it could cover KV and queue needs; the engineering resolution used PostgreSQL-backed application jobs and expiring state, with Valkey retained only as a fallback. Clerk continued to own authentication. | [Scope/identity/storage commit](https://github.com/islamkhanx/swe-personal-website/commit/521bab4fcf66bb8e0bb2fd5c65089767afcdc373) · [Requirements snapshot](https://github.com/islamkhanx/swe-personal-website/blob/521bab4fcf66bb8e0bb2fd5c65089767afcdc373/docs/requirements.md) |
| Protected categories and page structure | [EX-03](design-dialogue-2026-12-06.md#ex-03): the owner chose more detailed background and future plans for signed-in readers, and one longer profile page with separate project/application pages. Mandatory coursework summaries remained public. The answer about reading the profile was temporarily recorded as Q-16 rather than used to cancel the live tools. | [Page-structure commit](https://github.com/islamkhanx/swe-personal-website/commit/58c3cb26826748c800d270aa5ee126f18f639261) · [Design snapshot](https://github.com/islamkhanx/swe-personal-website/blob/58c3cb26826748c800d270aa5ee126f18f639261/docs/design.md) |
| Fixed authored profile, outside MCP | [EX-04](design-dialogue-2026-12-06.md#ex-04): the owner clarified that the profile is single, static and their own, and needs no MCP interface. The design removed profile CRUD, runtime editing and profile MCP tools/resources. Fixed protected sections still require authenticated HTTP delivery. The accepted storyboard and interview workflows remained. | [Clarification and wireframe commit](https://github.com/islamkhanx/swe-personal-website/commit/19ba94a7ee6dc241a7f0bbab739d09ce3da970cb) · [Design snapshot](https://github.com/islamkhanx/swe-personal-website/blob/19ba94a7ee6dc241a7f0bbab739d09ce3da970cb/docs/design.md) |

The PostgreSQL decision is an architecture resolution under the owner’s stated condition. It is not evidence that queue recovery, throughput, latency or deployed storage has been tested.

## VI-01 · Compare two opening hierarchies

**Artifact commit:** [19ba94a7ee6dc241a7f0bbab739d09ce3da970cb](https://github.com/islamkhanx/swe-personal-website/commit/19ba94a7ee6dc241a7f0bbab739d09ce3da970cb)

**Inputs:** the single static owner profile, one long page, separate project/application pages and the protected-content categories from [EX-03](design-dialogue-2026-12-06.md#ex-03) and [EX-04](design-dialogue-2026-12-06.md#ex-04).

Two editable low-fidelity options showed desktop and mobile arrangements of the same scope:

| Alternative | Proposal | Immutable preview and editable source |
| --- | --- | --- |
| A · Introduction first | Give the personal introduction more initial space, then move into background and selected work. The assistant recommended A. | [PNG](https://github.com/islamkhanx/swe-personal-website/blob/19ba94a7ee6dc241a7f0bbab739d09ce3da970cb/docs/wireframes/profile-intro-first.png) · [SVG](https://github.com/islamkhanx/swe-personal-website/blob/19ba94a7ee6dc241a7f0bbab739d09ce3da970cb/docs/wireframes/profile-intro-first.svg) |
| B · Work first | Use a brief introduction, place the selected projects higher, then continue with detailed background and the remaining profile sections. | [PNG](https://github.com/islamkhanx/swe-personal-website/blob/19ba94a7ee6dc241a7f0bbab739d09ce3da970cb/docs/wireframes/profile-work-first.png) · [SVG](https://github.com/islamkhanx/swe-personal-website/blob/19ba94a7ee6dc241a7f0bbab739d09ce3da970cb/docs/wireframes/profile-work-first.svg) |

In [EX-05](design-dialogue-2026-12-06.md#ex-05), the owner selected **“B · Brief introduction, projects higher”**. [Commit edfde97b3ade0278416998f8201d0b2f61663a53](https://github.com/islamkhanx/swe-personal-website/commit/edfde97b3ade0278416998f8201d0b2f61663a53) recorded D-16 and propagated that hierarchy into the requirements and TC-15.

**Disposition:** B selected; A retained as an unselected alternative. This records an owner choice different from the assistant’s recommendation. It is not a rejected code-review finding. Styling, factual copy and final assets were still open at this stage.

## VI-02 · Warm background and large visual panels

**Artifact commit:** [2957cc4b30c9b2907b213a510d613a33f32f68a5](https://github.com/islamkhanx/swe-personal-website/commit/2957cc4b30c9b2907b213a510d613a33f32f68a5)

**Immutable artifacts:** [Desktop/mobile PNG](https://github.com/islamkhanx/swe-personal-website/blob/2957cc4b30c9b2907b213a510d613a33f32f68a5/docs/wireframes/profile-work-first-styled.png) · [Editable SVG](https://github.com/islamkhanx/swe-personal-website/blob/2957cc4b30c9b2907b213a510d613a33f32f68a5/docs/wireframes/profile-work-first-styled.svg)

In [EX-06](design-dialogue-2026-12-06.md#ex-06), the owner chose **“Warm off-white — recommended”** and **“Large visual panels — prominent imagery, minimal text”**. The assistant had recommended product-preview cards; the owner chose the larger visual-panel treatment instead.

The resulting draft kept B’s order and added a warm off-white base, olive actions and two prominent illustrated project previews. Titles and actions remained outside the images. Desktop and mobile versions used sample profile text and labelled concept imagery. D-17 recorded the background choice; D-18 recorded the large project panels.

The review checked the colour pairs and whether important titles/actions remained distinct from the artwork. It also identified a mismatch that the subsequent redesign addressed: decorative app-window imagery and pastel framing did not express the more structured software interface the owner wanted. A storyboard illustration resembling a full video timeline could suggest functionality outside the first release.

**Disposition:** the warm treatment was an owner-selected exploration at this checkpoint and was later superseded by VI-03. The large project modules and work-first hierarchy continued. Do not describe the warm choice as having been rejected before the later feedback.

### Navigation clarification between VI-02 and VI-03

In [EX-07](design-dialogue-2026-12-06.md#ex-07), the owner asked about the distinction between projects and tools. The assistant explained the public project/detail/demo page versus the interactive application, and recommended a simpler primary navigation with **View project** and **Open app** actions.

**Profile / Projects / Contact** was the assistant’s navigation recommendation, applied in the requested redo as D-20. It is not quoted as a direct owner command. Separate public project pages and authenticated application routes remain part of the design.

## VI-03 · Structured graphite interface

**Artifact commit:** [5bf6439c780a1cbf24770cce6dca53416689df66](https://github.com/islamkhanx/swe-personal-website/commit/5bf6439c780a1cbf24770cce6dca53416689df66)

**Immutable artifacts:** [Desktop/mobile PNG](https://github.com/islamkhanx/swe-personal-website/blob/5bf6439c780a1cbf24770cce6dca53416689df66/docs/wireframes/profile-work-first-terminal.png) · [Editable SVG](https://github.com/islamkhanx/swe-personal-website/blob/5bf6439c780a1cbf24770cce6dca53416689df66/docs/wireframes/profile-work-first-terminal.svg) · [Visual-system snapshot](https://github.com/islamkhanx/swe-personal-website/blob/5bf6439c780a1cbf24770cce6dca53416689df66/docs/visual-system.md)

In [EX-08](design-dialogue-2026-12-06.md#ex-08), the owner requested:

> Redo please. The ui must look like palantir / Bloomberg and be as tasteful as linear

D-19 replaced the warm illustrated treatment with a concrete interpretation of that brief: graphite surfaces, restrained amber, aligned interface panes, readable text and quieter navigation. Official reference pages informed the design principles; the mockup geometry was independently authored. Source references and the interpretation are recorded in the [visual system](../visual-system.md#references-and-interpretation).

The revision:

- Preserved the brief introduction, both prominent projects and the rest of the single long owner profile.
- Replaced decorative floating app-window artwork with interface compositions: storyboard scene list/content/preview, and interview dialogue/voice/assessment.
- Used **Profile / Projects / Contact**, **View project** and **Open app**, following the earlier navigation recommendation.
- Kept preview text generic and labelled **Interface concept**; it introduced no fake live metrics, product usage counts, performance scores or claimed running services.
- Removed decorative outer section numbering during design review, while retaining meaningful storyboard scene identifiers.
- Preserved Google-only Clerk sign-in, private saved work and the exclusion of the profile from MCP. No trading dashboard, member-profile system or full video editor was added.

In [EX-09](design-dialogue-2026-12-06.md#ex-09), the owner responded:

> Nice push also dialogue and iteration in this conversation to respective evidence docs

**Disposition:** positive feedback on the current visual direction and an explicit instruction to push and preserve the conversation/iteration evidence. This is not teacher approval, approval of placeholder biography, or confirmation that the website and services work.

## Design checks actually performed

These checks concern the design artifacts and documentation. They do not mark any hosted acceptance test as passed. The current PNG is a combined design board, not a browser viewport or an image of a deployed website.

| Check | Observed result | Limit of the evidence |
| --- | --- | --- |
| Rendered desktop and mobile compositions | The graphite PNG was opened and visually inspected. Both compositions show a brief introduction, both project modules before background, and separate View project/Open app actions. The mobile composition simplifies the panes. | Inspection of a static rendered artifact does not verify browser responsiveness, navigation, keyboard operation or touch behaviour. |
| PNG output | The current graphite preview is **1760 × 3010 pixels**. Its editable SVG is retained alongside it. | Image dimensions establish the artifact size, not supported device dimensions or application rendering quality. |
| Primary text contrast | `#ECEEF2` calculates at **14.72–16.64:1** against `#171C24`, `#11151B` and `#0C0E11`. | Solid-colour math does not test every rendered control, font, image background or browser state. |
| Secondary text contrast | `#A2A9B4` calculates at **7.22–8.16:1** against the same three surfaces. | Actual typography, resizing and all translated layouts still need implementation checks. |
| Amber actions | Dark `#0C0E11` on amber `#EEA547` calculates at **9.30:1**. Light `#ECEEF2` on amber calculates at only **1.79:1**, so the design specifies dark labels. | A correct token pair does not prove that every implemented action uses it or has a visible focus state. |
| Structural borders | `#2B313B` calculates at **1.31–1.48:1** against the three surfaces. It is specified for decorative grouping, not as the only essential control boundary or focus indicator. | Essential control boundaries and focus remain runtime accessibility checks. |
| Local font sample | The local **DejaVu Sans** character map contained all glyphs in `English Қазақша Русский Әә Ғғ Ққ Ңң Өө Ұұ Үү Һһ Іі`; no sampled glyph was missing. | This is a limited local character-map check. It does not validate production font delivery, every character, browser shaping, translation accuracy or all three-language layouts. |
| Scope and traceability review | Documentation and preview labels were reviewed for stale active warm-theme requirements, a separate Tools menu, profile MCP/CRUD, fabricated metrics and out-of-scope video export. Current records retain **19 FR, 10 NFR, 8 US, 19 AC and 26 unique TC IDs**; every AC maps to a test. | This is a document/design consistency check. All 26 registered tests remain **Planned**. |

Contrast was calculated from sRGB relative luminance using `(lighter + 0.05) / (darker + 0.05)`. The [visual-system review checklist](../visual-system.md#review-checklist) maps future implementation checks to existing TC-01/02, TC-15, TC-17, TC-19, TC-20 and TC-23 rather than creating new test IDs for the styling revision.

## Design suggestion dispositions

This ledger records design feedback. It is separate from the coursework’s required AI code-review findings and must not be counted as completed code-review evidence.

| Suggestion or interpretation | Disposition and reason | Evidence |
| --- | --- | --- |
| Introduction-first A recommended by the assistant | **Unselected alternative.** The owner preferred B’s brief introduction and higher project showcase. | [EX-05](design-dialogue-2026-12-06.md#ex-05), VI-01 |
| Product-preview cards recommended by the assistant | **Not adopted.** The owner chose larger visual panels with prominent imagery and minimal text. | [EX-06](design-dialogue-2026-12-06.md#ex-06), VI-02 |
| Warm off-white visual treatment | **Selected, then superseded.** It was the accepted exploration before the later Palantir/Bloomberg/Linear redesign request. | [EX-06](design-dialogue-2026-12-06.md#ex-06), [EX-08](design-dialogue-2026-12-06.md#ex-08) |
| Generic profile management or profile MCP possibilities | **Removed by scope clarification.** The owner has one fixed authored profile and needs no profile MCP interface. | [EX-04](design-dialogue-2026-12-06.md#ex-04) |
| Shared project navigation with View project/Open app | **Applied as an assistant recommendation in the redo.** It distinguishes public explanation/demo from the authenticated application without a separate Tools menu. | [EX-07](design-dialogue-2026-12-06.md#ex-07), VI-03 |
| Light labels on amber or pale borders as the only control boundary | **Excluded by the design check.** The calculated contrast supports dark amber-button labels and a separate treatment for required boundaries/focus. | Contrast rows above; visual-system tokens |
| Graphite interface compositions | **Positive owner feedback.** The owner asked to push and preserve the dialogue/iteration evidence. Content and runtime approval were not inferred. | [EX-09](design-dialogue-2026-12-06.md#ex-09), VI-03 |

## Pending evidence and review boundaries

| Item | Current status |
| --- | --- |
| Complete original AI-response archive and final AI-evidence PDF | **Pending.** The sibling dialogue file preserves exact available owner wording and labelled assistant summaries. These documents are not a complete verbatim export of every assistant response. |
| Exact initial website implementation prompt and first usable implementation output | **Pending.** The recorded design-start prompt and SVG/PNG outputs are design evidence; they are not relabelled as the first website build. |
| Verified AI code review, including accepted/corrected/rejected findings | **Pending.** No design choice or static document audit is substituted for review of application code. |
| Runtime acceptance and independent manual testing | **Pending.** The 26 tests remain Planned. No Clerk/MCP authentication, account isolation, queue recovery, audio deletion, service timing or multilingual workflow is recorded as passing here. |
| Teacher checkpoint feedback and resulting changes | **Not yet recorded.** The two iterations are completed and owner-confirmed. Record actual teacher feedback and its resulting changes separately from owner feedback and assistant critique. |
| Final publication content and assets | **Pending.** Placeholder biography and interface concepts do not authorize publishing private facts or imply actual product screenshots. |
| Deployed release, tag/archive, launch evidence and reflection | **Pending.** Versioned design commits and this documentation push do not constitute a deployed website release. |

The [evidence index](README.md) tracks the remaining submission material. The design record preserves both the chosen direction and the alternatives that explain how it changed.
