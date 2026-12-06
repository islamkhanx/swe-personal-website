# Service screens and agent access

This is the design handoff for [ISL-7](https://linear.app/islamkhanx/issue/ISL-7). The two tools share a signed-in account. A creator works with a note, scenes and a preview. A candidate works through spoken questions and can return to the saved dialogue and feedback.

## Editable wireframes

| Screen | Desktop and mobile design | Recovery behavior |
| --- | --- | --- |
| [Storyboard studio](wireframes/storyboard-service.svg) | Enter from the public example, provide a note and language, select a scene, edit its narration, check the duration estimate, and play the video rendered from the saved revision. | Retain the note on validation or service failure. Follow the same submission or saved board after a lost response. |
| [Interview practice](wireframes/interview-service.svg) | Enter from the public example, choose a practice language, listen to the question, answer aloud and reopen the dialogue with its assessment. | Show microphone permission and processing states. After a disconnect, restore committed answers in order and offer the unfinished turn again. |

The SVGs contain original editable shapes and live text. Their fictional examples illustrate the storyboard flow with MP4 rendering and the shipped interview flow. The same controls and status messages need equivalents in Kazakh, Russian and English. Switching the interface language keeps the work item and its content language. The [storyboard](video-generation/iteration-2-review/README.md) and [interview](voice-interview/owner-review-2026-12-06/README.md) reviews record the owner’s requested changes.

## Agent operations

**Q-06 decision.** A connected agent may find and read its user's saved work. Storyboard and interview history have separate consent scopes so a user can grant access to either collection independently. Creation, editing, retrying a job, rendering, recording and interview control stay in the browser. The MCP surface has four tools and zero resources. It exposes neither profile data nor administrative or deletion operations.

| MCP tool and arguments | Required scope | Equivalent authenticated HTTP read | Result |
| --- | --- | --- | --- |
| `list_storyboards()` | `storyboards:read` | `GET /api/video/storyboards` | The caller's storyboard summaries with IDs, language, status and revision. |
| `get_storyboard(board_id)` | `storyboards:read` | `GET /api/video/storyboards/{board_id}` | The caller's note and generation state, plus scenes and revision when ready. |
| `list_interviews()` | `interviews:read` | `GET /api/voice/interviews` | The caller's sessions with IDs, language, progress and completion status. |
| `get_interview(session_id)` | `interviews:read` | `GET /api/voice/interviews/{session_id}` | The caller's saved questions and committed text answers, plus the assessment when complete. Audio is outside this contract. |

The MCP adapter must derive the account from the verified Clerk OAuth grant for this resource and check the tool's scope before calling the same owner-filtered service as the HTTP adapter. The two ID arguments are UUIDs. No tool accepts an owner or account argument. A request for someone else's ID gets the same unavailable result as a missing ID. The website owner's account follows the same rule.

### Implementation acceptance

[ISL-8](https://linear.app/islamkhanx/issue/ISL-8) owns the MCP adapter and **TC-26** for FR-19 / US-08 / AC-19. The deployed browser/API checks establish the HTTP baseline. Capture the MCP results when the adapter exists.

1. Connect with a grant for one service. List and open that account's saved work and compare the result with its authenticated HTTP read. The other service scope must be enforced independently.
2. Repeat with a second account. Each list contains only its owner's records. Direct reads of the other account's IDs fail, including when a client supplies an unexpected owner argument.
3. Check the four-tool catalogue, the absence of profile resources and write operations, and rejection of missing, expired, revoked or wrong-resource credentials. Check grant revocation separately from website sign-out.
4. Reconnect after a service restart and verify that the grant still maps to the same account and saved work, subject to its current validity.
