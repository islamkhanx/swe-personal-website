"""Black-box tests for the voice workstream's public routes and signed-out boundary.

Set VOICE_BASE_URL to the running site. The optional deployed test additionally
requires VOICE_RELEASE_URL (HTTPS) and the deployed commit as VOICE_RELEASE_SHA.
"""
import json
import os
import re
from pathlib import Path
from urllib.parse import urlparse

import httpx
import pytest
from playwright.sync_api import expect, sync_playwright

from qa_browser import chromium_launch_options

ROOT = Path(__file__).resolve().parents[2]
PROJECT = next(p for p in json.loads((ROOT / "content/site/projects.json").read_text())["projects"]
               if p["demo"]["id"] == "CNT-DEMO-02")


@pytest.fixture(scope="session")
def base():
    url = os.getenv("VOICE_BASE_URL")
    if not url:
        pytest.skip("Set VOICE_BASE_URL to the running voice frontend/API")
    return url.rstrip("/")


@pytest.fixture(scope="module")
def engines():
    with sync_playwright() as playwright:
        yield playwright


@pytest.fixture
def page(engines):
    browser = engines.chromium.launch(**chromium_launch_options())
    try:
        yield browser.new_page()
    finally:
        browser.close()


def open_demo(page, base, locale="en"):
    response = page.goto(f"{base}/{locale}/projects/interview")
    assert response and response.ok
    expect(page.locator("html")).to_have_attribute("lang", locale)


def test_vc01_public_demo_has_sample_input_and_result(page, base):
    open_demo(page, base)
    for key in ("question", "answer", "feedback"):
        expect(page.get_by_text(PROJECT["demo"][key]["en"], exact=False).first).to_be_visible()


def test_vc02_demo_links_to_signed_out_app(page, base):
    open_demo(page, base)
    entry = page.locator('a[href$="/en/app/interviews"]').first
    expect(entry).to_be_visible()
    entry.click()
    expect(page).to_have_url(re.compile(r"/en/app/interviews/?(?:[?#].*)?$"))
    expect(page.get_by_text(re.compile(r"sign in", re.I)).first).to_be_visible()


@pytest.mark.parametrize(("locale", "width", "sign_out", "sign_in"), [
    ("en", 1280, "Sign out", "Sign in with Google"),
    ("kk", 320, "Шығу", "Google арқылы кіру"),
    ("ru", 390, "Выйти", "Войти через Google"),
])
def test_vi21_vi22_identity_and_sign_out_across_routes(page, base, locale, width, sign_out, sign_in):
    """Exercise the rendered room, public demo and saved result with a local identity fixture."""
    session = "00000000-0000-4000-8000-000000000001"
    workspace = f"/{locale}/app/interviews"
    demo = f"/{locale}/projects/interview"
    result = f"{workspace}/{session}"
    page.set_viewport_size({"width": width, "height": 850})
    page.add_init_script("""window.Clerk = {
      loaded: true, user: sessionStorage.getItem('signed-out') ? null : {id: 'test-user'},
      session: {getToken: async () => 'local-test-session'}, addListener: () => () => {},
      signOut: () => { sessionStorage.setItem('signed-out', '1'); location.reload() }
    }""")
    page.route("**/api/voice/interviews", lambda route: route.fulfill(json=[{
        "id": session, "language": "en", "complete": True, "completed": 2, "updated_at": "2026-12-06",
    }]))
    page.route(f"**/api/voice/interviews/{session}", lambda route: route.fulfill(json={
        "id": session, "language": "en", "questions": [{"number": 1, "text": "What changed?"}],
        "answers": ["A test case."], "assessment": [{"turn": 1, "excerpt": "A test case.", "advice": "Compare outcomes."}],
    }))

    header = page.get_by_role("banner")
    account = header.get_by_role("button", name=sign_out, exact=True)

    def check_header():
        brand = header.get_by_role("link", name="Islamkhan Serikbayev", exact=True)
        expect(brand).to_have_attribute("href", f"/{locale}/")
        expect(brand.locator('[aria-hidden="true"]')).to_be_visible()
        expect(page.get_by_role("button", name=sign_out, exact=True)).to_have_count(1)
        expect(account).to_be_visible()
        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
        bounds = account.bounding_box()
        return round(bounds["x"] + bounds["width"]), round(bounds["y"])

    page.goto(base + demo)
    position = check_header()
    header.locator(f'a[href="{workspace}"]').click()
    assert check_header() == position
    page.locator(f'main a[href="{result}"]').click()
    expect(page.get_by_text("Compare outcomes.")).to_be_visible()
    assert check_header() == position
    header.locator(f'a[href="{demo}"]').click()
    assert check_header() == position
    header.locator(".vi-langs a").last.focus()
    page.keyboard.press("Tab")
    expect(account).to_be_focused()
    page.keyboard.press("Enter")
    expect(account).to_have_count(0)
    page.goto(base + result)
    expect(page.get_by_role("button", name=sign_in, exact=True)).to_be_visible()
    expect(page.get_by_text("Compare outcomes.")).to_have_count(0)


