---
title: Never hand over test access without a booked readout
type: play
updated: 2026-12-07
confidence: established
accounts: [revantage, wiley, intriq-ai, ascent-funding, dodge-construction]
---

# Never hand over test access without a booked readout

**In one line:** Self-serve or async tests go dark unless a dated review, an agreed corpus and metric, and a named owner exist before access is given.

## What we know
- API access handed over so the buyer could "test raw performance independently," with no booked review, metric or owner; the account went dark — [revantage, Oct 23–30](../../opportunities/revantage/CURRENT.md).
- A buyer-run async evaluation never started and the promised side-by-side was never confirmed delivered — [wiley, Oct 27–Dec 3](../../opportunities/wiley/CURRENT.md).
- Callers wanted to test on self-serve credits before agreeing to a formal evaluation; no scored result since — [dodge-construction, Oct 28–Nov 21](../../opportunities/dodge-construction/CURRENT.md).
- Iterative tuning without acceptance criteria or a cost cap turned into a billing dispute — [intriq-ai, Oct 28–Nov 17](../../opportunities/intriq-ai/CURRENT.md). The operations lead had to chase progress after a handoff — [ascent-funding, Nov 18](../../opportunities/ascent-funding/CURRENT.md).
- An unassisted trial was supported only with guardrails: name the top failure modes up front (unoptimized schema, LLM-generated schemas, not using their own human-corrected output as the golden set) and check in after 3–4 days [internal, 10-23](../../internal/meetings/2026-10-23-revantage-kickoff-debrief-mel.md). An async POC on a share link gave no visibility into what the buyer ran or why it failed [dodge-construction, Oct 22](../../opportunities/dodge-construction/CURRENT.md). Self-directed evals still need success criteria, a small labeled set and a recurring slot [internal, 10-26](../../internal/meetings/2026-10-26-mo-vinnie-sync.md) · [internal, 10-29](../../internal/meetings/2026-10-29-mel-vinnie-quick-sync.md).

## How to use it
- The calendar invite for the readout goes out in the same message as the credentials.
- Write down the corpus, metric, owner and date in the handoff email.
- For post-sale tuning: agree a test-cost cap, keep a control configuration, and record job IDs. See [commercial rigor](../lessons/commercial-paper-and-metering-rigor.md).
- Ask for the test start date on the first technical call, and book a progress check before access goes out.

## Open questions
- Is there a self-serve path that does work for small, technical buyers? No example yet.
