"""TC-26 exercises Streamable HTTP and the browser routes against the same saved work."""
import asyncio
import json
import multiprocessing
import os
import time
from concurrent.futures import ProcessPoolExecutor
from contextlib import asynccontextmanager
from datetime import datetime
from pathlib import Path
from uuid import uuid4

import httpx
import httpx2
import jwt
import psycopg
import pytest
import pytest_asyncio
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric import rsa
from fastapi import FastAPI
from mcp.client.session import ClientSession
from mcp.client.streamable_http import streamable_http_client

from backend.agent_access.server import create_agent_app
from backend.video_generation.api import build_router
from backend.video_generation.models import Storyboard, Submission
from backend.video_generation.store import Boards
from backend.voice_interview.api import create_router
from backend.voice_interview.auth import current_owner
from backend.voice_interview.store import InterviewStore

ORIGIN = "https://api.example.test"
ISSUER = "https://clerk.example.test"
WEBSITE = "https://site.example.test"
RESOURCE = ORIGIN + "/mcp"
METADATA = ORIGIN + "/.well-known/oauth-protected-resource/mcp"
SCOPES = ["storyboards:read", "interviews:read"]
CATALOGUE = {"list_storyboards", "get_storyboard", "list_interviews", "get_interview"}
BACKEND = Path(__file__).resolve().parents[2] / "backend"
pytestmark = pytest.mark.asyncio


@pytest.fixture
def grants(monkeypatch):
    monkeypatch.setenv("CLERK_SECRET_KEY", "fixture-instance-key")
    return {}


def grant(subject, scopes=SCOPES, **changes):
    return {"object": "clerk_idp_oauth_access_token", "subject": subject, "client_id": "same-test-client",
            "aud": [RESOURCE], "scopes": scopes, "revoked": False, "expired": False,
            "expiration": (int(time.time()) + 600) * 1000, **changes}


@asynccontextmanager
async def running(grants, dsn=None):
    def clerk_verify(request):
        assert request.method == "POST"
        assert str(request.url) == "https://api.clerk.com/v1/oauth_applications/access_tokens/verify"
        assert request.headers["Authorization"] == "Bearer fixture-instance-key"
        token = json.loads(request.content)["access_token"]
        if token == "clerk-unavailable":
            return httpx.Response(503)
        return httpx.Response(200, json=grants[token]) if token in grants else httpx.Response(404)

    mcp = create_agent_app(ISSUER, ORIGIN, dsn, clerk_transport=httpx.MockTransport(clerk_verify))
    api = FastAPI()
    api.include_router(build_router(current_owner))
    api.include_router(create_router(dsn))
    api.mount("/", mcp)
    async with mcp.lifespan(api), httpx2.AsyncClient(base_url=ORIGIN, transport=httpx2.ASGITransport(app=api)) as http:
        yield http


def bearer(token):
    return {"Authorization": "Bearer " + token} if token else {}


async def rpc(http, token, method, params=None):
    headers = {"Accept": "application/json, text/event-stream", "MCP-Protocol-Version": "2025-11-25", **bearer(token)}
    body = {"jsonrpc": "2.0", "id": 1, "method": method}
    if params is not None:
        body["params"] = params
    return await http.post("/mcp", json=body, headers=headers)


async def call(http, token, name, **arguments):
    return await rpc(http, token, "tools/call", {"name": name, "arguments": arguments})


def value(reply):
    assert reply.status_code == 200, reply.text
    result = reply.json()["result"]
    assert not result.get("isError"), result
    structured = result["structuredContent"]
    return structured["result"] if set(structured) == {"result"} else structured


def saved_row(row):
    # Either ISO 8601 spelling of UTC represents the same stored timestamp.
    return {k: datetime.fromisoformat(v) if k in ("created_at", "updated_at") else v for k, v in row.items()}


def denied(reply):
    if reply.status_code == 403:
        return True
    assert reply.status_code == 200, reply.text
    body = reply.json()
    return "error" in body or body["result"].get("isError")


@pytest.fixture(scope="module")
def saved():
    dsn = os.getenv("RELEASE_TEST_DATABASE_URL")
    if not dsn:
        pytest.skip("Set RELEASE_TEST_DATABASE_URL to a disposable PostgreSQL database")
    with psycopg.connect(dsn, autocommit=True) as db:
        for module in ("video_generation", "voice_interview"):
            db.execute((BACKEND / module / "schema.sql").read_text())
    boards = Boards(dsn, enqueue=lambda *_: None)
    ids = {}
    for name in ("A", "B"):
        subject = "user_tc26_" + uuid4().hex
        board = boards.create(subject, Submission(submission_id=uuid4(), language="en", note=f"Fictional note {name}"))
        claimed = boards.claim(str(board["id"]))
        scenes = [{"title": f"Scene {i}", "visual": "Book", "narration": f"Read page {i}."} for i in range(3)]
        boards.finish(str(board["id"]), claimed["attempt"], Storyboard(scenes=scenes))
        ids[name] = (subject, str(board["id"]), uuid4())
    return dsn, ids


