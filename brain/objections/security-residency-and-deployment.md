---
title: Security, data residency and deployment model
type: objection
updated: 2026-12-11
confidence: established
accounts: [servus-credit-union, dhl, hexaware, justworks, ascent-funding, dodge-construction, kroll]
---

# Security, data residency and deployment model

**In one line:** In regulated or EU buyers, residency and deployment model are gating decisions, not paperwork; answer in writing, tier by tier, before accuracy results land.

## What we know
- A ten-question security review (identity and SCIM, Private Link, in-country residency, zero retention, subprocessors, model training, malware and prompt-injection safeguards, SIEM logs) led to a formal security assessment that chooses the deployment model — [servus, Nov 24–Dec 9](../../opportunities/servus-credit-union/CURRENT.md).
- EU data residency is one of the buyer's mandatory gates; an adviser recommends on-prem for European stakeholders — [dhl, Nov 2–Dec 1](../../opportunities/dhl/CURRENT.md).
- EU residency asked during diligence while the product was US-only — [hexaware, Nov 19](../../opportunities/hexaware/CURRENT.md).
- A hybrid VPC deployment limits which products can be sold — [justworks, Nov 17](../../opportunities/justworks/CURRENT.md).
- SOC 2 and retention terms checked with InfoSec — [ascent-funding, Oct 14–Dec 3](../../opportunities/ascent-funding/CURRENT.md). Zero data retention is enterprise-only — [dodge-construction, Oct 28](../../opportunities/dodge-construction/CURRENT.md). Data retention raised early — [kroll, Aug 21](../../opportunities/kroll/CURRENT.md).

- Security recommended full on-prem on Dec 10. The sponsor was hoping otherwise and Servus IT is new to Kubernetes, so budget, staffing and the Dec 23 close are now open — [servus, Dec 11](../../opportunities/servus-credit-union/CURRENT.md).
- IT Services onboarding takes about 6 months and InfoSec is not done by end of January — [dhl, Dec 9](../../opportunities/dhl/CURRENT.md). The buyer's governance path is "no less than eight weeks" from submission, against a Jan 15 CRM close — [hackensack-meridian-health, Nov 13](../../opportunities/hackensack-meridian-health/CURRENT.md).
- Stall pattern: the technical test is qualified early and the security, governance and paper path late, so the dated close was never realistic — [stall deep dive](../../internal/coaching/2026-12-11-why-deals-stall.md).

## How to respond
- Ask in discovery: residency requirement, deployment preference, identity provider, security review process and timeline.
- Map each requirement to the tier that meets it, gaps included — see [be candid](../plays/be-candid-about-limits.md).
- Start the security review in parallel with the technical evaluation.
- Ask for the full gate path in the first two calls (who reviews, in what order, how long) and put the dates on the deal before agreeing a close date.
- If the buyer's likely answer is the tier you can't sell or support easily (full on-prem), size the managed-cluster option, a named engineer and a timeline before the review ends.
- Never state roadmap or regional dates product has not approved — see [unapproved claims](../lessons/dont-commit-unapproved-claims.md).

## Open questions
- Servus security chose full on-prem (Dec 10). Whether the sponsor can fund and staff it, and whether the deal survives, is open.
