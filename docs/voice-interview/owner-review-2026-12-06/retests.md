# Voice Interview owner-review retests

The [recorded owner walkthrough](README.md) supplies the starting observations. Run these cases on the revised deployment using fictional answers. Record the release commit, role, language, viewport and actual outcome in [ISL-23](https://linear.app/islamkhanx/issue/ISL-23).

| Case and scope | Procedure and expected result | Fix | Hosted retest |
| --- | --- | --- | --- |
| VI-18 · FR-15, FR-18 · AC-05/10 · TC-05/10 | Try the junior Java, data-analyst and machine-learning roles. Change the interview language independently. Check the first written and spoken prompt for each role in kk, ru and en against a factual answer key. Complete a short session in each role and verify that its prompts address that role. | [ISL-19](https://linear.app/islamkhanx/issue/ISL-19) | Pending |
| VI-19 · FR-15, FR-17 · AC-05/06/07 · TC-05/06/07 | Give distinct answers to two connected questions. Identify what part of the first question the follow-up asks about. Reopen the result and locate both numbered questions with their own answer and coaching. Open a pre-change session and verify the original wording and order. | [ISL-20](https://linear.app/islamkhanx/issue/ISL-20) | Pending |
| VI-20 · FR-15, FR-17 · AC-06/07 · TC-06/07 | Read the rubric, scale and pass rule. Use fictional answers with expected scores below, at and above the cutoff. Compare the reported scores, reasoning and pass/no-pass decisions with those expectations. Sign out, sign back in and reopen the result. The recorded outcome should agree. | [ISL-21](https://linear.app/islamkhanx/issue/ISL-21) | Pending |
| VI-21 · NFR-01/02 · TC-17/18 | Compare the site identity on the portfolio, interview example, room and saved result at desktop and mobile widths. The same portfolio mark and name should be recognizable on each page, and the interview should have a distinct page title. | [ISL-22](https://linear.app/islamkhanx/issue/ISL-22) | Pending |
| VI-22 · FR-09, NFR-01/03 · AC-13 · TC-13/17/19 | While signed in, visit portfolio → interview example → practice room → saved result → example. Locate Sign out in the same header area throughout, including on mobile. Activate it with the keyboard and revisit the protected result. The visitor should be prompted to sign in. | [ISL-18](https://linear.app/islamkhanx/issue/ISL-18) | Pending |


## Local regression results · 6 December 2026

All nine browser/API cases in the [owner-review test suite](../../../tests/voice-interview/test_owner_review.py) passed against the built Vue app and FastAPI. The run used Chromium, a disposable PGlite database, synthetic signed account tokens and scripted transcripts sent through the audio submission endpoint.

| Case | Observed locally |
| --- | --- |
| VI-18 | Started all nine role/language combinations from the English room. Each session exposed two prompts, both linked MP3s decoded, and the two factual answers for each role scored 2/2. |
| VI-19 | Reopened a scored SQL interview and a coaching-only interview using the original session format. Both saved views paired their two numbered prompts with the original answers and the corresponding advice. |
| VI-20 | The Java results were 0/2 (no pass), 1/2 (pass) and 2/2 (pass). The same score and outcome appeared after fixture sign-out and sign-in. |
| VI-21 | At 320 and 1280 CSS pixels, the example, room and saved result displayed the owner-name portfolio link in the header and a separate page heading, with no horizontal overflow. |
| VI-22 | At both widths, Sign out remained in the header through example → room → saved result → example. Keyboard activation signed the fixture account out. The saved route requested sign-in and its unauthenticated API returned 401. |

The fixture supplies authentication and the recognized answer text. Live Google sign-in and microphone recognition require separate hosted evidence.
