---
title: Let the buyer own the evaluation
type: play
updated: 2026-12-08
confidence: established
accounts: [servus-credit-union, dhl, wpp, hexaware, dodge-construction, levy-law-firms, kroll, ascent-funding, revantage]
---

# Let the buyer own the evaluation

**In one line:** Evaluations move when the buyer supplies the ground truth, a blind holdout and the scorer; Reducto's own scores do not move them.

## What we know
- Sophisticated buyers write their own gates. A technical owner turned operability concerns into a nine-gate criteria document (fabrication, split accuracy, latency, residency, cost per document) — [dhl, Dec 1](../../opportunities/dhl/CURRENT.md). A sponsor built ground truth for 10 members plus a separate 10-file holdout and scored both vendors — [servus, Nov 18–20](../../opportunities/servus-credit-union/CURRENT.md).
- Buyer criteria documents can hold two tiers: a short list of mandatory pass/fail gates that apply "regardless of the overall score", and a longer scored capability table whose scoring method is not defined. Some capabilities the buyer marks Critical sit only in the scored tier — [dhl, Dec 8](../../opportunities/dhl/sources/email/2026-11-30-reducto-success-criteria-poc.md).
- Self-scored accuracy against a seller-drafted answer key did not count; the deal waited until buyer-corrected values existed — [wpp, Nov 17–30](../../opportunities/wpp/CURRENT.md).
- Movement came when the customer scored against its own rules — [hexaware, Dec 1](../../opportunities/hexaware/CURRENT.md). A review package of configs plus 80 sample outputs lets the buyer's operations owner grade real edge cases — [ascent-funding, Dec 3](../../opportunities/ascent-funding/CURRENT.md).
- Score business outcomes, not raw accuracy: held-out auto-acceptance, wrong approvals, manual-review minutes, thresholds frozen in advance — [dodge-construction, Nov 21](../../opportunities/dodge-construction/CURRENT.md). Score failure types separately (wrong auto-link vs review rate) — [levy-law-firms, Nov 25](../../opportunities/levy-law-firms/CURRENT.md). Finance buyers weight recall and source evidence against practitioner-validated answers — [kroll, Dec 1](../../opportunities/kroll/CURRENT.md).
- POC deck feedback: the accuracy target and metrics came from Reducto, not the buyer, and read as a hypothesis; outcomes should be 2–3 measurable items in the buyer's own words, proposed as 14 days with room to push to 30 [coaching, 10-22](../../internal/meetings/2026-10-22-revantage-poc-deck-review-mel.md) [revantage, Oct 22](../../opportunities/revantage/CURRENT.md). Atlas POCs were judged worth running only at a six-figure ACV and only when the customer is committed to leaving its current process [internal, 10-16](../../internal/meetings/2026-10-16-vinnie-mike-atlas-sync.md).

## How to use it
- Before any test, agree in writing: corpus and page mix, holdout set, definition of success per field, who scores, how retries and timeouts count, and the decision that follows a pass.
- When the buyer sends criteria, separate the pass/fail gates from the scored items, and ask how the overall score is calculated and what score passes. Don't let a readout report only the gates if the buyer will also judge the score.
- Offer a scorecard template, but have the buyer fill in the answer key.
- Report per-document cost and time alongside accuracy.
- Ask "if Reducto passes, what happens next, and who signs?" before starting. See [booked readout](booked-readout-before-test-access.md).
- If the buyer pushes a 14-day POC to 30 days, ask what 30 days would show that 14 would not. Qualify Atlas POCs on deal size and the buyer's commitment to change before scoping.

## Open questions
- Does a buyer-owned eval shorten time to close, or only raise win rate? No closed outcome yet to compare.
