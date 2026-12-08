# MTM: Enterprise pricing proposal, first draft (C-0016)

> **Superseded Dec 8 evening** by the [call prep with Deal Desk dry runs](2026-12-09-prep-enterprise-pricing-call.md): $40,194 is today's fee ($31,500) + commit ($8,694), not an uplift; the credit rate is $0.02; Enterprise at list is $58,694.

**Call:** Wed Dec 9, 1:30–2:00 PM ET (12:30 PM CT). Amanda Roth, Max Kostovetski, Jeff Took (procurement), with Grace and Shahaf from Reducto.
**Status:** DRAFT, not approved and not sent. Sources are repo only (main, pulled Dec 8, 2:40 PM ET): `opportunities/mtm/CURRENT.md`, C-0016 in `commitments/open.md`, the Dec 2 note at `internal/meetings/unmapped/2026-12-02-mtm-subscription-review.md`, the Dec 2 scorecard, `internal/slack/2026-12-08.md`, the brain plays/objections, and `reducto-account-pov/references/reducto-knowledge.md`.
**Tags:** [NEEDS APPROVAL] means the price needs sign-off. The repo names Deal Desk / Grace as the source for the Enterprise price. [NO SOURCE] means the repo has nothing behind the number, so it's my assumption.

## Top 3 for the call
1. **The usage pool is small. The real number is the Enterprise platform fee, and nobody has sourced it.** Get it from Grace / Deal Desk before 1:30, ideally by taking Grace's offered sync (DM, Dec 8, 9:38 AM).
2. **Price against value, not pages** (Dec 2 coaching moment). Jeff is procurement, so he'll compare this to Growth. Anchor it to ambulance claims, to governing three or more teams (SSO, RBAC, cost centers) and to the transit go-live.
3. **Not Vinnie's opp:** "MTM | Renewal | Q4 2026" belongs to Grace and is in Salesforce at $40,194. Agree with Grace on who presents the number.

**Suggested opening:** "Before the numbers: Jeff, what do you need to see to sign this quarter, and does it come out of claims and billing or IT?"

## 1. Scope and workload
- **Current:** Growth plan with a signed HIPAA BAA.
- **Live workload:** ambulance claims processing (Amanda Roth's team), which moved off its old platform on Oct 30.
- **Next workloads:**
  - Transit system, in development (Amanda McAtee, Aaron).
  - The credentialing team (Sean McNeely) has asked for access.
  - Neither team has a volume figure, so treat both as [NO SOURCE].
- **Volumes (repo):**
  - Oct: 5,064 pages.
  - Nov: 6,966 pages, up 37.6% on Oct.
  - YTD: 16,520 pages. Oct and Nov together are 73% of that.
  - Peak day: 1,844 pages on Nov 20, which was bursty because of MTM-side config work.
  - MTM expects steadier weekday flow and higher ambulance volume.
- **Mix:** 53% Extract, 44% Parse (r-1), about 3% legacy Parse.
- **Enterprise asks:** SSO / Entra ID, RBAC, cost centers, spend budgets and audit tools.

## 2. Pricing structure (method, no other account's rates)
- **Annual Enterprise platform fee:** covers SSO/Entra, RBAC, cost centers and budgets, audit and the BAA. [NEEDS APPROVAL: Deal Desk / Grace]
- **12-month committed usage pool in credits, usable across every endpoint** (Parse, Extract, Split). This follows the land-small play: credits that work across endpoints are what made the platform an investment rather than a per-endpoint cost.
- **Overage** at the committed rate, with a quarterly usage review so a run-out early becomes an expansion talk instead of a surprise.
- **Agent markup:** none needed. The repo method (endpoint usage plus model cost plus a per-page uplift when everything runs through agents) applies only if MTM runs agents, and nothing in the repo says it does.

## 3. Year-1 math
**Pages**

| Case | Basis | Pages / yr |
|---|---|---|
| A: Oct–Nov average | (5,064 + 6,966) ÷ 2 × 12 | **72,180** |
| B: Nov run-rate | 6,966 × 12 | **83,592** |
| C: plus transit and credentialing | B × 1.5 [NO SOURCE: placeholder uplift] | **≈125,000** |

**Credits per page**
- Blended: 0.53 × 2 (Extract) + 0.47 × 1 (Parse) = **1.53 credits per page**.
- The per-endpoint credit rates are [NO SOURCE]. Confirm them with Deal Desk / Grace.

**Usage at the list rate** of about $0.015 per credit (Standard self-serve rate in reducto-knowledge.md; Growth and Enterprise get volume discounts that the repo doesn't give):

| Case | Calculation | Credits | Usage per year |
|---|---|---|---|
| A | 72,180 × 1.53 | 110,435 | ≈ **$1,657** |
| B | 83,592 × 1.53 | 127,896 | ≈ **$1,918** |
| C | 125,000 × 1.53 | 191,250 | ≈ **$2,869** |

All three usage figures are [NEEDS APPROVAL] for the committed rate and [NO SOURCE] for the credit rates.

**Year-1 total = platform fee (P) + usage pool (U)**
- Usage is only about $1.7K–$2.9K a year, so the price depends almost entirely on P.
- The one MTM-specific dollar figure in the repo is the $40,194 Salesforce renewal amount (Grace's opp).
- **Working proposal: Year-1 ≈ $40,194 [NEEDS APPROVAL: Deal Desk / Grace].**
  - That's a platform fee of about $38,276 (40,194 − 1,918) plus a Case B pool of about $1,918.
  - The Case C pool would make it about **$41.1K** (38,276 + 2,869).
- The repo doesn't show whether $40,194 is today's Growth contract value or the uplift to Enterprise. Ask Grace before saying it out loud.

## 4. Term and step-ups
- **Term:** 12 months, committed (C-0016).
- **Step-up trigger** written into the deal: when transit or credentialing goes live, add a pre-priced pool block at the same rate. Block size and rate are [NO SOURCE] [NEEDS APPROVAL].
- **Quarterly true-up** against the committed pool. If the Nov run-rate keeps growing, raise renewal sizing early rather than waiting for overage.
- **Multi-year or price lock:** the repo has no guidance on either. Don't offer them without Deal Desk.

## 5. Assumptions and gaps
- **Platform fee, credit rates and discount:** not sourced. Deal Desk / Grace own them.
- **Volume forecast:** the run-rate assumes Nov holds steady. MTM said volume should rise, but gave no number. Ask Amanda for claims per day and pages per claim.
- **Transit and credentialing:** no volumes. The 1.5× uplift is a placeholder.
- **Paper process:** unknown, as are the economic buyer and the budget owner (claims and billing or IT). Ask Jeff.
- **Open items before the call:**
  - The Dec 2 recap to Jeff Took is still an unsent draft.
  - The Teams channel setup is open (Grace offered to do it).
- **Colleague codes:** none found in brain/ for Grace or Shahaf, so they're named as in CURRENT.md.

## Discount rule (brain: "platform fee too high")
Concede only for something in return: a signed date, a second workflow committed, or a case study. Never concede before the value gap is closed.
