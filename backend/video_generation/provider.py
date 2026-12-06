import os

from openai import OpenAI

from .models import Language, Script, Storyboard

LANGUAGES = {"kk": "Kazakh", "ru": "Russian", "en": "English"}


def generate(note: str, language: Language, client: OpenAI, model: str) -> Storyboard:
    result = client.responses.parse(
        model=model,
        store=False,
        instructions=(
            f"Create a three-scene storyboard entirely in {LANGUAGES[language]}. "
            "Use the creator's note as the factual source. Give each scene a distinct part "
            "of the story. Preserve the note's sequence and distribute its concrete details "
            "across the scenes. Write spoken narration a listener can follow without seeing "
            "the screen: explain the scene's main point and develop it with specific facts, "
            "examples or relationships present in the note. For a detailed note aim for "
            "three to five connected sentences per scene; for a sparse note stay brief "
            "rather than repeating details or inventing any. Honor a requested running "
            "time by adjusting the amount of narration. Limit each narration to 600 "
            "characters. Give each scene an on-screen title (up to 100 characters) and a "
            "separate, filmable visual direction (up to 600 characters)."
        ),
        input=note,
        text_format=Script,
        max_output_tokens=2400,
    )
    if result.status != "completed" or result.output_parsed is None:
        raise ValueError("No complete storyboard")
    return Storyboard.model_validate(result.output_parsed.model_dump())


def generate_with_openai(note: str, language: Language) -> Storyboard:
    with OpenAI(timeout=35.0, max_retries=0) as client:
        return generate(note, language, client, os.getenv("STORYBOARD_MODEL", "gpt-4.1-mini"))
