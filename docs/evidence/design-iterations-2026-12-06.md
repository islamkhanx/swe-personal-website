# Design, content and implementation iterations · 6 December 2026

**SWE Personal Website · ISL-7, ISL-10, ISL-11, ISL-12 and ISL-13 · Almaty date**

[Evidence index](README.md) · [Dialogue record](design-dialogue-2026-12-06.md) · [Current design](../design.md) · [Visual system](../visual-system.md) · [Acceptance register](../acceptance-tests.md)

The owner confirmed two completed product, requirements and design iterations. The second includes three visual revisions, two T2 content passes and the implementations of [video generation](#video-generation-iteration), [voice interviews](#voice-interview-iteration) and [personal profile and contact](#personal-info-contact-iteration). Each entry links the change to its evidence.

The [Render deployment history](#render-deployment-iteration) follows those three features from local testing to the hosted release.

VI-03 records the selected graphite interface. CI-01 and CI-02 record the owner's work and education copy in three languages. VG-I-01 through VG-I-04 follow the storyboard from the first voice tests through local verification.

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

## T2 content refinement within I-02

The conversation continued from design into the required content inventory, privacy classifications, source/rights register and ethical assessment. [EX-11–14](design-dialogue-2026-12-06.md#ex-11) cover the work pass; [EX-15–19](design-dialogue-2026-12-06.md#ex-15) cover the education pass and publication; [EX-20](design-dialogue-2026-12-06.md#ex-20) requests this evidence update. These are content refinements within the established second product iteration. Authored text, structured data and documentation figures do not establish a usable website build, a deployed feature or another completed teacher checkpoint.

The stages in each pass were preparation from supplied sources, review and correction, authorized publication, and evidence capture. The two content commits below are the output evidence. Exact available dialogue and attributed summaries are retained in the sibling dialogue record; unavailable earlier assistant wording is not reconstructed as a quotation.

<a id="ci-01"></a>

### CI-01 · Work and professional training

**Content commit:** [8a7956c6cdc3d92a4c62035b8a5745694eca9e54](https://github.com/islamkhanx/swe-personal-website/commit/8a7956c6cdc3d92a4c62035b8a5745694eca9e54)

**Inputs:** [EX-11](design-dialogue-2026-12-06.md#ex-11), the owner's T2 request, Kaspi.kz career screenshot, initial achievements and Avito trainee account; [EX-12](design-dialogue-2026-12-06.md#ex-12), the start-date correction; [EX-13](design-dialogue-2026-12-06.md#ex-13), responsibilities and results for the four later Kaspi roles; and [EX-14](design-dialogue-2026-12-06.md#ex-14), metric clarification and the recorded work-content outcome.

The initial written account used March 2024 for the first Kaspi role, while the screenshot used April. The owner resolved that discrepancy:

> April 2024 — use the screenshot

The draft then incorporated the supplied Junior review-moderation scope, Middle call-centre NLP work, Senior leadership and technical work, and Team Lead process/throughput outcomes. The formal role dates continued to follow the screenshot; Senior mentoring responsibilities did not move the formal Team Lead start earlier. Avito remained professional training, with training-project evaluations and a planned A/B experiment rather than an invented production or execution claim.

The owner clarified **“Relative growth of 15–25%”** and **“FTE - full time equivalent”**. The copy therefore preserves relative automation growth and describes FTE as equivalent capacity. The abbreviation clarification alone does not confirm the ambiguous larger total, an evaluation window or a conversion method. The larger total was omitted; no layoffs or personnel outcomes were inferred from either FTE capacity or the separate dedicated-DA allocation.

| Versioned artifact | Purpose |
| --- | --- |
| [Structured work content](https://github.com/islamkhanx/swe-personal-website/blob/8a7956c6cdc3d92a4c62035b8a5745694eca9e54/content/profile/work.json) | Stable content/source IDs and equivalent Kazakh, Russian and English fields for five Kaspi roles and Avito training. |
| [Readable three-language work copy](https://github.com/islamkhanx/swe-personal-website/blob/8a7956c6cdc3d92a4c62035b8a5745694eca9e54/docs/content/work-experience.md) | Editorial review of the authored profile text and contextualized metrics. |
| [Work-stage inventory and source/rights register](https://github.com/islamkhanx/swe-personal-website/blob/8a7956c6cdc3d92a4c62035b8a5745694eca9e54/docs/content-inventory.md) | Public/private/omitted classifications, first-party sources, permission limits and remaining site topics. |
| [Work-stage privacy and ethical assessment](https://github.com/islamkhanx/swe-personal-website/blob/8a7956c6cdc3d92a4c62035b8a5745694eca9e54/docs/privacy-and-ethics.md) | Oversharing, copyright, fabricated claims, AI translation bias, account security, metric context and access boundaries. |

**Recorded verification:** the work-pass evidence reports **28 public work items, 32 complete localized fields, five Kaspi roles with 14 highlights, and six Avito project descriptions**. It records agreement between structured/readable copy, the corrected timeline, metric associations, source references and document links. These are historical results preserved from that content pass; this evidence edit does not present them as newly rerun checks. The source screenshot and employer artwork were not public assets.

**Disposition:** the work draft was prepared and published. The source is the owner's career account, not independent employer or performance verification. Exact translation review and the remaining personal sections stayed open; no hosted acceptance test was marked passed.

<a id="ci-02"></a>

### CI-02 · Education, PP2 anecdote and GPA/work comparison

**Content commit:** [5a0abef5d4de3d80e228e7d3578274cce77191c6](https://github.com/islamkhanx/swe-personal-website/commit/5a0abef5d4de3d80e228e7d3578274cce77191c6)

**Inputs:** [EX-15](design-dialogue-2026-12-06.md#ex-15), the owner's academic-record recording, first-three-years ISE/Data Science account, requested PP2 humour and GPA/work comparison; and [EX-16](design-dialogue-2026-12-06.md#ex-16), the explicit confirmations **“Yes — from autumn 2024”** and **“Final semester result”**. The resulting content records the move to SITE / Information Systems from autumn 2024 and includes Spring 2025–2026's displayed 0.00 as final. The current Fall 2026 result remains unreported.

#### Preparation and evidence review

[EX-17](design-dialogue-2026-12-06.md#ex-17) records the inspection, multilingual copy and analytical/editorial corrections:

- The Fall 2023 semester value was corrected to **3.59** after checking the displayed semester total. The earlier 3.50 reading was not retained as the final value.
- PP2 appears in Spring 2025 and Fall 2025. The final-grade columns for those two entries are outside the visible part of the recording, so the **two Fs remain owner-reported**. The “rumour” line identifies the owner as its source; it does not invent external gossip.
- Three selected subjects have supported course-to-final-result pairing: **Introductory Calculus II, Introductory Statistics II and Principles of Macroeconomics**, all in Spring of academic year 2021–2022. The public copy reports completion without the individual marks. Broader listed coursework is described as studied, not automatically passed.
- The school history uses a neutral transition. Neither formal expulsion, its administrative reason, a degree award nor earned-credit totals were inferred from the recording or the owner's colloquial wording.
- Ten final semester values are included; the unreported Fall 2026 value is preserved as missing. The five-term unweighted means are **3.616** before the Kaspi joining semester and **1.226** from that semester, a difference of **−2.390 GPA points**. The separately displayed cumulative GPA is **2.60**.
- The comparison begins its later group with Spring 2024, which includes months before the April employment start. Avito training, the school/programme transition and changing course/retake context overlap the chronology. The output describes a dated pattern and does not estimate a causal effect of employment or a relationship with unmeasured work hours.
- Review corrected “the first adjacent decline” to **“the decline across the joining-semester boundary”**: the full series also contains the earlier 4.00 → 3.33 decline. Kazakh figure labels were clarified to explicitly mean starting work at Kaspi.kz. Privacy wording was corrected to distinguish the three supported completions from completion inferred merely from course listings.

| Versioned artifact | Purpose |
| --- | --- |
| [Structured education content](https://github.com/islamkhanx/swe-personal-website/blob/5a0abef5d4de3d80e228e7d3578274cce77191c6/content/profile/education.json) | Stable public content IDs, source mappings, all three locales, final/missing result status, method and recorded publication approval. |
| [Readable education copy and calculations](https://github.com/islamkhanx/swe-personal-website/blob/5a0abef5d4de3d80e228e7d3578274cce77191c6/docs/content/education.md) | The academic narrative, PP2 anecdote, subject descriptions, complete term tables and analytical limits. |
| [Selected GPA CSV](https://github.com/islamkhanx/swe-personal-website/blob/5a0abef5d4de3d80e228e7d3578274cce77191c6/docs/content/education-gpa.csv) | Reusable selected data, retaining the unreported term as an empty GPA value. |
| English figure: [PNG](https://github.com/islamkhanx/swe-personal-website/blob/5a0abef5d4de3d80e228e7d3578274cce77191c6/docs/content/education-gpa.png) · [SVG](https://github.com/islamkhanx/swe-personal-website/blob/5a0abef5d4de3d80e228e7d3578274cce77191c6/docs/content/education-gpa.svg) | Original chart of semester values and descriptive group means, with interpretation and career context. |
| Russian figure: [PNG](https://github.com/islamkhanx/swe-personal-website/blob/5a0abef5d4de3d80e228e7d3578274cce77191c6/docs/content/education-gpa-ru.png) · [SVG](https://github.com/islamkhanx/swe-personal-website/blob/5a0abef5d4de3d80e228e7d3578274cce77191c6/docs/content/education-gpa-ru.svg) | Equivalent Russian figure labels and qualifications. |
| Kazakh figure: [PNG](https://github.com/islamkhanx/swe-personal-website/blob/5a0abef5d4de3d80e228e7d3578274cce77191c6/docs/content/education-gpa-kk.png) · [SVG](https://github.com/islamkhanx/swe-personal-website/blob/5a0abef5d4de3d80e228e7d3578274cce77191c6/docs/content/education-gpa-kk.svg) | Equivalent Kazakh figure labels and qualifications. |
| [Figure/CSV generator](https://github.com/islamkhanx/swe-personal-website/blob/5a0abef5d4de3d80e228e7d3578274cce77191c6/scripts/render-education-gpa.py) | Reproduces the documentation outputs from the selected structured data without reading the private recording or frames. |
| [Expanded inventory and permissions](https://github.com/islamkhanx/swe-personal-website/blob/5a0abef5d4de3d80e228e7d3578274cce77191c6/docs/content-inventory.md) · [Expanded risk assessment](https://github.com/islamkhanx/swe-personal-website/blob/5a0abef5d4de3d80e228e7d3578274cce77191c6/docs/privacy-and-ethics.md) | Work and education source/rights records, the explicit disclosure decision, private-source boundary and ethical risks. |

The figures use newly drawn chart elements and translated text; they do not reproduce the university interface or employer artwork. The rights register records the rendering font and its upstream license. The recording, extracted frames, full transcript, private identifiers and unselected marks remain outside the published package.

#### Publication review and explicit destination approval

During [EX-18](design-dialogue-2026-12-06.md#ex-18), automatic approval review blocked a chart upload because it required explicit permission for the transcript-derived grade payload and the identified public repository. One English chart upload had already succeeded, but no content commit or main-branch update had been created. The assistant reported the blocker and asked about publishing the prepared education copy, ten semester GPAs, cumulative GPA, PP2 anecdote and derived charts/CSV to **islamkhanx/swe-personal-website**, with the raw recording, full transcript and student/account identifiers excluded.

The owner answered:

> Yes, publish the selected education content to that public repository

That explicit destination and payload approval is **SRC-EDU-07**. Publication then proceeded to the education commit above. This sequence records an observed approval constraint and its resolution; it does not imply that the original course brief changed. The brief excludes grades from public output, and **no teacher waiver is recorded**. Owner publication consent and assessment compliance remain distinct.

#### Content and publication checks actually performed

| Check | Recorded result | Limit of the evidence |
| --- | --- | --- |
| Structured education coverage | **12 unique public education IDs and 46 complete localized fields**. Source references were reconciled with the inventory. | Locale completeness does not establish owner approval of every translation or independent verification of the biography. |
| Academic evidence and result status | **10 final terms, one unreported term and three selected completed subjects**. The confirmed zero and missing value were kept distinct. | The recording was inspected for selected facts; this does not certify the full academic record or independently verify the two PP2 Fs. |
| Copy, data and calculations | Targeted checks found agreement between JSON and readable copy, the CSV values, source references and exact means/difference. | The arithmetic is descriptive and unweighted. It does not recompute official cumulative GPA or establish causation. |
| Chart generation and review | The generator executed and produced **six PNG/SVG files** across three languages. Figure layouts were visually reviewed; selected data and interpretation remained consistent with the source content. | These are documentation figures, not browser rendering, accessibility or deployed multilingual-workflow tests. |
| Document references | **111 relative document links** were checked against local files and the known repository tree, with no unresolved targets. | This is the recorded content-pass link check; it is not a claim that every external site or future release link was tested. |
| Commit integrity and publication | The prepared **16-file** change matched the candidate Git blob hashes; no unplanned existing-file changes were found. Main was verified at `5a0abef5d4de3d80e228e7d3578274cce77191c6` at publication. | This establishes the published revision at that time, not a deployment, current future branch head or application test result. |

[EX-19](design-dialogue-2026-12-06.md#ex-19) records the assistant's completion report and the GitHub/Linear handoff. ISL-7 remained **In Progress** and ISL-13 **Backlog**. The education inputs extended existing TC-11, TC-20 and TC-23; **all 26 runtime checks remained Planned**.

**Disposition:** the selected education content and supporting documentation were prepared and published under the explicit repository approval. Exact owner language review, the course-brief conflict, other personal sections and website integration remain open.

### Content decision ledger

This ledger records owner content choices, factual corrections and editorial omissions. It is separate from the coursework's required AI application-code review. An editorial omission is not relabelled as an owner-rejected AI recommendation, and a content check is not counted as an executed runtime test.

| Decision or interpretation | Disposition and reason | Evidence |
| --- | --- | --- |
| First Kaspi start month | **Accepted owner correction:** April replaces March. | [EX-12](design-dialogue-2026-12-06.md#ex-12), CI-01 |
| Later-role responsibilities and training context | **Applied owner content:** keep role chronology, collaborative contribution and Avito trainee/evaluation context. | [EX-13](design-dialogue-2026-12-06.md#ex-13), CI-01 |
| Automation and capacity terminology | **Accepted clarification:** relative growth and FTE capacity. The larger total and unsupported personnel implications are **omitted**. | [EX-14](design-dialogue-2026-12-06.md#ex-14), work inventory |
| School transition and final zero | **Accepted owner clarification:** autumn 2024 and the final Spring 2026 result. The current unreported semester remains missing. | [EX-16](design-dialogue-2026-12-06.md#ex-16), CI-02 |
| Fall 2023 GPA | **Corrected from source inspection:** 3.59 replaces the initial 3.50 reading. | [EX-17](design-dialogue-2026-12-06.md#ex-17), education data |
| PP2 rumour wording | **Applied requested humour:** first-person self-deprecation. The evidence record retains owner-reported grades and visible repeated listings. | [EX-15](design-dialogue-2026-12-06.md#ex-15), [EX-17](design-dialogue-2026-12-06.md#ex-17) |
| Grade decline described as caused by employment | **Omitted unsupported inference:** retain the dated comparison, method and relevant overlapping context. | [EX-17](design-dialogue-2026-12-06.md#ex-17), education calculation/interpretation |
| “First adjacent decline” and ambiguous Kazakh joining label | **Corrected by editorial review:** identify the joining-semester boundary and explicitly refer to starting employment. | [EX-17](design-dialogue-2026-12-06.md#ex-17), education copy/figure generator |
| Formal expulsion, degree award or all listed courses treated as passed | **Omitted unsupported claims:** publish the supported chronology and the three specifically evidenced completions. | [EX-17](design-dialogue-2026-12-06.md#ex-17), education source limits |
| Public repository destination for the selected grade package | **Explicitly approved by the owner** after the automatic-review block; approval excludes raw personal documents and identifiers. | [EX-18](design-dialogue-2026-12-06.md#ex-18), SRC-EDU-07 |

### Evidence capture and latest feedback

After the education completion report, the owner said in [EX-20](design-dialogue-2026-12-06.md#ex-20):

> Nice push also dialogue and iteration in this conversation to respective evidence docs

This is positive feedback on the delivered content package and an explicit instruction to archive this conversation and its refinements. It is not blanket sign-off of every exact translation, teacher approval, a grade-publication waiver or a runtime-test result. The evidence update preserves the existing I-01/I-02 and VI-01–03 history and adds CI-01/CI-02 with their actual content commits. The archival commit is identifiable through [this file's history](https://github.com/islamkhanx/swe-personal-website/commits/main/docs/evidence/design-iterations-2026-12-06.md); no future commit identifier is invented here.

<a id="video-generation-iteration"></a>

## ISL-11 · Video generation implementation within I-02

The owner asked for a lightweight OpenAI implementation, separate frontend, backend and documentation, and voice tests first. The project requirement ends when a creator can preview a saved scene. Three scenes with an editable title, visual direction, narration and duration were implementation decisions. [Owner dialogue](design-dialogue-2026-12-06.md#video-generation-dialogue) · [ISL-11](https://linear.app/islamkhanx/issue/ISL-11) · [Feature boundaries](../video-generation/README.md)

| Refinement | What changed | What was observed |
| --- | --- | --- |
| VG-I-01 · Write voice tests before storyboard code | Added independent tests against the voice service's public routes and signed-out API. The voice workstream could keep developing its own frontend and backend. | The local tests-first commit was `730a907`. The voice workstream published the same test file before the storyboard code reached GitHub. The reusable suite covers navigation, languages, mobile widths, keyboard access, browser coverage, validation, errors and a hosted smoke check. [Original test file on GitHub](https://github.com/islamkhanx/swe-personal-website/blob/8fc8afde7055f88ab008c74f7278067e504306e9/tests/voice-interview/test_public_contract.py) · [Executed voice cases](../video-generation/traceability.md#voice-case-register) |
| VG-I-02 · Deliver a usable scene preview | A server-side OpenAI Responses call generates three scenes from one note. Vue previews edits locally, and FastAPI saves them for the signed-in creator. The public example uses the approved fictional library reservation. | In all three languages, the fixture-backed flow generated a storyboard, showed an edited scene, and reopened the saved change. Changing the interface language kept the scene language and board ID. [Implementation commit](https://github.com/islamkhanx/swe-personal-website/commit/e1f030f784ce4469aa30c68bfc9f65ecfc8091b1) · [First usable output](../video-generation/first-usable-output.png) |
| VG-I-03 · Recover the same submission after an interruption | The first Retry action refreshed history after a lost creation response. It now resends the original submission ID, including after a reload. The worker gives replacement attempts a new token, and the editor checks the saved revision on each write. | Dropping the first response produced one job and one board. Killing a worker during a fixture provider request produced two provider attempts and one saved result. A stale edit returned HTTP 409 and preserved the newer edit. [SB-07, SB-20 and SB-25](../video-generation/traceability.md#storyboard-case-register) |
| VG-I-04 · Retest language links, speech and browser behavior | A voice accessibility scan flagged three language links. The voice workstream included their visible language codes in the accessible names. Its first Russian speech sample missed “фильтр” and the workstream revised that synthetic recording. | The accessibility retest and the three-language speech-to-feedback checks passed. The storyboard passed its accessibility scan and a native Safari scene-selection check. The Firefox and WebKit test processes aborted before page load, and the headless voice room did not reach microphone capture or reconnect. [Voice observations](../video-generation/traceability.md#voice-case-register) · [Storyboard observations](../video-generation/traceability.md#storyboard-case-register) |

The clean-checkout report contains 57 automated cases. Storyboard had 33 passes and four skips. The public voice suite had 17 passes, two runner-startup failures and one skip. Three live OpenAI language samples awaited a configured key. The other two skips were the hosted smoke checks the owner deferred. The matrix also records the six local portfolio-to-project navigation checks and the voice service tests. The voice workstream tracks subsequent browser and recognition runs in its own matrix. [JUnit results](../video-generation/local-test-results.xml) · [19-criterion traceability matrix](../video-generation/traceability.md) · [Subsequent voice results](../voice-interview/traceability.md) · [Owner's deployment decision](design-dialogue-2026-12-06.md#vg-ex-02)

At publication, the shared voice test file gained both the voice workstream's hosted revision check and VC-13 for the second Chromium build. A local rerun against the merged file passed 16 cases, including VC-13. The signed-account form check and hosted smoke skipped because their inputs were absent. The two browser-launch cases were excluded from this targeted rerun. [Shared public tests](../../tests/voice-interview/test_public_contract.py)

<a id="voice-interview-iteration"></a>

## ISL-12 · Voice interview implementation within I-02

The owner assigned the interview to its own workstream so the portfolio, storyboard and site shell could proceed concurrently. The owner chose local testing and authorized publication to the shared GitHub repository. The following refinements belong to the existing project iteration I-02. [Voice dialogue](design-dialogue-2026-12-06.md#voice-interview-dialogue)

| Refinement | Decision or defect | Change and observed result |
| --- | --- | --- |
| VOICE-I-01 · Agree the integration points | Other workstreams needed stable routes and file ownership before coding started. | Published the Vue routes, FastAPI contract, database ownership and matrix covering AC-01 through AC-19. [Contract at the first commit](https://github.com/islamkhanx/swe-personal-website/blob/4efec294e3a880abffd29d1ef7a945d349b751b3/docs/voice-interview/README.md) |
| VOICE-I-02 · Deliver the first usable interview | A visitor needed to see an example, then practise and reopen their own saved work. | The first working version included a localized public demo, a private room with two spoken questions, answer-linked coaching and saved history. The storyboard workstream's independent public-route checks shipped with it. [First implementation and tests](https://github.com/islamkhanx/swe-personal-website/commit/8fc8afde7055f88ab008c74f7278067e504306e9) |
| VOICE-I-03 · Restore capture and improve recognition | Chromium could stall while loading its audio worklet. The initial recognizer lost details in a Kazakh answer. Accessibility checks also exposed a mismatch between visible language abbreviations and their accessible names. | Added an in-memory recording fallback, selected a Kazakh recognizer that retained the city and duration in the test answer, and included the visible abbreviation in each language control's accessible name. Repeat axe scans found zero violations on the tested screens. [Capture and speech fix](https://github.com/islamkhanx/swe-personal-website/commit/f5be58a5c803f2dad4498ed4461d88b125bebd70) · [Recorded defects and checks](../voice-interview/test-results.md#defects-found-during-execution) |
| VOICE-I-04 · Measure the wait between turns | With Whisper, the first English CPU sample took 18.87 s from the end of speech to the next audible question. An earlier Russian speech sample lost the technical term «фильтр». | Switched English to Vosk and kept Whisper for Russian. A full browser interview in each language measured 2.16 s in English, 2.43 s in Kazakh and 11.12 s in Russian against the 3 s reference. All three final assessments appeared within 10 s. The timings cover one scripted interview per language. [Tested revision](https://github.com/islamkhanx/swe-personal-website/commit/434f7fd1190fcd0d8556df3fec19cb827539dfff) · [Measurements](../voice-interview/test-results.md#browser-response-times) |
| VOICE-I-05 · Reconcile the final results | The shared public test suite gained a second Chromium build while the workstreams were merging their evidence. | The Russian demo and its practice link passed on Chromium 151. This raised the local total from 37 to 38 automated passes. The published matrix links each acceptance criterion to its site test, available local evidence and hosted status. [Published results](https://github.com/islamkhanx/swe-personal-website/commit/de0dd3f711483b090ec91ba0b991c11151aad9d7) · [Per-case results](../voice-interview/local-results.csv) |

The voice run used synthetic microphone input and real recognizers. It recovered a committed answer exactly once after a lost response and browser refresh. The crash check found zero application audio files after a worker was killed during transcription. Native Safari separately opened the Kazakh demo and followed its practice link. Firefox, physical-microphone quality and live Google sign-in still need verification. The owner deferred the Render smoke test VC-12. [Voice test report](../voice-interview/test-results.md) · [Acceptance matrix](../voice-interview/traceability.md) · [Owner's deployment decision](design-dialogue-2026-12-06.md#voice-ex-02)

<a id="personal-info-contact-iteration"></a>

## ISL-13 · Personal profile and contact implementation within I-02

These five refinements belong to the existing second project iteration. The owner set the public content, reader copy and deployment scope. Local checks supplied the implementation findings. [Owner dialogue](design-dialogue-2026-12-06.md#personal-info-contact-dialogue) · [ISL-13](https://linear.app/islamkhanx/issue/ISL-13)

| Refinement | What prompted the change | Implementation and observed result |
| --- | --- | --- |
| PC-I-01 · Write the acceptance tests first | The owner requested at least 12 cases and a result for every site criterion before implementation. | The first commit added browser and API contracts and mapped AC-01 through AC-19. The API tests initially failed to import the missing feature module, and the browser suite could not start the missing site. The pass counts exclude both attempts. [Test-first commit](https://github.com/islamkhanx/swe-personal-website/commit/499acb47c2d4fa443aefb737a979475ec41f4c6a) · [Initial run][pc-first-run] |
| PC-I-02 · Build the public pages and project links | The owner chose GitHub for contact, running and swimming for interests, and the selected GPA chart, table and PP2 anecdote for the website. | Dedicated Vue and FastAPI modules serve profile, projects, contact and privacy in Kazakh, Russian and English. The chart has a localized alternative and a term table. All 12 localized demo and app links returned HTTP 200 with both peer services running. [Implementation commit](https://github.com/islamkhanx/swe-personal-website/commit/d01ea7d22b805b6ea6d00d9f170da7675bc774b3) · [First desktop and mobile views][pc-first-views] · [Walkthrough results][pc-run] |
| PC-I-03 · Keep the reader sections empty | The owner supplied no signed-in copy and chose to leave additional background and future plans empty. | The read-only profile endpoint returns empty fields to an authenticated reader by default. Guest requests returned HTTP 401 with caching disabled. Two signed test identities received the same fictional copy when supplied. Browser tests covered retry and clearing the text on sign-out, including a late response. [Owner answer](design-dialogue-2026-12-06.md#pc-ex-05) · [AC-13 and reader cases][pc-matrix] |
| PC-I-04 · Repair keyboard navigation | Firefox did not consistently focus the main landmark when a keyboard user activated the skip link. | The client explicitly focuses and scrolls the main element. PC-07 passed in Chromium, Firefox and Safari after the fix. A manual Tab and Return check in Chromium reached the landmark. [Finding and retest][pc-fixes] |
| PC-I-05 · Correct the browser runner and verify the build | Headless browsers could not launch on the Mac. The replacement runner initially waited for a document load after a fragment change, and Safari sometimes reported its previous iframe width during resize. | The runner waits for the target fragment and measures the settled layout, accounting for the scrollbar gutter. PC-03 and PC-06 passed in all three installed browsers. Each measured 320, 768 and 1440 CSS pixels with text at 120%. [Final driver commit](https://github.com/islamkhanx/swe-personal-website/commit/4bb24539ec8146c6b4444a6fc75d10b9fabbd3a2) · [Recorded widths and case results][pc-browsers] |

**Local verification.** All 16 browser cases passed in each of Chromium 158, Firefox Nightly 141 and Safari 18.5. Ten API and rendered-content cases passed once, giving **26 distinct cases and 58 passing executions**. The matrix covers all 19 site acceptance criteria and identifies which belong to the other workstreams. [Matrix][pc-matrix] · [Clean build and test environment][pc-build]

**At the profile handoff** the owner deferred PC-22. It passed in the later Render release. Completing Google sign-in, independent usability review and the teacher’s decision about the coursework grade restriction remain open. [Original deployment decision](design-dialogue-2026-12-06.md#pc-ex-03) · [Hosted results](#render-release-checks) · [Education decision](design-dialogue-2026-12-06.md#pc-ex-04)

[pc-first-run]: https://github.com/islamkhanx/swe-personal-website/blob/4828e80a9577868e4666440d1deccbf47a5b324f/docs/personal-info-contact/evidence.md#decisions-and-first-run
[pc-first-views]: https://github.com/islamkhanx/swe-personal-website/blob/4828e80a9577868e4666440d1deccbf47a5b324f/docs/personal-info-contact/evidence.md#first-usable-profile-views
[pc-build]: https://github.com/islamkhanx/swe-personal-website/blob/4828e80a9577868e4666440d1deccbf47a5b324f/docs/personal-info-contact/evidence.md#tested-code-and-environment
[pc-run]: https://github.com/islamkhanx/swe-personal-website/blob/4828e80a9577868e4666440d1deccbf47a5b324f/docs/personal-info-contact/evidence.md#results
[pc-fixes]: https://github.com/islamkhanx/swe-personal-website/blob/4828e80a9577868e4666440d1deccbf47a5b324f/docs/personal-info-contact/evidence.md#findings-and-retests
[pc-matrix]: https://github.com/islamkhanx/swe-personal-website/blob/4828e80a9577868e4666440d1deccbf47a5b324f/docs/personal-info-contact/traceability.md
[pc-browsers]: https://github.com/islamkhanx/swe-personal-website/blob/4828e80a9577868e4666440d1deccbf47a5b324f/docs/personal-info-contact/evidence/browser-results.json

<a id="render-deployment-iteration"></a>

## ISL-10 · Deploy the integrated site to Render

The profile, storyboard and interview each had local test evidence. The owner asked for one hosted site with both tools, chose the free backend and database, then specified the existing Render project and GitHub push trigger. [Owner dialogue](design-dialogue-2026-12-06.md#render-deployment-dialogue) · [Release issue](https://linear.app/islamkhanx/issue/ISL-10) · [Deployment runbook](../deployment.md)

| Refinement | What changed | Evidence and result |
| --- | --- | --- |
| DEP-I-01 · Connect the three resources | A single static build serves the three Vue apps. One FastAPI service verifies Clerk sessions, transcribes speech with OpenAI and runs the storyboard worker. It reads its database connection from Render. | The approved plan provisioned the static site, the API and PostgreSQL 17. The API and database share Frankfurt’s private network. [Initial integration](https://github.com/islamkhanx/swe-personal-website/commit/7f807bcbc1a5c10e629bae0ff5027a88a3cfcfa2) |
| DEP-I-02 · Fix caching on private API errors | Authentication failures now return `Cache-Control: private, no-store` and `Vary: Authorization`. A shared regression test exercises the API, queue and speech adapter together. | With a disposable database, synthetic identities and provider fixtures, repeat submission returned the same storyboard, a second account could not open it, and the interview owner reopened the assessment. [Fix and regression test](https://github.com/islamkhanx/swe-personal-website/commit/cb6225ae310c095fd59aaa52760dcf031264998a) |
| DEP-I-03 · Set the project and push trigger | The Blueprint placed all three existing resources in the named project’s Production environment. The site and API both follow GitHub `main` on every commit. | All three Render resource records returned environment `evm-dcajap67bikc73cmmfi0`. The site and API subsequently deployed the same pushed revision. [Blueprint change](https://github.com/islamkhanx/swe-personal-website/commit/e88a49718103702758095d4da0ea272cc5524b5f) · [Project and resource IDs](../deployment.md#live-endpoints) |
| DEP-I-04 · Exercise the real OpenAI models | A one-time build check used the backend’s Render secret with one fictional storyboard note and three public question recordings. | Render build `dep-dcap9pvja79c73acdi7g` produced three scenes and nonempty English, Kazakh and Russian transcriptions. The one-time setting was cleared after the run. [Provider check](https://github.com/islamkhanx/swe-personal-website/commit/1bb15925ea103e8a5e39de4eecc3c5c5c722d4db) |
| DEP-I-05 · Make readiness depend on the database and worker | The health endpoint now checks the storyboard, interview session, turn and job tables. It also requires a running worker task and a database heartbeat less than 45 seconds old. | Both services deployed the revision from a GitHub push. The public API returned healthy for the same revision served by the static site. [Readiness change](https://github.com/islamkhanx/swe-personal-website/commit/40c10ab2baebd52445cdeb98423c911fdf75c13b) |

<a id="render-release-checks"></a>

### Checks on the released revision

On 6 December 2026, Render recorded the `new_commit` trigger and **Live** status for the static deploy `dep-dcapbhjtqb8s738bcbe0` and API deploy `dep-dcapbhjtqb8s738bcb70`. Both deployed `40c10ab2baebd52445cdeb98423c911fdf75c13b`. [GitHub commit](https://github.com/islamkhanx/swe-personal-website/commit/40c10ab2baebd52445cdeb98423c911fdf75c13b) · [Render project](https://dashboard.render.com/project/prj-dcajap67bikc73cmmfhg)

| Where the check ran | Observed result |
| --- | --- |
| Hosted site and API | 30 localized routes and deep links passed. Prompt audio loaded, private endpoints rejected guests, and CORS allowed the site origin. Readiness confirmed the database tables and worker heartbeat. [Repeatable release check](../../scripts/verify-deployment.py) |
| Hosted Chromium | PC-22 passed for profile, contact and privacy. SB-23 passed for the storyboard demo and sign-in entry. VC-12 passed for the voice demos and private boundary. Nine mobile pages passed language, heading and overflow checks at 390 × 844. [Profile test](../../tests/personal-info-contact/hosted.spec.mjs) · [Storyboard test](../../tests/video-generation/test_browser.py) · [Voice test](../../tests/voice-interview/test_public_contract.py) |
| Hosted sign-in | Clerk displayed Google as the sign-in provider. Completing OAuth with a real Google account and reopening private work in the hosted browser remain unverified. The authenticated save and reopen checks ran locally with test identities. [Integration test](../../tests/deployment/test_runtime.py) |

The free PostgreSQL instance expires on **5 January 2027 at 21:54 Almaty time**. The runbook records the database lifecycle and recovery procedure. [Deployment operations](../deployment.md#verify-and-recover)

<a id="delivery-closeout-iteration"></a>

## Delivery closeout within I-02

The owner first requested branch consolidation with the existing scope. Later messages corrected how delivered work was being counted and authorized the last service-design decisions. The following entries cover the nine original Linear issues. Iteration-two feature requests have their own tickets. [Full dialogue](design-dialogue-2026-12-06.md#delivery-closeout-dialogue)

| Change | Evidence available at that point | Result |
| --- | --- | --- |
| Consolidate the three feature implementations | GitHub `main` advanced from `d0c6395` to the existing profile/contact commit `0802948`. The storyboard and voice application files were already on the main branch. On the combined tree, all three frontend builds passed, along with 10 profile backend tests, two voice route/translation tests and one storyboard validation test. The local smoke run covered 12 localized portfolio pages, 12 links to the services and three guest API denials. | The three features could be tested together. The first board update still showed a deferred release. [Branch comparison](https://github.com/islamkhanx/swe-personal-website/compare/d0c639595404e7e06ef0590d449ffd177b7375a4...0802948b687014573846ec1a5ae515616b00e69c) · [Owner request](design-dialogue-2026-12-06.md#close-ex-01) |
| Verify the release and correct the requirements tickets | At `7eaf1d1`, the frontend manifest and API reported the same SHA. The release check passed 30 localized routes, question audio, Clerk configuration, CORS, guest API restrictions, worker and database readiness. The owner clarified that professor feedback belongs in the academic checkpoint record. | ISL-5 and ISL-6 closed on their delivered scope and requirements. The signed-in checks still needed evidence at this checkpoint. [Hosted procedure](https://github.com/islamkhanx/swe-personal-website/blob/7eaf1d134ec718e2d3e82231604178fec61b90a4/scripts/verify-deployment.py) · [Professor-review decision](design-dialogue-2026-12-06.md#close-ex-03) |
| Close the shipped portfolio and both tools | The owner’s hosted storyboard review showed sign-in, a generated three-scene board, a saved edit and the updated preview. The interview review showed a previously completed two-answer Kazakh session reopened with its feedback. The hosted portfolio check, PC-22, had passed. | ISL-11, ISL-12 and ISL-13 moved to Done. At that checkpoint five of nine original issues were complete. New feature requests stayed on the iteration-two backlog. [Storyboard review](https://github.com/islamkhanx/swe-personal-website/tree/6492dd0203026c399b95be76373677007368fc97/docs/video-generation/iteration-2-review) · [Interview review](https://github.com/islamkhanx/swe-personal-website/tree/4f10a4125032d9792fed4311c76dd0dc283259aa/docs/voice-interview/owner-review-2026-12-06) |
| Correct the QA and release definitions of done | The owner confirmed completion of independent testing, the application-code review outcomes, and the hosted microphone, fresh-session and two-account checks. The owner also clarified that the working Render deployment satisfied the release task. These QA outcomes are attributed to the owner. The previously recorded public smoke checks were executed by the assistant. | ISL-9 and ISL-10 moved to Done. This confirmation supplied no individual tester results, review dispositions, archive tag or coursework submission receipt. [Owner confirmation](design-dialogue-2026-12-06.md#close-ex-05) · [QA](https://linear.app/islamkhanx/issue/ISL-9) · [Release](https://linear.app/islamkhanx/issue/ISL-10) |

### Service design handoff

The owner delegated the remaining wireframe and permission choices. The storyboard sheet was updated against the newly merged MP4 workflow at `10d57f1`. It follows generation, scene editing, duration estimation, rendering and playback. The interview sheet follows question playback, microphone access, interrupted turns and reopening feedback. Both have editable desktop and mobile layouts. The Chromium layout checks found zero text overlaps or screen-boundary overflows across 201 storyboard and 148 interview text elements. [Storyboard SVG](https://github.com/islamkhanx/swe-personal-website/blob/a3f483dca19ca8f468264b8af3836dadf31027d0/docs/wireframes/storyboard-service.svg) · [Interview SVG](https://github.com/islamkhanx/swe-personal-website/blob/a3f483dca19ca8f468264b8af3836dadf31027d0/docs/wireframes/interview-service.svg)

The selected agent catalogue has four owner-scoped reads. `storyboards:read` covers `list_storyboards` and `get_storyboard`. `interviews:read` covers `list_interviews` and `get_interview`. The service grants are independent. Commit `a3f483d` delivered the specification and closed ISL-7. Eight of the nine original issues were then Done. ISL-8 retained the MCP adapter implementation and its TC-26 verification. [Design decision](https://github.com/islamkhanx/swe-personal-website/blob/a3f483dca19ca8f468264b8af3836dadf31027d0/docs/service-design.md#agent-operations) · [Integration issue](https://linear.app/islamkhanx/issue/ISL-8)

## Pending evidence and review boundaries

| Item | Current status |
| --- | --- |
| Complete original AI-response archive and final AI-evidence PDF | The [closeout dialogue](design-dialogue-2026-12-06.md#delivery-closeout-dialogue) adds five complete replies. Earlier sections identify their excerpts and summaries. The final coursework package is tracked separately from release completion. |
| First implementation prompt and first usable feature output | The storyboard record preserves its exact request and a screenshot from the running Vue build. The voice record preserves its exact request and the first working implementation commit. The profile record preserves its exact request and descriptions and hashes of the first desktop and mobile views. [Storyboard](../video-generation/implementation-evidence.md) · [Voice interview](../voice-interview/implementation-evidence.md) · [Profile views][pc-first-views] |
| Verified AI code review, including accepted/corrected/rejected findings | The owner confirmed the code-review outcomes were recorded. This exchange contains the completion statement. [Owner confirmation](design-dialogue-2026-12-06.md#close-ex-05) |
| Runtime acceptance and independent manual testing | The three hosted browser suites passed on the integrated release. The owner later demonstrated hosted sign-in and confirmed independent testing and the hosted microphone, fresh-session and two-account checks. [Closeout](#delivery-closeout-iteration) [Hosted release results](#render-release-checks) · [Storyboard matrix](../video-generation/traceability.md) · [Voice matrix](../voice-interview/traceability.md) · [Profile matrix][pc-matrix] |
| Teacher checkpoint feedback and resulting changes | **Not yet recorded.** The two iterations are completed and owner-confirmed. Record actual teacher feedback and its resulting changes separately from owner feedback and assistant critique. |
| Final publication content and assets | **Partially supplied at the CI-02 checkpoint.** CI-01 and CI-02 provide work and selected education facts in all three languages, including the recorded public-repository approval for the selected grade package. The later site-wide T2 update has its own [content-review record](t2-content-review-2026-12-06.md); consult that record and the current inventory for subsequent copy and remaining inputs. This conversation's archival record does not replace that follow-up or establish exact translation sign-off, a teacher waiver, final asset clearance or live demonstrations. |
| Deployed release, tag/archive, launch evidence and reflection | The hosted revision, deploy IDs and release checks are recorded. The owner accepted the working deployment as the release deliverable. The closeout supplied no archive tag or submission receipt. [Release results](#render-release-checks) · [ISL-10](https://linear.app/islamkhanx/issue/ISL-10) |

The [evidence index](README.md) tracks the remaining submission material. The design record preserves both the chosen direction and the alternatives that explain how it changed.

