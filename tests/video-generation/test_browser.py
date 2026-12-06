import os
import re
from uuid import uuid4

import pytest
from playwright.sync_api import expect

from backend.video_generation.models import Submission
from backend.video_generation.worker import process
from conftest import SAMPLES, fixture_generator, launch, sign_in

NAMES = {"en": "English", "ru": "Русский", "kk": "Қазақша"}


def test_sb14_public_navigation_scene_selection_and_guest_gate(browser_tab, setup):
    page = browser_tab
    seen = []
    page.on("request", lambda req: seen.append(req.method) if "/api/video/" in req.url else None)
    page.goto(setup.base + "/en/projects/storyboard")
    expect(page.get_by_role("heading", level=1)).to_have_text("Video Presentation Generator")
    expect(page.get_by_text(SAMPLES["input"]["en"])).to_be_visible()
    page.get_by_role("button", name=re.compile("Place a reservation")).click()
    expect(page.locator("figure h3")).to_have_text("Place a reservation.")
    page.get_by_role("link", name="Open app").click()
    expect(page.get_by_role("button", name="Sign in with Google")).to_be_visible()
    assert not seen


def test_sb15_three_language_switches_preserve_the_demo(browser_tab, setup):
    page = browser_tab
    page.goto(setup.base + "/en/projects/storyboard")
    for lang in ("kk", "ru", "en"):
        page.get_by_role("link", name=NAMES[lang]).click()
        expect(page.locator("html")).to_have_attribute("lang", lang)
        expect(page.get_by_text(SAMPLES["input"][lang])).to_be_visible()
        assert page.locator('meta[name="description"]').get_attribute("content")
        assert page.title().startswith(page.get_by_role("heading", level=1).inner_text())


@pytest.mark.parametrize("width", [320, 390, 1280])
def test_sb16_responsive_layout_and_reachable_controls(browser_tab, setup, width):
    page = browser_tab
    page.set_viewport_size({"width": width, "height": 820})
    page.goto(setup.base + "/kk/projects/storyboard")
    expect(page.locator("figure h3")).to_be_visible()
    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth + 1")
    page.locator(".vg-scene-list button").last.click()
    expect(page.locator("figure h3")).to_contain_text("Кітапты алып кету")


def test_sb17_landmarks_names_keyboard_and_focus(browser_tab, setup):
    page = browser_tab
    page.goto(setup.base + "/ru/projects/storyboard")
    expect(page.get_by_role("main")).to_have_count(1)
    for item in page.locator("button:visible,a[href]:visible").all():
        expect(item).to_have_accessible_name(re.compile(r"\S"))
    for _ in range(20):
        page.keyboard.press("Tab")
        if page.evaluate("document.activeElement?.classList.contains('vg-primary')"):
            assert page.evaluate("getComputedStyle(document.activeElement).outlineStyle") != "none"
            break
    else:
        pytest.fail("Open app is unreachable by keyboard")
    page.keyboard.press("Enter")
    expect(page).to_have_url(re.compile(r"/ru/app/storyboards$"))


def test_sb18_signed_in_invalid_note_and_error_recovery(browser_tab, setup, account):
    page = browser_tab
    sign_in(page, setup, account.id)
    page.goto(setup.base + "/ru/app/storyboards")
    page.get_by_role("button", name="Создать раскадровку").click()
    expect(page.get_by_role("alert")).to_contain_text("Введите заметку")
    assert setup.store.list(account.id) == []
    page.get_by_label("Ваша заметка").fill(SAMPLES["input"]["ru"])
    page.route("**/api/video/storyboards", lambda route: route.fulfill(status=503, json={"detail":"unavailable"}))
    page.get_by_role("button", name="Создать раскадровку").click()
    expect(page.get_by_role("alert")).to_contain_text("Сервис недоступен")
    expect(page.get_by_label("Ваша заметка")).to_have_value(SAMPLES["input"]["ru"])