@pytest_asyncio.fixture
async def accounts(saved, monkeypatch, grants):
    dsn, ids = saved
    monkeypatch.setenv("DATABASE_URL", dsn)
    monkeypatch.setenv("CLERK_ISSUER", ISSUER)
    monkeypatch.setenv("CLERK_AUTHORIZED_PARTIES", WEBSITE)
    key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
    monkeypatch.setenv("CLERK_JWT_KEY", key.public_key().public_bytes(
        serialization.Encoding.PEM, serialization.PublicFormat.SubjectPublicKeyInfo).decode())
    rooms = InterviewStore(dsn)
    output = {}
    for name, (subject, board, room) in ids.items():
        await rooms.create(subject, room, "en")
        for number in (1, 2):
            await rooms.commit(subject, room, number, f"Fictional answer {name} {number}.")
        now = int(time.time())
        browser = jwt.encode({"iss": ISSUER, "sub": subject, "sid": name, "azp": WEBSITE,
                              "exp": now + 180, "nbf": now - 1}, key, algorithm="RS256")
        grants[name] = grant(subject)
        output[name] = (board, str(room), browser)
    return dsn, output


async def test_discovery_and_missing_credentials(grants):
    async with running(grants) as http:
        metadata = (await http.get(METADATA)).json()
        assert metadata["authorization_servers"] == [ISSUER]
        assert metadata["resource"] == RESOURCE
        assert set(metadata["scopes_supported"]) == set(SCOPES)
        for reply in (await http.get("/mcp"), await rpc(http, None, "tools/list")):
            assert reply.status_code == 401
            assert METADATA in reply.headers["WWW-Authenticate"]
            assert "no-store" in reply.headers["Cache-Control"]


@pytest.mark.parametrize("record", [
    None, {"active": False}, grant("user_A", expired=True), grant("user_A", expiration=1000),
    grant("user_A", revoked=True), grant("user_A", aud=["https://other.example.test/mcp"]),
    grant("user_A", aud=[RESOURCE + "/else"]), grant("user_A", aud=[]), grant("", SCOPES),
    grant("client_test"), grant("user_A", object="session"), grant("user_A", revoked="false"),
], ids=["unknown", "inactive", "expired", "past-timestamp", "revoked", "other-host", "other-path",
        "no-audience", "no-subject", "non-user-subject", "wrong-token-type", "malformed-status"])
async def test_invalid_grants(grants, record):
    if record is not None:
        grants["invalid"] = record
    async with running(grants) as http:
        reply = await rpc(http, "invalid", "tools/list")
        assert reply.status_code == 401 and "invalid_token" in reply.headers["WWW-Authenticate"]


@pytest.mark.parametrize("outage", ["clerk-unavailable", "missing-secret"])
async def test_verifier_unavailable(grants, monkeypatch, outage):
    if outage == "missing-secret":
        monkeypatch.delenv("CLERK_SECRET_KEY")
    async with running(grants) as http:
        reply = await rpc(http, outage, "tools/list")
        assert reply.status_code == 503 and "no-store" in reply.headers["Cache-Control"]


async def test_sdk_catalogue(grants):
    grants["both"] = grant("user_A")
    async with running(grants) as http:
        http.headers.update(bearer("both"))
        async with streamable_http_client(RESOURCE, http_client=http) as streams, ClientSession(*streams) as session:
            await session.initialize()
            tools = (await session.list_tools()).tools
            assert {t.name for t in tools} == CATALOGUE
            assert all(t.annotations.read_only_hint for t in tools)
            assert all(t.input_schema.get("additionalProperties") is False for t in tools)
            assert not (await session.list_resources()).resources
            assert not (await session.list_resource_templates()).resource_templates


async def test_unrelated_scope(grants):
    grants["unrelated"] = grant("user_A", ["profile"])
    async with running(grants) as http:
        for name in ("list_interviews", "list_storyboards"):
            assert denied(await call(http, "unrelated", name))


