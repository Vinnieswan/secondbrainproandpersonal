---
name: reducto-design
description: Apply Reducto's supplied design system to Reducto-branded presentations and sales decks in Codex using the Reducto Office plugin. Use when creating, editing, or restyling a Reducto deck, or when the user explicitly requests Reducto branding. Includes brand fonts, logos, exact color tokens, and slide layout guidance.
---

# Reducto design

Create quiet, document-first Reducto presentations with editable PowerPoint content in Reducto Office. Use this skill alongside the installed `reducto-office` skill: this skill supplies the design; that plugin supplies the live editor and its current API.

## Start with the requested deck

- Read [Slide design and Office workflow](references/slides.md) before creating or restyling slides.
- For a new Reducto deck, use the brand defaults below. When editing an existing deck, inspect it first and preserve its content, dimensions, and template unless the requested change calls for restyling. Explicit user directions take precedence over these defaults.
- Use Reducto Office for the deck. Do not substitute an HTML slide site, a flattened slide image, or another presentation service merely because the source design system includes web previews. Keep text, tables, and diagrams editable where the API supports them.
- Read the plugin's current `read_guide` for `kind: "pptx"`, including its PowerPoint reference, before editing. Discover unsupported or unfamiliar properties through its `api.search` / `api.describe`; do not guess font-upload or theme APIs.

## Brand defaults

- Grey-first, plum-second: white or `#fafafa` backgrounds, near-black text, subtle grey borders. Reserve plum `#4b163d` for the supplied logo and small emphasis. Avoid full-slide plum backgrounds by default.
- Roobert Regular for body text; Roobert Medium for headings. Reducto Serif is an optional cover or section-title treatment. Berkeley Mono is for code, JSON, IDs, and technical examples.
- Use sentence case and precise, understated language. Avoid emoji, decorative punctuation, and unsupported claims. A source reference belongs with each material metric or customer claim; sample content in the original archive is not evidence.
- Use generous slide whitespace, consistent alignment, restrained rounding, and no decorative gradients or heavy shadows. Translate the source's spacing rhythm to slides; do not reuse its 12–14px UI body text as presentation text.
- Use the supplied logo artwork with its original proportions. Do not recreate the wordmark as typed text or recolor it arbitrarily.

## Included resources

- [Slide design and Office workflow](references/slides.md): presentation-specific defaults, layouts, asset handling, and verification.
- [Core colors and type](assets/brand/colors_and_type.css): original supplied token file, including all eight color scales. Treat its exact values as the source of truth; CSS is a reference, not an Office import format.
- [Original source guidance](references/source-design-system.md): preserved source README for deeper visual and UI context. Its original paths, Figma/codebase references, and web-only examples describe the original package, not files guaranteed available in this skill. Read it when those details matter; the slide workflow here controls presentation creation.
- `assets/brand/logo.svg` and `assets/brand/logomark.svg`: original plum brand artwork.
- `assets/brand/fonts/`: original Roobert Regular/Medium OTF, Berkeley Mono Regular OTF, and Reducto Serif WOFF2. These files are resources, not proof that the Office renderer supports or embeds them.

## Finish

Render the slides affected by layout or styling changes and inspect them for overflow, clipping, legibility, font substitutions, stretched logos, and excessive accent color. Fix demonstrated issues and recheck affected slides. Deliver through the live Reducto Office editor and its export workflow. State any unresolved font substitution or rendering limitation plainly.
