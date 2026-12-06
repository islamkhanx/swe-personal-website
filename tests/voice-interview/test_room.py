"""Browser-to-HTTP exercises. Only the Clerk identity UI and microphone device are fixtures."""
import base64
import json
import re
from pathlib import Path

import pytest
from playwright.sync_api import expect, sync_playwright

from qa_browser import chromium_launch_options

ROOT = Path(__file__).resolve().parents[2]


@pytest.fixture
def chromium():
    with sync_playwright() as runner:
        browser = runner.chromium.launch(**chromium_launch_options())
        yield browser
        browser.close()


def identity(page, site, owner="voice-qa-browser"):
    script = """
        const signedIn = !sessionStorage.getItem('qa-signed-out');
        window.Clerk = {
          user: signedIn ? {id: %s} : null, session: signedIn ? {getToken: async () => %s} : null,
          load: async () => {}, addListener: () => () => {},
          signOut: () => { sessionStorage.setItem('qa-signed-out', '1'); location.reload() },
          redirectToSignIn: () => { sessionStorage.removeItem('qa-signed-out'); location.reload() }
        }
    """ % (json.dumps(owner), json.dumps(site.token(owner)))
    page.route("https://voice-qa.invalid/**", lambda route: route.fulfill(
        content_type="application/javascript", headers={"Access-Control-Allow-Origin": "*"},
        body=script if "clerk.browser.js" in route.request.url else ""))


def fake_device(page, recordings):
    files = [base64.b64encode(path.read_bytes()).decode() for path in recordings]
    page.add_init_script("""
        const fixtures = %s;
        let index = 0;
        window.qaTracks = [];
        window.qaTiming = {ends: [], next: null, saved: null};
        const originalPlay = HTMLMediaElement.prototype.play;
        HTMLMediaElement.prototype.play = function (...args) {
          if (this.src.endsWith("-2.mp3")) this.addEventListener('playing', () => {
            qaTiming.next = performance.now()
          }, {once: true});
          return originalPlay.apply(this, args);
        };
        new MutationObserver(() => {
          if (!qaTiming.saved && document.querySelector('main h1')?.textContent === 'Interview complete')
            qaTiming.saved = performance.now()
        }).observe(document, {subtree:true, childList:true, characterData:true});
        navigator.mediaDevices.getUserMedia = async () => {
          const audio = new AudioContext();
          await audio.resume();
          const source = audio.createBufferSource();
          const bytes = Uint8Array.from(atob(fixtures[index++]), c => c.charCodeAt(0));
          source.buffer = await audio.decodeAudioData(bytes.buffer);
          const dest = audio.createMediaStreamDestination();
          source.connect(dest);
          source.onended = () => { qaTiming.ends.push(performance.now()); setTimeout(() => audio.close(), 2500) };
          const ready = new MutationObserver(() => {
            if (document.querySelector('.vi-meter')) { ready.disconnect(); source.start(audio.currentTime + .2) }
          });
          ready.observe(document, {subtree:true, childList:true});
          window.qaTracks.push(...dest.stream.getTracks());
          return dest.stream;
        }
    """ % json.dumps(files))


def check_axe(page):
    page.add_script_tag(path=str(ROOT / "frontend/voice-interview/node_modules/axe-core/axe.min.js"))
    issues = page.evaluate("""async () => (await axe.run(document, {
      runOnly: {type:'tag', values:['wcag2a','wcag2aa','wcag21a','wcag21aa']}
    })).violations.map(v => [v.id, v.nodes.length])""")
    assert issues == []


def test_vi09_keyboard_and_accessibility(chromium, site):
    page = chromium.new_page(viewport={"width": 390, "height": 844})
    try:
        page.goto(site.url + "/kk/projects/interview")
        page.keyboard.press("Tab")
        expect(page.locator(":focus")).to_have_attribute("href", "#voice-main")
        page.keyboard.press("Enter")
        expect(page.locator("main")).to_be_focused()
        check_axe(page)
        identity(page, site)
        page.goto(site.url + "/en/app/interviews")
        expect(page.get_by_label("Interview language")).to_be_visible()
        check_axe(page)
    finally:
        page.close()


def test_vi10_denied_microphone_can_retry(chromium, fast_site):
    page = chromium.new_page()
    try:
        identity(page, fast_site)
        page.add_init_script("""navigator.mediaDevices.getUserMedia = async () => {
          throw new DOMException('QA denial', 'NotAllowedError')
        }""")
        session = fast_site.create(owner="voice-qa-browser")
        page.goto(fast_site.url + "/ru/app/interviews/" + session)
        page.get_by_role("button", name="Записать ответ").click()
        expect(page.get_by_role("alert")).to_contain_text("Доступ к микрофону запрещён")
        expect(page.get_by_role("button", name="Записать ответ")).to_be_enabled()
        assert not fast_site.http("GET", "/" + session, owner="voice-qa-browser").json()["answers"]
    finally:
        page.close()


