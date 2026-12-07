---
name: weekly
description: Vinnie's weekly reset. Use for "/weekly", "weekly review", "reset my week", "clean up my lists", and the Friday 1 PM scheduled run. Triages commitments, refreshes stale deal snapshots, moves quiet deals to nurture, rebuilds ACCOUNTS.md, files the week's lessons and won/lost outcomes into the brain, lints the brain, and writes a one-page plan for next week.
argument-hint: (none)
---

# Weekly review

Goal: every Friday the system is reset to the truth, so Monday starts from a clean list. Write the review to `internal/weekly/YYYY-MM-DD.md` (the Friday's date) and show it in chat.

Two modes:
- **Interactive** (Vinnie typed `/weekly`): ask him the decisions in step 2 in batches of up to four with the question tool, and apply his answers.
- **Scheduled** (no one to ask): make no judgment calls on his behalf. Put every decision in the review's "Decide" list; the Monday to-do links it.

## 1. Sync
`python3 scripts/workspace_sync.py`. Stop and report on a conflict.

## 2. Commitments (`commitments/open.md`)
1. **Close on evidence.** For each open item, check the newest evidence (account log, Slack, email, Granola, Gong). If it's done, move it to `done.md` with the evidence link. Never close without evidence.
2. **Decide the rest.** Every item that is overdue or has no date gets one of: new date, done (Vinnie says so), drop, or delegate. Interactive: ask. Scheduled: list it under "Decide" with a suggested choice and the reason.
3. Re-sort the sections by today's date (`commitments/README.md`).

## 3. Deal snapshots
1. `python3 scripts/snapshots.py check`.
2. For each account it flags (stale, overdue next step, no dated next step, active with no touch in over 30 days, no snapshot), refresh the snapshot with `.agents/skills/account-snapshot/SKILL.md`:
   - Status `active` with no customer touch for over 30 days becomes `nurture`.
   - A deal that closed this week gets Status `closed` (or stays `active` if expanding) and Outcome `won …` or `lost …` with the reason from the evidence.
   - Stubs: if an account still has no customer evidence, leave it as `stub`.
3. `python3 scripts/snapshots.py board` to rebuild `ACCOUNTS.md`.

## 4. Brain
1. **Ingest the week.** For accounts whose log changed this week, file anything that generalizes, following `.agents/skills/brain-maintenance/SKILL.md` (ingest). Most weeks add one to three bullets.
2. **Outcomes.** For every account whose Outcome became `won` or `lost` this week, update the plays, objections and segment pages that the deal used. Add the result as evidence: which plays it ran, and whether they helped or failed. Confidence moves only per the skill's rules.
3. **Lint**, per the skill. Log it in `brain/log.md`.

## 5. Write the review
`internal/weekly/YYYY-MM-DD.md`:

```markdown
# Week of <Mon D> — review

## Top 5 for next week
1. <verb-first action, account, why it matters, due date>

## Decide (needs Vinnie)
- <C-#### or account>: <the decision> — suggested: <choice, reason>

## Pipeline changes this week
- <account>: <status/stage/next step change> (snapshot link)

## Commitments
- Closed on evidence: <n> (IDs) · Re-dated: <n> · Still overdue: <n>

## Brain
- <pages updated, outcomes filed, lint result>

## Not done / problems
- <anything skipped, connectors unavailable>
```

## 6. Finish
`python3 scripts/workspace_sync.py --message "Weekly review <date>"` and confirm `synced`. Reply with the top 5, the number of decisions waiting, and the commit ID.

## Rules
- Never send email or Slack, post anywhere, or change Salesforce. List proposed Salesforce stage, close-date and amount changes in the Decide list. The Monday daily to-do links this review; that is the only place it surfaces.
- Corrections Vinnie gives during the review override the snapshot and the brain; record them with the date.
- Don't capture compensation, HR, personnel or personal content.
