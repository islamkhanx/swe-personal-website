"""Test process only. Instrument one transcription so the test can kill a worker mid-turn."""
import os
import time
from pathlib import Path

from backend.voice_interview.app import create_app


def recognition(samples, language):
    controls = Path(os.environ["VOICE_QA_CONTROLS"])
    if (controls / "fail").is_file():
        raise RuntimeError("simulated recognizer failure")
    if (controls / "hold").is_file():
        (controls / "entered").touch()
        time.sleep(60)
    return {"en": "I compared twelve blue tickets.", "ru": "Я сравнил двенадцать заявок.",
            "kk": "Мен он екі өтінімді салыстырдым."}[language]


app = create_app(recognizer=recognition)
