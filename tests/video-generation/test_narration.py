import os
import re
from uuid import uuid4

import pytest

from backend.video_generation.models import Storyboard, Submission, estimate_seconds
from backend.video_generation.provider import generate_with_openai
from conftest import SAMPLES, fixture_generator, sample_story

API = "/api/video/storyboards"


@pytest.mark.parametrize("lang", ["en", "kk", "ru"])
def test_narration_sdk_computes_duration_for_each_language(lang):
    board = fixture_generator(SAMPLES["input"][lang], lang)
    assert board.model_dump() == sample_story(lang)


@pytest.mark.parametrize(("text", "seconds"), [
    ("Hello!", 1),
    ("  Бір\nекі\tүш  төрт бес алты  ", 3),
    ("один два три четыре пять", 2),
    ("a " * 180, 60),
])
def test_timing_estimates_spoken_words(text, seconds):
    assert estimate_seconds(text) == seconds


def test_timing_legacy_duration_changes_only_with_narration(setup, account):
    submission = Submission(submission_id=uuid4(), language="en", note=SAMPLES["input"]["en"])
    board_id = setup.store.create(account.id, submission)["id"]
    attempt = setup.store.claim(board_id)["attempt"]
    old = Storyboard(**sample_story("en"))
    old.scenes[0].seconds = 29
    setup.store.finish(board_id, attempt, old)
    url = f"{API}/{board_id}/scenes/1"

    # A title edit without seconds preserves a previously saved manual timing.
    fields = old.scenes[0].model_dump(exclude={"seconds"})
    fields["title"] = "Revised library scene"
    result = setup.api.put(url, headers=account.headers, json={"revision": 1, "scene": fields})
    assert result.is_success and result.json()["scenes"][0]["seconds"] == 29

    # A cached client can send its old seconds. The server times the revised narration.
    fields.update(narration="Visit the library and find the book.", seconds=29)
    result = setup.api.put(url, headers=account.headers, json={"revision": 2, "scene": fields})
    assert result.is_success and result.json()["scenes"][0]["seconds"] == 3

    del fields["seconds"]
    fields["narration"] = "Reserve it."
    result = setup.api.put(url, headers=account.headers, json={"revision": 3, "scene": fields})
    assert result.is_success
    assert setup.api.get(f"{API}/{board_id}", headers=account.headers).json()["scenes"][0]["seconds"] == 1


@pytest.mark.skipif(not (os.getenv("OPENAI_API_KEY") and os.getenv("STORYBOARD_LIVE_OPENAI") == "1"),
                    reason="Live narration retest requires an enabled OpenAI provider")
def test_narration_live_detailed_python_note():
    note = """Explain these three steps of a fictional Python library project in order.
The input file is catalogue.csv. One row represents one book. A volunteer exports the file
each morning so a reader can work offline. The reader opens it with the csv module and
turns each row into a dictionary. Keeping the original column names makes reused data easier to check.

The cleaning step writes clean.csv. It trims whitespace from titles, drops rows with missing
book identifiers, and keeps the first occurrence when identifiers repeat. A counter records how
many duplicate rows were removed so the volunteer can explain the difference from the input file.

The final report is called shelves.txt. The script groups the cleaned books by shelf and sorts
shelves by name. It writes one line per shelf with the number of books, which gives the volunteer
a short checklist for a physical stock count. Mention the exact filename for each step."""
    board = generate_with_openai(note, "en")
    for scene, filename in zip(board.scenes, ("catalogue.csv", "clean.csv", "shelves.txt"), strict=True):
        assert filename in scene.narration
        assert len(scene.narration.split()) >= 30
        assert len(re.findall(r"[.!?](?:\s|$)", scene.narration)) >= 2
        assert scene.seconds == estimate_seconds(scene.narration)
