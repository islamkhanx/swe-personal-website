# Voice Interview owner review · 6 December 2026

The owner walked through the deployed Voice Interview in desktop Safari, from the English practice room to an existing two-answer Kazakh interview. The recording shows the saved questions and feedback, then compares the interview header with the portfolio header. Microphone capture and the deployed commit are unverified in this walkthrough.

The source recording is `Screen Recording 2026-12-06 at 22.36.09.mov` (2 min 10.67 s). Times are elapsed from the first frame. All seven screenshots are crops of that recording. Opaque gray masks cover saved candidate answers and excerpts.

## Review transcript

The owner spoke in English. Punctuation and capitalization have been added for readability. Brackets mark indistinct words.

| Time | Owner’s words |
| --- | --- |
| 00:00–00:17 | “Now let’s review the interview platform app. Okay, why here I can’t… why there are no factual questions for some developer roles?” |
| 00:18–00:29 | “Let’s make junior Java developer and junior data analyst and junior machine learning [unclear] questions, so that it’s actually interesting to go through it.” |
| 00:30–00:37 | “Okay, let’s [unclear] this thing.” |
| 00:38–00:45 | “Why evaluation criteria? So, okay, I will actually start with Kazakh.” |
| 00:47–01:02 | “So, question one. Where is question one? Why? This is so broad question. This follow-up is relevant for first question, but how am I supposed to answer it?” |
| 01:02–01:17 | “Why there are no numeric evaluations? I know why there are no numeric evaluations, because this interview is so vague and does not have scales.” |
| 01:18–01:34 | “But you must make interviews that actually have scoring and pass/no pass, and the answers to actually relevant questions. Not so many questions, but you get the idea.” |
| 01:34–01:48 | “Mm, okay. Now I’m interested in why there is IS icon here and this is Interview practice. Then…” |
| 01:49–02:04 | “Why Sign out is here, not there? So that’s very annoying for me that Sign out is here, not there.” |
| 02:04–02:10 | “And why IS? That’s inconsistent with the main website.” |

## Role-specific questions

**00:18.** The start form offers an interview language. The owner asked to choose a junior role and practice a small number of factual questions in Java development, data analysis or machine learning. The word after “machine learning” is indistinct. [ISL-19](https://linear.app/islamkhanx/issue/ISL-19) · VI-18

![Practice room at 00:18, with an interview language selector and a Start interview button.](frames/0018-practice-setup.png)

## Transcription notice

**00:30.70.** The owner selects part of the OpenAI transcription notice. Asked afterward what change to record, the owner answered in chat, “Just record the highlight.” This frame documents that selection.

![The selected text explains that OpenAI receives each recorded answer for transcription.](frames/0031-transcription-notice.png)

## Questions and follow-ups

**01:01.** Under *Your dialogue*, the first Kazakh prompt asks the candidate to describe a problem they solved and what they did. The selected follow-up asks how they checked that the solution worked and what they learned. The owner eventually located both questions and recognized the connection, but found the first too broad and the second difficult to answer concretely. The separate feedback panel labels its entries *Answer 1* and *Answer 2*. [ISL-20](https://linear.app/islamkhanx/issue/ISL-20) · VI-19

![At 01:01 both Kazakh prompts are visible in the saved dialogue. The second prompt is selected. Gray masks cover the answers.](frames/0101-questions.png)

## Scoring and outcome

**01:20.** “Questions answered 2/2” counts completed turns. The result gives written coaching for each answer. The owner asked for an evaluation scale, a numeric result and a pass/no-pass practice outcome. The owner left the scale and cutoff open during the recording. The released rubric awards one point per question, with one of two points required to pass. [ISL-21](https://linear.app/islamkhanx/issue/ISL-21) · VI-20

![At 01:20 the completed interview shows the 2/2 count and two coaching cards. Candidate excerpts are masked.](frames/0120-assessment.png)

## Portfolio and interview headers

**00:00 and 02:02.** The portfolio pairs its orange mark with the owner’s name. The interview uses an outlined “IS” monogram beside *Interview practice*. The owner asked for consistent site identity across these views. [ISL-22](https://linear.app/islamkhanx/issue/ISL-22) · VI-21

![Portfolio header at 00:00 showing the site mark, owner’s name and Sign out.](frames/0000-portfolio-header.png)

![Practice room at 02:02 showing the IS monogram, the interview title and Sign out below the header.](frames/0202-room-header.png)

## Sign out across pages

**01:55.** The interview example header shows project navigation and languages. During the same walkthrough, the practice room shows *Sign out* beside the page heading (02:02), while the portfolio places it at the right end of its header (00:00). The owner pointed back toward the header when asking for a consistent location. The existing storyboard Sign out ticket now includes this interview path. [ISL-18](https://linear.app/islamkhanx/issue/ISL-18) · VI-22

![Interview example at 01:55. The header shows project links and language choices and has no Sign out action.](frames/0155-example-header.png)

## Follow-up testing

The [Linear evidence document](https://linear.app/islamkhanx/document/voice-interview-owner-walkthrough-6-december-2026-62e9ffa61f9f) contains the transcript and the same seven frames alongside the project backlog.

[ISL-23](https://linear.app/islamkhanx/issue/ISL-23) tracks five [hosted regression checks](retests.md). The original walkthrough supplies the observations above. The five fixes shipped in [`43dc3d5`](https://github.com/islamkhanx/swe-personal-website/commit/43dc3d5ea5f09c41c8d626b98570c1d5e4c1fb10). The owner reviewed and accepted the release. The [review dialogue](dialogue.md) records the decisions and sign-off. The [retest results](retests.md) give the observed results by environment. [Voice feature task](https://linear.app/islamkhanx/issue/ISL-12) · [Project QA task](https://linear.app/islamkhanx/issue/ISL-9)
