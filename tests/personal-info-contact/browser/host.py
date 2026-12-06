"""Local interactive runner for installed browsers. Never mounted by the portfolio."""
from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse, HTMLResponse
from backend.personal_info_contact.app import create_app

ROOT = Path(__file__).resolve().parent
checks = FastAPI(docs_url=None, redoc_url=None, openapi_url=None)
reports = {}


@checks.get("/")
def index():
    return HTMLResponse("""<!doctype html><html lang="en"><meta charset="utf-8">
    <title>Local portfolio browser checks</title><h1>Local portfolio browser checks</h1>
    <pre aria-live="polite" id="results">Running…</pre>
    <iframe title="Portfolio under test" style="border:0;width:960px;height:720px"></iframe>
    <script type="module" src="/_checks/run.js"></script></html>""")


@checks.get("/run.js")
def runner():
    return FileResponse(ROOT / "run.js", media_type="text/javascript")


@checks.get("/axe.js")
def axe():
    return FileResponse(ROOT.parent / "node_modules/axe-core/axe.min.js", media_type="text/javascript")


@checks.post("/report")
def report(result: dict):
    reports[result["browser"]] = result
    return {"recorded": True}


@checks.get("/report")
def all_reports():
    return list(reports.values())


app = FastAPI(docs_url=None, redoc_url=None, openapi_url=None)
app.mount("/_checks", checks)
app.mount("/", create_app())
