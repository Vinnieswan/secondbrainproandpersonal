# Reducto Design System

A partial design-system folder for **Reducto** — the AI document-parsing and extraction company that turns messy files (PDFs, spreadsheets, images, slides) into structured data for workflows and AI systems.

This folder contains tokens, assets, UI-kit components and HTML previews that agents can use to generate on-brand interfaces.

---

## Sources

- **Figma file:** `🟢 ❖ Reducto Design System - Partial file saved 4-17-2026.fig` (mounted read-only). 71 pages including `/Color`, `/Typography`, `/Shadows-elevation`, `/Space`, `/Borders`, `/Icons`, and dozens of `Atom-*`, `Molecule-*` and `Organism-*` component pages.
- **Codebase — `ui/`:** the production React component library (`ui/atoms`, `ui/molecules`, `ui/organisms`, `ui/tokens/index.css`). Exports are re-exported via `ui/index.ts`.
- **Codebase — `styles/globals.css`:** Tailwind v4 app-level stylesheet that wires tokens into shadcn-style aliases.
- **Uploaded fonts:** Roobert (Regular, Medium), Berkeley Mono (Regular), and a Reducto serif woff2. Plus `Logo_color_purple.svg` and `Logomark_purple.svg`.

---

## Index

| File / folder           | What it is                                                                                      |
|-------------------------|-------------------------------------------------------------------------------------------------|
| `colors_and_type.css`   | **Core token file.** Color scales, semantic tokens, fonts, type scale, spacing, radii, shadows. |
| `fonts/`                | Roobert, Berkeley Mono, Reducto Serif font files.                                               |
| `assets/`               | Logo, logomark, and other brand imagery.                                                        |
| `preview/`              | Small HTML cards surfacing each token cluster and component state in the Design System tab.     |
| `ui_kits/app/`          | React (JSX via Babel) recreation of the Reducto parsing app — sidebar, tables, run bar, etc.    |
| `SKILL.md`              | Skill-compatible entrypoint. Brief instructions for an agent entering this folder.              |

---

## Company / Product

Reducto ingests unstructured documents (PDFs, spreadsheets, slides, images) and produces structured, citation-backed output suited for downstream LLM workflows. The product surfaces include:

1. **Reducto App** — a parsing-and-extraction workbench: project list → document view → extracted results, with a sidebar, spreadsheet/table views, citations, a **Run Bar** for triggering extraction, and thumbnail/navigation patterns for multi-page documents. Uses a Workflow / Pipeline metaphor.
2. (Marketing site + docs exist but were not provided in scope — the supplied codebase focuses on the app UI library.)

---

## CONTENT FUNDAMENTALS

**Voice.** Precise, technical, understated. The product talks like senior infrastructure tooling — not a consumer app. No exclamation marks. No emoji in product UI. Copy is short and literal.

**Casing.** Sentence case everywhere: buttons, labels, menu items, navigation, dialog titles. Title Case is rare; reserved for proper nouns and some marketing headers. ALL-CAPS is not used outside of small tags/eyebrows.

**Person.** "You" for user-facing help and tooltips; imperative verbs on buttons ("Run", "Add column", "Upload files"). Never "we" in product UI. First-person plural is acceptable in marketing / docs voice.

**Concision.** Buttons are one or two words. Empty states are one short sentence, not a paragraph. Tooltips are fragments ("Open document", "Rename column").

**Examples pulled from the Figma + codebase:**
- Primary CTA: `Run`, `Add column`, `New project`, `Upload`
- Tertiary: `Cancel`, `Save changes`, `Download`
- Empty state text: *"No results yet — upload a document to get started."*
- Help text on inputs: *"Describe what to extract."*
- Error: *"Couldn't parse this page. Retry?"*

**Punctuation.** Sentences end with periods only when they are full sentences. Fragment labels (buttons, chips, column headers) don't get periods. Serial commas. Em-dashes for asides.

**No emoji.** Not in UI, not in marketing copy we saw. Use icons (see ICONOGRAPHY) or typographic punctuation only.

**Numbers & units.** Sizes are `12px`, not `12 px`. Percentages `30%`. Ranges `0–10`. Money `$1,200`. Dates in US long form or ISO where technical.

---

## VISUAL FOUNDATIONS

**Overall vibe.** Quiet, monochrome, document-first. It looks like a well-engineered developer tool with a tiny amount of warm editorial flourish (Plum brand + serif in hero moments). Close cousins: Linear, Vercel, Cursor — but warmer and a little more editorial thanks to the plum+serif pairing.

**Color palette.**
- **Neutral — Grey:** the 11-step grey scale is the load-bearing color of the system. 90%+ of surface / border / text comes from grey.
- **Brand — Plum (`#4b163d` 800):** used sparingly — CTA buttons, active nav, active flow tabs, focus rings (Plum 200), and the wordmark. Never as a page background.
- **Accents — Pine, Slate, Rust, Honey, Carmine, Espresso:** used semantically. Pine = success/positive, Carmine = destructive/error, Honey = warning, Slate/Rust/Espresso = categorical variety for tags/citations/avatars.
- **Citation colors** each get a muted 20%-alpha fill plus 500-weight border — they're how the app visually indexes different extraction types (title, section header, text, table, list item, figure, footer, key-value).

