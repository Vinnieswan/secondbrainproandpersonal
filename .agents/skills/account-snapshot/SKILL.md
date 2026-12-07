---
name: account-snapshot
description: Write or refresh the deal snapshot at the top of an account's CURRENT.md, the one place that says where a deal stands right now (status, stage, next step with date, last customer touch, what each side owes, people, MEDDPICC gaps, risks, outcome). Use after any account work that changes the picture (a call, an email, a debrief, a capture sweep, a forecast change), when asked "where are we with X", and in the weekly review. Never answer a status question from the dated log underneath without checking the snapshot and the newest evidence.
---

# Account snapshot

Each `opportunities/<slug>/CURRENT.md` has two parts:

1. **The snapshot** (top, between markers): the current truth in about 15 lines. It is **rewritten**, never appended to.
2. **The dated log** (everything below): what happened, newest first. It is appended to, never rewritten. The log is the evidence for the snapshot.

## Format

Put the block directly under the file's `# Title` line. Keep the markers and the bold labels exactly as written, because `scripts/snapshots.py` parses them.

```markdown
<!-- snapshot:start -->
## Snapshot — as of 2026-12-07

- **Status:** active
- **Outcome:** open
- **Stage / forecast:** Stage 3 evaluation · Q4 Most Likely · $40K ARR
- **Next step:** Vinnie sends 4M/5M pricing options to Thomas — due 2026-12-09
- **Last customer touch:** 2026-12-04 — reconnect call ([transcript](transcripts/meetings/gong/3190208704851706963.md))
- **We owe them:** pricing options; enum code example (C-0005)
- **They owe us:** confirmation of monthly page volume
- **People:** Thomas Michael (champion, Ops lead) · decision maker not confirmed
- **MEDDPICC gaps:** economic buyer, paper process
- **Risks:** price sensitivity at renewal volume
- **Newest source:** [Dec 7 internal credit request](outputs/2026-12-07-parse-credit-request.md)
<!-- snapshot:end -->
```

### Field rules

- **as of:** the date you wrote the snapshot (America/New_York).
- **Status** (one word, what attention the account needs):
  - `active`: an open opportunity with customer activity in the last 30 days, or in the current forecast.
  - `nurture`: an opportunity that is still open, but with no customer activity for over 30 days.
  - `paused`: the customer has explicitly paused it, or it is waiting on a dated event (budget cycle, re-org).
  - `closed`: won or lost, with nothing open right now. Use the Outcome field for which.
  - `stub`: no dated customer evidence in the repository yet.
  - `program`: a cross-account program folder, not a single deal (for example atlas-abm).
- **Outcome:** `open`, `won YYYY-MM-DD — <one-line reason>` or `lost YYYY-MM-DD — <one-line reason>`. A won account that is expanding keeps Status `active` and Outcome `won …`. The brain learns from these reasons, so state the real one if the evidence gives it ("lost to in-house build", "no budget after re-org") and "reason not recorded" if it doesn't.
- **Stage / forecast:** as Salesforce or the newest forecast evidence shows it. If you can't verify it, write `not verified` rather than carrying an old value forward.
- **Next step:** one action, an owner and a date, written as `— due YYYY-MM-DD`. If there is no dated next step, write `none dated — <what should happen>`. That gap is the point: it shows up in the board and the weekly review.
- **Last customer touch:** the most recent two-way contact with the customer (a call, a reply from them, a meeting). Internal work doesn't count. Link the evidence.
- **We owe them / They owe us:** short items. Add the `C-####` ID when the item is in `commitments/open.md`.
- **People:** names and roles of the champion, the decision maker and the technical owner, as the evidence shows them. Use "not confirmed" for gaps. No phone numbers or emails.
- **MEDDPICC gaps:** only the missing pieces.
- **Newest source:** a link to the newest evidence you used.

## How to write or refresh one

1. Read the newest evidence first, not the oldest: the newest dated sections in CURRENT.md, the newest files in `transcripts/`, `sources/email/`, `outputs/`, `updates/` and `deliverables/`, and this account's items in `commitments/open.md` and `commitments/done.md`.
2. Check sent/done status against the newest record. A draft is not a sent email. If the evidence doesn't show something was sent or done, say "drafted, not seen sent" or "not verified". Never infer completion.
3. Every field must be traceable to a dated source in the folder. Anything you can't support is `not verified` or `not confirmed`, never a guess.
4. Replace the whole block between the markers. Leave the dated log untouched, except that a refresh caused by new evidence also adds one dated log entry describing that evidence (the normal account-update rule).
5. Run `python3 scripts/snapshots.py check <slug>` to confirm it parses, then `python3 scripts/snapshots.py board` to refresh `ACCOUNTS.md`.

## When to refresh

- After a customer call, email, meeting or debrief that changes any field.
- When a capture sweep routes new account facts.
- When the forecast category, stage or amount changes.
- In the weekly review, for every `active` account whose snapshot is older than its newest log entry, or whose next-step date has passed.
