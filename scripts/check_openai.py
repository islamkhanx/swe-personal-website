"""An opt-in release check using the site's published fictional material."""
import os
from pathlib import Path

from openai import OpenAI, OpenAIError

from backend.video_generation.provider import generate_with_openai


def main():
    # Each explicit check makes one storyboard call and three short transcription calls.
    story = generate_with_openai("A fictional reader finds, reserves and collects a library book.", "en")
    assert len(story.scenes) == 3
    print("Provider check passed: three-scene storyboard", flush=True)
    samples = Path(__file__).resolve().parents[1] / "frontend/voice-interview/public/voice-assets"
    with OpenAI(timeout=35, max_retries=0) as client:
        for language in ("en", "kk", "ru"):
            with (samples / f"q1-{language}-1.mp3").open("rb") as clip:
                transcript = client.audio.transcriptions.create(
                    model=os.environ["TRANSCRIPTION_MODEL"], language=language, file=clip)
            if not transcript.text.strip():
                raise ValueError(f"Empty transcription for {language}")
            print(f"Provider check passed: {language} question transcribed", flush=True)


if __name__ == "__main__":
    try:
        main()
    except OpenAIError as error:
        # Provider error bodies can include credentials or supplied content.
        raise SystemExit(f"Provider check failed: {type(error).__name__}, HTTP {getattr(error, 'status_code', None)}")
