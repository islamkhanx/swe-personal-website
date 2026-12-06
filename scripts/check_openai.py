"""An opt-in release check using the site's published fictional material."""
import os
from pathlib import Path

from openai import OpenAI, OpenAIError

from backend.video_generation.provider import generate_with_openai
from backend.video_generation.render import render_video


def main():
    # Use only the fictional library example for provider and media verification.
    note = (
        "In a library catalogue, Mina searches for a book and checks which branch has a copy. "
        "The catalogue marks each copy as available or on loan.\n\n"
        "If every copy is on loan, Mina places a reservation. The library adds her to a queue "
        "and keeps the reservation visible in her account.\n\n"
        "When the library sets a copy aside, Mina gets a notification naming the pickup branch. "
        "She checks the pickup deadline and collects the book at the counter."
    )
    story = generate_with_openai(note, "en")
    assert len(story.scenes) == 3
    narrations = [scene.narration for scene in story.scenes]
    combined = " ".join(narrations).lower()
    assert all(any(word in combined for word in group) for group in (
        ("catalog", "search"), ("queue", "wait", "reserv"), ("notif", "pickup", "collect"),
    )), "Storyboard narration did not cover the three parts of the sample"
    print(f"Provider check passed: narration words per scene {[len(s.split()) for s in narrations]}", flush=True)
    media, durations = render_video([scene.model_dump() for scene in story.scenes])
    assert media[4:8] == b"ftyp" and len(durations) == 3 and min(durations) > 0
    print(f"Provider check passed: narrated MP4, {len(media)} bytes, "
          f"scene durations {[round(d, 1) for d in durations]}", flush=True)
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
