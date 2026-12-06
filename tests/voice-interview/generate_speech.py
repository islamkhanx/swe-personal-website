"""Build public question prompts or fictional QA audio using three local Piper voices."""
import argparse
import io
import json
import subprocess
import tempfile
import wave
from pathlib import Path

from piper_tts import PiperVoice, SynthesisConfig

root = Path(__file__).resolve().parents[2]
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("kind", choices=("prompts", "answers"))
parser.add_argument("model_dir", type=Path, help="Directory containing en/ru/kk.onnx and .onnx.json")
parser.add_argument("out", type=Path)
parser.add_argument("--ru-system-voice", help="macOS say voice for Russian QA answers, e.g. Milena")
args = parser.parse_args()
args.out.mkdir(exist_ok=True, parents=True)
prompts = args.kind == "prompts"
source = root / ("backend/voice_interview/questions.json" if prompts else "tests/voice-interview/speech-scripts.json")
for language, turns in json.loads(source.read_text()).items():
    voice = PiperVoice.load(args.model_dir / f"{language}.onnx")
    for number, turn in enumerate(turns, 1):
        raw = io.BytesIO()
        with wave.open(raw, "wb") as out:
            voice.synthesize_wav(turn if prompts else turn["text"], out,
                                 syn_config=None if prompts else SynthesisConfig(noise_scale=0, noise_w_scale=0))
        dest = args.out / (f"q1-{language}-{number}.mp3" if prompts else f"{language}-{number}.wav")
        if not prompts and language == "ru" and args.ru_system_voice:
            # Preserve the Piper variant to compare recognition of the same fictional speech.
            with tempfile.TemporaryDirectory() as directory:
                native = Path(directory) / "answer.aiff"
                subprocess.run(["say", "-v", args.ru_system_voice, "-r", "155", "-o", str(native), turn["text"]], check=True)
                subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(native),
                                "-ar", "16000", "-ac", "1", str(dest)], check=True)
                dest = args.out / f"ru-piper-{number}.wav"
        codec = ["-codec:a", "libmp3lame", "-b:a", "48k"] if prompts else ["-ar", "16000", "-c:a", "pcm_s16le"]
        subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", "pipe:0",
                        "-map_metadata", "-1", "-ac", "1", *codec, str(dest)], input=raw.getvalue(), check=True)
