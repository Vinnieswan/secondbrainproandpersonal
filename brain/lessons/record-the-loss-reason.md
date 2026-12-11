---
title: Record the reason on every loss
type: lesson
updated: 2026-12-11
confidence: repeated
accounts: [aecom, benchmark-international, careabout, cast-and-crew, questrade, spincsci, stewart-title, tn-kidney, zeomega, jane-street, commenda, crunchafi]
---

# Record the reason on every loss

**In one line:** About half of the lost deals have no recorded reason, so the brain can only learn from the few that do; one line at close says who, why and what to do differently.

## What we know
- Closed Lost with "reason not recorded" in the snapshot: [aecom](../../opportunities/aecom/CURRENT.md), [benchmark-international](../../opportunities/benchmark-international/CURRENT.md), [careabout](../../opportunities/careabout/CURRENT.md), [cast-and-crew](../../opportunities/cast-and-crew/CURRENT.md), [questrade](../../opportunities/questrade/CURRENT.md), [spincsci](../../opportunities/spincsci/CURRENT.md), [stewart-title](../../opportunities/stewart-title/CURRENT.md), [tn-kidney](../../opportunities/tn-kidney/CURRENT.md), [zeomega](../../opportunities/zeomega/CURRENT.md). Jane Street and ALLDATA record only a partial reason.
- The lost deals with a usable reason are the ones where a review or post-mortem happened: lost to Extend.ai on schema-less extraction while we kept selling prompted schemas — [commenda](../../opportunities/commenda/CURRENT.md); went dark after promised documents never arrived — [crunchafi](../../opportunities/crunchafi/CURRENT.md); decision maker not looking at new tools — [sensiba](../../opportunities/sensiba/CURRENT.md); price before value, single-threaded — [wiley](../../opportunities/wiley/CURRENT.md).
- Several closes in the Dec 4 stale-pipeline cleanup were bulk edits, so the loss reason came from the last customer touch rather than from a decision — [amtrust](../../opportunities/amtrust/CURRENT.md), [eq-collaborative](../../opportunities/eq-collaborative/CURRENT.md).
- The Dec 11 stall review could draw reasons from only a handful of accounts, which limits how far its patterns can be trusted — [stall deep dive](../../internal/coaching/2026-12-11-why-deals-stall.md).

## Do differently
- When a deal moves to Closed Lost, write one line in Salesforce and the snapshot Outcome: who stopped, the stated reason, the last real buyer contact, and what we would do differently.
- If the buyer went silent, say so ("went dark after <date>, last ask was <ask>") rather than leaving the reason blank. A silent loss is data too.
- Where there is a champion, ask for a five-minute loss call, as was done with Commenda. Record the answer even if it is one sentence.
- In the weekly review, list closed deals with no reason and fill them from the newest evidence before the brain files the outcome.

## Open questions
- Does Salesforce have a loss-reason field the team already uses? If so, the snapshot should copy it.
