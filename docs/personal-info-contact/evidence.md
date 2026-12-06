# Personal profile implementation record

The [About Me owner review](about-me-review.md) links 16 timestamped observations to recording frames. The [implementation and verification record](about-me-implementation.md) maps each observation to the revised profile and its checks. Earlier results below retain their original scope.

## Owner request

> now lets go to implementation. now you will do personal info and contact part . in docs, in backend and in frontend explicity split as docs say personal info and contact part so that other parts can be made concurrentyly by other agents - already going on. first write tests fot personal info and contact part:&#x20;
>
> - Create a requirements traceability matrix mapping every acceptance criterion to a test and its result.
> - Execute at least **12 test cases**, covering:
>   - Navigation and links.
>   - Language switching and content completeness.
>   - Responsive layouts.
>   - Forms and input validation, where applicable.
>   - Accessibility.
>   - Browser compatibility.
>   - Error handling.
>   - Deployed website functionality.

## Decisions and first run

The [dialogue](../evidence/design-dialogue-2026-12-06.md#personal-info-contact-dialogue) preserves the owner’s five decisions in their own words. The [iteration record](../evidence/design-iterations-2026-12-06.md#personal-info-contact-iteration) traces the first failing tests, the working profile and the browser retests.

The owner selected the public GitHub profile for contact, running and swimming for interests, and publication of the selected education chart, table and anecdote. The owner chose to leave both signed-in sections empty. Render deployment and hosted execution were explicitly deferred in favour of local testing.

Executable browser and API cases and the site-wide AC mapping preceded the implementation. Python discovery initially failed to import `backend.personal_info_contact.app`; Playwright could not start the absent feature host. Neither run is counted as a completed case.

## Tested code and environment

| Item | Record |
| --- | --- |
| Test-first revision | [499acb4](https://github.com/islamkhanx/swe-personal-website/commit/499acb47c2d4fa443aefb737a979475ec41f4c6a). Browser/API contracts and all 19 AC mappings precede the application files. |
| Implementation | [d01ea7d](https://github.com/islamkhanx/swe-personal-website/commit/d01ea7d22b805b6ea6d00d9f170da7675bc774b3). Public pages, content selections, server boundary and scoped runbook. |
| Clean build | [182af2b](https://github.com/islamkhanx/swe-personal-website/commit/182af2bd0d741b26b0e93c18ac3e2f381ed781fd). Built from a Git archive with fresh npm installations and a fresh Python environment. Production assets were identical after merging the concurrent documentation changes. |
| Final verification driver | [4bb2453](https://github.com/islamkhanx/swe-personal-website/commit/4bb24539ec8146c6b4444a6fc75d10b9fabbd3a2). The clean build was served on loopback. Only the browser driver was updated to measure each frame after layout settled. |
| System | macOS on Apple silicon, Node 22.16.0, Python 3.13.0, Vue 3.5.47, Vite 6.4.6, FastAPI 0.165.2. |
| Browsers | Chromium 158 in the desktop in-app browser, Firefox Nightly 141 and Safari 18.5. Browser identity and UTC completion times are in the [execution report](evidence/browser-results.json). |

The native browser run is the source of the reported results. The command-line Playwright runner could not launch its headless browser children under this Mac’s process restrictions. Its launch failures occurred before page assertions. The in-browser test host exercised the production files through real browser engines. It ran all 16 browser IDs on each engine. API tests used short-lived, locally signed identities and temporary fictional records. The owner chose to leave both real reader sections empty.

## Results

| Verification | Actual result |
| --- | --- |
| Build and local API/content suite | All 10 cases passed on the clean build. Direct unauthenticated reads returned 401/no-store. Two signed test identities received the same scoped content in all three languages. Invalid input, a missing or malformed reader source, and methods outside the read-only contract were covered. |
| Browser checks | 16/16 in each of the three engines, 48 browser executions. The [machine-readable results](evidence/browser-results.json) include each case and the actual widths. |
| Responsive behavior | Tested profile, projects, contact and privacy in kk/ru/en at 320, 768 and 1440 CSS pixels and 120% root text. All three engines measured the intended widths and reported no horizontal overflow. |
| Accessibility | axe-core 4.10.3 reported zero WCAG A/AA violations on four public pages per engine. A manual keyboard check in Chromium moved focus from the first Tab stop to the main landmark with Return. The grade chart has a localized alternative, visible interpretation and an equivalent term table. |
| Project handoffs | All 12 locale × demo/app links returned HTTP 200 after local handoff. From the profile, the English storyboard demo displayed the library-book input and three scenes. The interview demo displayed its question, answer and feedback. The two app-entry screens prompted the guest to sign in. |
| Contact | The public URL resolved to `https://github.com/islamkhanx` with HTTP 200. Public contact and return links were tested in every locale. These visits sent no contact message. |
| Deployment | PC-22 is defined and pending by owner decision. There is no tested Render revision for this workstream. |

## Findings and retests

1. Firefox did not consistently move focus into the main landmark after activating the skip link. The client now focuses and scrolls the existing main element explicitly. PC-07 passed in all three browsers after the change.
2. Fragment-only navigation does not produce an iframe document-load event. The browser runner now waits for the fragment on the existing document. PC-03 then passed in all three browsers.
3. Safari could report the previous viewport during an iframe resize. The responsive check now measures the frame and its available content width after layout, accounting for the browser’s scrollbar gutter. The final report records widths of 320, 768 and 1440 in every engine.

## First usable profile views

The two local captures are identified below. The public report contains their descriptions and hashes. The images were retained in the local project workspace.

| Local capture | Observed view | SHA-256 |
| --- | --- | --- |
| `profile-desktop.jpg` | English profile at 1280 × 720. The brief introduction precedes the storyboard concept and its two actions. | `04a67555a3712d2407c2bb891bb4c70981836073959710a3ac962febeb98ae82` |
| `contact-mobile.jpg` | Kazakh contact at a measured 375 × 720. The single-column GitHub contact card and privacy destination fit the viewport. | `0133c85acdb9ef9c0ee7874a71f1fcb6fcf6e7abc5c75a4266375f22131ef1d5` |

The [full matrix](traceability.md) maps site ACs and supplemental quality checks to these observations. The privacy notice is a development draft. Live Google/Clerk sign-in, the hosted release, independent usability review and a teacher decision about publicly displaying selected grades remain outstanding.
