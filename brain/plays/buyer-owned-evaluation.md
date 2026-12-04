---
title: Let the buyer own the evaluation
type: play
updated: 2026-12-03
confidence: established
accounts: [servus-credit-union, dhl, wpp, hexaware, dodge-construction, levy-law-firms, kroll, ascent-funding]
---

# Let the buyer own the evaluation

**In one line:** Evaluations move when the buyer supplies the ground truth, a blind holdout and the scorer; Reducto's own scores do not move them.

## What we know
- Sophisticated buyers write their own gates. A technical owner turned operability concerns into a nine-gate criteria document (fabrication, split accuracy, latency, residency, cost per document) — [dhl, Dec 1](../../opportunities/dhl/CURRENT.md). A sponsor built ground truth for 10 members plus a separate 10-file holdout and scored both vendors — [servus, Nov 18–20](../../opportunities/servus-credit-union/CURRENT.md).
- Self-scored accuracy against a seller-drafted answer key did not count; the deal waited until buyer-corrected values existed — [wpp, Nov 17–30](../../opportunities/wpp/CURRENT.md).
- Movement came when the customer scored against its own rules — [hexaware, Dec 1](../../opportunities/hexaware/CURRENT.md). A review package of configs plus 80 sample outputs lets the buyer's operations owner grade real edge cases — [ascent-funding, Dec 3](../../opportunities/ascent-funding/CURRENT.md).
- Score business outcomes, not raw accuracy: held-out auto-acceptance, wrong approvals, manual-review minutes, thresholds frozen in advance — [dodge-construction, Nov 21](../../opportunities/dodge-construction/CURRENT.md). Score failure types separately (wrong auto-link vs review rate) — [levy-law-firms, Nov 25](../../opportunities/levy-law-firms/CURRENT.md). Finance buyers weight recall and source evidence against practitioner-validated answers — [kroll, Dec 1](../../opportunities/kroll/CURRENT.md).

## How to use it
- Before any test, agree in writing: corpus and page mix, holdout set, definition of success per field, who scores, how retries and timeouts count, and the decision that follows a pass.
- Offer a scorecard template, but have the buyer fill in the answer key.
- Report per-document cost and time alongside accuracy.
- Ask "if Reducto passes, what happens next, and who signs?" before starting. See [booked readout](booked-readout-before-test-access.md).

## Open questions
- Does a buyer-owned eval shorten time to close, or only raise win rate? No closed outcome yet to compare.