@pytest.mark.parametrize("name,other", [("A", "B"), ("B", "A")])
async def test_api_parity_and_ownership(grants, accounts, name, other):
    dsn, users = accounts
    async with running(grants, dsn) as http:
        board, room, browser = users[name]
        for collection, ident, foreign, argument, route in [
            ("storyboard", board, users[other][0], "board_id", "/api/video/storyboards"),
            ("interview", room, users[other][1], "session_id", "/api/voice/interviews"),
        ]:
            history = value(await call(http, name, f"list_{collection}s"))
            web_history = (await http.get(route, headers=bearer(browser))).json()
            assert [saved_row(row) for row in history] == [saved_row(row) for row in web_history]
            assert [item["id"] for item in history] == [ident]
            detail = value(await call(http, name, f"get_{collection}", **{argument: ident}))
            web = (await http.get(f"{route}/{ident}", headers=bearer(browser))).json()
            if collection == "interview":
                for question in web["questions"]:
                    question.pop("audio")
                assert len(detail["answers"]) == 2 and detail["assessment"]
            else:
                assert len(detail["scenes"]) == 3 and detail["revision"] == 1
            assert saved_row(detail) == saved_row(web)
            absent = str(uuid4())
            foreign_error = await call(http, name, f"get_{collection}", **{argument: foreign})
            missing_error = await call(http, name, f"get_{collection}", **{argument: absent})
            assert denied(foreign_error) and foreign_error.json() == missing_error.json()
            assert "not_found" in foreign_error.text
            assert (await http.get(f"{route}/{foreign}", headers=bearer(browser))).status_code == 404
            assert (await http.get(route, headers=bearer(name))).status_code == 401
        assert (await rpc(http, browser, "tools/list")).status_code == 401


@pytest.mark.parametrize("index", [0, 1], ids=["storyboards-only", "interviews-only"])
async def test_separate_scopes_and_inputs(grants, accounts, index):
    dsn, users = accounts
    grants["one"] = {**grants["A"], "scopes": [SCOPES[index]]}
    board, room, _ = users["A"]
    groups = [("list_storyboards", "get_storyboard", "board_id", board),
              ("list_interviews", "get_interview", "session_id", room)]
    allowed_list, allowed_get, arg, ident = groups[index]
    denied_list, denied_get, other_arg, other_id = groups[1 - index]
    async with running(grants, dsn) as http:
        tools = (await rpc(http, "one", "tools/list")).json()["result"]["tools"]
        assert {t["name"] for t in tools} == {allowed_list, allowed_get}
        assert value(await call(http, "one", allowed_list))
        assert value(await call(http, "one", allowed_get, **{arg: ident}))["id"] == ident
        assert denied(await call(http, "one", denied_list))
        assert denied(await call(http, "one", denied_get, **{other_arg: other_id}))
        assert denied(await call(http, "one", allowed_list, owner=grants["B"]["subject"]))
        assert denied(await call(http, "one", allowed_get, **{arg: ident, "owner": grants["B"]["subject"]}))
        assert denied(await call(http, "one", allowed_get, **{arg: "invalid-uuid"}))
        assert denied(await call(http, "one", "get_profile"))
        assert denied(await call(http, "one", "create_storyboard"))


async def test_reconnect_restart_and_revocation(grants, accounts):
    dsn, users = accounts
    board, room, browser = users["A"]
    async with running(grants, dsn) as http:
        assert (await http.get("/api/voice/interviews", headers=bearer(browser))).status_code == 200
        before = [value(await call(http, "A", n)) for n in ("list_storyboards", "list_interviews")]
    async with running(grants, dsn) as restarted:
        assert [value(await call(restarted, "A", n)) for n in ("list_storyboards", "list_interviews")] == before
        assert (await restarted.get("/api/voice/interviews")).status_code == 401
        assert value(await call(restarted, "A", "get_storyboard", board_id=board))["id"] == board
        assert value(await call(restarted, "A", "get_interview", session_id=room))["id"] == room
        grants["A"]["revoked"] = True
        assert (await call(restarted, "A", "get_storyboard", board_id=board)).status_code == 401
        assert (await restarted.get("/api/voice/interviews", headers=bearer(browser))).status_code == 200
        assert value(await call(restarted, "B", "list_interviews"))[0]["id"] == users["B"][1]
        grants["reconnected"] = grant(grants["A"]["subject"])
        assert value(await call(restarted, "reconnected", "list_storyboards")) == before[0]


def read_ids_in_fresh_process(dsn, verified_grants):
    async def read():
        async with running(verified_grants, dsn) as http:
            http.headers.update(bearer("A"))
            async with streamable_http_client(RESOURCE, http_client=http) as streams, ClientSession(*streams) as client:
                await client.initialize()
                ids = []
                for name in ("list_storyboards", "list_interviews"):
                    result = await client.call_tool(name, {})
                    assert not result.is_error
                    ids.append([row["id"] for row in result.structured_content["result"]])
                return os.getpid(), ids
    return asyncio.run(read())


async def test_sdk_reads_after_process_restart(grants, accounts):
    dsn, users = accounts
    ctx = multiprocessing.get_context("spawn")
    with ProcessPoolExecutor(max_workers=1, mp_context=ctx, max_tasks_per_child=1) as pool:
        first, second = [pool.submit(read_ids_in_fresh_process, dsn, grants).result(timeout=45) for _ in range(2)]
    assert first[0] != second[0]
    assert first[1] == second[1] == [[users["A"][0]], [users["A"][1]]]
