# Hackensack Meridian Health opportunity context

## November 19, 2026 — user confirms team support; revised Lane email

Vinnie reports the FDE and product teams have approved proceeding with Lane's use case. Prepared a [revised follow-up email](deliverables/2026-11-19-lane-follow-up.md) stating support, explaining that amendment handling needs further work and a customer workshop, and framing automatic visit-roadmap creation and amendment updates as the vision. Preserve nurse edits and clinical review in that design. Proposed early-next-week working session (week of November 23); request representative protocol, resulting roadmaps and amendment. No time booked, source-system change or engineering delivery/capacity deadline asserted. This chat draft was not sent and the existing Gmail draft was not changed. Source: current user message and archived November 13/17 context.

## November 13, 2026 — FDE handoff reconciled to latest Lane call

The latest completed customer discussion is the November 13 reconnect with Lane, Vinnie and Ryan, not the previously scheduled November 2 review or September 17 call. The [FDE Slack recap](deliverables/2026-11-13-fde-use-case-recap.md) is based on the [full available Gong transcript](transcripts/meetings/gong/91292603382450047.md), re-read against the live custom archive in this session. No new workflow execution or source-system write was requested.

**Clarified scope:** Generate one nursing visit/day roadmap from the protocol’s schedule of activities, footnotes and relevant narrative, covering the full clinical visit rather than medication administration alone (02:44–05:54). These are nursing guides; actual signed pharmacy/lab orders are separate paper artifacts (07:24–08:48). Do not scope this as executable Epic order entry. Lane wants discrete instructions and a separate day/visit template, with source references retained (15:28–16:42).

**Amendments are the primary value driver:** Change only affected visit roadmaps and create a new roadmap when an amendment adds a visit; other visits stay unchanged (08:48). Lane calls repeated manual amendment edits the sticking point (26:58–27:21). She estimated 13–20 new Phase 1 protocols per six months, excluding amendments, and amendments potentially every two weeks (25:39–26:58). These are rough customer estimates, not a per-protocol amendment rate, contracted volume, validated savings or ROI.

**Review and product requirements:** Nurses expect to edit and scrutinize drafts; study coordinators, the PI and pharmacy validate them (06:42, 10:11). Lane has not specified an exact intake, editing or approval interface. HMH needs an end product because IT has no development capacity (12:44). Files are on shared Google Drive today, with a return to Microsoft planned for April (08:22; year not explicitly stated). Prior versions are retained; storage location and integration versus manual handoff remain undecided and cost-sensitive (20:49–22:11). Recommended FDE design questions are amendment-to-visit mapping, preserving reviewer edits, source traceability and version ownership—not agreed implementation choices.

**Governance and next steps:** Lane says these templates have no patient data and hosted storage may be possible, subject to actual security review (18:25–19:49). Research IT intake occurs first week of month, then advisory committees, AI/cybersecurity review, enterprise steering and contracting; allow at least eight weeks from readiness to submit. Cost and new-vendor qualification are significant hurdles. Lane offered a 90-minute working session to refine the output before presenting to Mike, Phase 1 nurses and the unit director/PI; Mike is the requester, distinct from the director/PI. Vinnie committed to debrief with Ryan and email to schedule it (24:38–29:01). No invitation, follow-up email, completed working session, approved pilot, budget or clinical acceptance was verified in this task.

**Recommended next actions:** Vinnie/Ryan align on a bounded end-product approach and arrange Lane’s refinement session. Obtain representative paired amendments plus the corresponding edited roadmaps to test affected visits, new visits, unchanged visits and reviewer edits. Confirm the authoritative template, clinical review ownership, Microsoft transition destination, storage/security constraints and measured drafting/amendment workload before estimating economics. Existing November 1 technical evidence remains limited to the exact tested profile; the 18-page draft versus three-page example usability gap and amendment automation remain unvalidated.

Source provenance and coverage: [S28](SOURCE_REGISTER.md). Historical snapshots below retain their original dates and are superseded where this update conflicts.

## November 2, 2026 — current verified handoff state

Direct Salesforce and Attio reads now confirm Scope / Pipeline, $50,000, January 15, 2027. The CRM's October 19 re-engagement next step and Notion's silence/Not in Salesforce fields are stale against the October 29 reply and reconfirmed November 2 calendar event. The $117,000 internal projection remains unreconciled. No customer-funded commitment, accepted pilot or hard deadline is established.

