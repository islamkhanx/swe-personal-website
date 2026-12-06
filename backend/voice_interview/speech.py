"""Raw waveforms are bounded in RAM and passed to the recognizer as arrays."""
import io
import json
import os
import wave
from functools import lru_cache

import numpy as np
from fastapi import HTTPException

RATE = 16_000
MAX_SECONDS = 90
MAX_BYTES = RATE * 2 * MAX_SECONDS + 44


def pcm_samples(payload):
    try:
        with wave.open(io.BytesIO(payload), "rb") as wav:
            frames = wav.getnframes()
            if ((wav.getnchannels(), wav.getsampwidth(), wav.getframerate(), wav.getcomptype())
                    != (1, 2, RATE, "NONE") or not RATE // 4 <= frames <= RATE * MAX_SECONDS):
                raise ValueError
            pcm = wav.readframes(frames)
            if len(pcm) != frames * 2:
                raise ValueError
    except (wave.Error, EOFError, ValueError, OverflowError):
        raise HTTPException(422, "invalid_audio") from None
    samples = np.frombuffer(pcm, dtype="<i2").astype(np.float32) / 32768
    if np.max(np.abs(samples)) < 0.005:
        raise HTTPException(422, "no_speech")
    return samples


@lru_cache(maxsize=1)
def speech_model():
    from faster_whisper import WhisperModel

    model = os.getenv("VOICE_WHISPER_MODEL")
    return WhisperModel(model or "Zoont/faster-whisper-large-v3-turbo-int8-ct2",
                        revision=None if model else "846f74797293e5f605d509a6ab5395a1f2f2874e",
                        device="cpu", compute_type="int8", cpu_threads=int(os.getenv("VOICE_CPU_THREADS", "4")))


LOCAL_MODELS = {"en": "vosk-model-small-en-us-0.15", "kk": "vosk-model-small-kz-0.42"}


@lru_cache(maxsize=2)
def local_model(language):
    from vosk import Model

    path = os.getenv(f"VOICE_{language.upper()}_MODEL")
    try:
        return Model(model_path=path) if path else Model(model_name=LOCAL_MODELS[language])
    except SystemExit as exc:
        # Vosk exits when its catalogue cannot resolve a requested model.
        raise RuntimeError("Speech model is unavailable") from exc


def transcribe(samples, language):
    if language in LOCAL_MODELS:
        from vosk import KaldiRecognizer

        recognizer = KaldiRecognizer(local_model(language), RATE)
        pcm = (samples * 32768).astype("<i2")
        passages = []
        for start in range(0, len(pcm), 4000):
            if recognizer.AcceptWaveform(pcm[start:start + 4000].tobytes()):
                passages.append(json.loads(recognizer.Result())["text"])
        passages.append(json.loads(recognizer.FinalResult())["text"])
        return " ".join(part for part in passages if part)

    segments, _ = speech_model().transcribe(samples, language=language, beam_size=5,
                                            condition_on_previous_text=False, vad_filter=True)
    return " ".join(segment.text.strip() for segment in segments if segment.text.strip()).strip()
