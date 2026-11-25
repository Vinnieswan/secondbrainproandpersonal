# Servus: reconcile the cost slide before sending it

Internal preparation based on the Nov 24 presentation review. The exact deck shown and written terms have not been verified. The existing Gmail reply is unsent and contains no pricing.

## Match the page counts and rates

| Basis | Pages | Usage at 2¢/page | With $25K annual fee |
| --- | ---: | ---: | ---: |
| First-year Treasury processing stated on the call | 35K–40K, implied; inclusions unknown | $700–$800 | $25,700–$25,800 |
| Earlier internal year-one Treasury scenario | 390K = 300K upfront + 90K annual; statements and credit applications | $7,800 | $32,800 |

The call stated $25K annually for either SaaS or Hybrid VPC. Confirm internally the written fee, currency, inclusions, and approved terms. Establish exactly which document families, backlog, recurring periods, endpoints and billable pages are in each estimate. The verbal lower estimate is not reconciled; do not substitute it for the broader model or send the existing deck unchanged until the deck and figures are checked.

**Crossover sensitivity:** Applying the 5.134¢ median of the eight individual document rates to every future page yields roughly 798K pages: $25,000 ÷ ($0.05134 − $0.02). The same evaluation cost $3.78 for 192 Azure pages, or 1.969¢/page in aggregate. The comparable 192 pages at 2¢ cost $3.84 before the fixed fee. Under the aggregate rate there is no positive crossover on usage plus the stated fee alone. The 89-page file is 46% of the sample pages; without that file Azure's aggregate rate is 3.223¢, illustrating sensitivity, not a reason to exclude it. Label the median case as a sensitivity, not a production forecast. Compare like-for-like outputs on a representative mix and include applicable layout, orchestration, review and integration costs separately.

## Keep Friday's outcome distinct from a purchase

- Boyan described capital-modernization funds set aside for the project and a conditional Reducto recommendation if internal Azure cannot satisfy the project's timing or Databricks requirements. No final decision-maker, approved spend or selection was established. Avoid inferring that the funds belong to Rajat's team.
- At the normal post-council check, establish which occurred: cleared to go to Purchasing, asked for the standard assessment, asked to test Databricks as a third option, or no decision. If advanced, confirm the named owner, remaining approval gates and dates. If more evidence is needed, confirm the rubric, owner and next decision date. Dec 23 was Vinnie's proposed signature date, not an agreed Purchasing timeline.
- Ryan/FDE and Servus to confirm the output handoff and ownership: raw extraction JSON and any field mapping, versus Servus validation, promotion into curated tables and downstream measures. Verify required network paths and security evidence before treating the design as accepted.

Evidence: [Nov 24 Granola transcript](https://notes.granola.ai/d/e3276ff8-5b23-4a8f-b33a-c845f3f09594), 4:14–4:41 p.m. ET, selected chunks; [Vinnie's separate internal model and rate note](https://reductoai.slack.com/archives/C0CJQE90DC4/p1795544734449429); [eight-file calculations](../outputs/2026-11-24-median-cost-slide/calculations.json); [existing post-call follow-up and draft receipt](2026-11-24-presentation-review-followup.md). Sources checked Nov 25 UTC. No email, deck, quote, or CRM change.
