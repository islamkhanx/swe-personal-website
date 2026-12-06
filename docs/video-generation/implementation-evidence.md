# Video generation implementation evidence

[Conversation and deployment decision](../evidence/design-dialogue-2026-12-06.md#video-generation-dialogue) · [Implementation iterations and retests](../evidence/design-iterations-2026-12-06.md#video-generation-iteration)

The [iteration 2 dialogue](iteration-2-review/dialogue.md) records the owner’s review instructions, corrections and publication approvals. The [release retest](iteration-2-review/release-retest.md) records what shipped and how it was verified.

## First implementation prompt, 6 December 2026

```text
now lets go to implementation. now you will do vdieo generation part - bare minimum with openai api only impl not so heavy as my main project. in docs, in backend and in frontend explicity split as docs say video generation so that other parts can be made concurrentyly by other agents - already going on. first write tests fot voice interview part:&#x20;

- Create a requirements traceability matrix mapping every acceptance criterion to a test and its result.
- Execute at least **12 test cases**, covering:
  - Navigation and links.
  - Language switching and content completeness.
  - Responsive layouts.
  - Forms and input validation, where applicable.
  - Accessibility.
  - Browser compatibility.
  - Error handling.
  - Deployed website functionality.
```

The owner's follow-up was “Keep deployment pending and run the implementation tests locally”.

## First tests and usable output

The first local commit for this request, `730a907`, contains the independent public voice tests. The voice workstream published the identical file before the storyboard implementation. The storyboard code and tests were verified in local commit `faf6a02` and published with identical file contents. [Original public voice tests](https://github.com/islamkhanx/swe-personal-website/blob/8fc8afde7055f88ab008c74f7278067e504306e9/tests/voice-interview/test_public_contract.py) · [Storyboard implementation](https://github.com/islamkhanx/swe-personal-website/commit/e1f030f784ce4469aa30c68bfc9f65ecfc8091b1)

The [ownership contract](README.md) assigns the video backend, Vue frontend, database schema, worker and tests to ISL-11. It follows the accepted scope of the [video creator story](../acceptance-tests.md#video-creators).

The first usable output lets a visitor select one of three scenes from a fictional library reservation walkthrough and open the sign-in gate. A creator can generate three scenes, revise the on-screen title, visual direction, narration and duration, and reopen the saved edit. The screenshot below was taken from the actual local Vue build with the approved fictional CNT-DEMO-01 example.

![Public storyboard demo with the library note and the selected reservation scene](first-usable-output.png)

## Implementation review

- The API commits the account-scoped submission and durable queue task in one transaction. A replay with changed input returns a conflict. The worker's attempt token protects a completed result from a late worker. SB-02–SB-07 and SB-25 cover these paths.
- An ambiguous browser response originally offered a retry that refreshed history. The action now retries the failed operation. The saved submission fingerprint and UUID let a reload recover the accepted creation request without persisting the note in browser storage.
- The visible language codes are part of each link’s accessible name. The mobile editor exposes separate edit and preview controls. The desktop editor shows both panes. UI language changes preserve the storyboard ID and the language of the saved scene. SB-16, SB-17, SB-19 and SB-26 inspect these paths.
- Synthetic identity, provider and speech fixtures are labelled in the [matrix](traceability.md). Browser and provider limits are recorded with their results.
