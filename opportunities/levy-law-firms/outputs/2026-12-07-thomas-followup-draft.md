# Levy: follow-up to Thomas after the Dec 4 call (draft, not sent)

Drafted 2026-12-07. Assumes the Parse credit was approved (per Vinnie's instruction; approval not yet in evidence). Fill the bracketed placeholders before sending.

**Attach:** `levylaw_extract_request.json` (from [Devin's DM, Dec 4 2:32 PM](https://reductoai.slack.com/archives/D0BMPDETSN9/p1796412773268169)) and Ryan's enum example ([DM, Dec 4 2:36 PM](https://reductoai.slack.com/archives/D0C826PRVT8/p1796412972607939)).

---

**Subject:** levy follow-up: credit, /extract switch, next steps

Hi Thomas,

Thanks for walking us through the Zendesk setup on Friday. Good news first: we've credited back [$X], the full amount you paid for Parse output you didn't need from September through November. [It's applied to ___.] I'm sorry again that we set your redaction workflow up that way.

**What we heard**
- Your redaction workflow was paying for a Parse step it never used, and the bill didn't match what you saw in the portal. You want that stopped and want to know your costs ahead of time as Reducto goes into production.
- Your Zendesk agents are starting to triage inbound court documents, with 10–15 document pipelines planned into CLS. Those fields need to come back as consistent values.
- You'd like new pricing to start with your January budget year, sized to a forecast you and Nabyl are building.

**How we can help**
- **The billing math:** the portal counts physical pages; the invoice bills by product. November: 80,631 Deep Extract pages ($3,225.24) + 2,858 Standard Extract pages ($57.16) + 80,985 Parse pages billed as Agentic Parse at 2 units each (161,970 × $0.015 = $2,429.55) = $5,711.95. Same total, different units.
- **One call instead of two:** the attached `levylaw_extract_request.json` mirrors your current pipeline as a single `/extract` call, where parsing is included. On November's volume that's $3,282.40 instead of $5,711.95. It returns the extracted values and bounding boxes but no separate `result.parse` object, so only the response path you read changes, and your schema and prompts move from Studio into your code.
- **Normalization:** Ryan's attached example limits schema fields to a fixed list of allowed values, so the same field always comes back the same way for Zendesk and CLS. Feel free to pass it to Nabyl.
- **Volume pricing:** 5M pages/yr at $0.02/page ($100K usage, platform fee separate), vs. $0.04/page for Deep Extract today.

**Next steps**
- **Thomas:** run a small batch through the new `/extract` payload and compare values and bounding boxes against the pipeline before switching all traffic. Ryan is happy to help check it.
- **Thomas + Nabyl:** a 12-month page forecast for the Zendesk rollout.
- Once you have it, can we set 20 minutes to size the package for a January start?

Best,
Vinnie

---

## Evidence
- Call commitments and the credit promise: [Gong transcript, Dec 4](../transcripts/meetings/gong/3190208704851706963.md) (07:30, 13:49–15:30, 28:48–34:23, 36:09)
- November page counts and Parse charge: [internal Parse vs Extract thread](../sources/slack/2026-12-02-parse-vs-extract-thread.md); $3,282.40 vs $5,711.95 from the [Ryan call brief](2026-12-03-ryan-call-brief.md)
- `/extract` caveats (no `result.parse`, config moves out of Studio, spot check): Ryan's draft in [Devin's DM](https://reductoai.slack.com/archives/D0BMPDETSN9/p1796412773268169)

## Not verified
- Credit approval and amount: assumed at Vinnie's request. Sep and Oct Parse amounts are not in any checked source; November alone is $2,429.55.
- How the credit is applied (open invoice vs account balance): unknown.
- Gmail was disconnected on Dec 7, so whether any Dec 4 follow-up already went out was not rechecked.
- The alpha `v3-lite` override was left out of the request JSON; it uses the GA `v3` default.
