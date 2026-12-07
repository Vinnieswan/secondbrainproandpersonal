---
title: Healthcare (payers and providers)
type: segment
updated: 2026-12-07
confidence: repeated
accounts: [blue-cross-blue-shield-north-carolina, elevance-health, hackensack-meridian-health, zeomega, tn-kidney, spincsci, amerihealth, healthfirst-nyc]
---

# Healthcare (payers and providers)

**In one line:** Mixed faxes, handwriting and very long medical-record packets; PHI blocks samples, governance is slow, and providers often need a finished product rather than an API.

## What we know
- **Documents:** provider medical records and faxes up to 1,000 pages, handwriting — [bcbs-nc, Nov 17–19](../../opportunities/blue-cross-blue-shield-north-carolina/CURRENT.md); mixed faxes into a FHIR repository with word-level citations — [zeomega](../../opportunities/zeomega/CURRENT.md); EMR indexing and referrals — [tn-kidney](../../opportunities/tn-kidney/CURRENT.md); handwritten referrals with human review — [spincsci](../../opportunities/spincsci/CURRENT.md); clinical-trial protocols into nursing roadmaps — [hackensack, Nov 13](../../opportunities/hackensack-meridian-health/CURRENT.md).
- **Incumbents:** UiPath IXP and Textract — [bcbs-nc](../../opportunities/blue-cross-blue-shield-north-carolina/CURRENT.md); Azure DI struggles with handwriting — [amerihealth](../../opportunities/amerihealth/CURRENT.md).
- **Gates:** PHI cannot be shared — [bcbs-nc, Nov 19](../../opportunities/blue-cross-blue-shield-north-carolina/CURRENT.md); governance runs 8+ weeks (IT intake, AI and cyber review, steering) and IT has no development capacity — [hackensack, Nov 13](../../opportunities/hackensack-meridian-health/CURRENT.md).
- **Cost driver:** split the packet and extract a few fields; don't pay to process a whole fax for one ID — [bcbs-nc](../../opportunities/blue-cross-blue-shield-north-carolina/CURRENT.md).
- **Payer angle (hypothesis):** prior-auth evidence assembly, measured by first-pass completeness and time to review readiness — [elevance-health, Dec 1](../../opportunities/elevance-health/CURRENT.md). Utilization-management case preparation and contract-to-payment checks, with clinicians keeping every decision. This is research only, with no conversation yet — [healthfirst-nyc, Oct 28](../../opportunities/healthfirst-nyc/CURRENT.md).

## How to use it
- Lead with Split plus a few fields, and a cost model per useful output.
- Bring synthetic or public medical packets — see [safe test](../plays/safe-test-before-nda.md).
- For providers, sell a finished, FDE-delivered workflow and plan for governance from day one.
- Keep clinicians in the loop; design for their edits.

## Open questions
- No healthcare deal has closed yet; payer versus provider buying paths are still hypotheses.