@pytest.mark.parametrize("locale", ["kk", "ru", "en"])
def test_vc03_demo_has_localized_content_and_title(page, base, locale):
    open_demo(page, base, locale)
    demo = PROJECT["demo"]
    for field in ("question", "answer", "feedback"):
        expect(page.get_by_text(demo[field][locale], exact=False).first).to_be_visible()
    expect(page).not_to_have_title("")
    if locale != "en":
        assert re.search(r"[А-Яа-яӘәҒғҚқҢңӨөҰұҮүҺһІі]", page.title())


def test_vc04_switch_language_on_demo(page, base):
    open_demo(page, base)
    link = page.locator('a[href$="/ru/projects/interview"]').first
    if link.count():
        link.click()
    else:
        page.get_by_role("combobox").first.select_option("ru")
    expect(page.locator("html")).to_have_attribute("lang", "ru")
    expect(page.get_by_text(PROJECT["demo"]["question"]["ru"], exact=False).first).to_be_visible()


@pytest.mark.parametrize("width", [320, 390, 1280])
def test_vc05_layout_reflows_without_horizontal_scroll(page, base, width):
    page.set_viewport_size({"width": width, "height": 820})
    open_demo(page, base, "kk")
    expect(page.get_by_text(PROJECT["demo"]["feedback"]["kk"], exact=False).first).to_be_visible()
    assert page.evaluate("document.documentElement.scrollWidth <= window.innerWidth + 1")
    assert page.locator('a[href$="/kk/app/interviews"]').first.bounding_box()["width"] > 0


def test_vc06_keyboard_can_reach_open_app(page, base):
    open_demo(page, base)
    target = '/en/app/interviews'
    for _ in range(30):
        page.keyboard.press("Tab")
        if page.evaluate("document.activeElement?.getAttribute('href')?.endsWith('" + target + "')"):
            break
    else:
        pytest.fail("Keyboard tab order never reached Open app")
    page.keyboard.press("Enter")
    expect(page).to_have_url(re.compile(target))


def test_vc07_page_has_primary_landmark_and_named_actions(page, base):
    open_demo(page, base)
    expect(page.get_by_role("main")).to_have_count(1)
    expect(page.get_by_role("heading", level=1)).to_be_visible()
    for item in page.locator("main button:visible, main a[href]:visible").all():
        expect(item).to_have_accessible_name(re.compile(r"\S"))


@pytest.mark.parametrize("engine", ["firefox", "webkit"])
def test_vc08_browser_engines_render_demo_and_entry(engines, base, engine):
    browser = getattr(engines, engine).launch()
    try:
        tab = browser.new_page()
        open_demo(tab, base, "ru")
        expect(tab.get_by_text(PROJECT["demo"]["answer"]["ru"], exact=False).first).to_be_visible()
        tab.locator('a[href$="/ru/app/interviews"]').first.click()
        expect(tab).to_have_url(re.compile(r"/ru/app/interviews"))
    finally:
        browser.close()


