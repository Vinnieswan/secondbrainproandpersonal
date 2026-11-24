# Servus — critique of the November 23 testing-results call

Prepared November 24, 2026, America/New_York. Reviewed the complete available [Gong transcript](../transcripts/meetings/gong/4619916970314337916.md) and independently retrieved the [Granola transcript](../transcripts/meetings/granola/2026-11-23-testing-results.md). Times below are Gong elapsed times. These are coaching judgments, not customer statements unless explicitly attributed.

## Assessment

You advanced access to the people who will judge the architecture and established a useful next meeting. You also weakened the commercial position by treating comparable sample extraction results as a reason to lower price before defining the full implementation and operating costs. The opportunity now depends on a credible build-versus-buy case and an accepted end-to-end design. More extraction demos alone will not settle that.

Boyan reports strong outputs on both sides, with a minor advantage to the internal model; he explicitly says accuracy is unlikely to decide the outcome (02:37–04:40). That is customer-reported performance on a small sample, not formal acceptance or proof of equivalent production quality. He identifies Databricks, security and the extraction / validation / database workflow as the next gates. He is a useful evaluator and internal advocate, but says the architecture judgment belongs to IT and that executives must decide whether broader investment makes sense (03:36; 23:25; 28:19–28:39).

## What worked

- **You asked the competitive question directly (17:58–18:54).** Asking why leadership would choose Reducto over the internal solution surfaced mandatory Databricks integration and uncertainty about how much development remained. Keep this question; probe the answer before changing price.
- **You listened to unfavorable results.** You let Boyan explain the large-packet economics rather than dismissing them, and you acknowledged the strengths of the internal option. That supports a credible evaluation.
- **You offered practical support for the internal presentation (14:52; 22:33; 27:57).** Boyan explicitly appreciated the work and accepted a review. This is useful access, though appreciation does not establish purchase authority or vendor preference.
- **The follow-up brings in the actual technical evaluators (28:19–29:30).** Boyan asked for Cuong, Yichuan and Gary. Today's calendar includes them; attendance is still to occur. Their judgments can turn a broad integration concern into a testable requirement.

## What to change

| Moment | Critique and implication | Better move |
| --- | --- | --- |
| 04:53–05:15 | You moved from architecture to the suggestion that the choice would ultimately come down to cost. Boyan had just described an unresolved architecture problem and called cost another factor. This narrowed discovery prematurely. | Ask the architects what must work, what is already built on each side, how much work remains, who owns it and what deadline matters. |
| 05:19–08:22 | Page versus document and dollars versus cents were repeatedly confused; the Reducto amount was also corrected from $2 to $20 per thousand pages. This makes a committee-ready comparison harder to trust. | Put USD, billable unit, included processing steps, actual versus modeled costs, retries and fixed fees in one table. Read back forty to sixty cents per document versus two cents per page. |
| 12:33–13:16 | You suggested Split would likely reduce cost before calculating it. Boyan correctly challenged that premise at the discussed rates. | Validate the complete pipeline cost first. With 89 input pages and seven retained pages, $0.02 × 89 + $0.02 × 7 = $1.92 versus $1.78 for extraction alone, excluding other charges. This is illustrative math, not an approved rate card. |
| 19:52–20:30 | After Boyan said Databricks integration was a deal breaker and might require substantial internal development, you offered to reduce price further. The call had not established equal integration effort, review cost, maintenance or delivery risk. | Ask for both sides' remaining work and cost. If a concession is needed, tie an internally approved proposal to a defined deployment, scope, term, volume or decision milestone. |
| 22:01–25:09 | The $50K fixed fee was the explicit objection. The discussion moved toward a broad partnership and roadmap without quantifying the fee's value or the internal alternative's fixed costs. | Explain exactly what the fee buys, its billing period, included support and deployment work, and the lowest-cost deployment that satisfies Servus's actual requirements. Keep potential expansion separate from the Treasury base case. |
| 27:29–29:32 | You learned the committee audience late and booked a follow-up, but the exact Friday decision, named approvers, remaining approval steps and subsequent checkpoint were not resolved. | Open today's review by defining Friday's requested outcome, then close with owners, dates, evidence and the next decision meeting. |

## Commercial reality to face directly

Boyan's [November 18 rough assumptions](../sources/email/2026-11-18-phase2-eight-statements.md) imply 300,000 upfront pages and 90,000 ongoing annual pages. These are Treasury planning assumptions, not committed consumption. The ongoing forecast includes credit applications as well as financial statements; the recent head-to-head sample covered financial statements. Confirm that the proposed rate and configuration apply to both workloads.

| Illustrative USD scenario | Page usage at $0.02/page | Total if a $50,000 fee applies each year |
| --- | ---: | ---: |
| Upfront backfill only, 300,000 pages | $6,000 | Fee timing/inclusion needs confirmation |
| Backfill plus a full recurring year, 390,000 pages | $7,800 | $57,800 |
| Subsequent recurring year, 90,000 pages | $1,800 | $51,800 |

The $50K fee's recurrence and exact inclusions are not established by the spoken flat-fee discussion. The totals are conditional scenarios, not quotes. They exclude any separately billable Parse, Split, retries, implementation, review labor, tax or currency conversion. Verify all-in pricing before use outside the account team. Do not compare these totals to an internal total invented from eight files.

At this scope, a lower extraction rate alone will barely address the fixed-fee concern. A viable case requires either a less costly compliant deployment, a measured advantage in engineering/review/operating effort, or additional funded workloads with identified owners. Boyan's aspiration for broader document infrastructure is an opening to qualify, not committed expansion revenue.

## Carry into today's call

Lead with the decision and the architecture, show the honest Treasury economics, and give Boyan and Cuong a defensible committee recommendation. Avoid more speculative savings, model-version assumptions or delivery dates. The 30–60-day performance improvement and roadmap discussed yesterday are seller expectations, not guarantees. A Parse-plus-customer-model route would change the evaluated stack and needs its own validation.

Use the [45-minute call plan](2026-11-24-boyan-presentation-review-plan.md) for exact questions, technical handoff and the closing ask.
