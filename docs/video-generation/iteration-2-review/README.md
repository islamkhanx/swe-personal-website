# Video generator review · Iteration 2

On 6 December 2026, the owner signed in to the deployed website, pasted a Russian note about Python, selected English and reviewed the three scenes it generated. At the time of the review, five items entered the [iteration 2 quality backlog](https://linear.app/islamkhanx/issue/ISL-9). The original [storyboard feature](https://linear.app/islamkhanx/issue/ISL-11) reached scene preview. The owner asked for a playable video as the next step.

**Follow-up.** All five items shipped in [release `10d57f1`](https://github.com/islamkhanx/swe-personal-website/commit/10d57f1f2dd900f6bd93d1f2d0498d6d328badb7). [Fixes and retests](release-retest.md) · [Owner–assistant dialogue](dialogue.md)

| Backlog item | Spoken feedback in the recording |
| --- | --- |
| [ISL-14 · Match the language picker to the form](#vg-r01) | 00:35–00:43 |
| [ISL-15 · Generate fuller scene narration](#vg-r02) | 01:37–01:41 |
| [ISL-16 · Estimate scene duration](#vg-r03) | 01:40–01:53 |
| [ISL-17 · Create a playable video](#vg-r04) | 02:17–02:34 |
| [ISL-18 · Keep Sign out available on the project demo](#vg-r05) | 02:38–02:53 |

The source is the owner's `Screen Recording 2026-12-06 at 22.31.54.mov`. Times are elapsed from the start of that recording. Each image pairs a cropped screen capture with an excerpt of the original English speech. Punctuation and capitalization have been supplied for readability. The time printed on each image identifies the frame. The ranges above locate the spoken comments.

<a id="vg-r01"></a>

## Language picker

> “weird and out of design”

The owner opened the **Storyboard language** menu before submitting the note. The open menu shows Қазақша, Русский and English, with English selected. The comment concerns how the control looks beside the rest of the form.

![Open language menu with English checked and the Generate storyboard button beneath it. The owner calls it “weird and out of design.”](01-language-picker.png)

**Retest.** Open the picker in the new storyboard form. Compare its type, spacing, border and focus treatment with the adjacent controls, then select each language using the keyboard. [ISL-14](https://linear.app/islamkhanx/issue/ISL-14)

<a id="vg-r02"></a>

## Scene narration

> “Why not much narration?”

The first scene’s narration introduces Python in two sentences. The owner wanted the generated narration to explain more of the material in the note.

![Scene one shows an English title, visual direction and two sentences of narration. The owner asks “Why not much narration?”](02-scene-narration.png)

**Retest.** Generate a storyboard from a comparable multi-paragraph note. Check that each scene explains its own subject with details supported by the note. Compare the result with this example at the next owner review. [ISL-15](https://linear.app/islamkhanx/issue/ISL-15)

<a id="vg-r03"></a>

## Scene duration

> “Where is estimation of duration?”
>
> “It’s unnecessary, completely unnecessary.”

The owner questioned the need to enter seconds manually. The frame captures an edit in progress. The input reads **16** and the preview still shows **15 s**.

![The duration input is focused and shows 16. The preview shows 15 seconds. The owner asks “Where is estimation of duration?”](03-scene-duration.png)

**Retest.** Save a scene without entering seconds. Change the narration and check that the editor refreshes its estimated duration. [ISL-16](https://linear.app/islamkhanx/issue/ISL-16)

## What worked during the review

> “yes, the sign in works”
>
> “good enough”

The owner confirmed sign-in at 00:11–00:17. Generation produced three English scene tabs. At 02:05–02:16 the owner tried saving an edit to scene two, **Core Features and Uses**. The edited direction appears in the preview and the studio displays **Scene saved.**

![The second scene is selected, its edited visual direction appears in the preview, and Scene saved is visible. The owner’s assessment was “good enough.”](04-scene-save.png)

<a id="vg-r04"></a>

## Create a playable video

> “Where is the actual video generation?”
>
> “pull from the main repo the minimum requirements”

After saving the final scene, the owner looked for a **Create video** action and asked to reuse the minimum needed from the main generator. The frame shows the third scene, its preview and **Save scene**. The [first-release scope](../../requirements.md) ended at storyboard preview. Rendering a playable video is an iteration 2 enhancement.

![The third and final scene is open. Save scene is available and the owner asks “Where is the actual video generation?”](05-create-video.png)

**Retest.** Choose **Create video** from a saved storyboard. Play the result and verify that it contains the saved scenes in order and reflects the creator’s edits. [ISL-17](https://linear.app/islamkhanx/issue/ISL-17)

<a id="vg-r05"></a>

## Signed-in navigation

> “Project demo and sign out disappears.”
>
> “That’s weird. Very, very bad.”

Read the frames from top to bottom. **My storyboards** shows **Sign out** at 02:43. **Project demo** hides it at 02:46. Returning to **My storyboards** restores it at 02:52.8. The owner switches pages in the same session.

![Three consecutive navigation states. Sign out is visible in My storyboards, disappears on Project demo, then reappears on returning to My storyboards.](06-navigation.png)

**Retest.** Follow the same route while signed in. Check that **Sign out** stays available on both pages and that using it ends the session. [ISL-18](https://linear.app/islamkhanx/issue/ISL-18)
