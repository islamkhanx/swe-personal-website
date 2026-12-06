"""Build public question prompts or fictional QA audio using three local Piper voices."""
import argparse
import io
import json
import subprocess
import tempfile
import wave
from pathlib import Path

from piper_tts import PiperVoice, SynthesisConfig


def spoken_question(text, language):
    terms = {
        "en": {"COUNT(price)": "count of price", "COUNT(*)": "count star", "HashSet": "hash set", "NULL": "null"},
        "ru": {"COUNT(price)": "каунт от прайс", "COUNT(*)": "каунт звёздочка", "HashSet": "хэш сет",
               "Java": "Джава", "price": "прайс", "NULL": "налл", "red": "рэд", "blue": "блу", "precision": "пресижн"},
        "kk": {"COUNT(price)": "каунт прайс", "COUNT(*)": "каунт жұлдызша", "HashSet": "хэш сет",
               "Java": "Джава", "price": "прайс", "NULL": "налл", "red": "рэд", "blue": "блу",
               "precision": "пресижн", "Precision": "Пресижн"},
    }
    for written, spoken in terms[language].items():
        text = text.replace(written, spoken)
    return text


def utterances(root, kind):
    if kind == "role-prompts":
        roles = json.loads((root / "backend/voice_interview/role_questions.json").read_text())
        uses = {}
        for role, languages in roles.items():
            for lang, questions in languages.items():
                items = uses.setdefault(lang, [])
                for turn, question in enumerate(questions, 1):
                    items.append((f"v2-{role}-{lang}-{turn}.mp3", spoken_question(question, lang)))
        return uses
    if kind == "prompts":
        legacy = json.loads((root / "backend/voice_interview/questions.json").read_text())
        return {lang: [(f"q1-{lang}-{i}.mp3", text) for i, text in enumerate(turns, 1)] for lang, turns in legacy.items()}
    scripts = json.loads((root / "tests/voice-interview/speech-scripts.json").read_text())
    return {lang: [(f"{lang}-{i}.wav", turn["text"]) for i, turn in enumerate(turns, 1)] for lang, turns in scripts.items()}


root = Path(__file__).resolve().parents[2]
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("kind", choices=("prompts", "role-prompts", "answers"))
parser.add_argument("model_dir", type=Path, help="Directory containing en/ru/kk.onnx and .onnx.json")
parser.add_argument("out", type=Path)
parser.add_argument("--ru-system-voice", help="macOS say voice for Russian QA answers, e.g. Milena")
args = parser.parse_args()
args.out.mkdir(exist_ok=True, parents=True)
prompts = args.kind != "answers"
for language, turns in utterances(root, args.kind).items():
    voice = PiperVoice.load(args.model_dir / f"{language}.onnx")
    for number, (filename, text) in enumerate(turns, 1):
        raw = io.BytesIO()
        with wave.open(raw, "wb") as out:
            voice.synthesize_wav(text, out,
                                 syn_config=None if prompts else SynthesisConfig(noise_scale=0, noise_w_scale=0))
        dest = args.out / filename
        if not prompts and language == "ru" and args.ru_system_voice:
            # Preserve the Piper variant to compare recognition of the same fictional speech.
            with tempfile.TemporaryDirectory() as directory:
                native = Path(directory) / "answer.aiff"
                subprocess.run(["say", "-v", args.ru_system_voice, "-r", "155", "-o", str(native), text], check=True)
                subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(native),
                                "-ar", "16000", "-ac", "1", str(dest)], check=True)
                dest = args.out / f"ru-piper-{number}.wav"
        codec = ["-codec:a", "libmp3lame", "-b:a", "48k"] if prompts else ["-ar", "16000", "-c:a", "pcm_s16le"]
        subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", "pipe:0",
                        "-map_metadata", "-1", "-ac", "1", *codec, str(dest)], input=raw.getvalue(), check=True)
