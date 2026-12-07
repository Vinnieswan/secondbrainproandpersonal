---
name: brain-maintenance
description: Maintain the cross-account second brain in brain/ (patterns that win, recurring objections, segments, competitors, lessons, and Vinnie's how-I-work profile). Use after substantive account work to file what generalizes (ingest), before drafting outreach, call prep, discovery or eval plans to pull relevant lessons (query), and on request or weekly to health-check the brain (lint). Triggers on "update the brain", "what have we learned about X", "lint the brain", "what objections do insurers raise", "what works with healthcare payers", or any cross-account question.
---

# Brain maintenance

`brain/` is the distilled, cross-account layer of this repository. Account folders hold the facts about one customer; `brain/` holds what those facts teach across customers. The agent writes and maintains it; Vinnie reads it, steers it and corrects it.

Three layers, after Karpathy's LLM-wiki pattern:

- **Raw evidence** (never edited here): `opportunities/*/transcripts/`, `sources/`, and the dated sections of each `CURRENT.md`.
- **The brain** (agent-owned): `brain/` pages.
- **The schema**: the "Second brain" section of `AGENTS.md` plus this skill.

## Layout

| Path | Holds |
|---|---|
| `brain/index.md` | One line per page, by category. Read this first. |
| `brain/log.md` | Append-only record of every ingest, query filed back, and lint. |
| `brain/me/how-i-work.md` | Vinnie's role, selling style, formats, conventions and preferences. |
| `brain/plays/` | Moves that win: eval design, champion building, commercial structures, framings. |
| `brain/objections/` | One page per recurring objection: who raises it, what works, outcomes. |
| `brain/segments/` | One page per industry segment: documents, buyers, wedges, what resonates. |
| `brain/competitors/` | One page per competitor or alternative: where met, how we compare, how to win. |
| `brain/lessons/` | Stalls, losses and near-misses with causes and what to do differently. |

## Page format

```markdown
---
title: <Title>
type: play | objection | segment | competitor | lesson | profile
updated: YYYY-MM-DD
confidence: seen once | repeated | established
accounts: [slug, slug]
---

# <Title>

**In one line:** <the takeaway>

## What we know
- <claim> — evidence: [account, Mon DD](../../opportunities/<slug>/CURRENT.md)

## How to use it
- <concrete guidance for the next deal>

## Open questions
- <what would confirm, refine or overturn this>
```

Confidence: `seen once` = one account; `repeated` = two to four accounts; `established` = five or more accounts, or confirmed by a won/lost outcome. Keep pages under about one screen. Split a page rather than let it sprawl.

## Operations

### Ingest (after substantive account work)
1. Ask: did this task teach something that would change how the next deal is run? Most tasks do not. Skip routine updates.
2. If yes, update the matching page(s): add a dated evidence bullet linking the account file, adjust the one-line takeaway and confidence if the new evidence changes them. Create a page only for a genuinely new pattern.
3. Contradicting evidence: keep both, mark the conflict in "Open questions", do not silently overwrite.
4. Update `brain/index.md` if pages were added or retitled.
5. Append to `brain/log.md`: `## [YYYY-MM-DD] ingest | <account> | <pages touched>`.

### Outcome (when a deal closes, and in the weekly review)
1. Read the account's snapshot (Outcome and reason) and its log: which plays ran, which objections came up, what the buyer said at the decision.
2. On each matching page, add a dated evidence bullet: "won/lost — <what this play or objection did in the deal>", linked to the account.
3. Adjust the one-line takeaway or confidence if the outcome contradicts or confirms it. Log `## [YYYY-MM-DD] outcome | <account> won/lost | <pages touched>`.

### Query (before outreach, call prep, discovery, eval design, forecasting commentary)
1. Read `brain/index.md`, then the relevant segment, objection, competitor and play pages, and `brain/me/how-i-work.md` for format.
2. Use them alongside the account's own files. Account facts win over brain generalizations when they conflict.
3. When an answer produces a reusable insight (a comparison, a new framing), file it back as a page and log it: `## [YYYY-MM-DD] query | <question> | <page>`.

### Lint (weekly, or when asked)
Check and fix, then log `## [YYYY-MM-DD] lint | <summary>`:
- Contradictions between pages, or between a page and newer account evidence.
- Stale claims: evidence older than about 90 days on fast-moving topics (pricing, product capability, competitor features). Mark "needs re-check" rather than deleting.
- Orphans: pages missing from `index.md`, or index lines pointing nowhere.
- Broken evidence links.
- Patterns now visible in three or more account briefs that have no page yet.
- Confidence labels that no longer match the evidence count.
- Outcomes: run `python3 scripts/snapshots.py json` and list accounts whose Outcome is `won …` or `lost …`. Each won or lost deal should appear as evidence on the plays, objections and segment pages it used, with the reason from its snapshot. A play that keeps appearing in lost deals gets an "Open questions" note. Outcomes are the strongest evidence the brain has: one won or lost result can confirm a page as `established`.

## Rules
- Distill, never copy. No transcripts, email bodies, contact details or pricing tables in `brain/`; link to the account evidence instead.
- Every claim carries at least one evidence link. Unsupported hunches go under "Open questions".
- Use role titles rather than personal names unless the name is needed to make the lesson usable.
- Vinnie's corrections override anything here; record them with the date.
- Dates in America/New_York.
