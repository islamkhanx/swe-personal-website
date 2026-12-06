# Privacy and ethical risk assessment

**6 December 2026 · T2 · Work-content draft and existing access boundaries**

[Content inventory and sources](content-inventory.md) · [Work copy](content/work-experience.md) · [Structured content](../content/profile/work.json) · [Requirements](requirements.md) · [Acceptance tests](acceptance-tests.md)

## Scope and current status

This assessment records the treatment of the owner's supplied Kaspi.kz and Avito experience in Kazakh, Russian and English. The supplied facts are authorized inputs for the public draft. The work copy and its source mapping are prepared; the translations are AI-assisted drafts, with owner language review still pending under the existing requirements. This document does not establish independent verification of career claims.

The work section is a completed content draft, not completion of site-wide T2. Education, interests, activities, future plans, contact details, final imagery and demonstrations still need their own inventory entries and review. The visitor-facing privacy statement in all three languages also remains separate work. This assessment changes no product scope, authentication method or approval requirement.

Editorial handling described below is visible in the draft files. All technical controls remain **planned and unverified**. No account configuration, deployed access boundary or runtime test is certified here; the acceptance-test register retains its **Planned** statuses.

## Information classes and intended audiences

“Private” needs an explicit audience: access to additional profile information does not grant access to a person's saved work or to the owner's reference material.

| Information | Classification and audience | Required handling under the existing baseline |
| --- | --- | --- |
| Supplied career timeline, achievements for all five Kaspi roles, Avito training and evaluation note (`CNT-WORK-01`–`16`, `19`–`30`) | Public draft; readable by anyone | Keep the same facts and qualifications across `kk`, `ru` and `en`. Public copy may enter the repository and static build. |
| Designated additional background and future plans | Private; readable by every authenticated website reader | Exact content remains to be supplied. Serve approved fixed content and protected assets through authenticated HTTP; exclude it from the public repository, build and evidence. The profile has no MCP interface. |
| Saved storyboards, interview text and assessments | Private; accessible only to the account that created them | Enforce ownership through API and approved side-project MCP operations. Reading the owner's additional profile information grants no access to another account's outputs. Website ownership grants no implicit exception. |
| Supplied LinkedIn screenshot (`CNT-WORK-17`) | Private; owner-only editorial reference | Do not add its bytes, private storage identifiers or unrelated interface information to the repository, deployed assets or public evidence. It is not authenticated-reader profile content. |
| Employer/customer records, internal assets, credentials and excluded personal information (`CNT-WORK-18`) | Omitted from this content set | Include no source data, queries, model artifacts, private identifiers, home address, phone number, grades or personal documents. The biography does not need them. |

The last two rows record exclusions and reference handling, not a new website storage feature.

## Risk register

Likelihood and impact are qualitative estimates before controls. The owner handles factual and disclosure choices; the maintainer handles implementation and technical evidence.

| ID and risk | Likelihood / impact | Concrete handling | Owner, status and evidence |
| --- | --- | --- | --- |
| **RISK-WORK-01 — Oversharing** | Medium / High | Use aggregate accomplishments and broad methods. Describing client-data injection does not include actual client context, transcripts or payloads. Exclude internal screenshots, SQL, model artifacts and credentials from translations, Git and release evidence. | **Owner/editor:** applied to the work draft. `CNT-WORK-01`–`30`; [work copy](content/work-experience.md). **Maintainer:** repository/build/release inspection remains planned under TC-20. |
| **RISK-WORK-02 — Copyright and asset provenance** | Medium / Medium | Use textual company and technology references. Do not publish the LinkedIn screenshot, extracted logos, course materials, code or datasets. Record source, ownership and reuse basis for subsequently selected external assets. | **Owner/editor:** draft uses text only; see `SRC-WORK-01`–`07` in the [inventory](content-inventory.md). Possession of the screenshot establishes no asset license. Final asset reconciliation: TC-20, planned. |
| **RISK-WORK-03 — Fabricated or overstated claims** | Medium / High | Attribute each result to its supplied role and source. Preserve measurement limits, relative growth and approximate counts. Do not infer employment actions or invent business effects, production deployments or an executed A/B test. | **Owner/editor:** sources `SRC-WORK-01`–`03` and `05`–`07` support the expanded draft. April 2024 is resolved. Independent employment/performance verification is not claimed; TC-20 remains planned. |
| **RISK-WORK-04 — AI bias and translation distortion** | Medium / Medium | Keep common content IDs, metric associations, dates and trainee status across all locales. Avoid unsupported prestige labels, stereotypes or inferences about ability from background. Do not embellish one language or omit its qualifications. | **Owner/editor:** three AI-assisted versions prepared; `SRC-WORK-04` records editorial assistance, not factual authority. Owner language review remains pending. Rendered equivalence and language checks: TC-23, planned. |
| **RISK-WORK-05 — Account compromise** | Medium / High | Keep credentials outside content, Git and evidence. Maintain controlled publishing access. Recommend MFA for privileged GitHub, hosting and identity-administration accounts using their available account controls.[2] This is an administration recommendation, not a new website sign-in feature. | **Owner/maintainer:** account settings have not been inspected; recommendation and technical checks are unverified. TC-20 covers accidental credential exposure. No claim is made that MFA is enabled or that compromise is prevented. |
| **RISK-WORK-06 — Training metrics mistaken for production evidence** | Medium / Medium | Label Avito as professional training and its projects as training projects. Keep the evaluation note in every language. Preserve medAPE, accuracy and ROC-AUC as distinct metrics; describe the reviews experiment as planned. | **Owner/editor:** reflected in `CNT-WORK-08`–`16`. Evaluation protocols remain unavailable; the draft makes no benchmark-superiority or real-world generalization claim. Final display review: TC-20 and TC-23, planned. |
| **RISK-WORK-07 — Confused access boundaries** | Medium / High | Deny protected access by default; check authorization on each protected request, including direct asset requests.[1] Apply the existing distinction between shared authenticated-reader profile content and account-owned outputs. Do not hide private data in a public bundle. | **Maintainer:** design only; enforcement is unverified. FR-12, FR-17, FR-19, NFR-04/05 and TC-13/14/26 define the existing checks. All remain planned. |

