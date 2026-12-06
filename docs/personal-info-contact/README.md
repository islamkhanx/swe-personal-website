# Personal profile and contact

Read the [recorded About Me review](about-me-review.md) for the owner’s statements and timestamped images. The [implementation and verification record](about-me-implementation.md) follows all 16 findings through the revised site.

[ISL-13](https://linear.app/islamkhanx/issue/ISL-13) owns the single authored profile, public project discovery, contact and privacy. The [test matrix](traceability.md) follows the site's stable AC and TC identifiers. The [implementation record](evidence.md) preserves the test-first baseline and execution evidence.

| Owner | Files | Integration contract |
| --- | --- | --- |
| Personal profile frontend | `frontend/personal-info-contact/` | Publish the pre-rendered Vue pages at `/{locale}/`, `/{locale}/projects`, `/{locale}/contact` and `/{locale}/privacy`. The primary navigation appears on each. Profile assets use `/_profile/`. |
| Personal profile backend | `backend/personal_info_contact/` | Include the read-only router once at `/api/profile`. Serve localized goals, work highlights and optional additional copy after account verification. |
| Personal profile verification | `tests/personal-info-contact/`, `docs/personal-info-contact/` | PC IDs are local evidence for existing site tests. The hosted case requires an actual URL and deployed revision. |
| Auth and release integration | Shared shell and Render owner | Supply the dedicated Clerk session and backend verifier. Mount the three-language profile pages alongside the service routes. |
| Storyboard and interview | Their respective frontend, backend and test directories | Own both project detail/demo and live app destinations. The profile supplies entry links and a small, labelled preview from the public examples. |

The owner approved GitHub contact, the two sport results, school achievements and test results, the selected GPA chart and PP2 anecdote, and publication of the revision and its 16 review images. The original course-brief restriction on publishing grades still has no recorded teacher waiver.

## Run and connect

Use the [repository quickstart](../../README.md#run-the-personal-profile-and-contact-pages). The build emits a real HTML document for every locale and public route, two localized error states and the localized data-driven chart in each profile page. Public contact is a direct link to GitHub. Reading the profile, navigating to privacy and opening the chart work with JavaScript disabled.

For the independently running apps, the local host can forward the four canonical project/app entry routes.

```sh
PROFILE_STORYBOARD_ORIGIN=http://127.0.0.1:8711 \
PROFILE_INTERVIEW_ORIGIN=http://127.0.0.1:8012 \
backend/personal_info_contact/.venv/bin/python -m uvicorn backend.personal_info_contact.app:app --host 127.0.0.1 --port 8433
```

A missing peer configuration produces a localized HTTP 503 with a link back to the portfolio. Public pages and the profile build have no database or service-provider dependency. In a combined host, install the peers at the canonical routes, serve the four pre-rendered paths plus `/_profile/`, and include `create_router(require_reader)` from `backend.personal_info_contact.api`. Use the standalone fallback only for the portfolio routes.

## Authenticated reader

`GET /api/profile/{locale}/details` requires a verified reader. On success it returns localized `goals` (a list of strings), `work` (a list of records with `id`, `title` and a list of `highlights`), and the optional `background` and `futurePlans` strings. Both optional fields default to null. Supply approved goals and role highlights to the backend through `PROFILE_READER_CONTENT_JSON`. Keep this environment variable off the frontend and out of the public repository. Guest HTML and the public static build contain role summaries and the invitation to sign in. The original material previously had public repository publication approval. New confidential overrides belong outside the repository.

The JSON object in `PROFILE_READER_CONTENT_JSON` contains `goals` and `work` arrays. A goal has `text` translations keyed by `en`, `ru` and `kk`. Each work item has a string `id`, a string `title` for the shared role name, and an array of `highlights`. Each highlight has the same localized `text` shape as a goal. The response contains only the requested goal and highlight translations. Omitting the variable yields empty arrays, and a malformed source fails closed with HTTP 503. Use synthetic content for integration tests.

The shell may supply its initialized `window.Clerk`. The standalone client can load the dedicated Google-only instance using the public build variable `VITE_CLERK_PUBLISHABLE_KEY`. Configure `CLERK_JWT_KEY` (instance public verification key), `PROFILE_CLERK_ISSUER` (exact issuer) and `PROFILE_AUTHORIZED_PARTIES` (comma-separated frontend origins) on the server. Google-only is an instance setting. Verified session tokens are sent in the Authorization header. Signing out clears reader content and invalidates in-flight reads. Public access still works if identity is unavailable.

Set `PROFILE_DETAILS_FILE` to a private server-only JSON file to supply optional reader copy alongside the configured goals and role highlights. Its top-level keys are `kk`, `ru` and `en`. Each has exactly `background` and `futurePlans`, as strings or null. Invalid override content yields HTTP 503 with no-store caching. The feature has no profile database table, edit form or MCP tool.

## Run the checks

Build first and install the backend as in the repository quickstart. Run these commands from the repository root.

```sh
npm ci --prefix tests/personal-info-contact
backend/personal_info_contact/.venv/bin/python -m unittest discover -v -s tests/personal-info-contact -p 'test_backend.py'
(cd tests/personal-info-contact && npx playwright install chromium firefox webkit)
npm --prefix tests/personal-info-contact test
```

On a Mac that prevents child browsers from launching, the same public build also has an in-browser verification route. Start the test-only host below and open [the checks](http://127.0.0.1:8432/_checks/) in each browser. Results appear on the page and at `/_checks/report`. The separate host serves axe-core for accessibility checks and uses disposable browser identity fixtures for retry and sign-out. The production host serves neither the test routes nor fixtures.

```sh
backend/personal_info_contact/.venv/bin/python -m uvicorn host:app --app-dir tests/personal-info-contact/browser --host 127.0.0.1 --port 8432
```

PC-22 is reserved for the deployed release. Set `PROFILE_DEPLOY_URL` to its HTTPS origin and `PROFILE_EXPECT_REVISION` to the full Render Git SHA, then run `npm --prefix tests/personal-info-contact run test:hosted`. See the [revision verification record](about-me-implementation.md) for the applicable release results.
