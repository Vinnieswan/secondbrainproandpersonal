# Intriq AI — workspace context

<!-- snapshot:start -->
## Snapshot — as of 2026-12-07

- **Status:** active
- **Outcome:** won 2026-08-11 — reason not recorded; Growth agreement signed Aug 10 ET via Juro, platform fee waived (Salesforce close date Aug 11). Now a high retention risk.
- **Stage / forecast:** Closed Won ("Intriq AI Land", Salesforce Nov 20) · no open expansion opportunity verified
- **Next step:** none dated — get an explicit credit decision on the disputed $592.94 invoice from the billing owner, then ask Jeremias for attempt-level job IDs and agree a bounded testing-cost plan (Nov 23 check-in drafted, not seen sent)
- **Last customer touch:** 2026-11-13 — Jeremias emailed disputing the Oct 11–Nov 11 invoice ([evidence](sources/2026-11-17-billing-dispute-review.md)); Vinnie's Nov 17 and Nov 19 emails have no reply
- **We owe them:** credit decision on the $592.94 invoice (promised Nov 13); bounded testing-cost and acceptance plan
- **They owe us:** reply to the Nov 17 invoice explanation and Nov 19 follow-up; working-group sign-off on the evaluation approach
- **People:** Jess Liew (CEO, signer, commercial decision) · Dana Echazu (technical evaluator) · Jeremias Romero (technical collaborator, raised the invoice dispute) · Josh (Reducto technical owner)
- **MEDDPICC gaps:** decision criteria (agreed acceptance criteria never met or signed off), metrics (no customer-validated accuracy), expansion path and timing
- **Risks:** Jess reported accuracy below requirements and broken integration (Oct 28) and has said they would switch if no agreement; unresolved billing dispute; Dec 7 Parse default change may affect their integration
- **Newest source:** [Nov 25 batch and parser check](#november-25-2026--check-batch-eligibility-and-effective-parser-before-retesting) · [Nov 18 sent billing reply](sources/email/2026-11-18-billing-response-and-acceptance-recheck.md)
<!-- snapshot:end -->

## December 7, 2026 — Backfill from internal Granola meetings (Oct 1–Nov 18)

- Oct 21 billing sync with Josh: concessions to date are the $25,000 annual platform fee waived, $6,225 in complimentary credits, a $1,500 goodwill testing credit, and the $339.51 October invoice waived one final time. No further concessions if the CEO won't re-engage on production readiness. [not_0g6b8unuup7360](https://notes.granola.ai/d/not_0g6b8unuup7360)

Source: internal meeting notes in `internal/meetings/`, captured in the Dec 7 backfill. These are internal readouts, not customer statements.

## November 25, 2026 — check batch eligibility and effective parser before retesting

- [Vinnie’s Nov 17 sent invoice explanation](https://mail.google.com/mail/u/0/#all/1a1ea0ec8f189855) suggested 20% lower usage for batch. [Official Batch Queue docs](https://docs.reducto.ai/workflows/batch-queue) limit this to eligible standard asynchronous Parse and Extract, with a 12-hour completion window. Synchronous calls ignore the queue setting; Deep Extract rejects batch requests. The reduction is in credits consumed for the same eligible job, not the per-credit price. Confirm Intriq’s actual endpoint, mode, queue and turnaround requirement before repeating a savings estimate. Identify any separate consumer of standalone Parse output before discussing removal.
- [Nov 13 internal snapshot](https://reductoai.slack.com/archives/C0ACZKZMPUH/p1794599415459759) reported Legacy for standalone Parse in that historical period; no exact live API generation or explicit model pin verified. [Reducto’s r-1 guide](https://docs.reducto.ai/parse/r-1) announces a Dec 7 default change on applicable V3 Parse requests. Check with Josh whether request version, an explicit model setting or a compatibility exception changes applicability. [Jess previously reported](sources/email/2026-10-28-jess-accuracy-and-testing-objection.md) that proposed settings broke their integration. Do not change a model or assume compatibility.
- Add to the existing six-statement investigation: record endpoint/version/SDK, queue and mode, explicit and effective parser/citation model, schema revision, consumer, attempt IDs and observed billable units. Separate standalone Parse from the Extract path and keep a known working configuration as control if available. If a default impact is confirmed, propose one agreed, cost-bounded comparison of the same approved sample and check the downstream consumer; no test has run, and working-group acceptance and the disputed $592.94 credit remain separate and unresolved.
- [Invoice thread](https://mail.google.com/mail/u/0/#all/1a1d6718565637e7): Nov 19 is still the latest verified send by Vinnie; the [Nov 23 generic check-in](https://mail.google.com/mail/u/0/#all/1a2087f0800b4f22) remains a draft. No more recent substantive buyer reply, meeting, or approved credit verified. No new nudge, draft change, setting change, billing action or run.

## November 2, 2026 — targeted email review

Original October 28 emails now verified. Jess reports accuracy remains below requirements, proposed settings broke their integration, another testing bill is in progress, and her team cannot keep investing time in defining extractions. These are customer reports, not an independently reproduced technical diagnosis. Josh apologized, took ownership of the technical response, and offered access to Studio MCP schema optimization/evaluation tooling plus a walkthrough with Dana, Jeremias and the larger team using their production documents, grading criteria and ground truth. His explanation that configuration/sample coverage caused the gaps remains a seller explanation. [E29, E30]

The targeted Gmail search after October 21 returned five messages with no next page: the October 21 exchange, both October 28 originals, and Vinnie's November 2 unsent follow-up draft. No later customer reply was returned. No walkthrough acceptance, setup delivery, new accuracy measurement, production acceptance, completed billing adjustment or cancellation is established. Other connectors were not refreshed.

Recommended next step: a short supported walkthrough, with scope and any testing costs agreed before further runs. Prepared an unsent follow-up; no Gmail draft or source-system record changed. [Draft](deliverables/2026-11-02-followup-email.md) · [Jess original](sources/email/2026-10-28-jess-accuracy-and-testing-objection.md) · [Josh original](sources/email/2026-10-28-josh-evaluation-tools.md)

### Previously preserved context (check dates below)

This index was assembled on 2026-10-28. It locates preserved work; it does not assert a newly verified deal status.

| File | Purpose |
| --- | --- |
| [README.md](README.md) | Existing account work; check its date and sources |
| [account-context.md](account-context.md) | Existing account work; check its date and sources |
| [sources.md](sources.md) | Existing account work; check its date and sources |
| [updates.md](updates.md) | Existing account work; check its date and sources |

## Recent conversations

- [Guardian review](transcripts/codex/01a16420-cf2e-79e3-97d3-678b0a0868ff.md)
- [write a followup to my response to Jess but dont send it. emphasizing what we accomplished and how much is left , also reiterate the success criteria and what we originally intended to accomplish when we established the project thus far](transcripts/codex/01a15f03-fd62-7641-aca9-cf88cfb7a191.md)
- [Draft response to Jess about invoice](transcripts/codex/01a159ac-3c74-7f32-ab52-deed469168c0.md)
- [this project is dedicated to Intriq AI. using granola, gong, circleback, email, slack and calendar, build context around this opportunity and continuously update the context as the deal progresses](transcripts/codex/01a10c76-aa95-7e11-b990-e6bac9945fb4.md)

## Next update

Read the latest dated account materials and evidence, reconcile changes, then maintain the current status, decisions, open questions and next steps here. Preserve supporting emails and full available meeting transcripts separately.

<!-- gong-archive:begin -->
## October 28, 2026 — Gong archive evidence added

Preserved 5 verified matching call transcripts, dated 2026-08-10 through 2026-10-08. [Call index and coverage](transcripts/meetings/gong/INDEX.md) · [Dated source context and next steps](sources/GONG-CONTEXT.md).

Latest source: [Intriq<>Reducto Next Steps](transcripts/meetings/gong/5964497304178485234.md), provider date 2026-10-08T12:00:54-07:00.

Gong-generated historical summary: Vinnie and Josh from Reducto discussed the progress of their document processing solution, Reducto, with Jeremias, focusing on achieving a production-ready state by addressing remaining issues with transaction labels and information not printed on documents. They emphasized the need for semantic clarity in value extraction to handle diverse document layouts and agreed on next steps, including Jeremias providing specific rules and more files, with a projected next meeting in two weeks. Jeremias confirmed Reducto is "one of the best solutions" they've encountered for processing approximately 36,000 pages per month.

The full transcript is the primary evidence. This historical import does not supersede later emails or updates above, verify seller claims, or establish completion of proposed next steps.
<!-- gong-archive:end -->

<!-- planner-report:2026-10-28-evening -->
## October 28, 2026 — evening planner report (secondary evidence)

The planner labels this post-close recovery, reports Jess says accuracy is still unacceptable, and says Josh replied at 4:17 PM. It proposes one recovery owner and a bounded validation/exit plan. This sync did not independently re-query CRM status or read that customer exchange. [Preserved report and source excerpts](sources/slack/2026-10-28-evening-planner-report.md). The full recap is archived in shared daily planning; these reports do not replace independently verified account evidence.

<!-- planner-report:2026-10-29-morning -->
## October 29, 2026 — morning planner report (secondary evidence)

The planner continues to classify Intriq work as post-close recovery and proposes alignment with Josh on one bounded recovery or exit plan. This is a planner report; no CRM or customer exchange was independently re-read here, and no new customer commitment is established. [Preserved report](sources/slack/2026-10-29-morning-planner-report.md).


## November 17, 2026 — billing dispute follow-through remains open

Jess replied November 3 agreeing to the proposed evaluation approach conditionally on working-group sign-off before charges; this is a customer request, not a verified billing hold. Jeremias requested review/credit for the $592.94 invoice November 13, and Vinnie promised to investigate and respond. No later resolution or approved/applied credit found in checked Gmail/Slack. Devin's internal review claims contract-consistent billing but leaves ~$12 unmatched and lacks per-statement IDs; technical job completion does not prove usable results. Its ~$95/$130 possible credit estimates are not approvals. Preserve post-close recovery status, not new pipeline. Next: verify billing reconciliation and job-level quality, secure an explicit credit decision and bounded testing-cost plan, then fulfill the promised response. No outreach/billing changes made. [Evidence, original texts and limitations](sources/2026-11-17-billing-dispute-review.md).

## November 18, 2026 — substantive billing reply sent; resolution remains unverified

Vinnie sent the $592.94 invoice explanation November 17 at 10:09 a.m. Eastern (SENT message `1a1ea0ec8f189855`), superseding the earlier same-day pending-response statement. No newer customer reply found. The sent response neither offers a credit nor explicitly denies one; optional internal ~$95/$130 estimates are not approvals. Jess's November 3 no-charge-until-sign-off condition remains a customer request, not a verified Reducto billing hold. October 21's separate $339.51 adjustment offer is not approval for this invoice; execution receipt was not verified. Working-group production acceptance and technical recovery remain unconfirmed. API completion is not output accuracy. Internal ~$12 mismatch and missing statement/job-ID mapping remain unresolved in reviewed evidence; sent reply omitted the draft's missing-ID request. Next: explicit credit decision and bounded testing-cost/acceptance plan, not duplicate invoice explanation. [Verified sources and exact sent body](sources/email/2026-11-18-billing-response-and-acceptance-recheck.md). No outreach or financial changes.

## November 20, 2026 — Salesforce MEDPICC refresh verified

Updated 1 Salesforce opportunity record(s) from available dated evidence, with unknowns explicitly identified; the fresh readback matched all planned field values. [Record-specific fields, sources and shared before/after audit](updates/2026-11-20-medpicc-sfdc-refresh.md). This receipt records CRM reconciliation, not new customer acceptance or a new buying commitment.

## November 22, 2026 — November 19 follow-up and workbook reconciled

Vinnie [followed up with Jeremias](https://mail.google.com/mail/u/0/#all/1a1f469279ab6964) on November 19 at 10:24 a.m. ET, asking whether he had reviewed the invoice explanation and offering to look at statements that failed balance checks. This neither requested Reducto job IDs nor decided the credit. No later customer response or approved/applied adjustment surfaced in checked Gmail and Slack; the billing system was not checked.

The [original customer workbook](https://mail.google.com/mail/u/0/#all/1a1d6718565637e7) has 385 detail rows (97 red, 28 partial, 260 retry-to-green). All have a customer statement ID and environment, 380 have a processing timestamp, and none have a Reducto file or job ID. On the next substantive touch, ask for attempt-level Reducto job IDs, UTC timestamps, environments, API operations and balance-check outcomes for two statements per category. Josh can match those to metering and output quality; route the credit decision separately to the billing owner and agree any testing-cost boundary before new runs. Do not repeat the invoice explanation or treat completed API jobs as customer acceptance.
