"""Render a saved storyboard as a narrated H.264 presentation."""
import html
import os
import subprocess
import wave
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from tempfile import TemporaryDirectory
from threading import BoundedSemaphore
from textwrap import wrap

from openai import OpenAI

from .slides import slide

SAMPLE_RATE = 24_000
MAX_SPEECH_SECONDS = 180
RENDER_SLOT = BoundedSemaphore(1)


class RenderBusy(Exception):
    pass


class RenderFailed(Exception):
    pass


def narrate(scene):
    with OpenAI(timeout=35, max_retries=0) as client:
        with client.audio.speech.with_streaming_response.create(
            model=os.getenv("STORYBOARD_TTS_MODEL", "gpt-4o-mini-tts"),
            voice="alloy", input=scene["narration"], response_format="pcm",
        ) as response:
            pcm = bytearray()
            for chunk in response.iter_bytes():
                pcm.extend(chunk)
                if len(pcm) > MAX_SPEECH_SECONDS * SAMPLE_RATE * 2:
                    raise RenderFailed("Speech exceeded the scene limit")
    if not pcm or len(pcm) % 2:
        raise RenderFailed("Incomplete PCM audio")
    return pcm


def subtitle_timestamp(seconds):
    whole, millis = divmod(round(seconds * 1000), 1000)
    minutes, whole = divmod(whole, 60)
    hours, minutes = divmod(minutes, 60)
    return f"{hours:02d}:{minutes:02d}:{whole:02d},{millis:03d}"


def compose(scenes, work):
    frames = []
    captions = []
    durations = []
    clock = 0
    with wave.open(str(work / "speech.wav"), "wb") as audio, ThreadPoolExecutor(max_workers=3) as pool:
        audio.setparams((1, 2, SAMPLE_RATE, 0, "NONE", "not compressed"))
        for index, (scene, pcm) in enumerate(zip(scenes, pool.map(narrate, scenes), strict=True)):
            speech_seconds = len(pcm) / (2 * SAMPLE_RATE)
            samples = max(scene["seconds"] * SAMPLE_RATE, len(pcm) // 2)
            duration = samples / SAMPLE_RATE
            durations.append(duration)
            audio.writeframesraw(pcm)
            audio.writeframesraw(bytes(samples * 2 - len(pcm)))
            filename = f"slide-{index}.png"
            slide(scene, index, len(scenes), work / filename)
            frames.extend([f"file '{filename}'", f"duration {duration:.6f}"])
            phrases = wrap(" ".join(scene["narration"].split()), 76, break_on_hyphens=False)
            letters = sum(map(len, phrases))
            progress = 0
            for phrase in phrases:
                start = clock + speech_seconds * progress / letters
                progress += len(phrase)
                end = clock + speech_seconds * progress / letters
                captions.append(f"{len(captions)+1}\n{subtitle_timestamp(start)} --> {subtitle_timestamp(end)}\n"
                                f"{html.escape(phrase)}\n")
            clock += duration
    # The concat demuxer uses the next image timestamp to hold the final slide.
    frames.append(f"file '{filename}'")
    (work / "slides.txt").write_text("\n".join(frames) + "\n", encoding="utf-8")
    (work / "captions.srt").write_text("\n".join(captions), encoding="utf-8")
    subprocess.run([
        "ffmpeg", "-nostdin", "-hide_banner", "-loglevel", "error", "-threads", "1",
        "-f", "concat", "-safe", "1", "-i", "slides.txt", "-i", "speech.wav", "-i", "captions.srt",
        "-map", "0:v:0", "-map", "1:a:0", "-map", "2:s:0",
        "-c:v", "libx264", "-threads", "1", "-preset", "veryfast", "-tune", "stillimage",
        "-pix_fmt", "yuv420p", "-g", "1", "-bf", "0", "-fps_mode", "vfr", "-c:a", "aac", "-b:a", "96k", "-c:s", "mov_text",
        "-movflags", "+faststart", "storyboard.mp4",
    ], cwd=work, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True, timeout=45)
    return (work / "storyboard.mp4").read_bytes(), durations


def render_video(scenes):
    if not RENDER_SLOT.acquire(blocking=False):
        raise RenderBusy
    try:
        with TemporaryDirectory(prefix="storyboard-video-") as directory:
            return compose(scenes, Path(directory))
    finally:
        RENDER_SLOT.release()
