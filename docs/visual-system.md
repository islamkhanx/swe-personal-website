# Visual system · product-interface direction

**6 December 2026 · ISL-7 · Current redesign draft**

[Design decisions](design.md#styled-profile-direction) · [Desktop/mobile preview](wireframes/profile-work-first-terminal.png) · [Editable SVG](wireframes/profile-work-first-terminal.svg) · [Iteration evidence](evidence/design-iterations-2026-12-06.md)

## Direction and scope

The owner requested a UI resembling Palantir and Bloomberg, with the tastefulness of Linear. This document translates that brief into a concrete visual system. It replaces the previous warm off-white/olive exploration. The site remains one fixed owner profile, with a brief introduction followed by two prominent project modules and the remaining profile content below.

This is a software-like portfolio with clear destinations, compact information hierarchy and coherent working surfaces. The design does not add trading data, enterprise account management, dashboards, public member profiles or a new profile MCP interface.

The owner gave positive feedback on this draft and requested preservation of the dialogue and iterations. [EX-08–EX-09](evidence/design-dialogue-2026-12-06.md#ex-08) records the redesign request and response. This feedback concerns the visual direction; final content, imagery, service interaction details and teacher review remain pending.

## References and interpretation

| Primary reference | Useful principle | Application here |
| --- | --- | --- |
| [Palantir: orientation and navigation](https://www.palantir.com/docs/foundry/getting-started/orientation-and-nav) | Stable navigation helps people locate applications and resources | Persistent primary destinations and a quieter section index |
| [Bloomberg Terminal](https://professional.bloomberg.com/products/bloomberg-terminal/) | A workspace can bring related information together in consistent panes | Aligned project previews with clear content, context and actions |
| [Linear: March 2026 interface refresh](https://linear.app/now/behind-the-latest-design-refresh) | Navigation recedes, controls stay predictable and structural decoration is reduced | Work is visually dominant; typography, spacing and surface levels establish hierarchy |

These choices are an interpretation of the references. All mockup UI geometry is independently authored. Reference screenshots are research material and are not redistributed as site assets.

## Colour and contrast

| Token | Value | Use |
| --- | --- | --- |
| Page | `#0C0E11` | Main canvas |
| Surface | `#11151B` | Project modules and quiet panels |
| Raised surface | `#171C24` | Selected panes and nested controls |
| Primary text | `#ECEEF2` | Titles, body and essential labels |
| Muted text | `#A2A9B4` | Secondary navigation and supporting copy |
| Accent | `#EEA547` | Primary action, selection and visible keyboard focus |
| Accent label | `#0C0E11` | Text on filled amber buttons |
| Structural line | `#2B313B` | Decorative grouping only |

Primary text calculates at 14.72–16.64:1 against the three surfaces; secondary text at 7.22–8.16:1. Dark text on amber calculates at 9.30:1. Light text on amber is only 1.79:1 and is not used. Structural lines calculate at only 1.31–1.48:1, so a required control boundary or focus indicator needs another treatment. These calculations describe the solid-colour pairs, not a completed accessibility audit.

Use accent colour for a clear purpose. Avoid colouring all headings, adding glowing edges, or making every panel compete for attention. Sample preview content may use another restrained colour where meaning requires it, but not for fabricated status.

## Typography and geometry

Use a clear sans-serif for names, project titles, descriptions and actions. Reserve monospace for short section labels and meaningful structured metadata. Do not turn paragraphs into terminal output.

Implementation targets are 16–18px body text, 14px common UI labels and 12–13px secondary metadata. Keep the opening compact; title scale should fit the content and viewport instead of pushing projects down. Use a consistent spacing rhythm and modest corner radii. Prefer alignment, surface levels and whitespace over boxing every line.

The editable mockup uses available fonts; production font files and actual Kazakh, Russian and English text still need validation. Keep essential copy as live text and preserve browser text resizing.

## Navigation and actions

| Element | Destination or behaviour |
| --- | --- |
| Profile | The single long owner profile |
| Projects | Public project index/detail/demo pages |
| Contact | Approved contact destination or profile contact section |
| Project image/title; View project | Public explanation, engineering context and demo |
| Open app | Corresponding live service; Clerk/Google sign-in when required |
| Language selector | Equivalent topic in kk, ru or en |
| More background/plans | Fixed protected sections, fetched through authenticated HTTP |

There is no separate Tools navigation label. A public project page and its live app remain distinct screens within the same project. Site ownership does not grant access to other users' saved work.

Keep the desktop section index subordinate to primary navigation. On mobile, use compact section links or a clearly labelled disclosure when needed. Do not introduce search, command palettes or keyboard shortcuts unless the implemented behaviour justifies them.

## Project modules

Both modules use the same title, purpose, preview and action hierarchy. The application imagery is part of the same visual language as the surrounding site, rather than a floating decorative browser illustration.

**Storyboard:** show a scene list, selected-scene content and the resulting scene preview. Do not imply video export or a complete timeline editor. Exact scene editing fields remain a separate product decision.

**Interview:** show a sample question, answer and related qualitative feedback. A waveform may explain voice input, but it is illustrative, not a live recording or a performance metric.

Label draft imagery **Interface concept**. Keep sample copy generic and public-safe. No invented online badges, uptime, usage counts, scores or financial feeds. Final screenshots and factual project claims need approval.

## Responsive behaviour and states

Both projects remain in ordinary page flow before detailed background. On mobile, simplify or reflow the visible panes, preserve the important content and keep titles/actions outside the preview. Do not scale the whole desktop interface into tiny text.

Project and app actions must remain visually distinct and keyboard accessible. Focus is explicit. Loading, unavailable, denied-access and signed-out states must use readable text. State colour supplements the label; it does not replace it. The style request adds no autoplay or continuous animation requirement.

## Review checklist

- TC-15: brief introduction, both projects, then background; navigation and action labels are unambiguous.
- TC-01/TC-02: public demo remains available; Open app respects the selected sign-in boundary.
- TC-17/TC-23: narrow layouts and translated labels remain readable and reachable.
- TC-19: contrast, focus, control boundaries, live text and image alternatives are verified in implementation.
- TC-20: interface concepts and final screenshots are labelled and approved accurately.

The mockup is a visual artifact. It does not establish working authentication, finished service controls, runtime test results or teacher approval.
