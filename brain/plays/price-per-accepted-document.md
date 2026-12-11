---
title: Price per accepted document, not per page
type: play
updated: 2026-12-11
confidence: established
accounts: [servus-credit-union, dhl, plante-moran, wiley, blue-cross-blue-shield-north-carolina, dodge-construction, gw-inc, hexaware]
---

# Price per accepted document, not per page

**In one line:** Compare total cost per correct, accepted output (including retries and reviewer time) on the real page mix; per-page list rates mislead in both directions.

## What we know
- Long documents flip the economics: cheaper on short files, more expensive on an 89-page file — [servus, Nov 23](../../opportunities/servus-credit-union/CURRENT.md). Some transport PODs run near 90 pages, and the buyer's own gate is cost per successfully processed document including retries — [dhl, Dec 1](../../opportunities/dhl/CURRENT.md).
- An internal build that looked cheap was revised up roughly tenfold once orchestration was counted — [servus, Nov 23](../../opportunities/servus-credit-union/CURRENT.md).
- Against a satisfied incumbent, reframe to total cost per accepted output; compare like for like (do not set a Parse price against an Extract output; check model limits such as no spreadsheets on mini) — [plante-moran, Nov 23](../../opportunities/plante-moran/CURRENT.md).
- Paying per page for a 1,000-page fax to find one ID is not justified; Split is the cost lever — [bcbs-nc, Nov 19](../../opportunities/blue-cross-blue-shield-north-carolina/CURRENT.md).
- Against a sub-cent internal tool, full replacement is not cost-justified; route the hard tail instead — [wiley, Dec 3](../../opportunities/wiley/CURRENT.md).
- Measure manual-review minutes and wrong approvals, not just accuracy — [dodge-construction, Nov 21](../../opportunities/dodge-construction/CURRENT.md).
- Logistics POD results: framed as cost per POD packet rather than per page, with fixed per-page pricing presented as an advantage over token-priced competitors [internal, 10-29](../../internal/meetings/2026-10-29-dhl-pod-results-ryan.md). The ROI case is built per business unit on cost, people and time, not on per-page price [coaching, 11-03](../../internal/meetings/2026-11-03-mel-vinnie-1on1.md) [dhl, Nov 3](../../opportunities/dhl/CURRENT.md).

- A buyer's in-house cost was about 0.036 cents a page against about 2 cents list; even 1 cent was "too far apart", so only a harder-document subset is winnable — [gw-inc, Dec 8](../../opportunities/gw-inc/CURRENT.md). The buyer cannot spend more than he does on Unstructured (about 1–3 cents a page, no platform fee) and called the price "not close" — [hexaware, Dec 9](../../opportunities/hexaware/CURRENT.md).
- On the Oct 16 Wiley call I asked whether under a cent would interest leadership before sizing the held-back content; value never got a number and the deal was judged per page — [wiley](../../opportunities/wiley/CURRENT.md). Same shape at Servus, where I framed the bake-off as a per-page fight — [servus, Nov 9](../../opportunities/servus-credit-union/CURRENT.md). Later-stage impact scores 2.19 for me against 2.32 for peers — [stall deep dive](../../internal/coaching/2026-12-11-why-deals-stall.md).

## How to use it
- Get the real page-length distribution before quoting. Small samples get challenged — [servus, Nov 24](../../opportunities/servus-credit-union/CURRENT.md).
- Build a one-page cost model before any pricing call (coaching theme: pricing math was shaky — [coaching](../../shared/call-coaching-and-feedback/CURRENT.md)).
- Lead with Split or routing when only part of a packet matters.
- Size the problem before any price: volume, failure rate, human rework, cost or risk, the KPI and its owner, a deadline. Name the price only after the buyer has said the number back.
- Trade every price move for something: "If X, I'll take Y to leadership." Never offer a discount, a credit or our own reason for a date before the buyer asks.
- Build the ROI for each business unit separately (operating cost, headcount, cycle time), then show the unit price as the result, not the pitch.

## Open questions
- Which page-mix assumptions have held up after go-live? No post-sale data filed yet.
