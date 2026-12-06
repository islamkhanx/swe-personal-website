# Requirements traceability matrix

The baseline has 19 acceptance criteria. The [voice test results](test-results.md) and [storyboard test results](../video-generation/traceability.md) record local evidence from their respective workstreams. TC IDs refer to the [site acceptance register](../acceptance-tests.md). The local voice result and the full release result are independent. A cross-feature criterion needs evidence from every listed feature before it can pass on the release.

| Criterion | Story | Acceptance target | Site test | Local evidence by workstream | Full release result |
| --- | --- | --- | --- | --- | --- |
| AC-01 | US-01 | Both public project examples | TC-01 | Pass for interview demo and public navigation · VC-01–04 and VC-13. Storyboard SB-14/15/21/28 also covered navigation from the local portfolio through both demos. | Pending on Render |
| AC-02 | US-01 | Sign-in before either live operation | TC-02 | Pass for guest API denial and sign-in boundary · VC-02, VC-09–10, VI-04. Google OAuth requires the shared instance. | Pending on Render |
| AC-03 | US-02 | Note produces relevant previewable scenes | TC-03 | Storyboard SB-01/19/25 passed with provider fixtures. Live output relevance awaits SB-13. | Pending on Render |
| AC-04 | US-02 | Scene edit changes preview | TC-04 | Storyboard SB-01/07/19 passed for previewing and reopening an edit. | Pending on Render |
| AC-05 | US-03 | Two spoken answers and automatic turn detection | TC-05 | Pass locally · VI-12, two spoken answers through a synthetic microphone and automatic end of speech. | Pending on Render |
| AC-06 | US-03 | Assessment refers to actual answers | TC-06 | Pass locally · VI-08, VI-12, two assessment excerpts from the saved answers. | Pending on Render |
| AC-07 | US-04 | Reopen saved work after sign-in | TC-07 | Pass for voice history after app restart and fresh signed requests · VI-03, VI-05, VI-12. Storyboard SB-01/19/24 also cover reopening saved work. Hosted account lifecycle remains pending. | Pending on Render |
| AC-08 | US-04 | Audio deletion after transcription, failure and crash | TC-08 | Pass on the instrumented local path · VI-02, VI-07, VI-08. A forced process kill during a turn left zero application audio files. | Pending on Render |
| AC-09 | US-05 | Storyboard generation/edit/preview in three languages | TC-09 | Storyboard SB-01/15/19 passed with fixtures in all three languages. Real provider output awaits SB-13. | Pending on Render |
| AC-10 | US-05 | Spoken questions, recognition and feedback in kk/ru/en | TC-10 | Pass for the six scripted answers and prompt delivery in three languages · VI-08, VI-13, VI-15. VI-12 also completed the full browser capture journey in every language. | Pending on Render |
| AC-11 | US-06 | Assessor can locate required public content | TC-11 | Outside voice · submission and portfolio TC-11 have no result from this run. | Pending on Render |
| AC-12 | US-06 | Trace tested HTTPS release to source | TC-12 | Deferred by owner · VC-12 is executable when the Render origin and SHA are supplied. | Pending on Render |
| AC-13 | US-07 | Fixed public and protected profile sections | TC-13 | Outside voice · shared profile TC-13 has no result from this run. | Pending on Render |
| AC-14 | US-07 | Each account can read only its own saved work | TC-14 | Pass for voice list, direct reads and writes across two synthetic accounts · VI-03. Storyboard SB-08 also checked cross-account access. | Pending on Render |
| AC-15 | US-01 | Discover the owner's background and projects | TC-15 | Outside voice · homepage/profile TC-15 has no result from this run. | Pending on Render |
| AC-16 | US-01 | Public contact and privacy in each language | TC-16 | Outside voice · contact/privacy TC-16 has no result from this run. | Pending on Render |
| AC-17 | US-02 | Recover one storyboard from an ambiguous retry | TC-24 | Storyboard SB-02–07/20/25 passed for concurrent requests, interrupted workers and ambiguous retries. | Pending on Render |
| AC-18 | US-03 | Restore committed interview turns exactly once | TC-25 | Pass for voice · VI-05–07 and VI-14 exercise an interrupted turn, a lost acknowledgment, concurrent retries and restart. | Pending on Render |
| AC-19 | US-08 | Authenticated MCP and HTTP permission parity | TC-26 | Outside voice · the shared MCP/identity workstream owns TC-26. The voice router accepts the same verified account dependency. | Pending on Render |

Voice quality checks contribute to TC-17 (responsive layouts), TC-19 (keyboard and accessibility), TC-21 (timing), TC-22 (reproducibility) and TC-23 (language and errors). Browser compatibility and deployed website checks are tracked separately. The [local run](test-results.md) records the environment, actual results, browser limits and measured timings.
