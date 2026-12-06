# Voice implementation evidence

The [recorded owner review](owner-review-2026-12-06/README.md) pairs the owner's narration with seven frames from the deployed interview and links each requested change to its backlog task and retest.

## First implementation prompt

The owner supplied the following text on 6 December 2026, including the encoded space after the first paragraph.

```text
now lets go to implementation. now you will do voice part. in docs, in backend and in frontend explicity split interview voice so that other parts can be made concurrentyly by other agents. first update necessary docs saing that and to tests fot voice interview part:&#x20;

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

The first project change defines the work boundary, routes, API contract, ownership and acceptance matrix before adding application code. See the [contract](README.md) and [matrix](traceability.md).

## First usable output and fixes

The [first published implementation](https://github.com/islamkhanx/swe-personal-website/commit/8fc8afde7055f88ab008c74f7278067e504306e9) contains the independent public example, private room and history, six spoken prompts, capture and transcribing code, account-scoped storage, coaching and executable tests. The [earlier contract commit](https://github.com/islamkhanx/swe-personal-website/commit/4efec294e3a880abffd29d1ef7a945d349b751b3) records the work split before implementation.

Testing surfaced an accessible-name mismatch, a stalled Chromium audio-worklet startup and recognition errors in the initial Kazakh model. The [capture and speech revision](https://github.com/islamkhanx/swe-personal-website/commit/f5be58a5c803f2dad4498ed4461d88b125bebd70) added a bounded PCM fallback and a dedicated Kazakh recognizer. The [tested revision](https://github.com/islamkhanx/swe-personal-website/commit/434f7fd1190fcd0d8556df3fec19cb827539dfff) also improved English response time and tested the complete browser journey in all three languages. [Results and remaining release checks](test-results.md)

The owner selected local implementation testing with deployment pending and explicitly authorized publication of voice code, tests, documentation and the shared links to the project repository. The evidence contains fictional QA data only.

## Owner review and release · 6 December 2026

The owner used a saved Kazakh interview to explain why the prompts needed a factual answer and why the completed-turn count did not answer “Did I pass?” The revision introduced three junior roles, two connected questions per role, a visible scoring rule and consistent portfolio navigation. After deployment the owner reviewed and accepted the changes. [Walkthrough and seven screenshots](owner-review-2026-12-06/README.md) · [Dialogue and release decisions](owner-review-2026-12-06/dialogue.md) · [Retest results](owner-review-2026-12-06/retests.md)
