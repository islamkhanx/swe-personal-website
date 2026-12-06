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
