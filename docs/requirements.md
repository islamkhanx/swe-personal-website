# Requirements and release scope

**Owner interview, 6 December 2026 · Requirements checkpoint**

The course assessor is the primary audience. They must be able to find every required item on the student’s public profile, use the site in three languages and test private profile sharing. Anyone can read public profiles. A person who signs in through OAuth can enter the signed-in area, see their own profile and read private profiles explicitly shared with their account. The owner excluded a blog. The teacher’s requirements review is pending.

The attached course brief defines the mandatory baseline. Owner decisions below settle the choices the brief leaves open. The full story and acceptance-criteria register is the next requirements task. [Course brief and checkpoints](https://linear.app/islamkhanx/project/swe-personal-website-1be25c688f77) · [Scope interview](https://linear.app/islamkhanx/issue/ISL-5/define-the-website-audience-user-goals-and-release-scope) · [Requirements and stories](https://linear.app/islamkhanx/issue/ISL-6/turn-the-agreed-scope-into-testable-requirements-and-stories)

## Audience and user goals

| Reader | What a successful visit or review looks like |
| --- | --- |
| Course assessor, primary | From the submitted demo file, open the student’s public profile, locate each required topic and match the submission to the released revision. Sign in to see their own profile and a private profile shared with their account. |
| Visitor to the public site | Read the student’s profile and other public profiles without signing in. Use Kazakh, Russian or English on a phone or desktop and find the approved contact route and privacy statement. |
| Signed-in member | Open their own profile and find private profiles shared with them. Another member’s private information is visible only when that member grants access. |
| Site owner and student | Approve public facts and assets, review the three translations and explain a requirement from the original decision through design, implementation and testing. |

## First-release boundaries

| Area | Included in the release | Boundary |
| --- | --- | --- |
| Public profile | Home and introduction, KBTU education and major, previous high school, selected completed subjects with accurate descriptions, interests, achievements, extracurricular activities, projects or evidence of skills, and future plans. | Publish only the owner-approved facts and assets. The brief defines the topics. Page count and layout are design decisions. |
| Contact and privacy | A clear contact method or professional link and a short privacy statement in all three languages. | The specific public destination needs the owner’s approval. A contact form is an open product choice. |
| Member profiles | OAuth sign-in opens the member area. Each account has its own profile. Profiles support visibility settings and private sharing with specific accounts. | Public readers can see the student’s profile and any other public information. Private profile content and its assets stay outside the public build, repository and evidence. |
| Assessment evidence | A versioned trail from requirements to release. The assessor receives a report, source link, AI evidence PDF and demo file. | Personal details, private material and real credentials stay out of the public evidence. Any required test credentials go through the private course submission. |
| Editorial scope | The required interests, experience and skills can be covered by the profile. | The owner excluded a blog from the first release. Animation is an elective enhancement in the brief and has no committed work item. |

**Publication exclusions.** Omit private identifiers, home address, phone number, grades and personal documents from public output. Third-party information or photos require permission. Reused assets require a recorded source, owner and license. Apply the same publication review to GitHub, screenshots, example data and the website. The mandatory KBTU coursework topics apply to the student’s public site.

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

These IDs cover the mandatory product behavior and the private section chosen by the owner. The checks describe what a reviewer should observe on the finished site.

| ID | Requirement | Observable check |
| --- | --- | --- |
| FR-01 | Show a short introduction, main navigation and language selector on the home page. | A new visitor can reach the required profile topics from home. |
| FR-02 | Present KBTU, the major, previous high school and selected completed subjects or learning portfolio. | The assessor finds an approved, accurate description for the education and coursework material. |
| FR-03 | Present interests, achievements and extracurricular activities. | The assessor can locate an approved example or description for each topic. |
| FR-04 | Present projects or evidence of skills, with safe links where the owner approves them. | The assessor can identify a skill and the work that demonstrates it. |
| FR-05 | Present future study or career plans. | A visitor can identify an owner-approved future goal. |
| FR-06 | Provide an approved contact route and a short privacy statement. | A visitor can find and use the contact route and read the statement in their selected language. |
| FR-07 | Offer language switching from every main page. | Switching among Kazakh, Russian and English keeps the visitor at the equivalent page or topic. |
| FR-08 | Localize essential content, labels, buttons, validation messages and page metadata. | The assessor can complete the public and sign-in journeys in each language, including a validation error. |
| FR-09 | Let visitors sign in through OAuth, enter the member area and sign out. | On Render, the assessor enters their own member area. A fresh request following sign-out cannot retrieve private content. |
| FR-10 | Make public profile information readable without an account, including the student’s project profile. | A signed-out visitor opening the student’s profile sees the required topics. A private profile URL reveals no private content. |
| FR-11 | Give every signed-in member their own profile and support changes to profile visibility. | Two independent test accounts open their respective profiles. A visibility change alters what an unrelated reader can retrieve. |
| FR-12 | Restrict a private profile to its owner and the accounts explicitly granted access. | For the same private profile, the owner and intended recipient can read it. A signed-out visitor and an unrelated signed-in member cannot. |
| FR-13 | Show the signed-in member their own profile and the private profiles shared with them. | A recipient can find a shared profile from their signed-in area without needing its direct URL. An unrelated member sees no entry for it. |

## Non-functional requirements

| ID | Quality | How it will be checked |
| --- | --- | --- |
| NFR-01 | Responsiveness | Run the public and private journeys on mobile and desktop. Check for clipped content, horizontal scrolling and inaccessible controls, including long translated labels. |
| NFR-02 | Usability | Ask another person to find the required topics, switch language, locate contact information and open a profile shared with their account. Record where they hesitate, any failures and the changes made. |
| NFR-03 | Accessibility | Verify meaningful page titles and headings, keyboard navigation, visible focus, labels, useful text alternatives and the correct page language. Include a manual pass. |
| NFR-04 | Privacy and rights | Check every published personal fact, asset and evidence capture against the content inventory, approval and any required license or consent. |
| NFR-05 | Security | Require HTTPS and a threat model. Enforce membership, ownership and sharing permissions on each protected page, data request and private file. Test direct requests as the owner, recipient, unrelated member and guest, including after sign-out. Check validation and secret handling. |
| NFR-06 | Performance | Measure the hosted home page and sign-in journey under a repeatable mobile profile. Record the page, device/network profile, loading state and result. Agree the metric and pass threshold with the owner before judging performance. |
| NFR-07 | Maintainability | Keep content and presentation separate where practical, document setup and commands, and keep editable design sources. Verify a clean checkout can follow the documented build and test steps. |
| NFR-08 | Language quality | Use UTF-8 and declare the active language. Review terminology and factual parity across translations and inspect Kazakh and Cyrillic characters on the hosted site. |
| NFR-09 | Data durability | Recheck saved profiles, visibility and recipient grants after a service restart or redeploy. Each account must retain the same access to the same saved data. |

NFR-05 applies to direct requests for protected files as well as to the page that links to them. [OWASP authorization guidance](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html)

## Risks and responses

| Risk | Response and evidence |
| --- | --- |
| The assessor misses required content or cannot connect it to evidence. | Use the required topics as a review checklist. Ask the manual tester to find them from the demo entry point. Link stories and test results to the release commit. |
| A private note, asset or password appears in the public repository, a client bundle or a screenshot. | Review the content inventory before committing. Inspect the public build and release evidence. Test direct requests with a fresh browser and after sign-out. |
| One member can see or alter another member’s private information without permission. | Build a permission test table for the profile owner, named recipient, unrelated account and guest. Check both the signed-in list and direct resource requests. |
| The assessor has no shared profile to review on demo day. | Arrange a consented demonstration profile and a share for the assessor’s account. Supply private demo instructions and verify the full recipient journey on Render. |
| Generated biographies or translations introduce false claims, bias or omissions. | Build the three versions from owner-approved facts, then have the owner compare meaning and terminology. Track approval for each item and locale. |
| A reused asset lacks permission. | Record authorship, source, license and any required consent. Omit the item from public output while permission is unresolved. |
| Same-day delivery leaves too little time for an independent tester or a teacher checkpoint. | Prioritize the complete assessor journey in the first iteration. Reserve the second for tests, fixes and release. Keep unobserved feedback and unrun tests visibly pending. |
| The hosted demo differs from the reviewed build or is slow to open. | Exercise the public and private journeys on the candidate Render revision, then recheck the final URL and commit. If a free web service is used, measure a first visit after idle separately. |

Render documents idle shutdown for free web services and loss of local filesystem changes on restart. Include durable storage for profiles and grants in the design and record any cost before selecting a hosting plan. [Render hosting limits](https://render.com/docs/free)

## Decisions awaiting the owner

| Decision | Why it matters | Where it will be resolved |
| --- | --- | --- |
| Who may edit each profile, visibility granularity and initial visibility | Determines the mutation permissions and what a first-time account publishes. | Scope interview |
| Which OAuth provider and how an owner selects or removes a recipient | Determines the sign-in and sharing paths to demonstrate. | Scope interview |
| Which public contact destination, biographical facts and assets may be used | Required subjects can be specified now. The owner supplies or approves their actual content. | Requirements and content inventory |
| Which performance metric and threshold the assessor should use | A repeatable measurement needs a pass condition. | Non-functional requirements |

## Two-iteration backlog

Work is listed in dependency order within each iteration. Linear holds live status and review outcomes. The owner interview and the teacher’s requirements approval are separate events.

| Iteration | Priority order and intended outcome | Checkpoints |
| --- | --- | --- |
| 1 · Reviewable prototype | [ISL-5](https://linear.app/islamkhanx/issue/ISL-5/define-the-website-audience-user-goals-and-release-scope) scope decisions → [ISL-6](https://linear.app/islamkhanx/issue/ISL-6/turn-the-agreed-scope-into-testable-requirements-and-stories) requirements, stories and criteria → [ISL-7](https://linear.app/islamkhanx/issue/ISL-7/review-the-content-inventory-access-model-and-website-design) content, access model and design → [ISL-8](https://linear.app/islamkhanx/issue/ISL-8/build-the-three-language-profile-oauth-sign-in-and-private-profile) working public and private journeys. | Requirements, design and prototype |
| 2 · Verified release | [ISL-9](https://linear.app/islamkhanx/issue/ISL-9/test-the-assessor-journey-verify-the-ai-review-and-fix-defects) test the Render candidate, collect feedback and fix defects → [ISL-10](https://linear.app/islamkhanx/issue/ISL-10/release-on-render-and-assemble-the-assessor-submission) recheck the release, tag it and assemble the submission. | Quality and launch |
