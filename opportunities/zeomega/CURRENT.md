# ZeOmega — workspace context

<!-- snapshot:start -->
## Snapshot — as of 2026-12-07

- **Status:** closed
- **Outcome:** lost 2026-11-30 — reason not recorded; no reply to the Nov 10 restart-or-pause email and no buyer activity since the Sep 8 call
- **Stage / forecast:** Closed Lost · Omitted · $40K (Salesforce, Dec 4; recorded in the Dec 7 log entry)
- **Next step:** none dated — reopen only if Nitin replies; then ask for the demo outcome, an implementation owner, a sponsor and a dated milestone
- **Last customer touch:** 2026-09-08 — sync call with Nitin ([Gong transcript](transcripts/meetings/gong/7404775354762942614.md))
- **We owe them:** nothing open (word-highlight retest plan prepared internally, not run)
- **They owe us:** internal demo outcome and a reply to the Nov 10 email (none seen)
- **People:** Nitin (led the technical POC; implementation could move to another team) · decision maker not confirmed
- **MEDDPICC gaps:** economic buyer, champion, metrics, decision process, paper process (BAA)
- **Risks:** word-level citation precision on handwriting was the open technical issue
- **Newest source:** [Dec 4 Salesforce snapshot](../../shared/salesforce-updates/updates/2026-12-04-forecast/salesforce-snapshot.json)
<!-- snapshot:end -->

This index was assembled on 2026-10-28. It locates preserved work; it does not assert a newly verified deal status.

## Recent conversations

- [Prepare for Nitin deal call](transcripts/codex/01a0829a-6be6-7c61-a396-bf205c177bc8.md)
- [Explain what ZeOmega does](transcripts/codex/01a08188-cfe5-7f00-9c4b-553a42404808.md)
- [Build ZeOmega opportunity context](transcripts/codex/01a063d9-3b3c-7860-8597-d5633233fe2d.md)

## Next update

Read the latest dated account materials and evidence, reconcile changes, then maintain the current status, decisions, open questions and next steps here. Preserve supporting emails and full available meeting transcripts separately.

<!-- gong-archive:begin -->
## October 28, 2026 — Gong archive evidence added

Preserved 4 verified matching call transcripts, dated 2026-07-08 through 2026-09-08. [Call index and coverage](transcripts/meetings/gong/INDEX.md) · [Dated source context and next steps](sources/GONG-CONTEXT.md).

Latest source: [ZeOmega<>Reducto Sync](transcripts/meetings/gong/7404775354762942614.md), provider date 2026-09-08T13:01:10-07:00.

Gong-generated historical summary: Vinnie and Joseph from Reducto, along with Nitin from ZeO, discussed the ongoing internal Proof of Concept (POC) for Reducto's parsing and extraction capabilities, which has expanded to include citation functionality and the creation of a FHIR repository. The primary goal of this POC is to gain internal buy-in from ZeOmega stakeholders and gather feedback on the business applicability of these features, particularly the ability to accurately search documents by keyword and extract data for FHIR reports. Joseph committed to providing a configuration to improve the precision of word-level citations, which is a key requirement for ZeOmega's internal teams and potential downstream customers.

The full transcript is the primary evidence. This historical import does not supersede later emails or updates above, verify seller claims, or establish completion of proposed next steps.
<!-- gong-archive:end -->

## October 30 — verified Salesforce MEDDPICC and next-step refresh

Read back in Salesforce: 2. Scope, $40,000, Best Case, close 2027-03-31. Vinnie requested Q1; March 31, 2027 is an administrative placeholder pending a customer buying milestone. This supersedes the November 21 Q4 date. Next step: 11/2: Vinnie requalify with Nitin and seek CTO/business-owner session: confirm priority, demo outcome and citation fix; define funded FHIR POC, acceptance, BAA path and Q1 buying plan. Next-step date 2026-11-02 is the planned action date; see evidence for confirmed versus proposed meetings.

