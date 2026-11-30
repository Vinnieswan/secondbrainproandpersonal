---
name: reducto-sales-forecast
description: Calculate Vinnie Vaswani's quarterly sales forecasts and weekly updates, including Q4/Q1 opportunity breakdowns, Commit, Most Likely, Best Case, customer evidence, and week-over-week changes. Always include Closed Won in every cumulative forecast total.
---

# Reducto sales forecast

Use for Vinnie's forecast, quarter outlook, pipeline rollup, or weekly leadership forecast update. This is his explicit reporting convention, confirmed November 30, 2026. Apply it across quarters and CRM providers unless he explicitly changes it.

## Cumulative totals

First calculate four mutually exclusive raw subtotals for the same owner, quarter, currency, amount measure, and as-of time:

- `W`: Closed Won in the quarter.
- `C`: open opportunities categorized Commit.
- `M`: open opportunities categorized Most Likely.
- `B`: open opportunities categorized Best Case.

Then report:

| Reported figure | Formula |
| --- | --- |
| Closed Won | `W` |
| Commit | `W + C` |
| Most Likely | `W + C + M` |
| Best Case | `W + C + M + B` |

Closed Won is the base of every cumulative total, even when there are no open Commit or Most Likely deals. Show Closed Won as its own subtotal while keeping it included in Commit, Most Likely, and Best Case. Do not add Closed Won again to an already cumulative figure.

Raw CRM category subtotals are useful for deal lists and reconciliation. Clearly label them as open-category amounts when shown; use the cumulative formulas for headline forecast numbers. Do not sum cumulative totals together. Do not apply probability weighting unless requested. Keep Closed Lost, Omitted, and Pipeline outside these formulas; disclose other pipeline separately when relevant. Do not change opportunity categories to make the report fit a desired total.

## Obtain and reconcile evidence

1. Resolve the current CRM user for requests about "my" opportunities. Verify fiscal-quarter dates and years, amount measure, currency, and record completeness. Use America/New_York for user-facing timestamps.
2. Follow the connected CRM's metadata and query rules. Fetch all relevant open opportunities and Closed Won for the quarter, with record IDs, amount, close date, stage, forecast category, and next steps. Deduplicate by opportunity ID. Treat missing amounts or incomplete retrieval as gaps, not zero.
3. Confirm whether the source provides raw category amounts or already cumulative totals before calculating. For raw Salesforce rows, use IsWon/Closed Won for `W` and open records for `C`, `M`, and `B`. Discover category labels/codes rather than guessing them.
4. For requested Best Case and Most Likely deal details, provide amount, close date, stage, use case, dated customer evidence, remaining decision/security/commercial gates, and a specific next action. Distinguish customer commitments from seller forecasts and proposed actions. Keep separate opportunities at the same account separate.
5. Reconcile deal amounts to each raw subtotal and each cumulative total. With nonnegative inputs, verify `Closed Won <= Commit <= Most Likely <= Best Case`. In particular, Commit and Most Likely cannot be zero when Closed Won is positive. Explain legitimate exceptions such as negative adjustments.

## Week-over-week changes

Use the same scope, amount measure, and cumulative formulas for both snapshots. For each reported figure, `change = current cumulative total - prior cumulative total`.

Prefer a saved forecast snapshot. If reconstructing from CRM history, label it reconstructed and state the exact baseline date/time, coverage, and any uncertainty, including missing ownership, deleted-record, or category-change history. Never present a current open-category subtotal versus a prior cumulative total. If the baseline is unavailable, report the change as unavailable rather than inventing a value.

Explain material movements: wins, losses, amount changes, category changes, or quarter slips/pull-ins. Count each opportunity once per raw bucket. A move between included categories can change a lower forecast tier while leaving Best Case unchanged; a win within the same quarter can leave cumulative totals unchanged while increasing Closed Won.

## Weekly update format

Honor the user's requested format. For the format established in this conversation:

**Date Updated: [date]**

- **Closed: $[W], [signed change] from last week**
  - List Closed Won names and amounts.
- **Commit: $[W+C], [signed change] from last week**
  - Deal — update with dated customer evidence.
- **Most Likely: $[W+C+M], [signed change] from last week**
  - Deal — update with dated customer evidence.
- **Asks for Leadership:** Specific introduction, support, commercial decision, escalation, or "none". Label suggested asks as proposed.

When Best Case is requested, also show **Best Case: $[W+C+M+B], [signed change]**, with the requested deal details. Explain that a total can be entirely Closed Won when there are no open deals in that tier. List open deal updates under their actual categories and identify Closed Won as the included base without repeating the same deal under every tier.

## Worked examples

The November 30, 2026 Q4 example is historical illustration, not a live forecast to reuse:

- Closed Won: Ascent Funding, `$26,000`.
- Open Commit: `$0`; open Most Likely: `$0`.
- Open Best Case: DHL `$100,000` + Hexaware `$100,000` + Servus `$32,800` = `$232,800`.
- **Commit: `$26,000`; Most Likely: `$26,000`; Best Case: `$258,800`.**

For a general example with nonzero open buckets, `W=10, C=20, M=30, B=40` yields Closed Won `10`, Commit `30`, Most Likely `60`, Best Case `100`.

Refresh CRM data for future forecasts. Persist this reporting convention, not the example amounts. Saving this skill does not authorize CRM writes or outbound messages.
