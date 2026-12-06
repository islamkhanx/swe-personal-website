# Render course deployment

The [swe-personal-website project](https://dashboard.render.com/project/prj-dcajap67bikc73cmmfhg) holds the release in its Production environment. The [Blueprint](../render.yaml) provisions one static site, one Python web service and one PostgreSQL 17 database. The API and database use the owner's selected free plans. PostgreSQL and the backend share Render's Frankfurt private network. The static site is served through Render's CDN.

| Resource | Runs | Connection |
| --- | --- | --- |
| swe-personal-website | Pre-rendered portfolio, projects, contacts, privacy and both browser apps in English, Kazakh and Russian | The build takes the backend's assigned HTTPS hostname. Each app sends Clerk session tokens to that API. |
| swe-personal-api | FastAPI, account verification, OpenAI voice transcription and the storyboard queue consumer in one Uvicorn process | The backend uses the internal PostgreSQL URL. The same frontend origin is allowed by CORS and Clerk token verification. |
| swe-personal-db | Interview sessions and transcribed turns, storyboards and durable Procrastinate jobs | The Blueprint disables external database connections. The backend creates the schemas at startup. |

## Provision and connect

1. Push the deployment files to GitHub `main`. In the chosen Render workspace, create a Blueprint for `islamkhanx/swe-personal-website` with `render.yaml` at the repository root. Check the plan for one static site, one free web service and one free PostgreSQL instance.
2. Supply the manual backend values below in Render. Use the dedicated **SWE Personal Website** Clerk development instance with Google enabled. The issuer is its exact HTTPS frontend API origin. Render generates the database password and resolves both service references.
3. Apply the plan. The backend installs [its requirements](../backend/requirements.txt), connects to PostgreSQL, applies the schemas and starts the worker. Render checks `/healthz`, which performs a database query and checks that the worker task is running. The static build installs all three lockfiles, renders the public pages and assembles the browser apps into `dist/site`. Scoped rewrites preserve links to individual interviews and storyboards.
4. Compare the assigned static URL with `CLERK_AUTHORIZED_PARTIES`. If Render assigned a suffix, enter the exact HTTPS origin in the API's Environment tab and deploy the change. Use `/release.json` on the site to see the compiled API origin and revision. A new public API hostname or Clerk publishable key requires rebuilding the static site.
5. Run the checks below against the exact commit. Building locally, applying the Blueprint and receiving a live deployment each establish different parts of the release.

## Deploy from GitHub

Push or merge a commit to `islamkhanx/swe-personal-website` on `main`. Both the static site and API use Render's **On Commit** trigger. The Blueprint also syncs infrastructure changes from `render.yaml`. PostgreSQL retains its resource identity across application pushes. The new API runs the repeatable schema migrations before becoming ready.

On the two service Deploys pages, check that each latest deploy shows the pushed commit and reaches **Live**. Then run the release check below with that SHA.

## Environment

| Resource | Name | Value or source |
| --- | --- | --- |
| API | OPENAI_API_KEY | Manual Render secret. Both provider clients read it at runtime. |
| API | DATABASE_URL | Internal connection string from swe-personal-db. |
| API | CLERK_PUBLISHABLE_KEY, CLERK_ISSUER | Public instance key and HTTPS issuer for the dedicated Clerk development application. JWT verification uses the issuer's rotating JWKS. |
| API | CLERK_AUTHORIZED_PARTIES | Exact public static origin, including https and without a trailing slash. |
| API | STORYBOARD_MODEL, TRANSCRIPTION_MODEL | gpt-4.1-mini and gpt-4o-mini-transcribe. |
| API | PYTHON_VERSION, PORT | Python is pinned in the Blueprint. Render supplies the listening port. |
| Static | API_HOST | Render resolves the backend's public hostname. The build prefixes it with https for VITE_API_ORIGIN. |
| Static | VITE_CLERK_PUBLISHABLE_KEY, NODE_VERSION | The Clerk publishable key is referenced from the API configuration. Node is pinned in the Blueprint. |

The voice room tells candidates that OpenAI receives each submitted recording. It validates duration, format and volume before sending the WAV from memory. PostgreSQL holds the questions, text and assessment. The storyboard worker sends the note and language to OpenAI with response storage disabled. The [visitor notice](../content/site/privacy.json) describes both flows in all three languages.

## Verify and recover

Run from the repository root with Python 3. Use the commit shown as live for both services.

```sh
python3 scripts/verify-deployment.py https://YOUR-STATIC-SITE.onrender.com FULL_GIT_SHA
```

The smoke check reads the static build manifest, API readiness and public Clerk configuration, then checks the localized routes, MP3s, browser origin and signed-out API responses. The three feature suites accept `RELEASE_API_ORIGIN` when their frontend and API run on different origins. Use the normal Google sign-in for a browser test of saving and reopening work.

A cold free API can take about a minute to start after 15 idle minutes. A queued storyboard resumes when the API wakes. The free database expires 30 days after creation and has no managed backups. Upgrade or export it before expiry if saved work must survive the course demo. OpenAI usage is billed separately. [Render free-tier lifecycle](https://render.com/docs/free) · [OpenAI data handling](https://developers.openai.com/api/docs/guides/your-data)

On a failed deploy, inspect the failing service's build or application logs. Rebuild the static site after changing its build inputs. For the API, verify the internal database reference and its region, then redeploy the reviewed revision. Startup migrations are repeatable and serialized. A code rollback uses a previous compatible Git revision and leaves database records in place.