**Type.**
- **Sans body** — *Roobert* at 13px Regular is the everyday UI size. 14px for slightly larger body. 12px for meta/caption. Medium weight (500) is the only "bold".
- **Mono** — *Berkeley Mono* for code blocks, API keys, document IDs, JSON.
- **Serif** — *Reducto Serif* for marketing/hero display moments only; rarely appears in product UI.

**Spacing.** 4px baseline grid. Common rhythm: 8 / 12 / 16 / 24 / 32. Dense by modern-web standards; tight inner padding is intentional.

**Borders.** Default 0.5px (`--border-width-xs`) hairline borders at `--grey-300`. Subtle 1px at `--grey-200` inside cards. Active state bumps to `--plum-700`. Radii are **small** — 4 / 8 / 10 / 12. Nothing is pill-round except avatars, badges and tags (`--radius-full`).

**Backgrounds.** Flat. No gradients on product surfaces. No hero imagery. The only "pattern" is a subtle **dot grid** used inside preview tiles (`--resource-card-dot-grid`). Full-bleed imagery and decorative photography are **not** part of the UI system; marketing may use document photography where appropriate.

**Shadows.** Two layers system — a small `shadow-xs` (`0 1px 2px rgba(10%-hsla, 0.05)`) for resting cards, and `shadow-card` (layered 4px blur + 16px blur, rgba(26,26,25,…)) for raised surfaces (dialogs, popovers). Shadows are **warm-neutral** (HSL 60°, 2% sat), never pure black.

**Transparency & blur.** Not a featured technique. Dialog overlays use a plain dim (no backdrop-filter). Focus rings and citation highlights use flat alpha over color.

**Corner radii.** Buttons and inputs: 8px. Cards: 8–10px. Dialog: 12px. Tags / avatars / pills: full. Code blocks: 4–8px. Nothing is sharp-cornered except dividers and table cells.

**Hover states.** Move UP the grey scale — `bg` → `bg-50` → `bg-100` → `bg-200`. Text deepens one step. Plum interactive elements go `700 → 800 → 900`.

**Pressed states.** No scale. Press just adds one more grey step (or Plum 900). Subtle.

**Focus states.** 2px plum-200 outline at 1px offset. Destructive uses carmine-200.

**Animation.** Minimal. `transition-colors` on interactive elements; brief 120–200ms ease-out for hover. A few purposeful keyframes in the app stylesheet: `citation-highlight` (pulse while locating a citation), `logo-shimmer` (loading), `timeline-grow` (ingest progress), `cursor-blink` (AI text). No bouncy springs. No page-level entrance animations.

**Cards.** White (`--base-white` in light) on the grey-50 app background, 0.5px grey-300 border, 8–10px radius, no shadow or `shadow-xs`. Resource cards add a dot-grid preview area + a tiny plum indicator dot.

**Layout rules.** Sidebar left (240–280px), main content right. Headers are slim (48–56px). Tight content density — think file explorer / data table, not marketing grid.

**Dark mode.** Fully defined in tokens. Grey scale inverts; Plum deepens (`800` becomes `c49fb9`). Borders become `--grey-500` (solid) instead of hairline.

---

## ICONOGRAPHY

- **System:** The app uses `@central-icons-react/square-outlined-radius-0-stroke-1.5` — a **square-cap, outlined, 1.5px stroke, 0-radius** icon family. Aesthetic: Lucide/Heroicons-adjacent but sharper corners.
- **Rendering:** Imported per-icon (tree-shakeable), then re-exported from `ui/atoms/Icon.tsx` with friendly aliases (`ChevronDownIcon`, `SearchIcon`, `FileTextIcon`, …).
- **Sizes:** 16px inside buttons, 20px inside inputs, 24px in headers/toolbars. Stroke is always 1.5px regardless of size.
- **Color:** Icons pick up the current text/icon token. `--icon` (grey-900), `--icon-hover` (grey-600), `--icon-disabled` (grey-400).
- **No emoji. No unicode "art" chars.** Never use 🔍 or similar as UI iconography.
- **Fallback in this design system:** Because `@central-icons-react` is not installable from a static HTML agent, we substitute **Lucide via CDN** (`https://unpkg.com/lucide@latest`) at the same 1.5px stroke, square caps. **Flag this substitution** — final production UI should swap back to Central Icons.
- **Custom icons.** One hand-rolled component ships today — `CustomFolderIcon` in `ui/atoms/icons/`. Keep custom icons in the same visual family (1.5px stroke, square join, 0 radius).
- **Logos / brand marks.** `assets/logo.svg` (full wordmark, plum) and `assets/logomark.svg` (logomark only, plum). Use the logomark at small sizes (≤24px).

---

## Caveats & substitutions

- **Icons:** Central Icons is proprietary; CDN Lucide is the substitute in previews. Visually very close.
- **Reducto Serif:** The uploaded `reducto-serif-regular.woff2` is used. Reducto also loads a "Season" serif VF from a CDN in production; we stick to the uploaded file.
- **Suisse Int'l, SF Mono, IBM Plex Sans, Inter** appear in older Figma artifacts but are **archive / migration remnants** — the system has converged on Roobert + Berkeley Mono + Reducto Serif. Don't use them.
- **Product scope:** Only the **app UI** is covered here. No marketing site or docs kit.
