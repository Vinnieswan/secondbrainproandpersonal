# WPP — workspace context

<!-- snapshot:start -->
## Snapshot — as of 2026-12-11

- **Status:** active
- **Outcome:** open
- **Stage / forecast:** 3. Technical & Business Validation · Q1 2027 Best Case · $150K Net New ARR · CRM close 2027-01-15 (Salesforce read Dec 4; not re-verified)
- **Next step:** none dated — Nordic export still outstanding (Hemant). Check Values review and the Hemant update were marked done 2:19 PM PT
- **Last customer touch:** 2026-12-10 — WPP delivered the NMS and UK exports; Vinnie messaged Hemant in the WPP Teams chat the same day (per [Ryan's DM, Dec 10 8:23 PM ET](https://reductoai.slack.com/archives/D0C826PRVT8/p1796952225772479); Teams message not seen directly)
- **We owe them:** Check Values review and Hemant update marked done by Vinnie at 2:19 PM PT (C-0135 closed; the Teams message was not re-read here). The Dec 10 email reply to Hemant is still drafted, not seen sent (C-0036); data-residency, retention, on-prem, rate-limit and first-pass pricing answers (none seen sent); Tom procurement follow-up not seen sent
- **They owe us:** the Nordic export; customer-confirmed correct values (answer key) for the paired comparison; Suresh's eval checklist (owed since Nov 20); a commercial date from Tom (Nov 24 call canceled, none since) (C-0056)
- **People:** Tom Kelshaw (sponsor, corporate funding) · Matt (media funding, co-decision; signature authority not confirmed) · Lokesh Palaparthi (IDP product owner) · Hemant Singh (rollout PM) · Shubhodeep Mukherjee (technical, Azure)
- **MEDDPICC gaps:** customer-validated metrics (no buyer answer key yet), decision process and signature authority, paper process (MSA execution, procurement, security review), champion unproven
- **Risks:** no commercial checkpoint since Nov 24; Tom out Dec 18–31; incumbent Azure Content Understanding at ~$0.04/page; scoring method not agreed ([Dec 10 gap review](deliverables/2026-12-10-opp-gap-review.md)); Dec 7 Parse/citation default change can skew the paired comparison
- **Newest source:** Vinnie, Dec 11, 2:19 PM PT (log below) · [DM Ryan Clymer, Dec 10, 8:23 PM ET](https://reductoai.slack.com/archives/D0C826PRVT8/p1796952225772479)
<!-- snapshot:end -->

## December 11, 2026, 2:19 PM PT — Check Values review and Hemant update marked done

Vinnie marked today's Check Values review and the Hemant update done. C-0135 closed on that. The Teams message was not re-read in this update, so this is his confirmation, not a separate read of the chat. The Nordic export is still outstanding.

Salesforce updated: NextStep (auto-log).

## December 11, 2026 — NMS and UK exports in; Nordic still due (capture sweep)

Ryan (DM, [Dec 10, 8:23 PM ET](https://reductoai.slack.com/archives/D0C826PRVT8/p1796952225772479)): the NMS and UK files arrived Dec 10 and he has run them; the Nordic export is still due. He built a "Check Values" section on the existing results in the Viewer and is holding it, unpublished, for the Nordic file and Vinnie's review, suggested for Dec 11 morning. Vinnie's Dec 10 Teams message to Hemant asked for the NMS export; Ryan suggested a one-line correction that the outstanding file is the Nordic export. Correction not seen sent (C-0135). The Teams message itself was not read; this is from Ryan's DM.

## December 8, 2026 — Salesforce Next Step

Salesforce updated: NextStep (auto-log)

## December 8, 2026 — Dec 7 reply was sent; a new reply is drafted

Vinnie's Dec 7 reply to Hemant went out at 11:32 PM ET. It is no longer a draft. Hemant emailed at 7:07 AM ET on Dec 8, and a new reply to that message is drafted and not sent. (C-0036)

## December 7, 2026 — Hemant's Dec 4 reply verified

Gmail recheck: Hemant wrote at 8:53 AM ET on Dec 4 (`1a2415548cb68900`, "RE: WPP / Reducto technical walkthrough"). He wants NMS and India in the first comparison and has uploaded sample invoices for NMS (US). That is the last customer touch. The reply to him is still a draft (`1a253a751509da1b`), not sent.

## December 7, 2026 — Hemant reply redrafted, not sent

The reply to Hemant is redrafted and waiting for Vinnie to send. It answers Hemant's Dec 4 message and copies Tom Kelshaw, Ryan, Lokesh and Shubhodeep. It asks Hemant for the Excel ETA and offers Tom Tue Dec 8 at 12:00, Wed Dec 9 at 10:45 and Thu Dec 10 at 11:00 ET for a commercial checkpoint before the Dec 11 freeze. It will replace the earlier draft `1a252752ed51fd92`. Drafted, not sent. None of those times is booked.

## December 7, 2026 — triage: slipping; Hemant draft not sent

Dec 7 evening triage: WPP is slipping. The Hemant draft was never sent. Tom has no commercial date before the Dec 11 code freeze. It has to go out before the Tue Dec 8 1 PM huddle. This is triage, not a new customer message, and Gmail was not rechecked. The Tom procurement draft was already "not seen sent" in the snapshot; this note does not treat that draft and the Hemant draft as the same email.

## December 7, 2026 — Backfill from internal Granola meetings (Oct 1–Nov 18)

- Azure Content Understanding, the incumbent, runs a GPT model underneath; committed Azure spend favors it. The ~$150K figure is based on about 10M invoices. [not_aagik531l5lb01](https://notes.granola.ai/d/not_aagik531l5lb01) · [not_jyextvtxinvene](https://notes.granola.ai/d/not_jyextvtxinvene)

Source: internal meeting notes in `internal/meetings/`, captured in the Dec 7 backfill. These are internal readouts, not customer statements.

## December 3, 2026 — buyer offered Teams group chat

[Hemant replied at 9:16 a.m. ET](https://mail.google.com/mail/u/0/#all/1a23c43a1a77416a) that WPP’s organization blocks external participants from the shared Teams channel; he plans to create a Teams group chat and invite everyone. This follows [Vinnie’s Dec 2 request](https://mail.google.com/mail/u/0/#all/1a237dbd0cd45d87) using his provisioned Microsoft account. Group chat creation, member access and file access remain unverified. Once invited, Ryan should verify access to the proposed France/UK invoices and UK schema, then obtain customer-corrected values, corresponding Azure outputs on the same inputs and a named reviewer. Keep commercial approval separate. No reply or access change was made.

## November 30, 2026 — comparison plan sent; scoring inputs still pending

[Ryan’s November 30 email](https://mail.google.com/mail/u/0/#all/1a22e0e7f159d59e) proposes 10 France and 10 UK invoices from the existing set, with NMS and US requested separately and Nordic/India inclusion to be decided by WPP. France/UK can start first if other markets lag; Nordics is not NMS. Ryan reported that the first test reproduced the NL schema’s structure and returned source locations; it was not an accuracy result. He proposed Amount and CurrencyCode for the SubTotalAmount placeholder and asked WPP to confirm UK and US/NMS schemas.

To score, obtain buyer-validated header and line-item values, Content Understanding output for those same invoices, and the IDP V4 checklist when available. Tune on the first set and hold out unseen invoices for a fixed-config test. The December 11 code freeze is a planning constraint, not a committed delivery, accuracy result, or signature date. No later buyer confirmation in the checked thread. The technical exchange does not resolve the separate procurement checkpoint below.

## November 27, 2026 — Additional samples reported; procurement checkpoint still open

[Hemant’s November 27 email](https://mail.google.com/mail/u/0/#all/1a21d5d7f7f4b0df) says WPP uploaded additional invoice samples to SharePoint. Gmail shows three schema attachments: `IDP_Nordics_Schema.json`, `IDP_NL_Schema.json`, and `IDP_India_Schema.json`. Hemant explicitly says the NL schema also applies to France and Spain. Attachment contents, SharePoint access for Ryan, invoice counts and markets, UK schema coverage, buyer-confirmed field values, and Azure outputs for the same files are not verified. Do not infer that Nordics equals NMS or that the evaluation is ready to score.

**Technical next step:** Ryan checks access and inventories the usable invoices and schema version by market before asking WPP for gaps. Confirm buyer-corrected reference values, same-invoice Azure results, and the reviewer before scoring. WPP reported that its Teams channel cannot invite external participants. No Teams setup, access request, restricted files, or attachment contents are part of this update.

**Commercial next step (separate):** [Tom canceled the November 24 checkpoint](https://mail.google.com/mail/u/0/#all/1a20a548cd2f22d0). No replacement surfaced in the November 29 scoped mail and calendar checks. The [procurement follow-up](https://mail.google.com/mail/u/0/#all/1a20e528b38dc0a5) remains an unsent draft. If still open before Monday forecast, the proposed internal leadership ask is help getting Tom and Matt (or a delegate) into a dated discussion covering the procurement owner, outstanding approvals and earliest feasible signature. This is a proposed ask, not a buyer commitment or forecast date.

## November 24, 2026: Friday target acknowledged

[Vinnie acknowledged Lokesh’s Friday target](https://mail.google.com/mail/u/0/#all/1a20e4366c3bebb7), with Hemant and Ryan copied. This did not include delivery of samples or schemas, answer the Teams access question, or reschedule Tom’s procurement discussion. Keep the Friday check focused on the files, access and reference values. Follow up with Tom separately on commercial timing and ownership rather than re-asking for the initial delivery date.

## November 24, 2026 — Microsoft accounts provisioned; WPP channel access unverified

[Hemant said](https://mail.google.com/mail/u/0/#all/1a20cada515844c8) he created the channel but could not find Vinnie’s usual work address. [Reducto IT confirmed](https://reductoai.slack.com/archives/C0BTBN25ZHA/p1795540017063259) that it provisioned separate Microsoft 365 accounts for Vinnie and Ryan at 12:06 p.m. ET. Vinnie’s internal request did not name the customer, but the timing and channel setup match WPP’s issue. The next step is for Hemant to try the new Microsoft invite addresses documented in the IT thread. Neither a WPP invitation nor working access has been verified. If the invite fails, confirm which tenant owns the channel and ask the relevant Teams administrators to review shared-channel settings. No new outreach was sent in this check.

Keep Friday’s sample and schema handoff independent of Teams setup. If needed, use a fresh recipient-restricted SharePoint link. [Vinnie opened the previous link](https://mail.google.com/mail/u/0/#all/1a1cb501e5e4e8ff); [Hemant granted Ryan access](https://mail.google.com/mail/u/0/#all/1a1cb87cc7c2cd03), but Ryan has not independently confirmed opening it.

For scoring, [Vinnie reported five years of human-corrected invoice data](https://reductoai.slack.com/archives/D0C826PRVT8/p1794848282411519). If WPP can share a matched subset, pair each invoice with buyer-corrected values and distinguish source-field corrections from downstream enrichment. Availability and alignment are unverified.

## November 24, 2026 — WPP targets Friday for initial evaluation inputs

[Lokesh replied](https://mail.google.com/mail/u/0/#all/1a20bcb49977be73) that his team is collecting invoice samples and market schemas and expects to share details by Friday, November 27. This supersedes the requested Wednesday, November 25 handoff. The reply did not include files or specify a time, markets, expected answers or Azure outputs. Check received artifacts by market before starting a paired run. Ryan can verify access and pin model and citation versions in advance. Tom’s canceled procurement checkpoint is separate; no replacement or commercial commitment was established.

## November 20, 2026 — evaluation reproducibility

December 7 Parse and citation defaults can affect a side-by-side test that spans the change. [Internal version-control note](updates/2026-11-20-eval-model-version-control.md) distinguishes an inspected non-deployed baseline from the unverified active evaluation setup and rollout status.

## November 20, 2026 — technical kickoff delta

Vinnie’s November 19 note to Tom is an unsent Gmail draft. It asks for ERP reference values, additional market invoices, and the Tom/Matt decision and procurement path; do not treat it as outreach. The kickoff subsequently took place; Shubhodeep accepted after the morning snapshot. [Completed kickoff](updates/2026-11-20-eval-kickoff.md) · [Morning delta](outputs/2026-11-20-kickoff-refresh.md) · [Draft evidence](sources/email/2026-11-19-tom-eval-followup.md).

An internal notification reported Lokesh’s WPP-domain signup at 11:03 a.m. ET. WPP organization membership, invoice viewer access, and Suresh signup remain unverified. [Access check](sources/2026-11-20-lokesh-signup-access-check.md).

## November 18, 2026 — user clarification and Friday call

Vinnie reports he called Shubhodeep this morning and confirms a call for Friday, November 20 at 9 a.m. EST. This supersedes the earlier booking-unconfirmed status for this call; calendar details and the full attendee list were not independently checked by this persistence run. Vinnie also clarifies that the Q1 rollout is ongoing rather than a single definitive launch deadline, and says the business impact is known; the correction does not supply quantified impact or a new signing deadline. MSA execution and other approval gates remain unconfirmed.

Source: [complete visible clarification chat](transcripts/codex/6afdb842-7e90-8191-988e-f72e59ed00e9.md), user message November 18, preserved November 18. No outreach or source-system change performed.

## Current status — after the November 17 call

The call with Tom, Vinnie and Ryan is complete. WPP is progressing to technical-team review and a like-for-like Azure Content Understanding comparison; no vendor selection or technical acceptance yet. [Full call update, actions and evidence](updates/2026-11-17-tom-call-update.md).

- **Decision/budget:** Tom owns corporate funding; Matt owns media funding. They intend one combined deal, starting with a paid pilot and increasing spend with actual deployments. Approved spend, pilot terms and signature authority are not established.
- **Technical gate:** engage Shubhodeep Mukherjee (Media Automation engineering/ops and Azure expert), Lokesh Palaparthi (IDP product owner), and Hemant Singh (rollout PM). Ryan is Reducto's ongoing technical contact.
- **Eval:** 262-file run and 97.6%/98.9% critical-field figures were presented as Reducto self-scoring. The separate 250-file coverage/no-issue measure is not customer-validated accuracy or a payment-automation rate. WPP still needs to provide reference values and review the work.
- **Next actions:** Ryan shares the viewer; Vinnie arranges the technical walkthrough and first-pass pricing; Tom mobilizes SME review, ERP ground truth and a couple hundred Thai/Chinese/Japanese/Korean invoices, and checks the decision/contract path with Matt.
- **Timing:** desired vendor decision before Christmas, subject to the media team's confirmation; year-end signature remains uncertain. Q1 2027 implementation in platform v4 supplies the business urgency.
- **Paper process:** Tom directly confirmed MSA review satisfactory; execution, procurement and vendor security assessment remain open.
- **Pricing basis:** approximately 10M invoices / roughly 10M pages was accepted for initial modeling, not a committed annual quantity. Tom's current Azure estimate is about $0.04/page and needs technical confirmation.
- **Forecast:** last Salesforce read on November 16 was $150K / 2. Scope / Most Likely / December 17. Those are internal CRM fields, not a customer-backed order or signature date; no CRM update was made here.

Earlier sections below are dated history and preparation. The latest completed-call evidence supersedes their unresolved budget/MSA-review questions and pre-call timing. No task has a customer-agreed due date yet.

This index was assembled on 2026-10-28. It locates preserved work; it does not assert a newly verified deal status.

| File | Purpose |
| --- | --- |
| [EVALUATION_CONTEXT.md](EVALUATION_CONTEXT.md) | Existing account work; check its date and sources |
| [OPPORTUNITY_CONTEXT.md](OPPORTUNITY_CONTEXT.md) | Existing account work; check its date and sources |
| [README.md](README.md) | Existing account work; check its date and sources |
| [SOURCES.md](SOURCES.md) | Existing account work; check its date and sources |

## Recent conversations

- [Tom asked for the MSA , see the email he sent. How does this response sound to suss out what his intentions are for asking? or at least his legal teams response

Hi Tom,

Please see the attachment.

Out of curiosity, is this required to conduct a POC or is this being reviewed to accelerate the legal review process if we meet all of the requirements needed to move forward?](transcripts/codex/01a16a70-aab7-7490-9875-5fea38eb51cd.md)
- [Prepare WPP deal brainstorm](transcripts/codex/01a120e7-d96d-78b1-934a-d77594b4ce18.md)
- [Find invoice document estimate](transcripts/codex/01a11312-b609-7ae1-aec5-89557649d297.md)
- [Prepare WPP MEDDPICC review](transcripts/codex/01a111d1-b3e1-73e2-9122-c8e429724c37.md)
- [Draft WPP what-we-heard slide](transcripts/codex/01a10dc5-21bb-7b81-9ea2-b7e2b2807055.md)

## Next update

Read the latest dated account materials and evidence, reconcile changes, then maintain the current status, decisions, open questions and next steps here. Preserve supporting emails and full available meeting transcripts separately.

<!-- gong-archive:begin -->
## October 28, 2026 — Gong archive evidence added

Preserved 3 verified matching call transcripts, dated 2026-08-05 through 2026-10-06. [Call index and coverage](transcripts/meetings/gong/INDEX.md) · [Dated source context and next steps](sources/GONG-CONTEXT.md).

Latest source: [Vinnie Vaswani - 30 mins](transcripts/meetings/gong/4031456031821092924.md), provider date 2026-10-06T09:00:00-07:00.

Gong-generated historical summary: Vinnie from Reducto, along with Tom from WPP, discussed Reducto's capabilities for processing invoices, particularly focusing on achieving high accuracy for diverse, market-specific data to reduce manual intervention and retooling. Tom emphasized the need for a "one-shot success percentage" and a feedback loop for continuous improvement, aiming for 90% accuracy to support WPP's expansion into new markets and integrate Reducto into their new architecture. They agreed on a plan for Reducto to evaluate 2,500 representative invoices from WPP to demonstrate accuracy and discuss pricing, with a goal to complete this before Thanksgiving.

The full transcript is the primary evidence. This historical import does not supersede later emails or updates above, verify seller claims, or establish completion of proposed next steps.
<!-- gong-archive:end -->

<!-- planner-report:2026-10-28-evening -->
## October 28, 2026 — evening planner report (secondary evidence)

The planner reports a legal-timing follow-up was sent and the outcome is waiting on WPP. Original sent mail and any legal response were not independently re-read in this sync. [Preserved report and source excerpts](sources/slack/2026-10-28-evening-planner-report.md). The full recap is archived in shared daily planning; these reports do not replace independently verified account evidence.

<!-- meeting-prep-archive:2026-10-29 -->
## October 29, 2026 — dated meeting preparation preserved

The October 29 preparation packet reports a Monday November 2 noon Eastern meeting with Tom Kelshaw, discusses a claimed new WPP Q3 release, and proposes invoice-review KPI questions. These research and CRM/Calendar claims are attributed to the packet and have not been independently revalidated here. Its public invoice packet is an industry example; the reused Studio draft is reported configuration-verified and extraction-untested, not measured customer performance. [Preserved account section](sources/meeting-prep/2026-10-29-preparation-report.md).

## October 30 — verified Salesforce MEDDPICC and next-step refresh

Read back in Salesforce: 2. Scope, $150,000, Most Likely, close 2026-12-17. Next step: 11/2 noon ET: Vinnie/Tom confirm legal/DDQ/MSA clearance and delivery of 2,500 invoices + ground truth; agree fair Azure comparison, review before Nov 26, initial paid volume, budget owner and procurement plan. Next-step date 2026-11-02 is the planned action date; see evidence for confirmed versus proposed meetings.

All eight MEDDPICC narrative fields and source notes were refreshed; buyer/champion contact lookups remain blank where qualification is unverified. This dated refresh supersedes older current-status statements in this file while preserving their history. [Full updated fields and sources](updates/2026-10-30-medpicc-refresh.md). [Shared forecast handoff](../../shared/salesforce-updates/updates/2026-10-30-medpicc-forecast/forecast.md): Gong submission remains blocked because this session has no Gong write/browser capability.

## November 11, 2026 — morning planner report (secondary evidence)

The completed planner chat reports WPP requested 2,000+ invoices and moved its meeting to November 17 at 12:30 PM ET. Underlying email/calendar evidence was not re-read by this sync; this does not establish delivery or processing completion. [Preserved report and provenance](sources/slack/2026-11-11-morning-planner-report.md).


## November 13, 2026 — user-confirmed legal progress and sponsor meeting

Vinnie confirmed MSA review is complete and a November 17 meeting with Tom. Execution/signature remains unconfirmed. The source forecast discussion reports $150K / Most Likely / December 17 as internal assumptions; technical acceptance and funding remain open. [Evidence and qualifications](sources/2026-11-13-forecast-chat-update.md).

## November 16, 2026 — November 17 call preparation

Calendar verifies Tom Kelshaw's November 17 12:30–1 PM ET call. Customer email verifies 1,900+ invoices supplied, Vinnie's access confirmed and Ryan granted access, and the same schema with per-invoice field applicability. Internal November 16 alignment is to clarify evaluation design and seek 20–50 customer-corrected paired examples before a broad accuracy claim; this is not customer agreement. The 262-invoice viewer discussion is not a verified quality score or proof all files ran. November 13 user-confirmed MSA review completion remains the latest known legal status; signature is not verified. [Actionable call brief](outputs/2026-11-16-nov17-call-prep.md), [original email evidence](sources/email/2026-11-16-invoice-thread-evidence.json), [internal discussion evidence](sources/slack/2026-11-16-evaluation-design-evidence.json).


## November 16, 2026 — forecast call reconciled against Salesforce

Salesforce read verifies WPP Land (`006an00000xHFYiAAO`): $150,000 Amount, Most Likely, 2. Scope, close December 17, 2026. In the November 16 internal forecast call, Vinnie retained WPP in Most Likely and reported MSA review complete (not signature), approximately 2,000 supplied invoices and an internal run on about 260. He identified unconfirmed economic-buyer authority, customer ground truth, success criteria and holiday timing as the gates for the November 17 conversation. The target to finish evaluation before Thanksgiving is a seller planning target, not customer acceptance or a committed December close. The internal run is not an independently validated accuracy result.

[Original transcript excerpt and Salesforce snapshot](sources/2026-11-16-forecast-reconciliation.md).


## November 17, 2026 — morning call readiness

[Live calendar/RSVP refresh and focused call objectives](outputs/2026-11-17-morning-prep-refresh.md). Tom and Vinnie accepted today's 12:30 PM ET call; Ryan is not listed. Evaluation/ground-truth and paid-decision plan remains unchanged. No outreach or source-system change.

## November 17, 2026 — next-call questions refreshed

User explicitly confirmed this chat is the WPP project. The next-call priorities are agreed acceptance criteria, customer-owned corrected reference values, a fair Azure Content Understanding comparison, the initial funded deployment and approver, and a dated decision plan. [Focused questions and source qualifications](outputs/2026-11-17-next-call-questions.md). November 11–12 invoice delivery/schema messages were independently re-read through Attio; they confirm 1,900+ invoices supplied and per-invoice field applicability. The 20–50 calibration batch is an internal proposal, and the 262-file viewer is not certified accuracy. MSA review completion remains seller-reported; execution and economic-buyer authority remain unconfirmed. No new customer answers, evaluation execution, CRM changes or outreach.

## November 17, 2026 — technical walkthrough email saved as draft

At the user's request, an unsent Gmail draft to Shubhodeep Mukherjee, Lokesh Palaparthi and Hemant Singh was created and read back, copying Tom Kelshaw and Ryan Clymer. It says Tom asked Vinnie to arrange the team session and requests availability for a 30-minute walkthrough of setup, invoice results, schema questions and the Azure comparison. [Saved draft text](outputs/2026-11-17-team-walkthrough-email-draft.md) · [Gmail verification receipt](sources/email/2026-11-17-team-walkthrough-gmail-draft.json). No sent message or booked meeting is established; sending and scheduling remain open.


## November 17, 2026 — post-call recap sent, walkthrough still a draft

Gmail independently verifies Vinnie sent the Tom/Ryan recap at 15:22 ET. The technical-walkthrough outreach remains an unsent draft; no meeting is established. No duplicate follow-up created and no email sent by the scheduled check. [Original sent text and verified status](sources/email/2026-11-17-post-call-sent-status.md).


## November 17 — technical-team outreach now sent

Vinnie sent the technical walkthrough request at 16:17:59 ET to Shubhodeep, Lokesh and Hemant, copying Tom and Ryan. The final message asks for **45 minutes**, replacing the draft's 30-minute request. This supersedes earlier unsent-draft status; availability/booking remains unconfirmed. [Verified sent message and original text](sources/email/2026-11-17-technical-walkthrough-sent.md). No duplicate draft or send performed by the scheduled check.


## November 18, 2026 — internal pricing scaffold

[Source-linked first-pass model and approval gates](outputs/2026-11-18-internal-pricing-model.md). The November 17 sent recap promises pricing; targeted email/project checks found no later delivery. Elliot's November 17 pricing experiment offers Regular Extract at $10/1k, Deep v4c only at $20/1k, and other Deep at $40/1k. Billing units and WPP eligibility need confirmation; the evaluated Deep model is not verified as v4c. Conditional extraction-only amounts at 10M billable pages are $100K/$200K/$400K, not annual committed totals or all-in quotes. Confirm period, billable-page conversion, rollout, paid-pilot cap/term, fixed fees and approvals before external use. Lower $6–7/1k requires escalation; no such discount assumed. No outreach or pricing commitment made.

## November 18 — Friday technical kickoff independently verified

Live calendar verifies Friday November 20, 9–9:45 AM EST, titled WPP<>Reducto Eval Kickoff. Vinnie, Ryan and Lokesh are accepted; Shubhodeep and Hemant remain needsAction. Tom is not listed. This confirms the booked time without implying every attendee accepted or the evaluation is technically approved. [Dated calendar evidence](sources/2026-11-18-kickoff-calendar-verification.json). No invite/email/draft changed. Vinnie's reported morning call with Shubhodeep has no separate transcript found; its known scheduling outcome is already reflected in this invitation, so no duplicate recap was fabricated.

November 18, 16:56 UTC RSVP refresh: **Hemant now accepted** Friday's 9–9:45 AM EST kickoff. Shubhodeep remains needsAction; Lokesh, Ryan and Vinnie accepted. This supersedes only Hemant's earlier pending RSVP. [Evidence history](sources/2026-11-18-kickoff-calendar-verification.json). No outreach or meeting change.

## November 18 — Ryan sent viewer access and kickoff preparation

Ryan's 13:02 ET customer-facing email verifies delivery of viewer instructions and a request for market schemas, Azure ground truth/scoring, and Thai/Chinese/Japanese/Korean examples. Shubhodeep must confirm adding wppmedia.com to the existing wpp.com organisation; that change and Lokesh's access are not yet verified. If access is not ready, Ryan offers a shared walkthrough Friday. The 97.6%/98.9% figures are explicitly seller-drafted answer-key results on 26 invoices/credit notes (three runs each); line items remain unscored pending customer ground truth. This resolves the viewer-instructions delivery task, not successful customer access or technical acceptance. [Original email evidence](sources/email/2026-11-18-ryan-viewer-followup.json). No duplicate draft, permission change or send by this workflow.

## November 18, 18:43 EST — Friday preparation refresh

[Friday kickoff prep](outputs/2026-11-18-friday-kickoff-prep.md) reconciles Ryan's customer-facing email with the pending validation work. The 262-document run spans five markets with one setup; the reported percentages concern only 26 unique invoices/credit notes and a seller-drafted answer key, three runs each. Line items remain unscored. No later substantive customer reply, market schemas, Azure reference/scoring data, language samples or domain-addition confirmation was found in the checked mailbox. This does not rule out off-email activity. Friday's 9–9:45 AM EST calendar booking remains confirmed. Proposed meeting agenda and owners/dates to settle are documented, not represented as customer commitments. No outreach or source-system changes.

## November 19, 2026 — Hemant signup reported; viewer access still unverified

A 2:04 a.m. EST signup alert associates `v-hemant.singh@wpp.com` with WPP's existing admin account. This is onboarding progress only: viewer login, result review and technical acceptance are not established. No Shubhodeep approval or implementation confirmation for adding wppmedia.com, or Lokesh access confirmation, was found in checked Gmail/public Slack. Keep Friday's shared-screen fallback and access-verification step. [Evidence and limitations](sources/2026-11-19-hemant-signup-access-check.md); [updated kickoff prep](outputs/2026-11-18-friday-kickoff-prep.md). No outreach or permission changes.


## November 20, 2026 — WPP technical kickoff completed

Shubhodeep, Lokesh, Hemant and Suresh attended with Vinnie and Ryan. WPP will compare the same existing-market invoices and newer Korea/Malaysia samples against Azure as available. Lokesh/Hemant own the initial test inputs; Suresh owns the IDP V4 checklist, Hemant the external Teams channel, and Reducto will configure schemas and gather deployment, support and commercial details. December 11 is the last code-deployment date; third week of December is a safer evaluation target, not a firm decision deadline. Customer validation, input delivery, regional terms, paid scope and approvals remain open. Vinnie sent the recap at 3:59 PM ET; no subsequent customer reply, initial inputs or delivery ETA appeared in the checked mailbox. [Verified sent receipt and dependencies](sources/email/2026-11-20-eval-kickoff-sent.md).

[Verified call outcomes and historical Gmail draft receipt](updates/2026-11-20-eval-kickoff.md) · [Full Granola transcript](transcripts/meetings/granola/2026-11-20-eval-kickoff.md).

<!-- gong-archive-revision:591a87939529ebcd5ee4e9b445781a29eb12bb650693d13ca4407e89c1e6edf8 -->
## November 20, 2026 — Gong archive evidence added

Preserved 4 verified matching call transcripts, dated 2026-08-05 through 2026-11-20. [Call index and coverage](transcripts/meetings/gong/INDEX.md) · [Dated source context and next steps](sources/GONG-CONTEXT.md).

Newly preserved or updated source: [WPP<>Reducto Eval Kickoff](transcripts/meetings/gong/575662177543343852.md), provider date 2026-11-20T06:00:52-08:00.

Gong-generated historical summary: Ryan and Vinnie from Reducto, along with Hemant and Shubhodeep from WPP, discussed a comparative evaluation of Reducto against Azure Content Understanding for WPP’s Intelligent Document Processing system. The parties agreed to conduct a two-to-four-week technical trial using market-specific schemas and datasets, with a goal to finalize the evaluation by the third week of December to inform potential future integration.

The full transcript is the primary evidence. This historical import does not supersede later emails or updates above, verify seller claims, or establish completion of proposed next steps.

Gong reconciliation (November 20): [full kickoff transcript](transcripts/meetings/gong/575662177543343852.md) is a second-provider record of the same Granola meeting above, not an additional kickoff. At 40:22 Shubhodeep corrects the last deployment date to December 11 and describes the third week of December as a safer evaluation window after code freeze. The provider summary incorrectly says this is ahead of the freeze; retain the primary transcript chronology and do not treat the window as a firm purchase deadline. At 45:20–48:33 the IDP V4 checklist, regional processing/data handling, support and commercial questions remain evaluation work; no new technical acceptance or approved commercial terms are established by this import.

## November 20, 2026 — Salesforce MEDPICC refresh verified

Updated 1 Salesforce opportunity record(s) from available dated evidence, with unknowns explicitly identified; the fresh readback matched all planned field values. [Record-specific fields, sources and shared before/after audit](updates/2026-11-20-medpicc-sfdc-refresh.md). This receipt records CRM reconciliation, not new customer acceptance or a new buying commitment.

## November 22, 2026 — sponsor coverage and invoice scoring prep

**Commercial:** Tom’s [November 11 signature](https://mail.google.com/mail/u/0/#all/1a1ce20f268de8f3) listed November 25–27, December 2–3 and December 18–31 out of office. Reconfirm before scheduling. If the technical read lands during the last window, identify who covers the Tom/Matt commercial decision and get a buyer-confirmed checkpoint. The November 17 recap recorded Tom checking with Matt and Finance; the [November 19 follow-up](sources/email/2026-11-19-tom-eval-followup.md) remains an unsent draft. No newer sponsor reply surfaced in scoped mail.

**Technical:** Hemant’s [22-row requirements attachment and covering email](https://mail.google.com/mail/u/0/#all/1a1ce20f268de8f3) call IBAN mandatory in the baseline, flag several fields as market-dependent, and state that not every field applies to every invoice. Before scoring either vendor, have Lokesh and Suresh confirm the current per-market rules and mark each field present/applicable, applicable but missing or unreadable, not applicable, or derived under an approved rule. Score direct values against the same answer key and invoices. Report missing required evidence, unsupported fills and derived or ERP-enriched values separately. The previous SharePoint grant does not establish current access, selected inputs or ground truth; no newer handoff was verified in scoped mail. No benchmark run. See the [paired measurement method](updates/2026-11-21-azure-content-understanding-measurement.md).

## November 23, 2026 — Wednesday sample request sent

[Vinnie sent the follow-up](https://mail.google.com/mail/u/0/#all/1a20a08e84809807) in the technical-walkthrough thread at 3:11 p.m. ET. He asked for initial market schemas and invoice samples by Wednesday, November 25, along with expected outputs and any existing Azure results, so Ryan can configure the comparison before the December 11 code freeze. This supersedes the [earlier draft status](transcripts/codex/6b048d5e-0898-83e9-8872-52bc1e8790d3.md). Wednesday is Reducto’s requested date, not a WPP commitment; delivery and buyer acceptance remain unverified.

## November 23, 2026 — Tom commercial checkpoint canceled

The November 24 10:30 a.m. ET [booking](https://mail.google.com/mail/u/0/#all/1a20a2a5ad246c57) was meant to discuss testing and procurement deliverables if technical fit is validated. Tom’s booking system sent a [cancellation](https://mail.google.com/mail/u/0/#all/1a20a548cd2f22d0) at 4:33 p.m. ET November 23. No reason or replacement was found in the checked correspondence. Keep evaluation inputs on their separate track. Get a new buyer-confirmed checkpoint and named commercial/procurement ownership with Tom, Matt or their delegates; do not interpret cancellation as a lost evaluation.

## November 25, 2026 — open-opportunity MEDDPICC verified

Updated 5 MEDDPICC narrative fields in Salesforce and verified them by read-back. [Field-level receipt and sources](updates/2026-11-25-open-medpicc-sfdc-refresh.md). Qualification gaps remain explicit; no new contract, buyer approval or technical acceptance is inferred.
