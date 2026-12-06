# Iteration 2 release retest

The five fixes from the [owner’s recorded review](README.md) shipped in [`10d57f1`](https://github.com/islamkhanx/swe-personal-website/commit/10d57f1f2dd900f6bd93d1f2d0498d6d328badb7) on **6 December 2026**. Both Render services served that revision by **23:03 Almaty time**. All five Linear items reached **Done**. The [dialogue](dialogue.md) records the owner’s decisions about scope, format and release.

| Original finding | Fix verified | Evidence |
| --- | --- | --- |
| [Language picker · ISL-14](https://linear.app/islamkhanx/issue/ISL-14) | Keyboard focus and selection moved together across Kazakh, Russian and English. Each language also passed the generate, edit, save and reopen flow. | SB-29 and three SB-19 cases in the [browser report](browser-results.xml) |
| [Short narration · ISL-15](https://linear.app/islamkhanx/issue/ISL-15) | Real OpenAI generation covered a fictional note’s catalogue search, reservation queue and pickup notification. The three English scenes contained 46, 47 and 43 spoken words. | [Provider check at the released revision](https://github.com/islamkhanx/swe-personal-website/blob/10d57f1f2dd900f6bd93d1f2d0498d6d328badb7/scripts/check_openai.py) |
| [Manual duration · ISL-16](https://linear.app/islamkhanx/issue/ISL-16) | Editing the narration changed the estimate from 2 to 6 seconds in the editor and preview. It remained 6 seconds after saving and reopening. | SB-30 in the [browser report](browser-results.xml) |
| [Playable video · ISL-17](https://linear.app/islamkhanx/issue/ISL-17) | Chromium played the MP4 of a saved edit. Decoder checks verified frame order, audio and captions. The real provider check on Render produced a 56-second MP4. | SB-31 in the [browser report](browser-results.xml) and [decoder tests](https://github.com/islamkhanx/swe-personal-website/blob/10d57f1f2dd900f6bd93d1f2d0498d6d328badb7/tests/video-generation/test_render.py) |
| [Sign out disappears · ISL-18](https://linear.app/islamkhanx/issue/ISL-18) | Sign out stayed visible on My storyboards, Project demo and the return trip in one signed-in test session. Signing out from the demo cleared access. | SB-32 in the [browser report](browser-results.xml) |

## Local test results

| Test group | Passed | Scope |
| --- | ---: | --- |
| Backend, rendering and worker | 30 | Includes timing compatibility, ownership checks, saved-revision rendering, MP4 decoding and worker recovery. Four live-model cases were skipped locally. |
| Slide layout | 2 | Audience-facing content, layout and Kazakh glyphs. |
| Integrated API and worker | 1 | Shared authentication, queue processing and persistence with a disposable database. |
| Browser | 19 | 20 cases collected. The hosted-only SB-23 was skipped locally and passed separately on Render. SB-29–32 are included in the 19. |
| **Total** | **52** | Signed-in editor, save, sign-out and native MP4 playback used local test accounts. The browser export used synthetic audio with the actual encoder and player. |

An earlier browser run had four failures against a single-connection database adapter. The final run used a multiplexed adapter and completed in 344.285 seconds with zero failures or errors. The [JUnit report](browser-results.xml) preserves case names, timings, outcomes and the skip reason. The local hostname and filesystem path were removed.

## Hosted results

The release build ran a real OpenAI storyboard request, synthesized each scene’s narration, and encoded the result with FFmpeg. The two lines below are from the API build log for the release revision.

```text
Provider check passed: narration words per scene [46, 47, 43]
Provider check passed: narrated MP4, 723115 bytes, scene durations [19.0, 19.0, 18.0]
```

The hosted smoke test passed on 30 localized routes and checked Clerk configuration, CORS, the worker and PostgreSQL readiness. The public storyboard demo passed SB-23. On a 390 × 844 viewport, all nine scene selections across Kazakh, Russian and English showed the expected titles and fit the screen. A signed-out request to create an MP4 returned HTTP 401 with private, no-store caching.

[Static deploy](https://dashboard.render.com/static/srv-dcap7mqvcj2c73aoovqg/deploys/dep-dcaq5l3bc2fs73eqo3vg) · [API deploy](https://dashboard.render.com/web/srv-dcap72qvcj2c73aomgk0/deploys/dep-dcaq5l3bc2fs73eqo3og) · [Linear review and retest](https://linear.app/islamkhanx/document/video-generator-review-iteration-2-6-december-2026-7f39cd14dab2)