@pytest.mark.parametrize("lang,mobile", [("kk", True), ("ru", False), ("en", False)])
def test_sb19_generate_edit_preview_language_switch_and_reopen(browser_tab, setup, account, lang, mobile):
    page = browser_tab
    if mobile:
        page.set_viewport_size({"width": 320, "height": 860})
    sign_in(page, setup, account.id)
    page.goto(setup.base + f"/{lang}/app/storyboards")
    page.locator("#vg-note").fill(SAMPLES["input"][lang])
    page.get_by_role("radio", name=NAMES[lang]).check()
    with page.expect_navigation():
        page.locator("form button").click()
    board_id = page.url.rsplit("/", 1)[1]
    process(setup.store, board_id, fixture_generator)
    page.locator(".vg-shots button").nth(1).click()
    text = SAMPLES["editExample"][lang]
    page.locator("form textarea").first.fill(text)
    page.locator("form button").click()
    expect(page.locator(".vg-notice")).not_to_be_empty()
    if mobile:
        page.locator(".vg-mobile-tabs button").last.click()
    expect(page.locator("figure .vg-screen-text p")).to_have_text(text)
    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth + 1")
    target = "ru" if lang == "en" else "en"
    page.get_by_role("link", name=NAMES[target]).click()
    expect(page).to_have_url(re.compile(f"/{target}/app/storyboards/{board_id}$"))
    page.locator(".vg-shots button").nth(1).click()
    if mobile:
        page.locator(".vg-mobile-tabs button").last.click()
    expect(page.locator("figure .vg-screen-text p")).to_have_text(text)
    expect(page.locator("figure .vg-screen-text")).to_have_attribute("lang", lang)
    page.goto(setup.base + f"/{target}/app/storyboards")
    page.locator(".vg-history a").click()
    expect(page).to_have_url(re.compile(board_id + "$"))
    expect(page.locator(".vg-shots button")).to_have_count(3)


def test_sb20_browser_recovers_lost_creation_acknowledgement(browser_tab, setup, account):
    page = browser_tab
    sign_in(page, setup, account.id)
    page.goto(setup.base + "/en/app/storyboards")
    ids = []
    def lose_first_response(route):
        if route.request.method != "POST":
            route.continue_()
            return
        ids.append(route.request.post_data_json["submission_id"])
        if len(ids) == 1:
            assert route.fetch().status == 202
            route.abort()
        else:
            route.continue_()
    page.route("**/api/video/storyboards", lose_first_response)
    page.locator("#vg-note").fill(SAMPLES["input"]["en"])
    page.locator("form button").click()
    expect(page.get_by_role("alert")).to_contain_text("unavailable")
    page.reload()
    page.locator("#vg-note").fill(SAMPLES["input"]["en"])
    with page.expect_navigation():
        page.locator("form button").click()
    assert len(ids) == 2 and ids[0] == ids[1]
    assert len(setup.store.list(account.id)) == 1


def test_sb21_second_chromium_build(engines, setup):
    executable = os.getenv("STORYBOARD_SECOND_CHROMIUM")
    if not executable:
        pytest.skip("Set STORYBOARD_SECOND_CHROMIUM to a second Chromium headless-shell executable")
    browser = launch(engines, executable)
    try:
        tab = browser.new_page()
        tab.goto(setup.base + "/kk/projects/storyboard")
        tab.locator(".vg-scene-list button").nth(1).click()
        expect(tab.locator("figure h3")).to_contain_text("Брондау")
        tab.locator("a.vg-primary").click()
        expect(tab.get_by_role("button", name="Google арқылы кіру")).to_be_visible()
    finally:
        browser.close()


def test_sb22_missing_private_storyboard_is_localized(browser_tab, setup, account):
    page = browser_tab
    sign_in(page, setup, account.id)
    page.goto(setup.base + "/kk/app/storyboards/" + str(uuid4()))
    expect(page.get_by_role("alert")).to_contain_text("осы аккаунтқа қолжетімсіз")


