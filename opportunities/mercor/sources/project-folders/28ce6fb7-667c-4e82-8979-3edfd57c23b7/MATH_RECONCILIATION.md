# Mercor commitment math reconciliation

Prepared from the November 22 source snapshots and subsequent user discussion. Scenario arithmetic, not approved commercial terms. User does not want the customer draft to imply an order form is being provided or that the $1.5M request has been accepted.

## What the usage supports

| Source | Reported pages | Annualized pages | Usage value at $4.25/1K | Expected fees under original Core |
| --- | ---: | ---: | ---: | ---: |
| Internal dashboard, 90 days | 75.6M | 306.6M | $1,303,050 | $1.4M minimum |
| Hex, 90 days | 79.11964M | 320.874M | $1,363,715 | $1.4M minimum |
| Hex, November 1–22 | 16.537748M | 274.376M | $1,166,099 | $1.4M minimum |

Annualization uses days reported divided into total pages, multiplied by 365. November 22 may be incomplete. Dashboard and Hex differ in scope/cutoffs and remain unreconciled. These are historical paces, not forecasts including new work.

The original Core minimum at $4.25/1K covers 329.412M pages. Both 90-day paces fit within it. Current usage alone does not establish a need for a $2M consumption commitment.

## Interpreting a $1.5M usage pool

- At $4.25/1K, $1.5M corresponds to 352.941M pages: about 32.1–46.3M additional pages, or 10.0–15.1% above the reported 90-day paces. This illustrates an alternative commitment at Core's unit rate; it is not the original Core plan and is not an approved offer.
- At $3.50/1K, $1.5M corresponds to 428.571M pages: about 107.7–122.0M additional pages, or roughly 34–40% headroom. Applying Growth pricing to $1.5M would be a new concession because the quoted rate was tied to $2M.
- A $2M pool at $3.50 covers 571.429M pages, or roughly 250.6–264.8M beyond the reported 90-day pace. The original Growth plan becomes cheaper than original Core at about 479.412M annual pages after accounting for Core's $4/1K overage; full Growth-pool utilization requires 571.429M pages.
- Core's quoted overage was cheaper than its included unit rate, so additional usage does not cause a penalty-price cliff. Actual costs depend on qualifying pages, endpoint/mode, deployment and the final contract.

Chris says he has included Kuai's projected usage in $1.5M. Obtain the split, ramp and assumed rate; do not count the same future usage twice. Grace and Joe's request to clarify usage and unit-pricing assumptions is supported; their discussion does not establish that $1.5M is insufficient.

## Why revenue figures differ

The dashboard headline $1,786,654 is revenue ARR under existing economics, not repriced demand under Core. Finance's documented formula is the greater of the current annual commitment and trailing net recurring revenue annualized by 365/90, subject to exclusions/exceptions. Applying that formula backward implies $440,544.82 in 90-day revenue; that amount has not been independently verified.

The displayed $413,215 invoiced last 90 days annualizes to about $1.676M. The last three paid invoices total $413,215.12 over older billing periods; treating them as three months and multiplying by four gives $1.653M. These different periods and invoice-versus-revenue bases do not reconcile exactly to headline ARR.

The displayed 53.2M 90-day credits at $0.0085 annualize to $1.834M, also not headline ARR. The displayed 0.96 credits/page and $7.84/1K appear to reflect TTM ratios, not the 90-day window. Do not multiply 90-day pages by those TTM measures.

A $1.5M usage minimum would be about $286,654 below the displayed revenue ARR, while increasing the legacy contractual floor from $29,750. A sensible customer commitment and lower seller revenue can both be true after discounting. A separate $250K annual VPC fee would make the proposed total $1.75M if additional; its treatment is unresolved.

## Sources

- [Dashboard reconciliation](DASHBOARD_RECONCILIATION.md) and preserved user screenshot.
- [Hex and Devin usage thread](https://reductoai.slack.com/archives/C0ACZKZMPUH/p1795393358308439).
- [Chris's $1.5M request](https://reductoai.slack.com/archives/C0CHFH2399S/p1795389221102709).
- [Grace/Joe clarification discussion](https://reductoai.slack.com/archives/C0CFJSRLA93/p1795392828108659).
- [Finance methodology](https://app.notion.com/p/37c4a78a1c8781d2bea5c853c42ce9fb) and [data-model formula](https://app.notion.com/p/3884a78a1c8781cf98eacb6f624b38c2).

Saved locally; no customer message, external draft, CRM update or repository upload was performed for this analysis.
