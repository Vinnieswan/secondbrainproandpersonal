# WPP — November 17, 2026 call update

Updated 2026-11-17 18:17:57 UTC. Call scheduled 12:30 PM America/New_York with Tom Kelshaw, Vinnie Vaswani and Ryan Clymer. This is a reconciliation of the completed call, not a proposed pre-call plan.

## Current position

WPP is comparing Reducto with Azure Content Understanding for its invoice-extraction layer. Today's first readout was positive, but WPP has not accepted the accuracy results or chosen a vendor. The next gate is hands-on product/engineering review, customer reference values, a like-for-like Azure comparison, and additional Asian-language invoices.

Tom confirmed he owns corporate funding and Matt owns media funding; they would combine budgets in one deal. He prefers a paid pilot followed by spend that grows with actual deployments, reviewed about every six months. No pilot price, duration, order quantity or purchase was agreed.

WPP wants a vendor decision before Christmas, subject to confirmation with the media product team. A signed contract this year is explicitly uncertain and depends on finance/procurement capacity. Planned implementation is Q1 2027 in platform v4; v3.2 currently uses Azure Content Understanding. The earlier pre-Thanksgiving evaluation objective and internal December 17 close date are not new customer commitments.

## What the call established

| Topic | Updated evidence | Remaining gap |
| --- | --- | --- |
| Buying criteria | First-pass invoice/header and line-item accuracy comes first; cost/page second; operational setup is lower priority. Avoiding correction effort can justify a higher unit cost. | Written field/invoice-level acceptance thresholds and exact weighting remain unagreed. |
| Comparison | WPP has already run Azure Content Understanding. Tom will have the team compare the same supplied invoices side by side. | Matched results, exact schema/normalization/scoring conditions and decision rubric. |
| Ground truth | Tom says ERP-booked invoice values exist and can be supplied; using them reflects how WPP operates. | Named delivery owner/date, paired files, field applicability and adjudication. Receipt is not established. |
| Market coverage | Current run covers France, Netherlands, Spain, UK and India. Tom wants a couple hundred Thai, Chinese, Japanese and Korean invoices for the Q1 rollout. | Actual new files and country schemas have not been retrieved or scored. |
| Schemas | WPP already uses country-specific schemas and considers their maintenance acceptable. Ryan proposed separating the initial unified schema by jurisdiction. | Jurisdiction-labeled field definitions, tax/output rules and final configuration. |
| Technical decision | Shubhodeep Mukherjee leads WPP Media Automation engineering/operations and knows Azure best; Lokesh owns IDP and reports to him; Hemant manages rollout and reports to Tom. | Technical team has not yet reviewed or approved Reducto; acceptance owner should be explicit. |
| Budget | Tom: corporate. Matt: media. One combined deal is the intended structure. | Matt's confirmed identity, budget allocation, amount, contracting entity and full signing authority. |
| Commercial path | Paid pilot, commit to known current needs, expand with six-month reviews and procurement involvement. | Pilot success/exit criteria, spend, term, scaled rates and approval process. |
| Legal/security | Tom directly confirmed MSA review is satisfactory. Vendor security assessment remains; he expects SOC 2/Trust Center material to cover much of it. | Executed MSA/order form, procurement sign-off and completed security approval are not established. |

## Evaluation readout — preserve the metric boundaries

Ryan reported running **262 of approximately 1,900 supplied invoices**. The screen presented critical-field results of **97.6% Extract vs 98.9% Deep Extract** with schema rules, and **95.8% vs 98.9% as returned**. These are Reducto's self-scored results. They are not WPP-approved scores or guaranteed performance.

The wider **250-file coverage set** is a different measure. Its screen explicitly says it has no answer key and does not measure accuracy: Deep Extract found no extraction issue in **229/236** invoice/credit-note classifications, compared with **213/235** for Extract; the two configurations classify one document differently. Fourteen other documents are set aside in the Deep Extract view. The displayed **97% no-issue rate is not a straight-through-payment rate**: 32 bank-change notices and 27 invoices without printed bank details still route to people by design.

The viewer shows **12 open questions** and **13 schema adjustments**. Examples concern credit-note signs, gross/discount treatment and withholding tax. These are output-definition and business-rule questions for WPP SMEs, not proof each issue is a model extraction failure. The screenshot's 100-invoice template and Ryan's earlier 20–50 proposal do not establish a customer-agreed ground-truth batch size. No broad-run completion, customer ground-truth score or independently audited baseline is claimed.

