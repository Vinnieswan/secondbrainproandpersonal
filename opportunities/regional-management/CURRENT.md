# Regional Management current opportunity

<!-- snapshot:start -->
## Snapshot — as of 2026-12-07

- **Status:** active
- **Outcome:** open
- **Stage / forecast:** Stage 2 Scope · Q1 2027 Best Case · $100K · CRM close 2027-01-15 (Salesforce, Dec 4); the buyer's year-end target is an architecture/vendor list, not a signature
- **Next step:** none dated — get Prabhash's reply to the Dec 2 photo-test email (photos, quick call with Ryan) and confirm Mark has the MNDA
- **Last customer touch:** shortly before Thanksgiving (2026-11-26), user-reported — Prabhash asked by phone for a photo-description test; last recorded call 2026-11-03 ([Gong transcript](transcripts/meetings/gong/5983182100209660226.md)). Dec 2 call unanswered; Dec 2 email [sent](sources/email/2026-12-02-sent-photo-test.md), no reply as of Dec 3
- **We owe them:** MNDA signed by Mark (Reducto deal desk), receipt not confirmed; Ryan to confirm how full-frame phone photos are processed; quick call with Ryan (proposed Dec 2, not booked)
- **They owe us:** a handful of pre-NDA-safe photos with what to describe; reply to the Dec 2 email; one channel's monthly volume
- **People:** Prabhash Verma (Lending Products; active evaluator, champion not confirmed) · decision maker not confirmed · technical/integration owner not confirmed
- **MEDDPICC gaps:** economic buyer, budget, decision process, paper process (MNDA unsigned), metrics and acceptance thresholds, champion
- **Risks:** MNDA stalled since Nov 3; Jan 15 CRM close not tied to a buyer milestone; fraud/authenticity detection is out of scope for Reducto; Prabhash's mobile carries a DNC flag
- **Newest source:** [Dec 3 refresh report](updates/dossier/2026-12-03T152600Z.md)
<!-- snapshot:end -->

## December 8, 2026 — Salesforce Next Step

Salesforce updated: NextStep (auto-log)

## December 3, 2026 — photo-test email was sent; awaiting reply

Correction to the Dec 2 entry below: Gmail shows the follow-up was **sent** Dec 2 at 4:14 p.m. ET ([sent text](sources/email/2026-12-02-sent-photo-test.md)), in its short form: send a handful of pre-NDA-safe photos with what to describe, quick call next week with Ryan, Mark signs the MNDA. No reply as of Dec 3, 10:26 a.m. ET. No Regional NDA activity in #deal-desk, no new meeting, Gong call or calendar event. Prabhash's mobile in Salesforce carries a ZoomInfo DNC flag ([note](sources/slack/2026-11-16-enrichment-dnc-flag.md)); confirm with RevOps before relying on cold calls. [Refresh report](updates/dossier/2026-12-03T152600Z.md).

## December 2, 2026 — photo-description test as the pre-NDA step

User-reported: shortly before Thanksgiving, Prabhash said by phone that he wants to test photos and whether Reducto can describe them, starting while the NDA is signed. This is the latest customer-stated next step and narrows the interim test to photo description. Vinnie's Dec 2 call went unanswered. A follow-up email is drafted, not sent: [photo test email](outputs/2026-12-02-photo-test-followup-email.md). Still open: the NDA has not been confirmed received by Mark, no photos have been received, no session is booked, and Ryan needs to confirm how full-frame phone photos are processed.

## November 25, 2026 — NDA, pilot labels, and sizing