def test_sb23_deployed_demo_and_auth_boundary(engines):
    from urllib.parse import urlparse
    import httpx
    url = os.getenv("STORYBOARD_RELEASE_URL", "").rstrip("/")
    if not url:
        pytest.skip("Deployment pending; set STORYBOARD_RELEASE_URL for the HTTPS smoke")
    api_origin = os.getenv("RELEASE_API_ORIGIN", url).rstrip("/")
    origin = urlparse(url)
    assert origin.scheme == "https" and origin.hostname not in ("localhost", "127.0.0.1", "::1")
    browser = launch(engines)
    try:
        page = browser.new_page()
        page.goto(url + "/en/projects/storyboard")
        expect(page.get_by_text(SAMPLES["input"]["en"])).to_be_visible()
        page.locator("a.vg-primary").click()
        expect(page.get_by_role("button", name="Sign in with Google")).to_be_visible()
        assert httpx.get(api_origin + "/api/video/storyboards", timeout=30).status_code in (401, 403)
    finally:
        browser.close()


def test_sb24_sign_out_removes_private_scene_from_open_page(browser_tab, setup, account):
    board = setup.store.create(account.id, Submission(submission_id=uuid4(), language="en", note=SAMPLES["input"]["en"]))
    process(setup.store, board["id"], fixture_generator)
    page = browser_tab
    sign_in(page, setup, account.id)
    page.goto(setup.base + "/en/app/storyboards/" + str(board["id"]))
    expect(page.locator("figure")).to_be_visible()
    page.get_by_role("button", name="Sign out").click()
    expect(page.get_by_role("button", name="Sign in with Google")).to_be_visible()
    expect(page.locator("figure")).to_have_count(0)


def test_sb26_accessibility_scan_on_demo_form_and_editor(browser_tab, setup, account):
    from pathlib import Path
    bundle = Path(__file__).resolve().parents[2] / "frontend/video-generation/node_modules/axe-core/axe.min.js"
    page = browser_tab
    def audit():
        page.add_script_tag(path=str(bundle))
        findings = page.evaluate("""async () => (await axe.run(document, {runOnly: {type:'tag',
                values:['wcag2a','wcag2aa','wcag21a','wcag21aa']}})).violations.map(v => [v.id,v.nodes.map(n => n.target)])""")
        assert findings == []
    page.goto(setup.base + "/kk/projects/storyboard")
    expect(page.locator("figure")).to_be_visible()
    audit()
    sign_in(page, setup, account.id)
    page.goto(setup.base + "/ru/app/storyboards")
    expect(page.locator("form")).to_be_visible()
    audit()
    board = setup.store.create(account.id, Submission(submission_id=uuid4(), language="en", note=SAMPLES["input"]["en"]))
    process(setup.store, board["id"], fixture_generator)
    page.goto(setup.base + "/en/app/storyboards/" + str(board["id"]))
    expect(page.locator("figure")).to_be_visible()
    audit()


@pytest.fixture
def ready_board(setup, account):
    saved = setup.store.create(account.id, Submission(
        submission_id=uuid4(), language="en", note=SAMPLES["input"]["en"]
    ))
    process(setup.store, saved["id"], fixture_generator)
    return setup.base + "/en/app/storyboards/" + str(saved["id"])


def test_sb29_output_language_keyboard_selection(browser_tab, setup, account):
    page = browser_tab
    sign_in(page, setup, account.id)
    page.goto(setup.base + "/en/app/storyboards")
    picker = page.get_by_role("group", name="Storyboard language")
    english = picker.get_by_role("radio", name="English")
    expect(english).to_be_checked()
    page.get_by_label("Your note").focus()
    page.keyboard.press("Tab")
    expect(english).to_be_focused()
    for language in ("kk", "ru", "en"):
        page.keyboard.press("ArrowRight")
        choice = picker.get_by_role("radio", name=NAMES[language])
        expect(choice).to_be_focused()
        expect(choice).to_be_checked()