All eight MEDDPICC narrative fields and source notes were refreshed; buyer/champion contact lookups remain blank where qualification is unverified. This dated refresh supersedes older current-status statements in this file while preserving their history. [Full updated fields and sources](updates/2026-10-30-medpicc-refresh.md). [Shared forecast handoff](../../shared/salesforce-updates/updates/2026-10-30-medpicc-forecast/forecast.md): Gong submission remains blocked because this session has no Gong write/browser capability.

## November 10, 2026 — Project-status follow-up draft

Preserved the [draft version of the follow-up to Nitin](deliverables/2026-11-10-nitin-project-status-followup.md), asking whether evaluation remains active or follow-ups should pause and incorporating user-supplied product announcements. Prior citation-highlighting requirements and product claims are attributed to the drafting conversation; no new customer response or independently verified deal-stage change. The final email was later verified as sent; see the November 25 update. Full available visible history is preserved in both ChatGPT and execution-chat exports.

## November 20, 2026 — Salesforce MEDPICC refresh verified

Updated 1 Salesforce opportunity record(s) from available dated evidence, with unknowns explicitly identified; the fresh readback matched all planned field values. [Record-specific fields, sources and shared before/after audit](updates/2026-11-20-medpicc-sfdc-refresh.md). This receipt records CRM reconciliation, not new customer acceptance or a new buying commitment.

## November 25: sent follow-up and word-highlight retest plan

[Vinnie sent the restart-or-pause follow-up](https://mail.google.com/mail/u/0/#all/1a1c74cca709395a) on November 10 at 4:11 p.m. ET. The later item was a reminder, not a new buyer response. Scoped checks found no restart or meeting. [Joseph supplied the alpha config and script September 11](https://mail.google.com/mail/u/0/#all/1a0928a79ffeb2be); no buyer validation or internal demo outcome is verified.

In the [September 8 discussion](transcripts/meetings/gong/7404775354762942614.md), Nitin led the technical proof of concept but said implementation could move to a different team. The outstanding workflow requirement is searching mixed faxes, finding each exact occurrence and opening the right page with a box on the precise printed or handwritten word. It is not an Extract field-citation or downstream FHIR mapping test.

**Regression plan if they reengage.** In a fully synthetic two-page packet, put the same word in print, handwriting, a table cell and a rotated image. Add a longer substring decoy. Record page and expected box for each match, then score OCR recognition, exact match, correct page and visible box/scroll position separately. A null box must be reported as unlocated, not displayed on the wrong word or at the top of the page. Compare the existing viewer mapping against [documented Parse word citations](https://docs.reducto.ai/api-reference/api/sections/parse/operations/parse-async) for an applicable model. Test cell citations separately if the exact word inside a table matters, and check rotation, page indexing and text offsets. Word citations differ from [raw OCR geometry](https://docs.reducto.ai/configs/parse/settings#return-ocr-data); merged-table formatting is not supported with word citations. No test run or fix verified.

If Nitin reopens the project, ask for the demo outcome, a named implementation owner and sponsor, and a dated buyer milestone. The $40K March Best Case is a sensitivity, not a committed evaluation or buying date. No new outreach, forecast change or CRM update.

## November 25, 2026 — open-opportunity MEDDPICC verified

Updated 3 MEDDPICC narrative fields in Salesforce and verified them by read-back. [Field-level receipt and sources](updates/2026-11-25-open-medpicc-sfdc-refresh.md). Qualification gaps remain explicit; no new contract, buyer approval or technical acceptance is inferred.

## December 7, 2026 — Closed Lost recorded (Salesforce, Nov 30)

The Dec 4 Salesforce readback shows `zeomega.com` (`006an00000xHFYBAA4`) as **Closed Lost**, Omitted, $40,000, close date 2026-11-30, last activity 2026-11-30 ([snapshot](../../shared/salesforce-updates/updates/2026-12-04-forecast/salesforce-snapshot.json)). This supersedes the 2. Scope stage in the Nov 25 entry above. No loss reason is recorded in Salesforce or in this folder; the last buyer activity on file is the Sep 8 call, and the Nov 10 restart-or-pause email got no reply. Record the reason here if Vinnie supplies it.
