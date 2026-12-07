# Levy: internal request to credit Parse charges (draft, not sent)

Drafted 2026-12-07 for Vinnie to send internally (suggested: Deal Desk channel / Billing owner). Nothing has been sent.

---

**Ask: credit Levy Law for the Parse charges caused by how we set up their redaction pipeline**

Hi team, I'd like approval to credit Levy Law (Thomas Michael) for the Parse charges they shouldn't have paid.

**What happened**
- Joseph built Levy's PII redaction workflow for them as a Studio `/pipeline`: Parse, then Deep Extract. Our Aug 12 setup also told them to call Parse and pass the job_id to Extract.
- `/pipeline` bills Parse separately ($0.03/page Agentic Parse) on top of Deep Extract. Calling `/extract` directly includes parsing at $0.
- Levy never needed the Parse output. Redaction only uses the PII bounding boxes from Extract, and Thomas confirmed this on our Dec 4 call.
- In November that came to 80,985 pages of Parse, or **$2,429.55**. September and October were billed the same way.

**Why it matters**
- On the call, Thomas said "you guys built that and set it up." He expected us to keep their setup on the right endpoints, so he sees this as our mistake, and I agree.
- He's worried about a surprise bill as they build Reducto into production. Getting this right protects the account.
- Expansion is live: we presented 5M pages/yr at $0.02 ($100K usage) for a January start. He'll commit once he and Nabyl forecast the Zendesk ramp. I don't want an open billing dispute to hold that up.
- They currently have about $18.4K in open invoices (Sep–Nov). A credit against those would also help clear the payment backlog.

**The ask**
1. Credit all Parse charges for Sep–Nov, applied against Levy's open invoices. Can Billing pull the Sep and Oct Parse amounts? November is $2,429.55.
2. If the full credit isn't possible, at least credit November.

**What we're doing to stop it**
- Ryan has validated an `/extract` request to replace the pipeline, and it'll go to Thomas with my follow-up. Once Levy switches, the separate Parse charges stop.

Happy to walk through the invoice math. Thanks!

---

## Evidence
- Dec 4 call, credit and "you guys built that" discussion (07:30, 13:49–15:30), full transcript: [Gong 3190208704851706963](../transcripts/meetings/gong/3190208704851706963.md)
- Parse vs Extract billing, Nov Parse $2,429.55 (80,985 pages), Aug 12 setup: [internal Slack thread](../sources/slack/2026-12-02-parse-vs-extract-thread.md)
- Contract, rates, open invoices (~$18.4K): [Ryan call brief](2026-12-03-ryan-call-brief.md)

## Not verified
- September and October Parse amounts: not in any checked source. Billing has to pull them.
- The ~$18.4K open balance comes from a Dec 3 Slack billing thread. Payments may have landed since.
- Parse was billed at the contracted $0.03/page Agentic Parse rate. That makes this a goodwill credit for our setup guidance, not a billing error.
