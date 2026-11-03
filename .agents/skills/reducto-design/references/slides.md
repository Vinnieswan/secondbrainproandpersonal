# Slide design and Reducto Office workflow

## Scope and provenance

The source is the user-supplied `Reducto Design System.zip`, received November 2, 2026. The preserved README describes a partial app UI system, not an approved corporate slide template. Fonts, logos, color values, and the grey-first visual direction come from that source. Slide sizes, typography ranges, layout patterns, and Office mapping below are practical adaptations for readable decks, not claims about an official Reducto presentation standard.

The package omits duplicate uploaded assets, generated preview runtime files, and TD account-specific examples. Do not import those examples' commercial claims into new decks. The original README mentions external Figma files, production components, and dark-mode tokens that are not all supplied here; do not assume they are available.

## Palette

Use the supplied CSS for additional shades. These values are taken directly from it:

| Purpose | Token | Hex |
| --- | --- | --- |
| Main slide / card surface | base-white | `#ffffff` |
| Soft background | grey-50 | `#fafafa` |
| Muted panel | grey-100 | `#f5f5f5` |
| Subtle rule | grey-200 | `#e5e5e5` |
| Panel outline | grey-300 | `#d4d4d4` |
| Secondary text | grey-500 | `#737373` |
| Stronger secondary text | grey-600 | `#525252` |
| Body text | grey-900 | `#171717` |
| Heading text | grey-950 | `#0a0a0a` |
| Primary brand accent | plum-800 | `#4b163d` |
| Secondary plum accent | plum-700 | `#6f255b` |
| Muted plum highlight | plum-50 | `#f4ebf1` |
| Positive result | pine-600 | `#34845f` |
| Error / adverse result | carmine-600 | `#91252b` |
| Warning background | honey-100 | `#ede2c9` |
| Category accent | slate-500 | `#5270a4` |
| Category accent | rust-500 | `#c5744b` |
| Category accent | espresso-500 | `#896249` |

Keep the great majority of each slide neutral. In charts, highlight the series or point that matters with plum and use grey for context. Use semantic accents only when they convey meaning; pair color with labels. Put dark text on pale highlights. Very light grey or pastel text is unsuitable for small labels.

## Typography and geometry

Use the existing deck dimensions when editing. For a new deck without a template, prefer 16:9 when the current API supports choosing it. Read `presentation.pageSetup.slideWidth` and `slideHeight` before positioning shapes; do not assume the blank editor has particular dimensions.

The following starting points assume a 960 × 540 point canvas; adapt proportionally to the actual canvas, then inspect legibility:

| Element | Starting range |
| --- | --- |
| Cover title | 40–48pt, Reducto Serif or Roobert Medium |
| Slide title | 28–34pt, Roobert Medium |
| Main body | 20–24pt, Roobert Regular |
| Diagram / table labels | 16–20pt, Roobert Regular |
| Source / footer | 10–12pt, Roobert Regular |
| Code / JSON | 16–20pt, Berkeley Mono |

Prefer shorter text or another slide over shrinking the main body below a comfortable presentation size. Dense technical appendix slides may need smaller type. Do not make account briefs' dense print layouts the default for slides.

Start with approximately 48pt outer margins and 24pt inter-column gutters. Use a 4pt alignment rhythm, stable title and footer positions, and a consistent content zone. These point values adapt the source's 4px web grid; they are not literal CSS-to-PowerPoint conversions. Panels can use subtle 0.5–1pt grey outlines and modest rounded corners where supported. Avoid pill-shaped containers for paragraphs.

## Font handling

The supplied files are:

- `assets/brand/fonts/Roobert-Regular.otf`
- `assets/brand/fonts/Roobert-Medium.otf`
- `assets/brand/fonts/BerkeleyMono-Regular.otf`
- `assets/brand/fonts/reducto-serif-regular.woff2`

For editable text, use the actual family names recognized by the target renderer. The CSS names are Roobert, Berkeley Mono, and Reducto Serif; a font file's internal name can differ from a CSS alias. Verify custom font support using the current plugin documentation and a rendered sample. Uploading a font as an asset does not by itself register or embed it. A browser WOFF2 file is not automatically a usable PowerPoint font.

Prefer the actual supplied Medium face where supported. Do not assume `bold = true` selects weight 500; the bundle has no Roobert Bold file. Use regular weight with size and color hierarchy if Medium cannot be selected reliably.

If custom fonts cannot render or export reliably, disclose the limitation and use a compatible installed fallback: Arial for sans, Georgia for display serif, and Consolas for code. These are technical fallbacks, not additional approved brand fonts. Preserve editability unless the user prioritizes exact visual fidelity over editable text. Do not silently rasterize text or flatten whole slides to hide a missing font.

