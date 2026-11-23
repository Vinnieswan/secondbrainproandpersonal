# Mercor moved to Most Likely — November 23, 2026

User instruction: “put mercor opportunities in most likely please”.

Both open opportunities were resolved to the exact Mercor account `001fn00000edyLXAAY`, website mercor.com. Updated only `ForecastCategoryName`, then verified the values with a fresh Salesforce SOQL read.

| Opportunity | Previous category | Verified category | Close date | Owner ID | Amount | Net New ARR |
|---|---|---|---|---|---:|---:|
| [Mercor - Renewal](https://reducto.lightning.force.com/lightning/r/Opportunity/006an00000xHFYGAA4/view) | Best Case | Most Likely | 2026-12-04 | 005fn000007yMw5AAE | $2,000,000 | $213,127 |
| [Mercor Expansion Q1 2027](https://reducto.lightning.force.com/lightning/r/Opportunity/006an000011MTP5AAO/view) | Pipeline | Most Likely | 2027-03-31 | 005fn000007yK7DAAU | $250,000 | $250,000 |

Readback confirms owner, stage, amounts, baseline ARR, net-new ARR, opportunity type, record type and close date match the before snapshot. This is a user-directed forecast classification, not acceptance of proposed commercial terms or a signed purchase.

## Personal forecast impact

A fresh complete two-quarter read for Vinnie (`005fn000007yK7DAAU`) returned 39 records (done=true). Using the established cumulative Net New ARR convention:

- FY2026 Q4: Closed $26,000; Commit $26,000; Most Likely $176,000. No change from the earlier November 23 answer because the Mercor renewal is owned by another rep.
- FY2027 Q1: Closed $0; Commit $0; Most Likely $250,000, up $250,000 from the earlier category state. Mercor expansion is the sole current open Most Likely deal in this owned quarter cut.

[Before](before.json) · [After](after.json) · [Write receipts](write-receipts.json) · [Owned forecast readback](owned-forecast-after.json).

Coverage: supplemental record of the visible user instruction and verified outcome, not a full conversation export. No messages were sent and no Gong board save was performed.
