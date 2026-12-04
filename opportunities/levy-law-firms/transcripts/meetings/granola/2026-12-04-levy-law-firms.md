# Reducto<>LevyLaw Firms Reconnect — Dec 04, 2026
- **Source:** [Granola](https://notes.granola.ai/d/not_s101onccj5k9o2) · ID `not_s101onccj5k9o2` · retrieved 2026-12-04 · coverage: notes only (AI summary). The full available transcript is the Gong copy: [3190208704851706963](../gong/3190208704851706963.md).
- **Attendees:** Thomas Michael (Levy, founder); Vinnie Vaswani (AE); Ryan Clymer (Reducto SE)

## Summary
- Levy's redaction workflow calls Studio /pipeline, which bills Parse separately on top of Deep Extract; Thomas confirmed he does not need the parse output. Fix: move to a direct /extract call (configs cloned; SE to confirm scope).
- Portal vs invoice gap explained: the portal counts physical pages, the bill counts credits (Agentic Parse 2 credits/page, extract 4 credits/page). Vinnie to email the math.
- Vinnie promised to look into crediting the unneeded Parse charges; no credit approved on the call.
- Zendesk demo: Zendesk AI agents triage inbound court documents into views (e.g. Court Appearances, QC Manual Triage); Reducto extract pulls hearing fields in a test environment; classify planned for manual triage; 10–15 document pipelines into CLS intended.
- SE demoed enum-constrained schema fields for normalization; Thomas will pass the example to Nabil.
- Pricing presented: 5M pages at $0.02/page ($100K/yr usage, platform fee separate) vs today's $23K commit (~575K pages) and ~1M pages/yr run rate. Thomas wants a January (budget-year) start but won't commit $100K until he and Nabil forecast the Zendesk ramp.
- Seller statements about pricing and the Dec 7 R1 migration are call evidence, not verified product or invoice facts.

## Asks and commitments
- Vinnie → Thomas: email the billing math breakdown · due none stated · → C-0005
- Vinnie → Thomas: credit review for the pipeline double-billing · due none stated · → C-0065
- Vinnie + SE → Thomas: migrate the redaction pipeline to /extract · → C-0031
- SE → Thomas: enum normalization code example (SE sent it to Vinnie at 2:36 PM to include in the follow-up) · → C-0005
- Thomas + Nabil → Vinnie: forecast Zendesk rollout and 12-month volume · → C-0069
