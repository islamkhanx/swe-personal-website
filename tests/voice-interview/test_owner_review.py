"""Regression cases from the owner's walkthrough. Real HTTP, storage and production UI."""
from uuid import uuid4

import httpx
import pytest
from playwright.sync_api import expect

from test_room import chromium, identity
from test_service import put

OWNER = "voice-qa-browser"
ANSWERS = {"java": ("1", "2"), "data": ("2", "3"), "ml": ("75", "60")}
SUBJECT = {"java": "hashset", "data": "count(price)", "ml": "precision"}


def start_session(site, role=None, language="en"):
    data = {"session_id": str(uuid4()), "language": language}
    if role is not None:
        data["role"] = role
    reply = site.http("POST", owner=OWNER, json=data)
    assert reply.is_success, reply.text
    return reply.json()


def complete_session(site, session, answers):
    control = site.controls / "answer.txt"
    try:
        for turn, answer in enumerate(answers, 1):
            control.write_text(answer, encoding="utf-8")
            reply = put(site, session["id"], turn, owner=OWNER)
            assert reply.is_success, reply.text
        return reply.json()
    finally:
        control.unlink(missing_ok=True)


@pytest.mark.parametrize("role", ANSWERS)
def test_vi18_factual_track_in_each_language(chromium, fast_site, role):
    page = chromium.new_page()
    try:
        identity(page, fast_site)
        for language in ("en", "ru", "kk"):
            page.goto(fast_site.url + "/en/app/interviews")
            page.get_by_label("Interview role").select_option(role)
            page.get_by_label("Interview language").select_option(language)
            expect(page.get_by_role("heading", name="Scoring criteria")).to_be_visible()
            page.get_by_role("button", name="Start interview").click()
            expect(page.get_by_role("heading", name="Question 1")).to_be_visible()
            session = fast_site.http("GET", "/" + page.url.rsplit("/", 1)[1], owner=OWNER).json()
            assert (session["role"], session["language"]) == (role, language)
            assert len(session["questions"]) == 2
            first, second = session["questions"]
            assert SUBJECT[role] in first["text"].casefold()
            assert second["text"] != first["text"]
            expect(page.get_by_text(first["text"], exact=True)).to_have_attribute("lang", language)
            for number, question in enumerate(session["questions"], 1):
                assert question["audio"] == f"/voice-assets/v2-{role}-{language}-{number}.mp3"
                duration = page.evaluate("""async url => {
                    const context = new AudioContext();
                    try {
                        const response = await fetch(url);
                        if (!response.ok) throw new Error(response.status);
                        return (await context.decodeAudioData(await response.arrayBuffer())).duration;
                    } finally { await context.close(); }
                }""", question["audio"])
                assert duration > 1
            result = complete_session(fast_site, session, ANSWERS[role])
            assert result["result"]["score"] == 2
    finally:
        page.close()


def test_vi19_questions_answers_and_feedback_remain_paired(chromium, fast_site):
    page = chromium.new_page()
    try:
        identity(page, fast_site)
        for role, answers in (("data", ANSWERS["data"]), (None, ("I removed a duplicate.", "I checked both totals."))):
            result = complete_session(fast_site, start_session(fast_site, role), answers)
            page.goto(fast_site.url + "/en/app/interviews/" + result["id"])
            for i, item in enumerate(result["assessment"]):
                turn = page.locator(f'[data-turn="{i + 1}"]')
                expect(turn.get_by_role("heading", name=f"Question {i + 1}")).to_be_visible()
                expect(turn.locator(".vi-question")).to_have_text(result["questions"][i]["text"])
                expect(turn.locator("blockquote")).to_have_text(answers[i])
                expect(turn.get_by_text(item["advice"], exact=True)).to_be_visible()
            if role is None:
                assert result["result"] is None
                expect(page.locator(".vi-result")).to_have_count(0)
            else:
                assert "COUNT(*)" in result["questions"][1]["text"]
    finally:
        page.close()


@pytest.mark.parametrize("answers,points", [(("0", "0"), 0), (("1", "0"), 1), (("1", "2"), 2)])
def test_vi20_scores_boundary_and_reopened_result(chromium, fast_site, answers, points):
    result = complete_session(fast_site, start_session(fast_site, "java"), answers)
    assert result["result"] == {"score": points, "max_score": 2, "pass_score": 1, "passed": points >= 1}
    assert [item["score"] for item in result["assessment"]] == [int(a == b) for a, b in zip(answers, ANSWERS["java"])]
    page = chromium.new_page()
    try:
        identity(page, fast_site)
        url = fast_site.url + "/en/app/interviews/" + result["id"]
        page.goto(url)
        for visit in range(2):
            panel = page.locator(".vi-result")
            expect(panel.get_by_text("Pass" if points else "No pass", exact=True)).to_be_visible()
            expect(panel).to_contain_text(f"{points}/2")
            if visit == 0:
                page.get_by_role("button", name="Sign out").click()
                page.get_by_role("button", name="Sign in with Google").click()
                expect(page).to_have_url(url)
    finally:
        page.close()


@pytest.mark.parametrize("width", [320, 1280])
def test_vi21_vi22_identity_and_keyboard_sign_out(chromium, fast_site, width):
    result = complete_session(fast_site, start_session(fast_site, "ml"), ANSWERS["ml"])
    page = chromium.new_page(viewport={"width": width, "height": 840})
    try:
        identity(page, fast_site)
        routes = ["/en/projects/interview", "/en/app/interviews", "/en/app/interviews/" + result["id"]]
        for path in [*routes, routes[0]]:
            page.goto(fast_site.url + path)
            header = page.get_by_role("banner")
            expect(header.get_by_role("link", name="Islamkhan Serikbayev")).to_be_visible()
            expect(header.get_by_role("button", name="Sign out")).to_be_visible()
            expect(page.get_by_role("main").get_by_role("heading", level=1)).to_be_visible()
            assert page.evaluate("document.documentElement.scrollWidth <= innerWidth + 1")
        button = header.get_by_role("button", name="Sign out")
        for _ in range(25):
            page.keyboard.press("Tab")
            if button.evaluate("el => el === document.activeElement"):
                break
        expect(button).to_be_focused()
        page.keyboard.press("Enter")
        expect(button).to_have_count(0)
        page.goto(fast_site.url + routes[-1])
        expect(page.get_by_role("button", name="Sign in with Google")).to_be_visible()
        assert httpx.get(fast_site.url + "/api/voice/interviews/" + result["id"]).status_code == 401
    finally:
        page.close()