## Evidence and claim limits

- **Provenance:** `SRC-WORK-01` is the screenshot; `02` is the initial written account; `03` confirms April 2024; `04` records AI editing only. `SRC-WORK-05` supplies the later role descriptions; `06` confirms relative automation growth; `07` clarifies FTE. No raw private conversation or screenshot is reproduced.
- **Kaspi outcomes:** reduced defaults and monthly nonperforming loans are qualitative owner-reported results. No effect size, intervention definition or causal evaluation was supplied. The optimization claim remains approximately 3× faster inference on average and around nine compute hours daily, without a financial conversion.
- **Role attribution:** Junior review moderation, Middle call-center NLP work, Senior leadership of four engineers and technical outcomes, and Team Lead process changes have owner-supplied descriptions (`CNT-WORK-19`–`30`). Preserve co-development and mentoring language; do not imply sole authorship. Month/year ranges establish no exact transition day.
- **Senior results:** the 15–25% automation increase is **relative growth**, not percentage points. Baseline values, denominators, measurement windows and aggregation methods were not supplied. Autocomplete latency and summary-assisted handling improvements have no supplied effect size. These are owner-reported outcomes, not verified benchmarks.
- **Team Lead results:** retain the reported 40% increase in throughput for major product iterations with the same headcount during the relevant comparison, and approximately 80 PRs per week. No observation window, merge status or lifetime average is established. Dedicated DA staffing allocation changed from two to zero; this says nothing about dismissals or reassignment. Do not treat that allocation metric as the denominator of the separate iteration-throughput claim.
- **Avito evaluation:** dataset, split, evaluation protocol and the plate-recognition accuracy unit were not supplied. medAPE 4.6% is not accuracy; ROC-AUC 0.97 belongs only to prohibited-goods detection. Training, employment and production deployment are not interchangeable descriptions.
- **Capacity, not employment actions:** FTE means full-time equivalent. `CNT-WORK-30` records a contribution to voice/chat automation freeing capacity equivalent to hundreds of FTE. Conversion methodology and timeframe were not supplied; no layoffs are implied. A larger total with unclear scope and attribution is omitted.

## Remaining verification and site-wide work

Complete the existing owner language review, inventory the remaining profile topics and selected external materials, and write the multilingual visitor-facing privacy statement. When a release candidate exists, use TC-20 for published-content/rights reconciliation, TC-23 for rendered language equivalence, and TC-13/14/26 for the actual access boundaries. Record the tested revision and observed result before changing any test status.

The existing temporary-audio policy and its TC-08 deletion/encryption checks remain applicable to the interview service; this work-content review does not verify them. Keep real account outputs and recordings out of public demonstrations and assessment evidence.

## Technical references

1. [OWASP Authorization Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html) — supports the narrow recommendations to deny access by default, validate permissions on every request and protect static resources. It does not establish that this project's implementation is secure.
2. [OWASP Multifactor Authentication Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Multifactor_Authentication_Cheat_Sheet.html) — supports the recommendation to protect privileged accounts with MFA. Current administrative account settings are unknown.
