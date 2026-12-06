# Synthetic question audio and QA sources

The six public MP3 files speak the six authored questions in [the question bank](../../backend/voice_interview/questions.json). Each session stores its question text and versioned audio path. The text next to **Hear question** is the transcript. All six assets are synthetic speech. No interviewee took part in recording them.

| Output | Piper voice | Voice dataset credit and terms reported by the model card |
| --- | --- | --- |
| q1-en-1.mp3, q1-en-2.mp3 | en_US-ljspeech-medium | Keith Ito, LJ Speech Dataset, public domain. [Voice card](https://huggingface.co/rhasspy/piper-voices/blob/a6a610ca99eea18a5730d7db5b46ad129b80d5ac/en/en_US/ljspeech/medium/MODEL_CARD) |
| q1-ru-1.mp3, q1-ru-2.mp3 | ru_RU-denis-medium | OHF-Voice voice datasets, CC0, fine-tuned from the CC0 Flemish base identified by the authors. [Voice card](https://huggingface.co/rhasspy/piper-voices/blob/a6a610ca99eea18a5730d7db5b46ad129b80d5ac/ru/ru_RU/denis/medium/MODEL_CARD) |
| q1-kk-1.mp3, q1-kk-2.mp3 | kk_KZ-iseke-x_low | Institute of Smart Systems and Artificial Intelligence, Kazakh TTS. Original authored prompts were synthesized using the Iseke voice and encoded as MP3. [Voice card](https://huggingface.co/rhasspy/piper-voices/blob/a6a610ca99eea18a5730d7db5b46ad129b80d5ac/kk/kk_KZ/iseke/x_low/MODEL_CARD) · [Dataset](https://github.com/IS2AI/Kazakh_TTS) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) |

Piper 1.9.0 and FFmpeg generated the prompts offline. The repository distributes these six outputs. Voice weights stay with their upstream publishers. The QA generator can create fictional answers in a temporary directory using the same voices. On macOS it can also synthesize an independent Russian sample using the installed Milena voice. QA recordings and model weights stay outside Git.

The hosted backend sends each submitted turn to OpenAI for transcription. The standalone version supports local recognition with the following models. [Hosted voice configuration](../deployment.md)

For standalone recognition, Russian uses a CTranslate2 INT8 conversion of Whisper large-v3-turbo. The service pins the default model revision and accepts a local model directory for offline use. [Model revision](https://huggingface.co/Zoont/faster-whisper-large-v3-turbo-int8-ct2/tree/846f74797293e5f605d509a6ab5395a1f2f2874e) · [faster-whisper](https://github.com/SYSTRAN/faster-whisper)

English uses Vosk small US English 0.15 and Kazakh uses Vosk small Kazakh 0.42. Both archives contain recognition weights and dictionary data. The service reads the unpacked model and passes waveform samples in memory. [Vosk model catalogue and license](https://alphacephei.com/vosk/models) · [Kazakh model](https://alphacephei.com/vosk/models/vosk-model-small-kz-0.42.zip) · [English model](https://alphacephei.com/vosk/models/vosk-model-small-en-us-0.15.zip)
