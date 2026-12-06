# Local voice interview test results

6 December 2026, Almaty. Tested the built Vue site, FastAPI routes and speech engines from a fresh checkout. [Tested implementation](https://github.com/islamkhanx/swe-personal-website/commit/434f7fd1190fcd0d8556df3fec19cb827539dfff) · [Acceptance matrix](traceability.md) · [Commands and configuration](README.md#run-the-checks)

**38 automated checks passed.** The main pytest run recorded 35 passes and one explicitly deferred Render check. A separate run passed the additional Chromium compatibility case after the shared test file merged. Node recorded two passes. The two standalone browser-engine launch checks were excluded from the successful rerun after their launch failures had been recorded. Native Safari supplied a separate compatibility check. [Per-case pytest results](local-results.csv)

## Environment and evidence

| Component | Observed configuration |
| --- | --- |
| Browser | Playwright 1.55.0 with Chromium 140.0.7339.16 on macOS. VC-13 also ran on Google Chrome for Testing 151.0.7922.34. Single-process mode kept the renderer inside the permitted process. Native Safari separately opened the Kazakh public demo and followed its practice link. |
| Database | Psycopg connected over a private Unix socket to disk-backed PostgreSQL 19.0 compiled to WebAssembly, PGlite 0.6.1. The checks used the shipped SQL schema, application process restarts and independent synthetic accounts. A native multi-process PostgreSQL deployment remains a separate release check. |
| Identity | Ephemeral RSA-signed sessions passed through the production JWT verifier. A browser fixture supplied the synthetic session. Live Google OAuth, Clerk account setup and sign-out against that instance remain shared-platform checks. |
| Speech | Two original fictional answers per language crossed the actual WAV upload, local recognition and commit path. English and Kazakh used language-specific Vosk models. Russian used Whisper large-v3-turbo INT8. The browser got its input from synthetic MediaStream tracks. Physical microphone/noisy-room quality and native-speaker editorial review remain open. |
| Audio privacy | The crash test held a real non-silent PCM input at an instrumented recognizer boundary and killed that worker. It inspected the application temp directory, logs, database column types and recovered session. The real-recognizer tests inspected the temp directory after completion. |
| Deployment | The owner selected local implementation tests and deferred deployment. VC-12 checks the Render commit, three localized public demos, app entries, prompt audio and signed-out API once a URL and SHA are supplied. |

## Cases

| ID | What ran | Result |
| --- | --- | --- |
| VC-01 | Public authored question, answer and matching feedback are visible | Pass |
| VC-02 | Follow the public link to the signed-out room | Pass |
| VC-03 | Check titles, document language and sample content in kk, ru and en | Pass in all three |
| VC-04 | Switch language and keep the same project | Pass |
| VC-05 | Inspect Kazakh text and the practice link at 320, 390 and 1280 CSS px | Pass at all widths |
| VC-06 | Tab to the live-tool entry and follow it with Enter | Pass |
| VC-07 | One main landmark, level-one heading and named interactive controls | Pass |
| VC-08 | Cross-browser public example and entry | Pass in Chromium and native Safari. The standalone Playwright Firefox and WebKit processes exited before navigation on this host. Firefox coverage is pending. |
| VC-09 | Anonymous list, create and direct read requests | Pass for all three requests |
| VC-10 | Anonymous raw-audio submission | Pass, rejected before recording could be processed |
| VC-11 | Authenticated session creation with unsupported language | Pass, validation error |
| VC-12 | Check the deployed public HTTPS site and revision | Deferred by owner |
| VC-13 | Read the Russian public example in Chromium 151 and follow its practice link | Pass |
| VI-01 | Retry session creation, reuse the UUID with another language, send an unknown field | Pass |
| VI-02 | Empty/truncated audio, silence, wrong format, oversized and out-of-order turn | Pass, zero committed answers |
| VI-03 | Two accounts list their work and attempt direct cross-account reads and writes | Pass |
| VI-04 | Expired, premature, pending, malformed, wrong-origin and wrong-issuer sessions | Pass |
| VI-05 | Lose the acknowledgement, restart the API, replay the same turn and reopen after another restart | Pass, one ordered copy per turn and the same assessment |
| VI-06 | Submit the same turn concurrently | Pass, both callers recovered the same single committed answer |
| VI-07 | Fail transcription, then kill a worker mid-turn, inspect storage and repeat the interrupted answer | Pass, zero application audio files at kill and on immediate inspection after exit, within 15 minutes |
| VI-08 | Two real recognitions, audible prompt assets, answer-linked feedback and private reread | Pass in en, ru and kk |
| VI-09 | Keyboard skip link and axe checks on public and signed-in screens | Pass |
| VI-10 | Deny the microphone in Russian and offer a reachable retry | Pass, no answer committed |
| VI-11 | Select Kazakh practice in an English interface and switch the same session to Russian at 320 px | Pass, the saved language and session ID persisted |
| VI-12 | Use the browser microphone pipeline twice, finish both turns by silence, play the second question, see quoted feedback, release both tracks and reopen from history | Pass in en, kk and ru |
| VI-13 | Fetch and decode all six versioned MP3s in the browser | Pass, 3.33–4.66 seconds per prompt |
| VI-14 | Drop the HTTP response after the server commits, then refresh from the browser's error state | Pass, next question restored and first answer appeared once |
| VI-15 | Recognize the same fictional Russian technical answer in a second synthesized voice | Pass on the fixed QA recordings. An earlier synthesis variant lost the word «фильтр». |
| VI-16 | Compare all UI/error keys and require nonempty translations | Pass, Node test |
| VI-17 | Round-trip the nine canonical voice routes and reject unsupported or unrelated routes | Pass, Node test |

## Defects found during execution

- The visible language abbreviations differed from their accessible names. The control now includes the abbreviation and the full language name. The repeat axe scans found zero WCAG A/AA violations on the tested public example, workspace and assessment.
- Chromium's restricted renderer exposed AudioWorklet but never completed loading its module. The recorder now falls back to in-memory PCM capture when startup stalls. Synthetic speakers in the test wait for the visible listening state before answering.
- Multilingual Whisper transcribed parts of the Kazakh sample inconsistently. The dedicated Kazakh recognizer preserved the named city and the duration in the test recording. Russian also showed pronunciation-dependent errors, so the suite includes a second speaker.
- The first measured English CPU run used Whisper and took 18.87 s to the next audible question and 9.11 s to the assessment. The implementation switched English to its smaller recognizer and repeated the browser measurement. Timings are individual observations, including silence detection and inference.


## Browser response times

The synthetic speaker finished its answer, then the test measured the first playback event for the next question and the visible final assessment. The owner set ordinary QA references of 3 seconds and 10 seconds respectively.

| Interview language | End of speech to next question | End of speech to saved assessment |
| --- | ---: | ---: |
| English | 2.16 s | 1.81 s |
| Kazakh | 2.43 s | 1.69 s |
| Russian | 11.12 s | 9.26 s |

Russian exceeded the next-question reference on this CPU. The tested Whisper configuration retained the technical keyword in both fixed Russian speaker fixtures. The two smaller language-specific models met the next-question reference on the English and Kazakh runs. All three assessments were visible within 10 seconds. The measurements cover one scripted browser interview per language.