Ryan described Deep Extract as an additional verification pass, potentially with higher latency. Country-specific schemas could change the comparison; no equivalence or improvement is established until tested.

## Owners and next steps

All statuses are open at this refresh; no delivery or scheduling completion was verified. The call did not assign firm individual deadlines.

| Owner | Action from the call | Timing / verification |
| --- | --- | --- |
| Ryan | Share the viewer with Tom, Hemant, Lokesh and WPP/WPP Media participants from the existing email thread. | Explicitly requested by Tom. Sending remains unverified. |
| Vinnie | Arrange a platform/setup walkthrough with Shubhodeep, Lokesh and Hemant, supported by Ryan as ongoing technical contact. | No booked session or date verified. |
| Tom / WPP product team | Review the viewer, answer schema questions or find market SMEs, and compare Azure on the exact same invoices. | Tom will mobilize the team; no completed review found. |
| Tom / WPP team | Supply ERP-ground-truth pairs and a couple hundred additional Thai, Chinese, Japanese and Korean invoices. | Commitment stated; delivery date and receipt remain open. |
| Ryan + WPP technical team | Use labeled country schemas, agree a small calibration set and held-out validation, then settle scope/timing of the broader run. | Proposed technical approach; no accepted sample count or pass threshold. Ryan offered the full corpus and Excel output, not a completed delivery. |
| Vinnie | Prepare first-pass pilot/scaled pricing using approximately 10M invoices, roughly 10M pages, as the discussed modeling basis. | No quoted rate or committed annual/minimum volume. Confirm pages, cadence and actual pilot scope before a binding proposal. |
| Tom | Check with Matt/finance and the media product team on vendor-decision timing and whether procurement can sign before year-end. | Explicit follow-up promised; no answer yet. |
| WPP security/procurement + Reducto owner to confirm | Complete vendor security assessment and commercial approvals. | Requirement identified; no agreed completion date or named final reviewer. |

## What changed from the preparation notes

- Budget ownership moved from unknown to two named functions/owners, while actual signing mechanics and approved spend remain open.
- MSA review completion is now directly customer-confirmed, superseding the earlier seller-only report. Execution remains unverified.
- The November 17 call happened, and Ryan participated; the morning invitation-only attendance snapshot is historical.
- Current emphasis is technical-team co-ownership and a paid pilot, not another generic demo for Tom alone.
- Tom's current Azure estimate is about **$0.04/page**, subject to confirmation with Shubhodeep. This newer rough ACU estimate is not interchangeable with the older $0.01/page provider remark or August all-in TCO.
- Timing now separates a desired pre-Christmas vendor decision from uncertain year-end signature and Q1 2027 implementation.

## Immediate open questions

Get the technical review booked; confirm ground-truth and additional-language delivery; agree exact acceptance/scoring and review date; obtain Matt's participation and the procurement route; define the paid pilot, validated volume basis and security owner. Winning Shubhodeep's confidence is a critical technical gate, not evidence of existing acceptance or a guaranteed close.

## Sources and coverage

- [Granola meeting](https://notes.granola.ai/d/24c72054-2e92-444d-8954-14a9d9ae6a95) and [full archived transcript](../transcripts/meetings/granola/2026-11-17-tom-kelshaw.md): two contiguous pages, all 30,649 returned characters. Provider clock labels retained. Microphone contains both Reducto participants.
- [Circleback meeting](https://circleback.ai/meetings/wAOkmXsDpeC3RWW3pyWI4) and [full archived transcript](../transcripts/meetings/circleback/2026-11-17-tom-kelshaw.md): all 165 returned segments, about 23m48s. Same event as Granola, not a separate customer touch.
- [Structured source registry, screen observations and limitations](../sources/2026-11-17-call-update.json); [Granola notes](../sources/meetings/2026-11-17-granola-notes.json); [Circleback notes/actions](../sources/meetings/2026-11-17-circleback-notes.json).
- Direct dialogue controls over generated summaries: the Granola summary's Q1 2026 is corrected to Q1 2027 from both transcripts. Canonical contact spelling comes from existing Attio/email records; Matt's surname remains unconfirmed.
- No customer messages, invitations, CRM edits, new evaluation run, security approval or private-visibility change were made. Private repository visibility was checked through the GitHub connector.
