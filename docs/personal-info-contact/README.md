# Personal profile and contact

[ISL-13](https://linear.app/islamkhanx/issue/ISL-13) owns the single authored profile, public project discovery, contact and privacy. The [test matrix](traceability.md) follows the site's stable AC and TC identifiers. The [implementation record](evidence.md) preserves the test-first baseline and execution evidence.

| Owner | Files | Integration contract |
| --- | --- | --- |
| Personal profile frontend | `frontend/personal-info-contact/` | Publish the pre-rendered Vue pages at `/{locale}/`, `/{locale}/projects`, `/{locale}/contact` and `/{locale}/privacy`. The primary navigation appears on each. Profile assets use `/_profile/`. |
| Personal profile backend | `backend/personal_info_contact/` | Include the read-only router once at `/api/profile`. Fixed additional background and plans come from a private server-side source after account verification. |
| Personal profile verification | `tests/personal-info-contact/`, `docs/personal-info-contact/` | PC IDs are local evidence for existing site tests. The hosted case requires an actual URL and deployed revision. |
| Auth and release integration | Shared shell and Render owner | Supply the dedicated Clerk session and backend verifier. Mount the three-language profile pages alongside the service routes. |
| Storyboard and interview | Their respective frontend, backend and test directories | Own both project detail/demo and live app destinations. The profile supplies entry links and a small, labelled preview from the public examples. |

The owner chose GitHub as the public contact route, running and swimming as public interests, and publication of the previously selected GPA chart, table and PP2 anecdote on the website. The original grading-brief conflict remains recorded. The owner requested local implementation tests and deferred the Render deployment.

## Run and connect

Use the [repository quickstart](../../README.md#run-the-personal-profile-and-contact-pages). The build emits a real HTML document for every locale and public route, two localized error states and the three authorized chart images. Public contact is a direct link to GitHub. Reading the profile, navigating to privacy and opening the chart work with JavaScript disabled.

For the independently running apps, the local host can forward the four canonical project/app entry routes.

```sh
PROFILE_STORYBOARD_ORIGIN=http://127.0.0.1:8711 \
PROFILE_INTERVIEW_ORIGIN=http://127.0.0.1:8012 \
backend/personal_info_contact/.venv/bin/python -m uvicorn backend.personal_info_contact.app:app --host 127.0.0.1 --port 8433
```

A missing peer configuration produces a localized HTTP 503 with a link back to the portfolio. Public pages and the profile build have no database or service-provider dependency. In a combined host, install the peers at the canonical routes, serve the four pre-rendered paths plus `/_profile/`, and include `create_router(require_reader)` from `backend.personal_info_contact.api`. Use the standalone fallback only for the portfolio routes.

## Authenticated reader

`GET /api/profile/{locale}/details` returns the same reader-approved `background` and `futurePlans` strings to each verified account. Both values currently return JSON null. Public HTML and JavaScript contain only the generic access labels. The owner explicitly selected empty sections for this iteration.

The shell may supply its initialized `window.Clerk`. The standalone client can load the dedicated Google-only instance using the public build variable `VITE_CLERK_PUBLISHABLE_KEY`. Configure `CLERK_JWT_KEY` (instance public verification key), `PROFILE_CLERK_ISSUER` (exact issuer) and `PROFILE_AUTHORIZED_PARTIES` (comma-separated frontend origins) on the server. Google-only is an instance setting. Verified session tokens are sent in the Authorization header. Signing out clears reader content and invalidates in-flight reads. Public access still works if identity is unavailable.

Future approved reader translations belong in a private JSON file outside the public build, referenced by `PROFILE_DETAILS_FILE`. Its top-level keys are `kk`, `ru` and `en`. Each has exactly `background` and `futurePlans`, as strings or null. The feature has no profile database table, edit form or MCP tool.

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

PC-22 is reserved for the deployed release. Set `PROFILE_DEPLOY_URL` to its HTTPS origin and `PROFILE_EXPECT_REVISION` to the full Render Git SHA, then run `npm --prefix tests/personal-info-contact run test:hosted`. The owner deferred deployment for this iteration.