def test_vi11_switch_ui_preserves_session_and_language(chromium, fast_site):
    page = chromium.new_page(viewport={"width": 320, "height": 780})
    try:
        identity(page, fast_site)
        page.goto(fast_site.url + "/en/app/interviews")
        page.get_by_label("Interview language").select_option("kk")
        page.get_by_role("button", name="Start interview").click()
        question = json.loads((ROOT / "backend/voice_interview/role_questions.json").read_text())["java"]["kk"][0]
        expect(page.get_by_text(question)).to_be_visible()
        session = page.url.split("/")[-1]
        page.get_by_role("link", name="Русский").click()
        expect(page.locator("html")).to_have_attribute("lang", "ru")
        assert page.url.endswith("/ru/app/interviews/" + session)
        expect(page.get_by_text(question)).to_have_attribute("lang", "kk")
        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
    finally:
        page.close()


@pytest.mark.parametrize("language", ["en", "kk", "ru"])
def test_vi12_record_two_turns_without_finish_button(chromium, site, audio_dir, record_property, language):
    page = chromium.new_page(viewport={"width": 390, "height": 844})
    try:
        identity(page, site)
        fake_device(page, [audio_dir / f"{language}-1.wav", audio_dir / f"{language}-2.wav"])
        page.goto(site.url + "/en/app/interviews")
        page.get_by_label("Interview language").select_option(language)
        page.get_by_role("button", name="Start interview").click()
        expect(page.get_by_role("heading", name="Question 1")).to_be_visible()
        page.get_by_role("button", name="Record answer").click()
        expect(page.get_by_text("Listening", exact=True)).to_be_visible()
        expect(page.get_by_role("heading", name="Question 2")).to_be_visible(timeout=90000)
        assert page.evaluate("qaTracks.every(t => t.readyState === 'ended')")
        page.get_by_role("button", name="Record answer").click()
        expect(page.get_by_role("heading", name="Interview complete")).to_be_visible(timeout=90000)
        scripts = json.loads(Path(__file__).with_name("speech-scripts.json").read_text())[language]
        for i, script in enumerate(scripts):
            expect(page.locator("blockquote").nth(i)).to_contain_text(re.compile(re.escape(script["detail"]), re.I))
            expect(page.locator("blockquote").nth(i)).to_have_attribute("lang", language)
        assert page.evaluate("qaTracks.every(t => t.readyState === 'ended')")
        timing = page.evaluate("qaTiming")
        assert len(timing["ends"]) == 2 and timing["saved"] and timing["next"]
        record_property("end_to_next_question_ms", round(timing["next"] - timing["ends"][0]))
        record_property("end_to_assessment_ms", round(timing["saved"] - timing["ends"][1]))
        check_axe(page)
        session_url = page.url
        page.get_by_role("link", name="All interviews").click()
        expect(page.locator('a[href="' + session_url.split(site.url)[1] + '"]')).to_be_visible()
        page.goto(session_url)
        expect(page.get_by_role("heading", name="Interview complete")).to_be_visible()
    finally:
        page.close()


def test_vi13_playback_and_asset_formats(chromium, site):
    page = chromium.new_page()
    try:
        for lang in ("en", "ru", "kk"):
            page.goto(site.url + f"/{lang}/projects/interview")
            for i in (1, 2):
                seconds = page.evaluate("""async path => {
                  const audio = new AudioContext();
                  const result = await fetch(path);
                  const clip = await audio.decodeAudioData(await result.arrayBuffer());
                  await audio.close();
                  return clip.duration;
                }""", f"/voice-assets/q1-{lang}-{i}.mp3")
                assert 1 < seconds < 20
    finally:
        page.close()


def test_vi14_lost_response_ui_refresh(chromium, fast_site, audio_dir):
    page = chromium.new_page()
    try:
        identity(page, fast_site)
        fake_device(page, [audio_dir / "en-1.wav"])
        session = fast_site.create(owner="voice-qa-browser")
        page.goto(fast_site.url + "/en/app/interviews/" + session)
        def lose_ack(route):
            assert route.fetch().ok
            route.abort("failed")
        page.route("**/turns/1", lose_ack)
        page.get_by_role("button", name="Record answer").click()
        expect(page.get_by_role("alert")).to_contain_text("Connection interrupted", timeout=20000)
        page.get_by_role("button", name="Refresh saved progress").click()
        expect(page.get_by_role("heading", name="Question 2")).to_be_visible()
        assert len(fast_site.http("GET", "/" + session, owner="voice-qa-browser").json()["answers"]) == 1
    finally:
        page.close()
