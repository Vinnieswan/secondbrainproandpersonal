# Mercor internal dashboard reconciliation

**User-supplied screenshot, November 22, 2026 at 9:03 p.m. Eastern.** This is the internal sales dashboard according to the user. The screenshot is preserved with provenance; its underlying queries were not accessed. Values such as 75.6M are rounded displays.

## Effect on the Core calculation

Using the same annualization convention as Hex, **90-day pages ÷ 90 × 365**:

| Source | 90-day pages | Annualized pages | Value at $4.25/1K | Core fees after $1.4M minimum |
| --- | ---: | ---: | ---: | ---: |
| Internal dashboard screenshot | 75.6M | 306.6M | $1,303,050 | **$1,400,000** |
| Earlier Hex thread | 79.11964M | 320.874M | $1,363,715 | **$1,400,000** |

The discrepancy changes the utilization estimate, but not expected Core fees at either reported pace. Core's $1.4M minimum at $4.25/1K covers approximately **329.412M pages**. The dashboard pace leaves about **22.812M pages of headroom**, versus about 8.538M on the Hex pace. Both calculations assume the counted pages qualify for the proposed Core rate and exclude future workload changes or product-specific charges.

If the separate $250K VPC platform fee applies, annual fees at either 90-day pace would be **$1.65M**. Whether it remains additional to Chris's $1.5M counter is still unresolved.

The dashboard's **27.6M pages over 30 days** is a different window. Annualized by 365/30, it implies 335.8M pages and approximately **$1.426M Core fees**, including about $25.6K overage at $4/1K. This illustrates sensitivity to the chosen lookback; it is not a forecast or a change to the requested 90-day calculation.

## Visible dashboard values

| Metric | Screenshot value | Scope or qualification |
| --- | ---: | --- |
| Headline 90-day ARR | $1,786,654 | Revenue annualization; dashboard labels it the same number as finance.reducto.ai |
| Pages 30d | 27.6M, +9% | Rolling 30-day display, not November calendar-month total |
| Pages 90d / TTM | 75.6M / 160.0M | Different from Hex's 79.12M 90-day pages |
| Credits 90d / TTM | 53.2M / 154.0M | Different from Hex's 54.20M credits |
| Revenue TTM accrued | $1.16M | Accrued, distinct from invoiced/cash |
| Invoiced TTM | $1,253,897 | Separate basis from accrued revenue |
| Invoiced last 90 days | $413,215 | Matches the rounded last-three-invoice total from Devin |
| All-time invoiced | $1,267,440 | Screenshot value, not reconciled to prior source snapshots |
| Average monthly, active months | $179,128 | Not the average of the last three invoices |
| Contracted ARR | $29,750 | Legacy minimum, not current revenue pace |
| Credit rate | $0.00850 | Legacy contract usage rate |
| Hosted margin, 28d | 48%, about $130K revenue less $67K cost | Hosted-only reported margin; not a projected VPC margin |
| Pending invoice projected | $133,106 | Screenshot says $99K accrued, 23/31 days, finalizes November 30 |
| November MTD chart | 17.3M pages, $92K accrued revenue | Differs from Hex's earlier 16.537748M pages; snapshot cutoffs/definitions unverified |
| Blended credits/page | 0.96 | Appears to be TTM: 154/160 = 0.9625 |
| Realized dollars/1K pages | $7.84 | Appears consistent with invoiced TTM/pages TTM: $1,253,897 ÷ 160M × 1,000 = $7.8369 |
| Estimated renewal | November 30, 2026 | Explicitly anniversary estimate and “verify vs order form”; project contract evidence says December 4 |
| Contract start | November 30, 2025 | Matches billing-system term start, distinct from December 4 signing/contract date |
| Account owner | Elliot Goldwater | Differs from previously fetched Salesforce account/expansion owner Vinnie and renewal owner Grace |
| Open opportunity | Stage 3 Technical and Business Validation, one record | Different aggregation from two known Salesforce opportunities |
| Last activity / users | November 22 / 26 users | User count label says latest September 2 |

The 0.96 and $7.84 interpretations are arithmetic inferences from the visible TTM fields, not verified definitions. The 90-day credit/page ratio is approximately **0.704**, so the displayed 0.96 should not be used as the 90-day conversion factor. Likewise, annualizing the displayed $413,215 invoiced over 90 days produces about $1.676M, not the headline $1.787M; accrued ARR and invoice totals need their own methodologies.

## What this means commercially

The screenshot corroborates a large gap between the old minimum and actual revenue, the $0.0085 credit rate, the last-three-invoice total and 26 users. It also provides a distinct revenue baseline and hosted-margin view.

Core at $1.4M is about **$386,654 or 21.6% below** the dashboard's $1,786,654 headline revenue ARR, before the separate platform fee. This is a comparison of proposed annual contract fees to reported revenue pace; it is not proof of identical scope, unchanged volume or recognized revenue.

For Chris's $1.5M counter, using the dashboard headline instead of the prior CRM baseline gives **–$286,654** renewal-only and, if platform is separately $250K, **–$36,654** combined. Prior CRM calculations were –$286,873 and –$36,873 because the CRM baseline was $1,786,873—only $219 higher. Preserve the source distinction rather than silently replacing CRM fields.

## Reconciliation questions

1. Why do dashboard and Hex disagree on 90-day pages/credits? Verify org/account mapping, source tables, exact UTC cutoff, test filters, hosted/on-prem coverage and billable-page definitions.
2. Why does the monthly chart differ materially from the older proposal history, including the absent December 2025 burst? A small rolling-window difference alone may not explain that history.
3. Which time period and numerator define headline ARR, realized price/page, blended credits/page and average active-month revenue?
4. Does the pending invoice use a billing cycle rather than calendar November? Its 23/31-day label, $99K accrued, and chart's $92K MTD are not the same displayed measure.
5. Keep December 4 as the working renewal date pending executed-paper verification; do not promote the dashboard's explicitly estimated November 30 to a confirmed date.

The $1.5M requested amount and unsigned status remain unchanged. The dashboard does not select a new rate or settle the separate VPC fee.

## Source

[Preserved screenshot](sources/attachments/Mercor%20internal%20sales%20dashboard%202026-11-22.png) · [Image provenance and extracted values](sources/user/2026-11-22-internal-dashboard.json) · [Hex and Devin thread](https://reductoai.slack.com/archives/C0ACZKZMPUH/p1795393358308439)