[Current handoff](NEXT-STEPS.md#november-25-2026--nda-and-pilot-evidence-gates): verify internal NDA receipt first; then propose two independent Regional reviewers and a policy-owner tie-break on cleared samples, with unresolved cases kept in review. Scope one channel and reconcile pages, uploads, unique documents and retries. CRM is $100K Best Case/Scope, Dec 15 seller date; buyer's stated year-end target was architecture/vendor list, not signature. No outreach, approval or CRM change.

## November 3, 2026 — technical evaluation with Prabhash, Ryan and Omar

[Full available Gong transcript](transcripts/meetings/gong/5983182100209660226.md). All 23 exposed chunks verified; 35,928 characters. This call supersedes earlier speculation that a Document Agent is the selected first implementation.

- **Near-term scope (26:26–32:41):** Prabhash says general classification, extraction and highlighting uncertain/yellow cases for underwriters would be enough initially, with humans continuing review. Priority examples are rejecting a cat as ID and rejecting an unacceptable foreign ID. Splitting is not a major use case. Classification-score optimization is a later phase.
- **Architecture choice (22:27–25:54; 32:10):** he is weighing a standalone document agent against feeding Reducto primitives into a broader decision engine combining application, DMV and credit-bureau information. No agent/Atlas architecture is selected. Omar offers either approach; agent capabilities and self-improvement remain seller positioning to evaluate.
- **Authenticity (31:39):** Prabhash explicitly needs a different solution for AI-generated/fraudulent documents. Classification is not proof of authenticity.
- **Samples/legal gate (30:38–30:57; 33:08):** customer documents require the mutual NDA/legal process first. Prabhash asks for the Reducto signer; Vinnie offers to resend Mark's email. No signed NDA or received samples are established by this call.
- **Evaluation support (29:09–30:38; 33:08–34:40):** Omar offers access to a beta evaluation tool; Ryan/Omar request documents and expected outputs/ground truth. Vinnie proposes assisted classify/extract pipelines and one or two weeks of tests after the NDA and documents. Prabhash will work through the options and seek support. Existing Studio API access is acknowledged; beta enrollment, test kickoff and quantitative acceptance thresholds are not verified.
- **Timing (32:59; 34:40):** Prabhash reiterates architecture and vendor-list finalization by year-end 2026, with use beginning early next year. This broader latest wording does not prove acceleration from the earlier late-Q1/early-Q2 2027 launch dependency. Budget, signed order and delivery date remain unqualified.

Next: complete NDA routing, obtain representative allowed/disallowed documents plus ground truth and policy, define classification/error-review criteria, and confirm whether Regional or Reducto owns agent reasoning. No outreach, legal execution or CRM mutation was performed by this import. Prior dated evidence remains historical below.

Updated October 30, 2026 after discovery. [Master dossier](outputs/dossier/dossier.md) · [Refresh report](updates/dossier/2026-10-30T175345Z.md)

**Opportunity:** Regional wants to automate manual borrower-document intake, flag unacceptable uploads early and send normalized, traceable JSON into its own underwriting engine. Prabhash Verma (Lending Products) is actively using Reducto's classification/extraction sandbox and defining requirements/vendor direction. A friend at Harvey referred him. He is an active evaluator; budget authority remains unknown.

**Customer requirements:** category and image-quality feedback during phone capture, ideally immediate or otherwise within seconds; extraction with confidence/citations; policy-based acceptability and useful exception flags. Examples include rejecting a mailer as address proof, spotting relevant expiry issues, and comparing DOB against the application. Regional retains underwriting decisions and income-calculation vendors. Splitting is not a current pain point because uploads are assigned to categories.

**Document scope:** IDs, address evidence, W-2/paystub/1099, bank statements, auto title/registration/insurance/inspection, and vehicle/odometer/VIN photos. Photo interpretation and native capture remain technical questions, not verified Reducto capabilities.

**Timing:** architecture by December; requirements/vendor direction in about a month. Intended launch late Q1/early Q2, interpreted as 2027 from the call date, depends on an underwriting-engine change. No confirmed budget, purchase deadline or link to the public Q4 branch-platform rollout.

**Next commitment:** Monday **November 2, 2 p.m. EST** agreed on the call. Vinnie committed to send a hold and bring a technical resource briefed on the use case/document agents. October 30 calendar searches found no matching follow-up; invitation, acceptance, duration and technical attendee remain unverified. [Next steps and agenda](NEXT-STEPS.md)

**Sizing gate:** the form says 50–150k pages/month; the call discussed almost 700k loans/year and the customer agreed to the seller's 5–6-documents/loan estimate. Reconcile population, channels and pages/document before sizing or pricing. Loan/document counts are not pages or committed Reducto usage.

**Product recommendation:** lead with embedded API classification/extraction and source evidence. Separate mobile capture, authenticity and policy judgments. Vinnie explicitly said Reducto cannot verify authenticity and suggested Socure; no vendor was selected. Document agents were proposed, but the live Atlas guide says its Agent node is in limited release. Confirm actual surface, tenant access, latency and behavior with the technical resource. Exact field comparisons need not use an agent. Atlas is not a customer-selected underwriting platform.

**CRM, read October 30:** [opportunity](https://reducto.my.salesforce.com/006an00000zI5PVAA0) remains stage 0. Meeting Set, Vinnie-owned; $100,000 and December 29 are unqualified CRM values. NextStep, problem, solution, use case, notes and annual-page-volume fields remain blank. No CRM edits performed.

**Open gaps:** received customer samples/policy, measured test results, latency/error targets, technical/integration owner, fraud/capture provider, budget approver and procurement path. Seven researched stakeholders remain a discovery shortlist; only Prabhash is a confirmed participant. His six KPI hypotheses were updated; no personal numeric target was confirmed.

**Evidence:** [full available Gong transcript](transcripts/meetings/gong/2371253645130633764.md), [Granola transcript](transcripts/meetings/granola/12d2b2c5-4217-45b5-b179-90900fd993fb.md), [automated meeting emails](sources/email/2026-10-30-meeting-notifications.json). Public-news/API-doc refresh failed; October 29 research is retained with that date. Live Atlas guide checked successfully. Historical cross-platform coverage remains partial.

**Project continuity:** one master dossier for Regional Management Corp. and Regional Finance. The [Atlas Devin prompt](outputs/atlas/Devin-prompt.md) preserves the earlier simple Source → Extract seller-preparation scope; it is not an agreed customer architecture. No new workflow was built or run here. [Pre-meeting brief](outputs/2026-10-30-discovery-brief.md) is historical preparation.

## October 30 — later CRM date change reported

The [Find my Stage 0 opportunities conversation](../../shared/salesforce-updates/transcripts/codex/01a18e09-331d-700c-b218-b04c3b30f0c1.md) records Vinnie asking to move all five listed Stage 0 close dates to March 1. Its assistant reports a verified Salesforce update to March 1, 2027, including Regional opportunity 006an00000zI5PVAA0, whose name reportedly changed from Q4 2026 to Q1 2027. This is attributed execution evidence; the sync did not independently query or change CRM. The earlier December 29 read above is historical. The user-directed CRM date is not a customer purchase commitment and does not change the discovery-call launch timeline.

## October 30 — later user-directed forecast update

The [Find my Stage 0 opportunities conversation](../../shared/salesforce-updates/transcripts/codex/01a18e09-331d-700c-b218-b04c3b30f0c1.md) records Vinnie requesting Regional Management at December 15, 2026 and Best Case. The originating assistant reports verification in Salesforce with Stage 2 — Scope. This is attributed execution evidence; this archive sync did not query or modify CRM. Forecast and date are seller-directed fields, not customer purchase commitments. This supersedes the earlier March 1, 2027 CRM change report and earlier Stage 0 read; customer launch and architecture timelines remain as recorded on the discovery call.

## October 30 — verified Salesforce MEDDPICC and next-step refresh

Read back in Salesforce: 2. Scope, $100,000, Best Case, close 2026-12-15. Next step: 11/2: Vinnie confirm/reschedule Prabhash's agreed 2pm ET technical follow-up (conflicts with forecast); bring SE, samples/policies and API demo; agree latency/quality tests, sizing, buyer and procurement path. Next-step date 2026-11-02 is the planned action date; see evidence for confirmed versus proposed meetings.

All eight MEDDPICC narrative fields and source notes were refreshed; buyer/champion contact lookups remain blank where qualification is unverified. This dated refresh supersedes older current-status statements in this file while preserving their history. [Full updated fields and sources](updates/2026-10-30-medpicc-refresh.md). [Shared forecast handoff](../../shared/salesforce-updates/updates/2026-10-30-medpicc-forecast/forecast.md): Gong submission remains blocked because this session has no Gong write/browser capability.

## October 30, 5:21 PM Eastern — sent follow-up proposes Tuesday

[Direct sent email](sources/email/2026-10-30-sent-follow-up.md) verifies Vinnie sent the recap to Prabhash and proposed Tuesday, November 3 at 2 p.m. ET, saying an invite would follow shortly. This later seller email supersedes the earlier Monday scheduling proposal; customer acceptance and a sent invitation remain unverified. Product statements are seller positioning, with document-agent fit, response time and capture experience explicitly for validation.

The [SE handoff drafting conversation](transcripts/codex/01a18eba-fbf3-73ff-be03-37858df710ef.md) records Vinnie saying he filled out the form for Arth to review. Submission/review is not independently verified. The handoff is a draft, not evidence that an SE was contacted. Loan counts remain distinct from page volumes and committed usage.

## October 31 — technical invitation reported sent

The [follow-up chat](transcripts/codex/01a18e99-68d7-704a-b6d9-f5545065c0d0.md) records Vinnie requesting a 45-minute invitation to Prabhash and Ryan Clymer for Tuesday, November 3 at 2 p.m. ET. The assistant reports converting an empty hold into a 2:00–2:45 p.m. meeting with agenda and Google Meet link. [Reported calendar event](https://www.google.com/calendar/event?eid=MGdqc3NmOHIzZ2hodnN1cGlpcHRnMjY2ZGQgdmlubmllQHJlZHVjdG8uYWk). This is attributed execution evidence; attendee acceptance and current event state were not independently checked by the sync. Earlier notes that an invitation still needed sending are historical.

<!-- gong-archive-revision:f702920282dc67f91c84e66951b268a27ca8705faf0dc43ad4824e7daed70205 -->
## November 3, 2026 — Gong archive evidence added

Preserved 2 verified matching call transcripts, dated 2026-10-30 through 2026-11-03. [Call index and coverage](transcripts/meetings/gong/INDEX.md) · [Dated source context and next steps](sources/GONG-CONTEXT.md).

Newly preserved or updated source: [Regional Management + Reducto: Document Validation and Technical Evaluation](transcripts/meetings/gong/5983182100209660226.md), provider date 2026-11-03T12:00:40-08:00.

Gong-generated historical summary: Vinnie, Ryan and Omar from Reducto, along with Prabhash from Regional Management, discussed automating loan document classification and extraction to streamline underwriting. Prabhash agreed to review the proposed architecture and provide documents for testing once a mutual NDA is signed. The parties aim to finalize the project architecture by the end of the year to begin implementation early next year.

The full transcript is the primary evidence. This historical import does not supersede later emails or updates above, verify seller claims, or establish completion of proposed next steps.

## November 20, 2026 — Salesforce MEDPICC refresh verified

Updated 1 Salesforce opportunity record(s) from available dated evidence, with unknowns explicitly identified; the fresh readback matched all planned field values. [Record-specific fields, sources and shared before/after audit](updates/2026-11-20-medpicc-sfdc-refresh.md). This receipt records CRM reconciliation, not new customer acceptance or a new buying commitment.
