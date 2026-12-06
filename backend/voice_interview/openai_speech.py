"""Transcribe an already validated, bounded voice turn without writing an audio file."""
import io
import os
import wave

from openai import OpenAI

from .speech import RATE


def transcribe(samples, language):
    with io.BytesIO() as buffer:
        with wave.open(buffer, "wb") as audio:
            audio.setparams((1, 2, RATE, 0, "NONE", ""))
            audio.writeframes((samples * 32768).astype("<i2").tobytes())
        buffer.seek(0)
        with OpenAI(timeout=35, max_retries=0) as client:
            result = client.audio.transcriptions.create(
                model=os.environ.get("TRANSCRIPTION_MODEL", "gpt-4o-mini-transcribe"),
                language=language, file=("answer.wav", buffer, "audio/wav"),
            )
    return result.text
