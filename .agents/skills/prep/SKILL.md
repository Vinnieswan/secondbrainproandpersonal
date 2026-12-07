---
name: prep
description: Prepare Vinnie for an upcoming customer call or meeting on one account. Use for "/prep <account>", "prep me for Levy", "get me ready for the DHL call", "what do I need to know before my 2pm". Produces a one-page prep in the account folder with the goal, what to learn, what each side owes, questions, the one dated next step to ask for, and the play the brain recommends.
argument-hint: <account> [meeting or date]
---

# Prep for a call

Goal: Vinnie walks into the call knowing where the deal stands, what he needs out of it, and the exact next step he will ask for. One page, readable in two minutes.

## 1. Find the account and the meeting
- Resolve the account from the argument, the chat's sidebar section or the folder, through `migration/accounts.json`. Ask only if two accounts are equally likely.
- Find the meeting: today's or the next calendar event with this customer (Google Calendar or Notion Calendar tools). If none is found, prep for "the next conversation" and say so.

## 2. Read, newest first
1. The snapshot at the top of `opportunities/<slug>/CURRENT.md`. If it's missing or `scripts/snapshots.py check <slug>` warns that it's stale, refresh it first with `.agents/skills/account-snapshot/SKILL.md`.
2. The newest dated log entries, the last call transcript (`transcripts/meetings/`), and recent email (`sources/email/`).
3. This account's open items in `commitments/open.md`.
4. `brain/index.md`, then the segment page for this account's industry, the objection pages that match its risks, and the plays that fit its stage.
5. `brain/me/conversation-patterns.md`: the current focus habit.
6. Attendees: who's coming, their roles and what each cares about, from the folder's evidence. Research new attendees briefly (public profile, role); don't guess.

## 3. Write the prep
Save to `opportunities/<slug>/outputs/YYYY-MM-DD-prep-<short-meeting-name>.md` and show it in chat:

```markdown
# Prep: <Account> — <meeting>, <Day Mon D, time ET>
**Where it stands:** <two lines from the snapshot>
**Goal of this call:** <one outcome; what "good" looks like at the end>
**The next step to ask for:** <specific action, owner, date> (this is the coaching gap: never leave without a date)

## Who's there
- <name, role: what they care about, what they've said before>

## What we owe them / what they owe us
- <items with C-#### IDs; say what's already done so nothing is redone>

## Learn on this call (ask, one at a time)
1. <question tied to a MEDDPICC gap or open risk>
2. …(3–6 questions; discovery before demo)

## Likely objections and answers
- <objection> → <answer from the brain page, linked>

## Play to run
- <brain play and why it fits, linked>

## Focus habit for this call
- <from conversation-patterns.md>
```

## Rules
- Every fact comes from a dated source; mark anything else "not verified". Never state an email as sent from a draft.
- Don't send anything or create calendar events.
- Add any new ask or promise you discover to `commitments/open.md`.
- Save, then run `python3 scripts/workspace_sync.py --message "Prep <account>: <meeting>"`.
