# Requirements traceability matrix

The baseline has 19 acceptance criteria. TC IDs refer to the [site acceptance register](../acceptance-tests.md). The local voice result and the full release result are independent. A cross-feature criterion needs evidence from every listed feature before it can pass on the release.

| Criterion | Story | Acceptance target | Site test | Voice evidence to execute | Full release result |
| --- | --- | --- | --- | --- | --- |
| AC-01 | US-01 | Both public project examples | TC-01 | Interview demo, navigation and locale parity | Pending |
| AC-02 | US-01 | Sign-in before either live operation | TC-02 | Interview entry and unauthenticated API | Pending |
| AC-03 | US-02 | Note produces relevant previewable scenes | TC-03 | Storyboard owner | Pending |
| AC-04 | US-02 | Scene edit changes preview | TC-04 | Storyboard owner | Pending |
| AC-05 | US-03 | Two spoken answers and automatic turn detection | TC-05 | Capture, end of speech and two turn commits | Pending |
| AC-06 | US-03 | Assessment refers to actual answers | TC-06 | Final assessment and source excerpts | Pending |
| AC-07 | US-04 | Reopen saved work after sign-in | TC-07 | Ordered private dialogue and assessment | Pending |
| AC-08 | US-04 | Audio deletion after transcription, failure and crash | TC-08 | Memory-only processing, storage and controlled crash | Pending |
| AC-09 | US-05 | Storyboard generation/edit/preview in three languages | TC-09 | Storyboard owner | Pending |
| AC-10 | US-05 | Spoken questions, recognition and feedback in kk/ru/en | TC-10 | Three-language speech and UI checks | Pending |
| AC-11 | US-06 | Assessor can locate required public content | TC-11 | Portfolio and submission owners | Pending |
| AC-12 | US-06 | Trace tested HTTPS release to source | TC-12 | Public deployment smoke and source revision | Pending |
| AC-13 | US-07 | Fixed public and protected profile sections | TC-13 | Profile and identity owners | Pending |
| AC-14 | US-07 | Each account can read only its own saved work | TC-14 | Voice list and direct-access isolation | Pending |
| AC-15 | US-01 | Discover the owner's background and projects | TC-15 | Portfolio navigation owner | Pending |
| AC-16 | US-01 | Public contact and privacy in each language | TC-16 | Portfolio owner | Pending |
| AC-17 | US-02 | Recover one storyboard from an ambiguous retry | TC-24 | Storyboard owner | Pending |
| AC-18 | US-03 | Restore committed interview turns exactly once | TC-25 | Lost acknowledgement, concurrent submissions and resume after restart | Pending |
| AC-19 | US-08 | Authenticated MCP and HTTP permission parity | TC-26 | Shared identity and MCP owners | Pending |

Voice quality checks contribute to TC-17 (responsive layouts), TC-19 (keyboard and accessibility), TC-21 (timing), TC-22 (reproducibility) and TC-23 (language and errors). Browser compatibility and deployed website checks are tracked separately. Record each execution with its environment, actual result and limits.
