# Ascent Funding — workspace context

<!-- snapshot:start -->
## Snapshot — as of 2026-12-07

- **Status:** active
- **Outcome:** won 2026-10-21 — Ascent Funding Land ($26K) for loan-document extraction (transcripts first); won on simple, table-like documents, API plus a tailored Atlas workflow, hands-on test guidance and a dated signing push
- **Stage / forecast:** Closed Won (Q4 Closed, $26K) · now in implementation: buyer review of Extract configs and sample outputs · no open expansion opportunity verified
- **Next step:** none dated — get Chris/Sid's review date and their edited schemas/field definitions on Josh's Dec 3 package (Ascent said "next week", nothing booked)
- **Last customer touch:** 2026-12-03 — check-in with Garrett, Chris and Sid ([Granola notes](transcripts/meetings/2026-12-03-granola-check-in.md))
- **We owe them:** eval best practices (C-0035, open); retention terms confirmed by InfoSec before restating in writing
- **They owe us:** review of the 80 sample JSON outputs and revised field lists; billing address/invoice routing to accounting, then payment (C-0058)
- **People:** Garrett Galley (CTO) · Chris Boynton (VP Operations) · Ysidro "Sid" Huerta (loan-processing ops lead, hands-on user) · champion and economic buyer for any expansion not confirmed
- **MEDDPICC gaps:** buyer-accepted accuracy scorecard (metrics), decision criteria for self-serve rollout, expansion paper process
- **Risks:** invoice still unpaid as of Dec 3; accuracy so far is seller-reported (LLM audit), not buyer-validated; most-recent-major rule unresolved for edge cases
- **Newest source:** [Dec 3 log: review package sent](#december-3-2026-evening-et--ascent-review-package-sent-buyer-review-pending)
<!-- snapshot:end -->

## December 7, 2026 — Backfill from internal Granola meetings (Oct 1–Nov 18)

- Why it won (internal reviews Oct 12–21): simple, table-like transcripts suited the product; the offer paired the API with an Atlas workflow tailored to their documents; Reducto gave hands-on test guidance; Mel pushed to sign by Oct 21. [not_wu8x1o4skpyxiy](https://notes.granola.ai/d/not_wu8x1o4skpyxiy) · [not_eubaxynv5iu1vr](https://notes.granola.ai/d/not_eubaxynv5iu1vr)

Source: internal meeting notes in `internal/meetings/`, captured in the Dec 7 backfill. These are internal readouts, not customer statements.

## December 3, 2026 evening ET | Ascent review package sent; buyer review pending

[Josh’s email at 8:33 p.m. ET](https://mail.google.com/mail/u/0/#all/1a23eaf81df7fe1c) went to Chris and Garrett, copying Vinnie, with `ascent-reducto-extract-review.zip`. Josh described the Extract configurations and schemas plus 80 sample JSON outputs (20 per group: academic transcripts, bank statements, identity/immigration, income/tax). Verified attachment metadata; did not open or archive customer output files. Josh asked Chris/Garrett to add Sid and send edited schemas or definitive field lists with definitions.

Josh reported both micro and macro F1 above 98% from an LLM audit of this subset. This is seller-reported scoring, not buyer validation or production accuracy. No reply or review date in the package thread. Remaining: confirm the most-recent-major rule for concurrent/undated cases and get a date for Chris/Sid to return field changes and representative corrections. No additional recap needed now. The [earlier unsent draft](https://mail.google.com/mail/u/0/#drafts/1a23e0dc47cc2770) still promises the package and is superseded by Josh’s sent email; leave it untouched.

## December 3, 2026 | Customer check-in outcome: configs and JSON first

[Granola, Dec 3 at 4:30 p.m. ET](https://notes.granola.ai/d/not_432h3julf337ou) · [Circleback notes notice](https://mail.google.com/mail/u/0/#all/1a23df0f06c6ab1a). Vinnie and Josh met with Garrett Galley, Chris Boynton and Ysidro “Sid” Huerta. Chris introduced Sid as Ascent’s loan-processing operations lead and hands-on user. Ascent plans to review next week; no review meeting or sign-off date booked.

- **Ascent’s transcript requirement:** Use the most recent major when a student changed programs. Capture its associated term/date when shown; don’t assume list order. Confirm the expected output for simultaneous majors or missing/ambiguous dates. For the review set, include the current major printed first, the current major printed last, and missing/conflicting dates. Check each reported term against the source; ask Ascent how it wants unresolved cases surfaced. School, GPA and credit hours remain in scope. Keep W-2/pay-stub fields provisional until Ascent provides requirements, and confirm the bank-statement fields.
- **Reducto handoff:** Josh said he would send the current Extract configs and sample JSON outputs this week; Vinnie offered evaluation guidance. Ascent will review and return exact field/shape requirements and feedback. Include buyer-approved examples that failed their prior process; distinguish a demonstrated output from a scored result. No verified accuracy percentage, sample-coverage claim or production-readiness decision.
- **Separate checks:** Verify the exact account-specific retention terms with InfoSec before restating them in writing. Garrett said the invoice was forwarded internally; wait for Holly to confirm a billing address rather than relying on the guessed address in the call. No payment confirmation.
- **Draft receipt:** [Unsent Gmail recap](https://mail.google.com/mail/u/0/#drafts/1a23e0dc47cc2770) to Garrett and Chris, cc Josh. Sid’s email was not verified and was not guessed. No files were attached or sent; Josh’s configs and JSON are still a separate handoff.

## December 3, 2026 | 4:30 p.m. ET customer check-in

**Decision to leave with:** agree who at Ascent grades the first set, what qualifies as safe for self-serve, and when they will review it. Garrett Galley (CTO) and Vinnie accepted; Chris Boynton (VP Operations) is pending. Josh is helping internally and is not listed on the invite. This is an implementation check-in, not a new buying decision. Garrett previously described a backload around 50,000 documents and wanting proof before the next summer peak; reconfirm the timeline and throughput rather than present a contractual threshold. [October 14 Gong transcript](transcripts/meetings/gong/5160569518111985614.md).

- **What changed:** Vinnie reported processing most submitted files on the earlier pipelines, then shared four links with Josh. Josh said he plans to simplify the schemas. No completed simplified run, verified sample manifest or grading result was established. Do not assume all Nov 13 examples ran or carry over results between versions. [Run handoff](https://reductoai.slack.com/archives/D0BQA1D7CA0/p1796261768419579) · [Josh’s update](https://reductoai.slack.com/archives/D0BQA1D7CA0/p1796268700196249) · [Nov 13 cases](sources/email/2026-11-16-sharepoint-transcript-scenarios.md).
- **Suggested proof:** grade the same approved clean, rejected and added edge examples on both versions. Record version, run ID, source-backed expected result and actual result. Score credit hours, major, school and GPA (term vs cumulative), wrongful pass and avoidable hold separately from failed jobs, then time the reviewer. Bank transaction requirements need specifics; proposed pay statement and W-2 fields are inferred. [Chris’s requested transcript fields](https://mail.google.com/mail/u/0/#all/1a0ac163be872319).
- **Ask Garrett:** “Who can grade the first set, and what would make you comfortable handing it to your team to run on their own?” If Chris is absent, name the reviewer and review date rather than handing off ungraded configurations. If the revised runs are not in, walk through one already-run example as a demonstration, not as an accuracy result.

[Recovered cloud work and original deliverables](RECOVERED-WORK.md)

This index was assembled on 2026-10-28. It locates preserved work; it does not assert a newly verified deal status.

| File | Purpose |
| --- | --- |
| [OPPORTUNITY_CONTEXT.md](OPPORTUNITY_CONTEXT.md) | Existing account work; check its date and sources |
| [SOURCES.md](SOURCES.md) | Existing account work; check its date and sources |

## Recent conversations

- [Outline student loan underwriting](transcripts/codex/01a17f1c-94a3-7677-9a42-fcd5f2fcd0fa.md)
- [Draft answer on Ascent pricing](transcripts/codex/01a14695-7853-72b9-a046-82d9939400e4.md)
- [Find top 5 opportunities and risks](transcripts/codex/01a144e2-f3f3-7619-a97d-b54a8c4110f2.md)
- [Recap latest Ascent Funding call](transcripts/codex/01a14126-c27b-701d-81fa-6c48fad9d0ff.md)
- [Draft Garrett follow-up email](transcripts/codex/01a13d42-0500-71f3-a930-1e35aab4d0c2.md)

## Next update

Read the latest dated account materials and evidence, reconcile changes, then maintain the current status, decisions, open questions and next steps here. Preserve supporting emails and full available meeting transcripts separately.

<!-- gong-archive:begin -->
## October 28, 2026 — Gong archive evidence added

Preserved 3 verified matching call transcripts, dated 2026-08-12 through 2026-10-14. [Call index and coverage](transcripts/meetings/gong/INDEX.md) · [Dated source context and next steps](sources/GONG-CONTEXT.md).

Latest source: [Reducto + Ascent | Transcript testing and next steps](transcripts/meetings/gong/5160569518111985614.md), provider date 2026-10-14T13:01:20-07:00.

Gong-generated historical summary: Josh and Vinnie from Reducto discussed Garrett's proposal to move forward with a contract for 50,000 backloaded documents, primarily transcripts, for a one-year term, aiming for 90% accuracy despite Garrett's initial 30% expectation. Vinnie committed to providing a quote and necessary security documentation, including SOC 2, to facilitate the internal approval process. The goal is to prove the technology's effectiveness during this initial phase, with potential for a multi-year extension if successful.

The full transcript is the primary evidence. This historical import does not supersede later emails or updates above, verify seller claims, or establish completion of proposed next steps.
<!-- gong-archive:end -->

<!-- planner-report:2026-10-28-evening -->
## October 28, 2026 — evening planner report (secondary evidence)

The planner lists Thursday October 29, 9–10 AM for defining workflow, owners, inputs and first-week success criteria, and Friday October 30, 11 AM for kickoff with an 11:30 AM Pipeline Review overlap. It reports Attio Negotiation/Commit. These schedule/status statements remain attributed to the planner; this sync did not re-read Calendar or Attio. [Preserved report and source excerpts](sources/slack/2026-10-28-evening-planner-report.md). The full recap is archived in shared daily planning; these reports do not replace independently verified account evidence.

<!-- planner-report:2026-10-29-morning -->
## October 29, 2026 — morning planner report (secondary evidence)

The October 29 planner reports a 9:00 AM design block, $27K Commit, and Friday's 11:00 AM kickoff overlapping Pipeline Review at 11:30 AM. It proposes defining workflow, owners, inputs, first-week deliverables and success criteria. These are planner-reported schedule and CRM details, not independently rechecked here; a kickoff title does not establish a completed sale. [Preserved report](sources/slack/2026-10-29-morning-planner-report.md).

<!-- meeting-prep-archive:2026-10-28 -->
## October 29, 2026 — dated meeting preparation preserved

The October 28 preparation packet preserves attendee-specific hypotheses and the transcript-schema summary for Friday’s proposed kickoff. It explicitly leaves Pam Hughes’s role unresolved, distinguishes her from Pam Lysaght, and reports no verified completed public academic transcript. Treat these as dated preparation hypotheses and source gaps, not proof of customer approval, production readiness or measured accuracy. [Preserved account section](sources/meeting-prep/2026-10-28-preparation-report.md).

<!-- planner-report:2026-10-29-evening -->
## October 29, 2026 — evening planner report (secondary evidence)

The planner reports internal alignment with Josh on a 4–5-field starting schema and sample-only baseline, with Friday’s Pipeline Review moved to 12:30 PM. It lists the October 30 kickoff at 11:00 AM and asks to finalize owners, first-week work and success criteria. These remain planner-reported updates; no customer-approved scorecard, production result or calendar change is independently verified here. [Preserved report](sources/slack/2026-10-29-evening-planner-report.md).

## November 16, 2026 — additional transcript scenarios

Chris's November 13 email reports extra transcript-scenario files added to SharePoint by customer Ryan Valenzuela. Vinnie confirmed file access November 12 and IT closed the access ticket. The November 9 sample was customer-described as 310 folders across application/document types, including rejected documents; this is not a verified transcript count. Test-set inclusion, execution/results and a named reviewer for the added batch remain unverified. Do not assign those outcomes from the access confirmation or historical SE role. [Dated evidence, ownership distinctions and search coverage](sources/email/2026-11-16-sharepoint-transcript-scenarios.md).

## November 18, 2026 — customer requests progress update

Chris asked whether files had been accessed and progress made, cc Garrett. No reply found in the checked Gmail thread/search. November 12 access confirmation predates November 13 extra scenarios. Studio shows an existing three-file transcript pipeline and schema, but its metadata does not establish new-batch inclusion, runs or results. Those remain unverified; do not describe the work as completed or not started without run/file evidence. [Source evidence and coverage limits](sources/email/2026-11-18-progress-check.md).

## November 20, 2026 — Salesforce MEDPICC refresh verified

Updated 1 Salesforce opportunity record(s) from available dated evidence, with unknowns explicitly identified; the fresh readback matched all planned field values. [Record-specific fields, sources and shared before/after audit](updates/2026-11-20-medpicc-sfdc-refresh.md). This receipt records CRM reconciliation, not new customer acceptance or a new buying commitment.

## December 3, 2026 — October 30 kickoff evidence and downstream handoff

Chris described Reducto’s extracted fields flowing into Ascent’s database and then into its underwriting calculations. Garrett described starting with the API and comparing transcript output against Ascent’s human-labeled data. Reducto’s API responses are JSON. The destination database/table, write path and where the underwriting logic would run remained open at the kickoff. Chris intended to review the transcript flow with Garrett after a walkthrough, and Garrett asked Pam to review the field list. SharePoint was used to hand off sample inputs. The December 3 check-in was listed in progress at verification, so its outcomes remain unverified. [Dated recap and source transcripts](updates/2026-12-03-kickoff-recap.md) · [November 19–24 Gmail follow-up](sources/email/2026-11-24-check-in-scheduling.md).