## Useful slide patterns

Choose patterns to fit the user's narrative; do not force a fixed deck structure or slide count.

- **Cover:** supplied wordmark, a concise title, short audience/context line, and date if relevant. White or grey-50 field with ample whitespace. Serif is optional.
- **Problem or opportunity:** claim title plus two or three concise supporting facts. One restrained evidence panel or diagram can anchor the slide.
- **Document workflow:** three to five editable stages with simple connectors, such as input documents → parsing → extraction → downstream system. Use the actual workflow from the user's evidence. Highlight one stage in plum.
- **Evidence or results:** a native chart or table, an explicit takeaway, units, and source. Avoid invented benchmarks or decorative metric tiles without context.
- **Document and structured output:** a legible source-document crop alongside editable output fields or a short code sample; citation highlights may use muted accent fills. Never expose information outside the user's authorized audience.
- **Comparison:** aligned rows, consistent column widths, concise criteria, neutral backgrounds, and one purposeful emphasis. Avoid unsupported competitor claims.
- **Next steps:** short action list with owners or timing only when supplied or agreed. Keep the ask clear.

Reuse existing master/layout placeholders where appropriate. Use native shapes for diagrams and native tables/charts when the current API supports the required representation. Decorative icons are optional; if needed, use the source's outlined 1.5px-style Central Icons or a visually similar Lucide substitute, and identify the substitute when relevant. Do not fetch a new icon library just to decorate a slide.

## Live Office workflow

1. Follow the installed `reducto-office` skill to open or reuse the intended file. For a new deck, `open_editor` uses `kind: "pptx"`. If a file is already open, use its supplied `fileId`; do not open duplicate editors.
2. Read `read_guide({ kind: "pptx" })` and its PowerPoint reference before the first edit. Use the current guide as authority when it differs from these examples.
3. Inspect the deck with `readPage()` and render slides whose existing design matters. Read actual dimensions, layouts, and shape IDs. A blank deck has no slides; add a slide using an available layout.
4. Upload needed assets through the current file's returned asset-upload URL. Local paths are not remote Office paths. The current guide documents raw-byte PUT uploads and `fs.readFile("uploads/<name>", "base64")` inside `exec`; follow its latest instructions. Never paste large base64 assets into code. Upload links are temporary credentials; do not save them in the skill or repository.
5. Prefer SVG logos when the current picture API and export path support them. Otherwise convert a copy locally to a transparent high-resolution PNG with an available deterministic converter, preserving artwork and proportions. Keep the SVG originals. Do not use generated approximations.
6. Apply shared styles through masters/layouts when supported. Make focused `exec` edits with the same `fileId` and agent name. Collections expose `.items` and indexed/ID access; store IDs or plain values rather than live handles between calls.
7. Render layout-sensitive changes, fix visible issues, and recheck affected slides. If the tool reports concurrent user edits, reread before continuing. A failed exec may leave earlier mutations applied; inspect before retrying to avoid duplicate shapes.
8. Leave the deck in the live editor and use its current export/download flow if the user wants a local `.pptx`. Do not replace the editor with a browser link or an HTML artifact.

The optional `kits.corporate` helper can accelerate a new deck, but its default styling is not this brand. If used, explicitly set the brand font, ink, body, plum accent, and supported tints from the supplied palette. Inspect its cover and section treatments for unwanted full-slide accent fills. Native custom layouts are equally valid.

## Small API mapping

These examples come from the installed plugin guide checked on November 2, 2026. They run inside the plugin's `exec` runtime, which binds `presentation`; they are not a standalone Node program. Always read the current guide first.

```js
// Inspect before editing; coordinates and type sizes are points.
text({
  width: presentation.pageSetup.slideWidth,
  height: presentation.pageSetup.slideHeight,
  slides: presentation.slides.items.length
});

// Apply to a known text shape after selecting it from the current deck.
// const shape = slide.shapes.getItem(verifiedShapeId);
// shape.textFrame.textRange.font.name = "Roobert";
// shape.textFrame.textRange.font.size = 22;
// shape.textFrame.textRange.font.color = "#171717";
```

Only use documented APIs for page size, theme fonts, embedding fonts, SVG support, chart styling, and corner geometry. Call `api.search` / `api.describe` for uncertain capabilities rather than extrapolating from browser CSS or another PowerPoint library.

## Verification

For a newly authored deck, inspect every slide at presentation scale. For a local edit, inspect the affected slides; broaden the check after master/theme changes. Confirm title/body hierarchy, no clipped or overlapping text, all boxes within bounds, legible citations and chart labels, consistent margins, correct logo proportions, restrained plum use, and faithful rendering of intended fonts. Keep source and factual checks separate from visual checks. Report limitations rather than calling an unrendered deck verified.