The user identifies Ryan Clymer as their solutions engineer. Ryan/Lane/Vinnie have accepted November 2, 15:30–16:00 EST; Mike is not listed. Technical status is the November 1 repair appended below: 54 prepared instructions, 14 timing records and an 18-page generated draft, pending visual/usability and clinical review. Earlier S17/S18 output limitations are historical where superseded by this repair; local/manual, interpretation, broader-profile and amendment gaps remain open.

Full customer transcripts from Granola and full available Circleback review transcripts are now preserved separately. Live Gong returned the two known calls/four emails. The September 22 certification session remains internal role-play. Original customer wording qualifies the 3–4-hour baseline and the one-study-MSA precedent; neither a measured denominator nor a Reducto pilot agreement follows.

See [Ryan's Slack message](deliverables/2026-11-02-ryan-slack-update.md), [proposed progression/evaluation plan](deliverables/2026-11-02-progression-plan.md), and [S27 coverage](sources/2026-11-02-ryan-brief/coverage.md). Recommendations are unagreed and no external records/messages/workflows were changed.


Updated October 29, 2026, at the afternoon Eastern refresh, preserving prior preparation and technical evidence. Internal Reducto account brief. HMH is evaluating protocol-to-nursing-order automation for Phase 1 oncology research. Customer interest and workflow pain are established; a funded purchase, agreed pilot, measurable acceptance test, and production-ready solution are not established. The immediate objective is to refine the output with Lane, then earn the primary nurse's endorsement. [S1–S3]

## Latest review outcome and next meeting

**Lane re-engaged October 29 and confirmed a replacement review for Monday, November 2, 2026, 3:30–4:00 PM Eastern (EST, UTC−05:00).** Vinnie's October 29 email introduces Reducto Office and proposes the time; Lane replies at 13:32:50 EDT, “This is FANTASTIC! Thank you so much! That time works great.” This supersedes the earlier unanswered-outreach status and confirms renewed engagement and scheduling, not product acceptance, funded urgency or a purchase commitment. [S25]

The [new Calendar event](https://www.google.com/calendar/event?eid=MnJxcG5mc3ZxanUxNWt2dXNhMTdxbGNiOWkgdmlubmllQHJlZHVjdG8uYWk), `2rqpnfsvqju15kvusa17qlcb9i`, is confirmed; Lane, Ryan Clymer and Vinnie have accepted. Josh is copied on the email but is not on the event; Mike and Alina are also absent from the attendee list. Ryan's specific meeting responsibility is not documented. The event description is blank, so the preparation agenda below is a recommendation. Only this future account event was found through December 28 on the primary calendar. [S25]

**October 6 remains a missed customer review:** Lane did not join; Vinnie and Josh held internal preparation. September 17 remains the last completed substantive customer discussion. October 13/19 follow-ups and seller-reported cell attempt are history; October 29 is the latest verified customer reply. The authoritative blank template, paired amendments, volumes and budget cutoff remain unresolved, with no newly received inputs established. [S2–S5, S19, S25]

Vinnie's internal “90%” phrasing was proposed sales framing, not a measured completion score or customer validation. The discussion confirmed that he reconstructed the template internally because Lane had not provided the blank. Unrelated deal and ambient office conversation in the recording are excluded from HMH evidence. [S19]

The pending review agenda remains refined layout and remaining fields, sample amendments and the update workflow, and trial/order volumes before involving Mike. Recommended outcomes are a nurse review owner/date, missing-input plan and budget timing. The Atlas tracker now lists **Alina Kim (alina@reducto.ai) as Product FDE**, a new property value since the October 26 morning read. The page was last edited October 26 at 14:20:47 EDT; the user ID was resolved directly in Notion. This establishes an internal tracker assignment, superseding the earlier unassigned status. Her start date, capacity, agreed deliverables and completed work remain unverified; reconcile support with the eventual rescheduled agenda. [S7, S23]

## What the customer needs

Phase 1 oncology nurses also coordinate studies, see and consent patients, and support recruitment. They manually turn long sponsor/CRO protocols into separate visit-specific nursing guides/order drafts. Details span schedule-of-activities tables, footnotes, and narrative sections. The example protocol is 172 pages; it produces about 12 orders, with 15 orders per trial used as a separate scoping illustration. Neither number is a validated portfolio average. [S1, S2]

Amendments create recurring work: identify what changed, find affected visits/orders, revise existing drafts, and obtain provider validation. Lane's example was an added CBC on Cycle 1 Day 14. The desired result is less drafting/rework, more time for patients and recruitment, consistent formatting, and faster preparation for review. This is a desired workflow, not an implemented amendment capability. [S2]

Initial discovery included protocols and pharmacy manuals. On September 17, Lane narrowed the immediate proof of value to the protocol itself. Preserve pharmacy/lab manuals as broader requirements to clarify. Prohibited medications and inclusion/exclusion content are possible extensions. [S1, S2]

Orders were described as paper nursing visit guides that may be scanned into Epic's media manager. Epic executable order entry was not established as scope. Discovery and the later amendment discussion differ on signatures: confirm with Mike which artifacts need provider validation/signature and how that is recorded. Human review remains required. [S1, S2]

## Stakeholders

| Person or group | Role and evidence | What remains to establish |
|---|---|---|
| J. Lane Glenn, MRA/MHA — lane.glenn@hmhn.org | Email signature: Applications Analyst V, Epic Research & Cosmos, Information Technology. Research technology liaison and active internal coordinator. [S4] | Budget authority, executive influence, and ability to secure approval. Emerging champion is a seller assessment. |
| Mike Postma | Primary Phase 1 research nurse, requester and example-order author, per the prior direct transcript review. [S2, S11] | Confirm spelling, direct evaluation, workload baseline and sign-off ownership. Circleback's generated “Mike Cataffo” is conflicting; do not substitute it. |
| Provider approver | Validates revised orders; notes render the name Guo/Gua. [S2] | Correct name and exact approval requirements. |
| Vinnie Vaswani | Reducto commercial lead and follow-up owner. [S3, S4] | Preliminary economics after volumes; sponsor and approval-path discovery. |
| Josh Nkoy | Reducto solutions engineer; SE-375 assignee. [S6] | Refined output, amendment design, and test evidence. |
| Ryan Clymer — ryan.clymer@reducto.ai | Reducto participant introduced in October 29 email; accepted November 2 meeting. [S25] | Confirm meeting role and preparation responsibility; no FDE reassignment established. |
| Alina Kim — alina@reducto.ai | Product FDE listed in the internal Atlas tracker on October 26; Notion user identity verified. [S23] | Start date, capacity, agreed scope and evidence of work; assignment alone does not establish readiness. |
| IT leadership, likely Clinical/AI/Research councils, Enterprise Steering | Lane described the governance path; VP of Health Apps presents to Enterprise Steering. [S2] | Named approvers, final council list, submission dates, budget owner and procurement sequence. |

## Current qualification

| Area | Evidence and assessment |
|---|---|
| Stage and commercial estimate | September 18 Attio snapshot: 2. Scope / Pipeline, $50,000 incremental ARR, annual term, January 15, 2027 close date. Historical CRM planning values, not re-read in this refresh and not customer-approved. The October 2 internal forecast email repeats $50,000 / Pipeline / Scope and January 15 in its Q1 2027 section; this corroborates the seller forecast only. The October 9 internal forecast again lists hmhn.org at $50,000 / Pipeline in Q1 2027, without restating an HMH-specific stage or exact close date; it is not customer budget confirmation. The October 16 internal forecast repeats hmhn.org at $50,000 / Pipeline in Q1 2027. The October 23 forecast again lists $50,000 under Q1 2027, without an HMH-specific stage, forecast category or exact close date. These add no customer commitment. [S14] A newly reviewed internal Atlas tracker has projected deal size $117,000, Demo/Discovery status and Watch focus, with status-as-of October 6 despite an October 26 page edit. The basis, annual/total contract denominator and reconciliation to the $50,000 seller forecast are unknown; this is not verified expansion, an approved budget or a new customer commitment. [S23] September 17 Slack says size is TBD, with seller speculation above $100,000. [S7, S11] |
| Pain | Strong qualitative case: manual protocol reading, visit drafting, footnote interpretation and repeated amendments consume specialist nursing time. No measured savings or clinical outcome improvement established. [S1, S2] |
| Metrics | The corrected 3–4-hour statement has no reliable per-protocol, per-order or recurring daily denominator. Team-size estimates vary. $8,372 per enrolled patient was an illustrative sponsor-budget figure, not universal revenue or attributable ROI. [S11] |
| Decision criteria | Source accuracy including footnotes; correct visit scope; familiar editable format; amendment-to-order updates; review/validation; acceptable cost. Quantitative acceptance criteria remain unagreed. [S1, S2] |
| Economic buyer and funding | Unknown. Lane is not a confirmed budget owner. No approved budget found. |
| Decision process | Refine with Lane → nurse endorsement → preliminary scope/pricing → IT intake/review → applicable councils → Enterprise Steering. IT review is monthly per prior call review. Named owners/dates are incomplete. [S2, S11] |
| Paper process | Final quoting/contracting follows an IT yes; later sequencing and required agreements are unconfirmed. The one-study MSA was a precedent with another vendor; Vinnie's September 14 email proposes conditional pilot scoping. No agreed Reducto pilot or signed agreement established. [S1, S3, S11] |
| Competition | Manual work/no purchase and unsatisfactory internal Claude/Gemini experiments. No verified named third-party competitor. [S1] |
| Timing | No hard implementation deadline was established. Budget submission cutoff is pending. Rescheduling has a documented logistical explanation; it does not itself prove loss of interest. [S2, S4] |

Detailed qualification baseline: [September 18 MEDDPICC](</Users/vinniesfolder/Documents/Customers and Prospects/Hacensack Meridian Health/MEDDPICC.md>). Its September 24 scheduling and unverified Lane-title wording are superseded here.

Same-day preparation re-read both customer transcripts. On September 14, Lane said the team had wanted a solution for probably over a year, had brought it to her six or seven weeks earlier, and that her unsatisfactory internal attempts prompted vendor outreach. She described the Phase 1 unit as growing and distinguished the nurses' urgency from her own. On September 17, she said there was no implementation time constraint and offered to obtain the budget cutoff. These establish why evaluation began, not a funded deadline or demonstrated cost of delay. Discovery should determine what has changed, the consequences of continued manual work, and which decision an agreed test would enable. These are seller recommendations, not customer commitments. [S16]

## Commitments and next steps

No new individual customer delivery dates were found. “Not verified received” is limited to the sources searched; it does not prove nothing was shared elsewhere.

| Owner | Item | Status as of October 29 |
|---|---|---|
| Lane | Original protocol and example order | Received September 16 by linked files; also posted to the SE thread. [S3, S6] |
| Lane | Blank nursing order template | Not verified received. Requested again September 22–24; Circleback task 27573478 still pending. The internally generated October 5 blank is a separate artifact. [S2–S4, S9] |
| Lane | Sample amendments, preferably paired with original protocol and order | Not verified received. Circleback task 27573472 pending; explicit paired-example request in September 22 email. [S2, S3] |
| Lane | Active Phase 1 trials, average orders/trial, typical protocol pages | Not verified received; task 27573474 pending. Annual new-protocol and amendment counts still needed for economics. [S2, S3] |
| Lane | Budget submission cutoff | Unconfirmed; Circleback task 27573470 pending. [S2] |
| Vinnie | Reconnect with Lane and reschedule review | Scheduling complete: Lane replied October 29 and accepted November 2, 15:30–16:00 EST; Ryan and Vinnie accepted. Meeting delivery and current scope/priority confirmation remain pending. [S25] |
| Vinnie and Josh | Refine familiar output and review with Lane | In progress; repaired template uploaded and Edit rerun. Latest live output retains all 18 instructions with zero authoring tokens, but Edit still emits literal formatting markers and long single paragraphs. A locally normalized review draft is available; automatic final formatting is not integrated. Current extraction has 68/77 unresolved topics and missing source-page citations; no customer acceptance. [S7–S9, S13, S15, S17] |
| Vinnie and Josh | Design and validate amendment handling | Open; depends on representative examples and agreed review flow. |
| Vinnie | Preliminary price and business case | Open; dependent on verified volumes and workload. No customer-approved quote found. |
| Owner to agree with Lane | Mike whiteboard/evaluation session | Not scheduled in reviewed evidence; Mike is absent from the November 2 invite. [S25] |

## Technical and internal work

The September 17 V1 demo received positive feedback on selected content. Lane wanted formatting improved before Mike's review. That is evidence of relevance, not exhaustive validation. [S2]

SE-375 was marked Done September 18; its deliverable was the customer call. Josh said that evening that preliminary workflows existed and needed finalization for a nontechnical nursing stakeholder. Ticket completion is not proof that the full workflow is ready. [S6, S7]

The September 22 HMH-titled Granola note is an **internal Atlas certification role-play**, corroborated by Circleback and its participant list. Do not treat its overtime, additional-FTE, 5–6 nurse, no-checking, or pilot-agreement language as HMH facts. Its 242-value demonstration is internal demo evidence only. [S8]

On October 5, Vinnie requested an internal blank-template rebuild. The 10:19 AM stripped version had removed headings and stale page numbering. At 1:55 PM, Clippy reported a later three-page rebuild restoring timepoint headers, checkboxes and automatic page numbering, with the footer logo still not visually verified. The newer report supersedes those earlier reported defects for that rebuild, but the artifact was not independently inspected in this refresh and is not Lane's promised authoritative blank. [S9]

The project's October 5 update log records two user-authorized replacements of the live edit-node template, with the newer `(1).docx` superseding the first. A subsequent read-only evaluation found `profile_supported=false`, empty `section_content`, and 56/77 topics unresolved. The extracted arm label was “Monotherapy Dose Escalation and Safety Expansion”; the expression only accepted “BG-C0979 monotherapy” or “Monotherapy,” while its other nine conditions passed. The output followed the unsupported-profile branch, prepended INPUT REVIEW REQUIRED, and retained all 130 placeholders and the seven template tables. This established the earlier demo blocker and an overly strict label comparison; S15 below supersedes that label failure, while completeness remains unvalidated. The evaluation did not change or rerun the workflow. [S13]

The evaluated warning output supersedes an account-wide claim that no new document exists. The legacy v3 test below remains historical evidence about its own run. The locally observed live graph is Source Documents Received → Extract Physician Order Values → Prepare Order Content → Fill Physician Order Template → Review Nursing Order Draft; legacy v3 snapshots are not the current live graph. [S13]

Later October 5, a user-authorized repair corrected all three arm-label guards; ten regression scenarios passed. Live rerun confirms profile TRUE, 18 instructions in five populated sections and no false mismatch warning. The editor still retained all 130 template tokens, and rendering exposed clipping and a mostly blank first page. A repaired zero-token template with expandable sections was prepared and visually checked locally, but the October 5 repair report records upload blocked by the locked Mac and unavailable direct browser upload permission. No completed repair upload was verified in this refresh; the Mac lock state was not rechecked. That October 5 run had 56 unresolved topics and absent page citations. The October 6 upload and rerun below supersede the upload blocker. [S15]

On October 6, the user reported continued output-formatting problems. The repaired template was uploaded and two Edit-only runs were executed. Latest output has zero template tokens, zero pipe-separated fields or raw visit enums, and retains all 18 primary instructions and nonempty metadata values plus all 71 review IDs (68 coverage gaps and three questions). Edit nevertheless emits literal Markdown bold markers and multiline payloads as single Word paragraphs, omits the requested footer draft label, and does not reliably honor appendix pagination. A deterministic local formatting pass produced a reviewed Word draft with real paragraphs/headings and draft footers. That normalization is not integrated into the live workflow; the raw live output remains pending human review. Current 68 unresolved coverage topics were already present before these Edit-only reruns, superseding the older 56-topic snapshot. No clinical content was invented or approved. [S17]

The user then requested review items inside the template. Edit instructions now place concise, grouped REVIEW NEEDED notes beneath the affected section and prohibit a separate appendix or internal gap IDs. Saved prompt verified; Changes not run, so no new output demonstrates this placement yet. Review/completeness checks remain unchanged. [S18]

The saved v3 test status was re-read October 5: graph/formula and schema meta-validation passed, but fresh extraction failed strict schema and pre-generation checks for missing structured durations/source-page evidence. The visible gate predates subsequent alias/reference-ID fixes. No fresh Word order was generated or approved in that run; the document audit was not verified on a newly generated output. The supported profile is BG-C0979-101 v2.0, Phase 1a monotherapy, Q3W, Cycle 1 Day 1. No new execution was performed for this brief. [S10, S11]

Useful links: [Workflow](https://workflows.reducto.ai/workflows/clinical-protocol-physician-order) · [Saved test status](</Users/vinniesfolder/Documents/Customers and Prospects/Hacensack Meridian Health/atlas-physician-order-workflow/production-v3/TEST-STATUS.md>) · [Implementation](</Users/vinniesfolder/Documents/Customers and Prospects/Hacensack Meridian Health/atlas-physician-order-workflow/production-v3/README.md>).

## Priority questions for the next review

Prepare for November 2, 3:30–4:00 PM EST with Lane and Ryan. Confirm Ryan’s role and align the demonstration with the Office follow-up email; Josh is copied but not invited. Ask what has changed in priority and agree how to involve Mike. Lane’s enthusiasm and RSVP do not close scope, budget or acceptance questions. [S25]

1. Choose a clearly labelled example for the Office review: the October 29 converted source order is available for editing/format review, while the locally normalized workflow draft is separate. Do not present either as a newly validated protocol-to-order run. Use the locally normalized draft for layout review; integrate deterministic final Word formatting before describing the live workflow as reliably formatted. Template upload and token removal are verified, but 68 coverage topics and absent citations remain open. Confirm with Lane what makes the format ready for Mike. [S13, S15, S17]
2. Can Lane provide the authoritative blank template and an amendment paired with its original protocol/order? Confirm ownership and an achievable delivery date.
3. How many new protocols and amendments occur each year, and how much drafting, correction and review time does each require?
4. Who approves the spend, what is the budget cutoff, and which governance dates and materials matter?
5. Which outputs require provider validation, and what acceptance examples will Mike review?

The October 29 user-requested PDF-to-Word conversion is separately preserved with page/text checks. It restores a three-page example order in Reducto Office; fixed header is an image and body/tables are editable. This internal conversion is not the promised blank template, a workflow rerun, clinical validation, delivery to Lane or customer acceptance. [S26]

## Coverage and maintenance

All requested sources were checked October 29 afternoon using October 22 overlap, with Gmail/Slack after October 21. Gmail returned seven matches; full reads found four new messages (seller follow-up, Lane reply and two RSVPs). Five existing threads now contain 8/2/4/2/1 messages, plus two one-message RSVP threads. Eight primary Calendar searches found one deduplicated November 2 event, directly fetched. Search horizon is December 28. Weekly backfill remains October 26. [S25]

Granola reports no new or updated account meeting notes; S2/S19 detailed responses match the morning read. All three Circleback searches are empty and S2/S19 notes/actions unchanged. Eight public Slack searches found only known S24; three active threads match morning responses. Ordinary Gong request `727uba451zobr8r60uf` returned zero calls/emails and NO_ACTIVITY_FOUND; it has not surfaced the same-day Gmail messages and must not override them. CTO archive SQL returned the same two calls and source versions, truncated=false; no transcript re-import needed. Upstream archive completeness remains unverified. All reads succeeded; morning transient transport failures remain historical. [S2, S12, S19, S24, S25]

S23 remains edited October 26 with Alina Kim, $117,000 projection and Watch/Demo-Discovery labels. Its “silent since” next step and blank next-meeting field are now stale against October 29 Gmail and Calendar. No external tracker changes were made. Assignment does not prove capacity/start/delivery; $117,000 versus $50,000 remains unreconciled. Private Slack/DMs, secondary calendars and live CRM remain outside this refresh. S20/S21 internal preparation and all corrected workload/technical limitations remain historical evidence, not new clinical or production validation. [S23, S25]

## November 1, 2026 — Atlas workflow repairs applied

The user authorized live changes through Reducto Atlas MCP after providing the verified handoff ZIP. The original cloud handoff's inability to change Atlas is superseded by this desktop session: workflow `47c7bbd0-b621-4805-905b-49a3fea4342d` now has source-verification passes, repaired assembly, stronger Word-template instructions, and document read-back before manual review. [Repair report and evidence](deliverables/2026-11-01-atlas-repair/README.md).

The supported BG-C0979-101 v2.0 Phase 1a monotherapy Q3W C1D1 test produces 54 distinct source-linked instructions and 14 timing records; graph and live calculation checks pass. This is not a clinical accuracy score, customer acceptance or production-readiness finding. Final generation and text read-back completed; the 18-page draft is waiting at manual review. All 54 prepared instructions and 14 timing rows are retained, with blank execution fields and consistent footer totals. Visual usability remains unverified; details are in the repair report. Missing local/manual inputs, ECG postdose anchor and PK/vitals/local-grid questions remain for review. Patient values, assigned dose and signatures remain intentionally blank; no clinical review was approved.

Next: inspect the generated Word pages and all clinical wording with the study/site reviewers, resolve local inputs, and use the evidence at the scheduled November 2 reconnect. Commercial facts and customer commitments are unchanged.
