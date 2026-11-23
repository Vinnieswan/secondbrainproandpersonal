# Review of user-supplied parsed dashboard

The user supplied the complete JSON parse of the internal Mercor dashboard screenshot. This is a transcription of the display, not a query result from the dashboard. The file has one chunk, 24 blocks, no non-null chart_data, and no daily revenue ledger or ARR formula. Parser-generated estimates such as approximately 0.1M pages or $100 for tiny unlabeled bars are not exact dashboard values.

## Direct reconciliation

| Displayed input or reconstruction | Calculation | Result |
| --- | --- | ---: |
| Invoiced last 90 days | $413,215 × 365/90 | $1,675,816 |
| Credits over 90 days at latest-invoice rate | 53.2M × $0.00850 × 365/90 | $1,833,922 |
| Published headline | Displayed directly | $1,786,654 |

Neither direct calculation reproduces the headline. The difference from the credit calculation is $47,268 annualized, equivalent to $11,655 over 90 days. Assuming the credit display rounds to the nearest 0.1M, credit rounding can account for only about $1,724 annualized at the displayed rate. The difference is not explained by that rounding alone.

The headline implies $440,544.82 of revenue over 90 days under the documented 365/90 rule. At the stated $0.0085 rate, that corresponds to 51.8288M credits rather than displayed 53.2M. Alternatively, applying the headline to all 53.2M credits gives an effective rate of $0.00828092. Both are reverse calculations, not independently verified source inputs.

## Correction to earlier explanation

The prior chat's approximately $16.5K late-August amount was obtained by subtracting rounded September, October and November chart totals from the implied $440.5K. It is a balancing figure, not an observed August daily revenue sum. It supports only a possible rolling-window reconstruction and must not be presented as an independent verification of the headline.

Finance methodology and the October implementation announcement support annualizing daily accrued revenue. Exact revenue eligibility, rate history/product rates, cutoff, netting and any overrides behind this specific headline remain unverified. The screenshot says the $0.00850 rate is from the latest invoice, which does not prove it applies identically to every credit in the trailing window. The file does not establish which explanation accounts for the mismatch.

The user has now clarified that Chris's requested $1.5M is for usage. Do not treat it as inclusive of the proposed VPC fee. Acceptance of that fee and the final usage rate remain separate questions.

Requested the live dashboard URL to trace the headline's source input. No source-system write or repository upload was performed.

## Sources

- [Complete supplied parse](sources/attachments/Mercor%20internal%20dashboard%20user%20parse%202026-11-22.json).
- [Provenance](sources/user/2026-11-22-dashboard-parse.json).
- [ARR data model](https://app.notion.com/p/3884a78a1c8781cf98eacb6f624b38c2).
- [October deployed accrued-usage ARR change](https://reductoai.slack.com/archives/C08FZEJNWUE/p1791313552522439).