def test_sb30_edit_narration_updates_preview_and_saved_duration(browser_tab, setup, account, ready_board):
    page = browser_tab
    sign_in(page, setup, account.id)
    page.goto(ready_board)
    narration = page.get_by_role("textbox", name="Narration")
    estimate = page.get_by_label("Estimated duration")
    preview_time = page.locator(".vg-frame-meta span").last
    expect(page.get_by_role("spinbutton")).to_have_count(0)
    narration.fill("Find a book.")
    expect(estimate).to_have_text("2 s")
    expect(preview_time).to_have_text("2 s")
    expanded = "Search the catalogue by title. Select an available copy and reserve it for pickup."
    narration.fill(expanded)
    expect(estimate).to_have_text("6 s")
    expect(preview_time).to_have_text("6 s")
    page.get_by_role("button", name="Save scene").click()
    expect(page.get_by_text("Scene saved.", exact=True)).to_be_visible()
    page.reload()
    expect(narration).to_have_value(expanded)
    expect(estimate).to_have_text("6 s")
    expect(preview_time).to_have_text("6 s")


def test_sb31_create_and_play_saved_revision(engines, setup, account, ready_board, monkeypatch):
    from backend.video_generation import render

    # Replace only external speech synthesis. Request, encoder, media stream and player are real.
    monkeypatch.setattr(render, "narrate", lambda scene: b"\x00\x00" * 24000)
    browser = launch(engines, os.getenv("STORYBOARD_SECOND_CHROMIUM"))
    try:
        page = browser.new_page()
        if not page.evaluate("""document.createElement('video').canPlayType('video/mp4; codecs="avc1.42E01E, mp4a.40.2"')"""):
            pytest.skip("Set STORYBOARD_SECOND_CHROMIUM to an H.264/AAC-capable Chromium for the playback test")
        sign_in(page, setup, account.id)
        page.goto(ready_board)
        create = page.get_by_role("button", name="Create video")
        narration = "Check the library hold confirmation before collecting the book."
        page.get_by_role("textbox", name="Narration").fill(narration)
        expect(create).to_be_disabled()
        page.get_by_role("button", name="Save scene").click()
        expect(page.get_by_text("Scene saved.", exact=True)).to_be_visible()
        board_id = ready_board.rsplit("/", 1)[-1]
        detail = setup.api.get("/api/video/storyboards/" + board_id, headers=account.headers)
        render_path = f"/{board_id}/video?revision={detail.json()['revision']}"
        with page.expect_response(
            lambda r: r.request.method == "POST" and r.url.endswith(render_path), timeout=60000
        ) as response:
            create.click()
        assert response.value.ok and response.value.headers["content-type"] == "video/mp4"
        player = page.locator("video")
        expect(player).to_be_visible()
        expect(page.get_by_role("link", name="Download MP4")).to_have_attribute("href", re.compile("^blob:"))
        page.wait_for_function("document.querySelector('video')?.readyState >= 1")
        assert player.evaluate("(video) => video.videoWidth > 0 && video.duration > 0")
        player.evaluate("""async video => { video.muted = true; await video.play() }""")
        page.wait_for_function("document.querySelector('video').currentTime > 0")
        player.evaluate("video => video.pause()")
        captions = player.locator("track[kind=captions]")
        captions.evaluate("el => { el.track.mode = 'hidden' }")
        page.wait_for_function("document.querySelector('video track').track.cues?.length === 3")
        assert captions.evaluate("el => el.track.cues[0].text") == narration
        page.get_by_role("textbox", name="On-screen title").fill("Revised scene")
        page.get_by_role("button", name="Save scene").click()
        expect(player).to_have_count(0)
    finally:
        browser.close()


def test_sb32_demo_keeps_sign_out_across_navigation(browser_tab, setup, account):
    page = browser_tab
    sign_in(page, setup, account.id)
    page.goto(setup.base + "/en/app/storyboards")
    sign_out = page.get_by_role("button", name="Sign out")
    for link in ("Project demo", "My storyboards", "Project demo"):
        expect(sign_out).to_be_visible()
        page.get_by_role("link", name=link, exact=True).click()
    expect(sign_out).to_be_visible()
    sign_out.click()
    expect(sign_out).to_have_count(0)
    expect(page.get_by_role("heading", name="Video Presentation Generator")).to_be_visible()
    page.get_by_role("link", name="My storyboards").click()
    expect(page.get_by_role("button", name="Sign in with Google")).to_be_visible()
