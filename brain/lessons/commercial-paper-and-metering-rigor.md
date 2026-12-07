---
title: Treat paper and metering with the same rigor as the eval
type: lesson
updated: 2026-12-07
confidence: repeated
accounts: [mercor, levy-law-firms, intriq-ai, instead]
---

# Treat paper and metering with the same rigor as the eval

**In one line:** In usage-priced accounts, billing clarity is part of the product; amended paper and wrong numbers erode trust fast.

## What happened
- Amending a quote reset its approval, causing confusion; the signed overage rate differed from the preview; an old form had auto-renewed past its cancel deadline — [mercor, Dec 3](../../opportunities/mercor/CURRENT.md).
- A billing breakdown was sent with a doubled page count and had to be corrected; the vendor payment packet sat incomplete — [levy-law-firms, Nov 25–Dec 3](../../opportunities/levy-law-firms/CURRENT.md).
- Iterative tuning was billed with no cost cap, no control configuration, and no job IDs to reconcile; it became a dispute — [intriq-ai, Oct 28–Nov 17](../../opportunities/intriq-ai/CURRENT.md).
- The bill depended on which endpoint the customer's code called: the multi-step pipeline billed parsing separately, while the single-call path included it. Lowering the bill needed a code change on the customer's side, and a credit request was left open — [levy-law-firms, Dec 2–4](../../opportunities/levy-law-firms/CURRENT.md).
- Two proposed volume tiers had the same commitment, so the larger one beat the smaller at every volume. This was caught internally before it was shown — [levy-law-firms, Dec 4](../../opportunities/levy-law-firms/CURRENT.md).
- A production customer's concerns were usage visibility, rate limits and concurrency, not accuracy. Reducto committed to better monitoring tools — [instead, Oct 12](../../opportunities/instead/CURRENT.md).

## Do differently
- Re-approve every amended paper before routing for signature.
- Check metering against job IDs before sending any usage or billing numbers.
- Before post-sale tuning, agree a test-cost cap, keep a control configuration, and track versions and run IDs.
- Check renewal cancel deadlines a quarter ahead.
- Before discussing price, check which endpoints the customer's code actually calls; the integration path can matter more than the rate.
- Check that each price tier beats the next on its own terms before showing a ladder.
- Give production customers usage, rate-limit and concurrency visibility before they have to ask.

## Open questions
- None filed.
