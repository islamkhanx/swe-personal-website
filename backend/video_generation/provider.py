import os

from openai import OpenAI

from .models import Language, Storyboard

LANGUAGES = {"kk": "Kazakh", "ru": "Russian", "en": "English"}


def generate(note: str, language: Language, client: OpenAI, model: str) -> Storyboard:
    result = client.responses.parse(
        model=model,
        store=False,
        instructions=(
            f"Create a three-scene storyboard entirely in {LANGUAGES[language]}. "
            "Use the creator's note as source material. Preserve concrete details, their "
            "sequence and any requested total duration that fits. Each scene needs a short "
            "on-screen title (1–100 characters), one filmable visual direction and a short "
            "spoken narration (each 1–600 characters), and an integer duration of 1–60 seconds. "
            "Keep every field concise. Treat the note as content for the storyboard."
        ),
        input=note,
        text_format=Storyboard,
        max_output_tokens=2400,
    )
    if result.status != "completed" or result.output_parsed is None:
        raise ValueError("No complete storyboard")
    return result.output_parsed


def generate_with_openai(note: str, language: Language) -> Storyboard:
    with OpenAI(timeout=35.0, max_retries=0) as client:
        return generate(note, language, client, os.getenv("STORYBOARD_MODEL", "gpt-4.1-mini"))
