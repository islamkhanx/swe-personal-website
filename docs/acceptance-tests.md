# Acceptance tests by audience

Use this register to follow a product goal from design to the check on the hosted release. The [requirements](requirements.md#user-stories-and-acceptance-criteria) define the stories and acceptance criteria. Each row below has a stable test ID. When a check runs, record the result, revision, language, device or browser, and a link to the observed evidence. For a failure, link the defect and its retest.

## Portfolio visitors

A portfolio visitor starts at home to learn about the owner, explore the work or get in touch. The design and prototype cover the paths from home to the profile, demos and contact. [Design (ISL-7)](https://linear.app/islamkhanx/issue/ISL-7/review-the-content-inventory-access-model-and-website-design) · [Public portfolio (ISL-13)](https://linear.app/islamkhanx/issue/ISL-13/build-the-public-portfolio-project-demos-and-contact-route)

| Test | Requirement | Story and criterion | Check on the hosted site | Result |
| --- | --- | --- | --- | --- |
| TC-15 | FR-01, FR-02, FR-03, FR-04, FR-05, FR-10 | US-01 / AC-15 | Start at home in a fresh browser. Find the owner’s background, interests and future plans. Choose a project and identify the skill it demonstrates. These paths open without an account. | Planned |
| TC-01 | FR-01, FR-16, NFR-03 | US-01 / AC-01 | Open both project demos from home without signing in. Each shows a sample input and the corresponding result. A recording has captions or a text walkthrough. | Planned |
| TC-16 | FR-06, FR-07, FR-08, NFR-04 | US-01 / AC-16 | In each language, follow the public contact route and read the privacy statement. Verify the owner-approved destination. If a form is selected, use controlled test data. | Planned |
| TC-02 | FR-09, FR-16, NFR-05 | US-01 / AC-02 | From each public demo, try the live action while signed out. The site offers sign-in and starts no job or interview. A direct service request without a session also leaves the operation unstarted. | Planned |

## Video creators

A video creator brings notes, makes editorial choices and checks how a changed scene looks. Design the note input, editable scene and preview together. The prototype is ready for this audience when a creator can see the effect of an edit and reopen the saved storyboard. [Design (ISL-7)](https://linear.app/islamkhanx/issue/ISL-7/review-the-content-inventory-access-model-and-website-design) · [Storyboard (ISL-11)](https://linear.app/islamkhanx/issue/ISL-11/turn-a-note-into-a-saved-editable-storyboard-with-scene-previews)

| Test | Requirement | Story and criterion | Check on the hosted site | Result |
| --- | --- | --- | --- | --- |
| TC-03 | FR-14 | US-02 / AC-03 | Sign in and enter a note with a recognizable subject and detail. Generate a storyboard and open a scene preview. Confirm that the scenes reflect the note. | Planned |
| TC-04 | FR-14 | US-02 / AC-04 | Edit a specific detail in a generated scene. Open its preview and compare the rendered change with the edit. | Planned |
| TC-09 | FR-14, FR-18, NFR-08 | US-05 / AC-09 | Run the note, edit and preview flow once in Kazakh, once in Russian and once in English. Check the generated content and the edited preview in each language. | Planned |

## Interview candidates

An interview candidate wants speaking practice and feedback they can use. Design the path from the public example through microphone access, spoken questions, answers and the final assessment. The prototype must process the candidate’s answers in their chosen language. [Design (ISL-7)](https://linear.app/islamkhanx/issue/ISL-7/review-the-content-inventory-access-model-and-website-design) · [Voice interview (ISL-12)](https://linear.app/islamkhanx/issue/ISL-12/run-a-practice-interview-and-save-the-candidates-assessment)

| Test | Requirement | Story and criterion | Check on the hosted site | Result |
| --- | --- | --- | --- | --- |
| TC-05 | FR-15 | US-03 / AC-05 | Sign in, allow microphone access and start a practice interview. Answer at least two spoken questions aloud and complete the interview on the site. | Planned |
| TC-06 | FR-15 | US-03 / AC-06 | Use an approved sample answer with a distinctive detail. Open the final assessment and verify that its feedback addresses what the candidate actually said. | Planned |
| TC-10 | FR-15, FR-18, NFR-08 | US-05 / AC-10 | Complete a spoken interview in each of Kazakh, Russian and English. Verify the language of the spoken questions, the system’s understanding of the answers, and the language and relevance of the feedback. | Planned |
| TC-08 | NFR-04, NFR-10 | US-04 / AC-08 | With approved test speech, check completed, failed and interrupted runs. After processing or cleanup finishes, inspect service storage, temporary media and logs for residual raw audio. Record the cleanup evidence without retaining the audio. | Planned |

## Shared profiles and saved work

Ownership, sign-in state and named-recipient sharing determine access. Exercise these conditions across the portfolio and both tools. [Prototype (ISL-8)](https://linear.app/islamkhanx/issue/ISL-8/build-the-personal-website-with-two-live-services-and-member-profiles)

| Test | Requirement | Story and criterion | Check on the hosted site | Result |
| --- | --- | --- | --- | --- |
| TC-07 | FR-09, FR-17, NFR-09 | US-04 / AC-07 | Save a storyboard and a final assessment. Sign out and back in, reopen both and edit the storyboard. Repeat after a candidate service restart or redeploy to verify durability. | Planned |
| TC-13 | FR-10, FR-11, FR-12, FR-13, NFR-05, NFR-09 | US-07 / AC-13 | Exercise the agreed visibility control. Share a private profile with one account. The owner can read it and the recipient can find and open it. Direct requests for that profile and its assets disclose no private content to an unrelated account, a guest or the recipient after sign-out. Recheck the grant after a candidate redeploy. | Planned |
| TC-14 | FR-12, FR-17, NFR-05 | US-07 / AC-14 | Open the shared profile as its recipient. Then request the owner’s saved storyboard and assessment from the same account. Both requests must deny access. | Planned |

## Coursework review

The course submission has its own verification story. [Coursework criteria](requirements.md#coursework-review)

| Test | Requirement | Story and criterion | Check on the hosted release or submission | Result |
| --- | --- | --- | --- | --- |
| TC-11 | FR-01, FR-02, FR-03, FR-04, FR-05, FR-06 | US-06 / AC-11 | Start from the submitted demo file. Locate every required content topic, the safe contact method and the privacy statement against the approved inventory. | Planned |
| TC-12 | Course release evidence, NFR-07 | US-06 / AC-12 | Match the public HTTPS URL and tested Render revision to the submitted commit and tag or archive. Follow a requirement through design, implementation, test result and release evidence. | Planned |

## Conditions for the quality and launch reviews

- Run the three audience journeys on desktop and mobile. Record browsers, viewport, language and commit. Check navigation, links, assets, keyboard use, focus, labels, page language, captions and layout with long translations. Switching languages should keep the same topic. Covers FR-07, FR-08, NFR-01, NFR-03 and NFR-08.
- Have at least one other person try the product tasks. Give them a goal, observe where they get stuck and record the fix and retest. Include an invalid note, denied microphone access and an unavailable service in the error checks. Covers NFR-02 and the course’s browser, validation and error-handling checks.
- Record home and sign-in load times, the wait for an editable scene, time between interview turns and time to final feedback. Use the agreed device and network profile. Numeric pass thresholds are an open owner decision under NFR-06.
- Review public assets against the content and consent inventory. Check the documented build and test commands from a clean checkout. Use approved sample material for release evidence and keep private outputs and credentials out of public artifacts. Covers NFR-04, NFR-05 and NFR-07.
- Run the checks on the Render candidate during quality review. For launch, recheck portfolio discovery, both live tools, language coverage and access rules at the final public URL and attach evidence for that deployed commit. [Quality review (ISL-9)](https://linear.app/islamkhanx/issue/ISL-9/test-portfolio-discovery-storyboard-creation-and-interview-practice) · [Render release (ISL-10)](https://linear.app/islamkhanx/issue/ISL-10/release-the-portfolio-and-both-tools-on-render)
