# LevyLaw Firms: 4M / 5M page package options vs. current $0.04/page

Prepared 2026-12-04 for Vinnie, ahead of the Dec 4 2:00 PM ET call with Thomas. **Internal draft.** Not a quote, approved discount or customer commitment. Rates are Vinnie's proposed figures; Deal Desk approval not yet checked (the `pricing_reference` connector is not linked to the Notion pricing page, so floors and approval levels were not verified).

## The options

12-month commit, priced per page. Usage only; the $25K/yr platform fee is shown separately because whether it continues is not decided.

| | Current contract | Option A | Option B |
|---|---:|---:|---:|
| Annual pages | pay as you go | 4,000,000 | 5,000,000 |
| Rate per page | $0.04 (Deep Extract) | $0.025 | $0.02 |
| Annual usage commit | $23,000 | **$100,000** | **$100,000** |
| Monthly page allowance | n/a | ~333K | ~417K |
| Cost of the same pages at $0.04 | n/a | $160,000 | $200,000 |
| Saving vs $0.04 | n/a | $60,000 (37.5%) | $100,000 (50%) |
| Total with $25K platform fee (if kept) | $48,000 minimum | $125,000 | $125,000 |

## What Levy would pay at different actual volumes

Assumes the commit is use-it-or-lose-it within 12 months and pages above the commit bill at the package rate (both assumptions, not decided terms).

| Actual annual pages | Current $0.04 | Option A (4M @ $0.025) | Option B (5M @ $0.02) |
|---:|---:|---:|---:|
| 1.0M (today's pace, Parse removed) | $40,000 | $100,000 ($0.100/pg effective) | $100,000 ($0.100/pg) |
| 2.0M (today's pace, Parse included) | $80,000 | $100,000 ($0.050/pg) | $100,000 ($0.050/pg) |
| **2.5M (break-even)** | **$100,000** | **$100,000** | **$100,000** |
| 3.0M | $120,000 | $100,000 | $100,000 |
| 4.0M | $160,000 | $100,000 | $100,000 |
| 4.5M | $180,000 | $112,500 | $100,000 |
| 5.0M | $200,000 | $125,000 | $100,000 |
| 6.0M | $240,000 | $150,000 | $120,000 |

## Compare and contrast

1. **Both packages are the same $100K check, so Option B beats Option A at every volume.** B gives 1M more pages and a lower rate for identical money; nobody would pick A. Before showing these, either drop A or re-ladder it. One example (needs approval): A = 4M at $0.025 ($100K), B = 5M at $0.022 ($110K), so the extra million pages cost $10K. Alternatively make A the smaller entry point, e.g. 3M pages for less than $100K.
2. **Break-even against $0.04 is 2.5M pages a year for both.** Below that, Levy pays more for a commit than it would at today's rate.
3. **Levy is well below 2.5M today.** November was 164,474 billed pages (~2.0M/yr pace), but 80,985 of those were Agentic Parse pages Thomas plans to stop calling. Without Parse the pace is ~83.5K pages/month, about 1.0M/yr. Reaching 4–5M needs the Nanonets replacement and new extraction flows to land: a 4–5x jump. 4–5M is Thomas's own projection, not a forecast.
4. **Package vs. current contract.** Current: $48K/yr ($25K platform + $23K usage commit), runs 2026-09-02 to 2027-09-01, about $12.1K of the usage commit used through November. A package raises the usage commit from $23K to $100K (about 4.3x) and cuts the per-page price by 37.5–50%. It trades a bigger commitment for a lower rate.
5. **Define which products the rate covers.** $0.04 is the Deep Extract rate. Levy also pays $0.02 for Standard Extract and $0.03 for Agentic Parse. A flat $0.025 across all products would *raise* Standard Extract (court notices) from $0.02. State that the package rate applies to Deep Extract and Parse, and that Extract stays at or below $0.02. November's blended effective rate was $0.0347/page ($0.0393 without Parse), so $0.04 is a fair proxy for the redaction-heavy mix.
6. **Watch the cheaper-model pricing.** An internal Nov 17 Slack announcement (see the WPP pricing model in this repo) described Deep Extract v4c at $20 per 1,000 pages ($0.02) as a pricing experiment. If that is still live and Levy is eligible, Thomas could get $0.02 on Deep Extract without a 5M commit, which weakens Option B. Check status and eligibility with Elliot/Deal Desk, and test v4c against current Deep Extract on redaction output and bounding boxes before offering it.

## Open before sending anything

- Confirm with Thomas: pages, not documents, and the 12-month period for 4–5M.
- Deal Desk: approval for $0.025 and $0.02 per page (run `preview_quote`), platform fee treatment, overage rate, rollover of unused pages.
- Contract mechanics: amendment or early renewal; how the remaining ~$10.9K of the current usage commit and the Sep 2027 end date carry over.
- Keep separate from the November Parse credit request and the ~$18.4K of open invoices.

## Sources

- Contract terms and usage: [account CURRENT.md](../CURRENT.md) (Dec 1–3 entries) and [Ryan call brief](2026-12-03-ryan-call-brief.md); Deal Desk contract register read 2026-12-03.
- November page counts: [Thomas Dec 3 reply](https://mail.google.com/mail/u/0/#all/1a23c294ec318a11) and [corrected Parse metering](https://reductoai.slack.com/archives/C0ACZKZMPUH/p1796229504990929).
- 4–5M pages/yr estimate: [Nov 30 Thomas call transcript](../transcripts/meetings/granola/7d569794-f360-42bd-aa47-389d67aafa9e.md).
- v4c experiment: [WPP internal pricing model](../../wpp/outputs/2026-11-18-internal-pricing-model.md), citing [Elliot's Nov 17 Slack post](https://reductoai.slack.com/archives/C0B2A12EJUR/p1794968969032799).
- Proposed rates ($0.025 at 4M, $0.02 at 5M): Vinnie, in this session.
