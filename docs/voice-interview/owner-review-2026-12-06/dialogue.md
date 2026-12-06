# Voice Interview review dialogue and release decisions

6 December 2026 · Swe Personal Website. The owner reviewed the previous deployment in desktop Safari, requested changes, and reviewed the revised release. The [original evidence](README.md) preserves seven cropped frames and ten timestamped excerpts of the spoken feedback.

## From the recording to the backlog

**Owner**

> my review in video, take screenshots from it and text of audio and paste it as evidence, make tasks for backlog and to the tasts

The review opened on the English practice room and continued in a saved Kazakh interview. The owner asked for three factual junior interviews, a follow-up that referred to a specific question, a numerical result with a pass rule, and consistent portfolio branding and sign-out. The sign-out finding extended an existing ticket. The five acceptance cases went into [ISL-23](https://linear.app/islamkhanx/issue/ISL-23).

**Assistant**

> At 00:30–00:37 you highlight the OpenAI transcription notice. I can see the selection, but one phrase is unclear. What change, if any, did you want there?

**Owner**

> Just record the highlight

The [00:30.70 frame](frames/0031-transcription-notice.png) preserves the selection. The owner also specified the destination for the GitHub material.

> Keep the GitHub evidence and tests in the Voice Interview folder

## From request to release

**Owner**

> ok now do this, fast

| Original observation | Change in the deployed release | Task |
| --- | --- | --- |
| 00:00–00:29 · The room offered a language but no developer role. | Candidates choose junior Java developer, data analyst or machine-learning practice independently of Kazakh, Russian or English. Each track has two linked factual questions with recorded prompts. | [ISL-19](https://linear.app/islamkhanx/issue/ISL-19) |
| 00:47–01:02 · The first question was hard to find and the follow-up was too broad. | Each numbered question appears with its answer and feedback. The follow-up builds on the same Java set, SQL data or precision calculation. Existing interviews preserve their original prompts and coaching. | [ISL-20](https://linear.app/islamkhanx/issue/ISL-20) |
| 01:02–01:34 · The result counted answers without telling the candidate whether they passed. | The room explains the rubric. Each correct numerical answer earns one point, and one of two points passes. Saved results show the total, outcome and reason for each mark. The owner requested a scale and left the cutoff to implementation. | [ISL-21](https://linear.app/islamkhanx/issue/ISL-21) |
| 01:34–01:48 and 02:04–02:10 · The interview’s “IS” mark differed from the portfolio. | The interview example, room and saved result use the portfolio mark and owner name, linked to the localized home page. Each screen keeps its own heading. | [ISL-22](https://linear.app/islamkhanx/issue/ISL-22) |
| 01:49–02:04 · Sign out moved between views. | Signed-in visitors can find Sign out in the same header area throughout the interview, including on mobile. | [ISL-18](https://linear.app/islamkhanx/issue/ISL-18) |

Both Render services reported the [implementation commit](https://github.com/islamkhanx/swe-personal-website/commit/43dc3d5ea5f09c41c8d626b98570c1d5e4c1fb10). The [67 passing local test executions](test-executions.csv) included nine browser/API regressions for this review. Hosted checks covered 30 localized routes, all 18 question recordings, the signed-out access boundary and the portfolio identity at mobile and desktop widths. The [retest register](retests.md) records the score boundaries, saved interview checks, viewport sizes and test conditions.

**Assistant’s release update, excerpt**

> The signed-in hosted walkthrough is the remaining check.

## Owner acceptance

After receiving the implementation and hosted-check results, the owner gave this sign-off.

> i reviewd it, its ok now. nice now push all evidence from this dialogue as did with outhers

This is the owner’s acceptance of the revised Voice Interview. The owner gave an overall verdict. The per-case results in the [retest register](retests.md) identify the interactions exercised independently in the local and hosted runs.