@pytest.mark.parametrize("method,path,body", [
    ("GET", "", None),
    ("POST", "", {"language": "en", "session_id": "f585c2c3-f508-48c5-b5a1-36a8f397a36a"}),
    ("GET", "/f585c2c3-f508-48c5-b5a1-36a8f397a36a", None),
])
def test_vc09_guest_cannot_list_create_or_read_interviews(base, method, path, body):
    result = httpx.request(method, base + "/api/voice/interviews" + path, json=body)
    assert result.status_code in (401, 403)


def test_vc10_guest_audio_submission_rejected(base):
    result = httpx.put(base + "/api/voice/interviews/f585c2c3-f508-48c5-b5a1-36a8f397a36a/turns/1",
                       content=b"", headers={"Content-Type": "audio/wav"})
    assert result.status_code in (401, 403)


def test_vc11_invalid_practice_language(base):
    token = os.getenv("VOICE_TEST_TOKEN")
    if not token:
        pytest.skip("Requires a signed-in test account on the chosen origin")
    result = httpx.post(base + "/api/voice/interviews", headers={"Authorization": f"Bearer {token}"},
                        json={"language": "de", "session_id": "f585c2c3-f508-48c5-b5a1-36a8f397a36a"})
    assert result.status_code in (400, 422)


def test_vc12_deployed_https_demo_and_private_boundary(engines):
    url = os.getenv("VOICE_RELEASE_URL", "").rstrip("/")
    if not url:
        pytest.skip("Requires the deployed public HTTPS URL")
    api_origin = os.getenv("RELEASE_API_ORIGIN", url).rstrip("/")
    origin = urlparse(url)
    assert origin.scheme == "https" and origin.hostname not in ("localhost", "127.0.0.1", "::1")
    sha = os.getenv("VOICE_RELEASE_SHA", "")
    assert re.fullmatch(r"[a-f0-9]{40}", sha), "Set VOICE_RELEASE_SHA to the expected full commit"
    assert httpx.get(api_origin + "/api/voice/config", timeout=30).json()["revision"] == sha
    browser = engines.chromium.launch(**chromium_launch_options())
    try:
        tab = browser.new_page()
        for locale in ("en", "ru", "kk"):
            open_demo(tab, url, locale)
            expect(tab.get_by_text(PROJECT["demo"]["question"][locale], exact=False).first).to_be_visible()
            expect(tab.get_by_text(PROJECT["demo"]["feedback"][locale], exact=False).first).to_be_visible()
            tab.locator(f'a[href$="/{locale}/app/interviews"]').first.click()
            expect(tab).to_have_url(re.compile(f"/{locale}/app/interviews"))
            clip = httpx.get(url + f"/voice-assets/q1-{locale}-1.mp3", timeout=30)
            assert clip.is_success and clip.headers["content-type"].startswith("audio/")
        assert httpx.get(api_origin + "/api/voice/interviews", timeout=30).status_code in (401, 403)
    finally:
        browser.close()


def test_vc13_second_chromium_build(engines, base):
    path = os.getenv("VOICE_SECOND_CHROMIUM")
    if not path:
        pytest.skip("Set VOICE_SECOND_CHROMIUM to the second browser executable")
    browser = engines.chromium.launch(executable_path=path, **chromium_launch_options())
    try:
        tab = browser.new_page()
        open_demo(tab, base, "ru")
        expect(tab.get_by_text(PROJECT["demo"]["answer"]["ru"], exact=False).first).to_be_visible()
        tab.locator('a[href$="/ru/app/interviews"]').first.click()
        expect(tab).to_have_url(re.compile(r"/ru/app/interviews"))
    finally:
        browser.close()
