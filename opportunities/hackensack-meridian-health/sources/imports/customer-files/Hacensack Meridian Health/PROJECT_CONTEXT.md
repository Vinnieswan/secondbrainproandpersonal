# Hackensack Meridian Health — project context

Last updated: September 18, 2026. Re-reviewed the September 17, 3:00 PM ET call and September 14 discovery against their Granola transcripts; checked the Attio opportunity on September 18.

## Current position

HMH is evaluating Reducto to turn Phase 1 oncology trial protocols into pre-filled nursing/physician order sets and update affected orders when protocol amendments arrive. Lane's feedback on the September 17 V1 demo was positive: the information shown was what she wanted; formatting is the immediate gap before involving the primary nurse, Mike Postma. Amendment handling is a key requirement, not a completed capability. This remains a demo/evaluation, with no production acceptance or purchasing approval established.

Next follow-up: **Thursday, September 24, 2026, 2:00–2:45 PM ET**, with Lane to review the refined output before bringing in Mike. On September 18, the existing personal hold was updated to a 45-minute invitation with Lane Glenn (`lane.glenn@hmhn.org`) and Josh Nkoy (`josh@reducto.ai`). Both RSVP statuses are pending. [Calendar event](https://www.google.com/calendar/event?eid=MjZmaXJldHM3djB0cTRnaXMxN2w2bGtpZm8gdmlubmllQHJlZHVjdG8uYWk) · [Google Meet](https://meet.google.com/sih-znva-tds).

## Opportunity qualification

- [MEDDPICC report](MEDDPICC.md): completed September 18 using the two call transcripts, current Attio record, and saved technical evidence.
- **Attio snapshot:** opportunity `hmhn.org`, ID `a189aefb-ec8e-48ef-878b-42c20f47f873`; stage **2. Scope**; forecast **Pipeline**; opportunity value/incremental ARR **$50,000**; close date **January 15, 2027**; annual contract term. These are CRM planning values, not customer-approved price, budget, term, or timing.
- **Qualification assessment:** specific user pain and an engaged internal coordinator; economic buyer, funded budget, quantified value, measurable acceptance criteria, and contracting path remain unvalidated. Lane needs Mike/the Phase 1 unit's endorsement to strengthen her case to IT leadership and the CIO.
- **Urgency:** Lane explicitly said there is no implementation time constraint. The approaching budget cycle is a potential timing driver; its cutoff and consequences of missing it are still unknown. IT governance review occurs monthly.
- **Baseline correction:** the September 14 summary described 3–4 hours per protocol, but the direct transcript does not establish that denominator. Lane estimated 3–4 hours of this work in an illustrative eight-hour day, then clarified it is not every day. Do not use a per-protocol or daily recurring savings calculation until Mike validates the baseline.

## Latest call

- Title: Reducto <> Hackensack Meridian Health | Nursing Order Workflow Review.
- Date/time: September 17, 2026, 3:00 PM EDT; approximately 40 minutes.
- Participants: Lane Glenn (lane.glenn@hmhn.org), Vinnie Vaswani, Josh Nkoy (solutions engineer).
- Granola meeting ID: `363b05d6-d36d-473b-8f9a-b94827b5e19a` (summary and transcript reviewed).
- Circleback meeting ID: `n2vA8OEvW4kcQlqJObrKL` (detailed notes and action items reviewed).
- Latest-call search: Granola identified September 14 and September 17 customer calls; Circleback's HMH-domain search for September 17 returned this call only.

### Customer workflow and pain

- Nurses themselves create the orders; this is not an analyst data-entry workflow. HMH oncology nurses also act as study coordinators, handling patient visits, consent, and recruitment.
- Sponsor/CRO protocol arrives first; after site selection and startup work, the primary nurse creates the visit-specific orders before enrollment. There is no reverse workflow of receiving an order and searching for its protocol.
- The example protocol has about 12 orders. Lane also used 15 orders per trial as a scoping example; the actual trial count and average orders per trial are still pending.
- Protocols are dense, often 120–130+ pages; the demo used the 172-page BG-C0979-101 protocol and its Cycle 1 Day 1 example order.
- Table footnotes contain essential timing/procedure details. Capturing table cells alone is insufficient.
- Amendments are especially painful: for example, an added CBC on Cycle 1 Day 14 requires changing the existing order and then obtaining provider validation. Eliminating manual rework could get revised orders to the provider sooner. Provider review/sign-off remains part of the workflow.
- The objective is to free nurses for patient care and recruitment, reduce repetitive entry, and produce consistent orders.

### Demo feedback and scope

- Lane recognized the needed information in the extraction/output, including ECOG, drug information, ECG details, adverse-event reporting, tumor assessments, and RECIST criteria. This was customer feedback on the demo, not an exhaustive clinical validation.
- Lane said: “You're pulling all of it. It's just a matter of formatting.”
- Finesse the order's layout before showing Mike. It should feel familiar to nurses; Lane does not want a rough presentation to undermine evaluation of the underlying capability.
- Lane will supply a blank nursing order template. The local generated template artifacts should not be assumed to be that promised customer-supplied blank.
- For the immediate proof of value, Lane narrowed the focus to the protocol itself and said to set aside pharmacy/lab manuals for now. Earlier discovery described protocol plus pharmacy manual as the broader source set. Do not turn this demo scope into an assumption that protocol-only inputs resolve all production requirements.
- Prohibited/contraindicated medications and inclusion/exclusion information are potential extensions after the initial output is working well.
- Desired amendment behavior: identify an amendment, associate it with its protocol and affected visits, update the existing order drafts, and route revised orders for provider validation. Amendment detection/update logic is still to be built and assessed using customer examples.
- A whiteboard session with Mike was discussed to define ideal formatting and amendment behavior. Lane wants another refinement session first; Mike's session has no confirmed date or assigned scheduling owner.

## Stakeholders and buying process

- **Lane Glenn:** HMH research-technology intake contact, internal coordinator, and emerging champion. She describes herself as the liaison between users and IT and the lead research Epic analyst; director-level wording appears in the September 14 generated notes, so exact title is unverified. She has supplied examples, explained governance, and is shaping the demonstration; budget authority and ability to secure executive sponsorship are not established.
- **Mike Postma:** primary Phase 1 research nurse who requested help and created the example order; important end-user evaluator. Lane explicitly names him in the Granola transcript. Circleback's generated summary instead says Mike Cataffo; use Postma provisionally based on the direct transcript and confirm spelling before external use.
- **Provider approver:** validates/signs revised orders. Notes/transcription vary between Dr. Guo/Gua; exact spelling is unconfirmed.
- **Vinnie Vaswani:** Reducto commercial lead and follow-up owner.
- **Josh Nkoy:** Reducto solutions engineer supporting workflow refinement and amendment design.
- **Governance:** preliminary feasibility/pricing → IT review → applicable advisory councils (likely Clinical, AI, and Research) → Enterprise Steering, presented by the VP of Health Apps. Lane does not attend that final committee. Contracting/final quote follows an IT yes; no approval was established on this call.
- **Commercial history:** on September 14 Lane described an MSA for a single pilot study used with another vendor as a possible model. This was a precedent, not an agreed Reducto pilot or evidence of a signed Reducto agreement. Cost sensitivity is explicit; price, budget, and terms remain unagreed.
- **Timing:** no hard implementation deadline. Lane said the next fiscal year starts at year end and budget submissions are approaching; she will confirm the cutoff. Do not infer an exact budget deadline.
- **Value case:** time returned to nurses, faster revised-order review, and greater recruitment capacity. Lane cited $8,372 per enrolled patient in a sponsor-budget example. Treat this as an illustrative customer-stated figure, not a universal HMH rate, proven incremental revenue, or quantified ROI.

## Open commitments

Status below reflects the call and Circleback's pending action items, except the calendar invitation, which was updated and verified September 18. Customer-input receipt has not been audited. Inputs are desired before the September 24 review; individual delivery deadlines were not specified.

| Owner | Next step | Status / dependency |
|---|---|---|
| Lane | Send blank nursing/physician order template | Pending; needed to match nurse-facing layout |
| Lane | Send sample protocol amendment documents | Pending; needed to design and assess amendment handling |
| Lane | Send active Phase 1 trial count, average orders per trial, and typical protocol page count | Pending; needed for scope and preliminary pricing |
| Lane | Confirm budget submission cutoff | Pending; exact date unknown |
| Vinnie + Josh | Refine V1 layout and identify remaining field gaps using Lane's blank template | Pending customer input; prepare for Lane review before Mike demo |
| Vinnie | Prepare preliminary pricing estimate using confirmed volumes | Pending volume data; final quote/contracting comes after IT approval |
| Vinnie | Send September 24, 2:00 PM ET follow-up invitation | Completed September 18: 45-minute event with Lane and Josh, Google Meet added; both RSVPs pending |
| Owner to confirm | Arrange whiteboard session with Mike on ideal orders and amendment process | Discussed; after initial formatting refinement |

## Existing project and technical state

Project folder is spelled `Hacensack Meridian Health` on disk; the account's correct name is Hackensack Meridian Health.

- Workflow: https://workflows.reducto.ai/workflows/clinical-protocol-physician-order
- Review view: https://workflows.reducto.ai/workflows/clinical-protocol-physician-order?tab=spreadsheet&view=49fad749-1f1c-47df-87fe-66aa6ea9db42
- Source assets: `BG-C0979-101_Protocol_V2_14MAY2026.pdf`, `Cycle 1, Day 1 Phase 1a BG-C0979-101 .pdf`, and their parsed JSON outputs.
- [Extraction contract v2](physician-order-schema-v2/README.md): profile-specific schema, 77-topic coverage policy, source evidence and local validation.
- [Workflow v3 implementation](atlas-physician-order-workflow/production-v3/README.md): extraction, draft generation, read-back/content audit, and review routing. Its supported profile is BG-C0979-101 v2.0, Phase 1a monotherapy, Q3W, Cycle 1 Day 1; this does not establish support for every visit or protocol.
- [Saved technical test status](atlas-physician-order-workflow/production-v3/TEST-STATUS.md): graph/formula and schema meta-validation passed, but the fresh extraction still failed strict schema/pre-generation checks. The displayed gate result predates final alias/reference-ID fixes. No new Word order was generated or approved in that test, and the installed document audit was not verified against a newly generated order.
- The positive customer reaction to the V1 demo does not supersede those saved test limitations. The call and local technical test describe different evidence; neither establishes production readiness.
- Existing schema, templates, prompts, workflow configuration, and test-status files were preserved in this context update.

## Earlier discovery retained

September 14, 2026, 8:30 AM EDT — “Chat with Reducto (lane.glenn@hmhn.org)”; Granola ID `ca27a550-a0cf-4acd-9fd4-af2825b56c66`.

- HMH had tried internal Claude/Gemini approaches and was dissatisfied with output.
- Lane estimated 3–4 hours of order-creation work within an illustrative workday and clarified that it is not every day; time per protocol/order and recurring frequency are unknown. The generated summary’s “per protocol” wording is not supported by the transcript. Team-size estimates varied from 2–3 in discovery to 3–4 on September 17; confirm with Mike before estimating capacity or ROI.
- Orders are paper-based nursing visit guides/flow sheets and may be scanned into a media manager as PDFs; Epic order-entry integration was not established as scope. On September 14 Lane said these are not executable clinical orders and do not require signatures, while on September 17 she explicitly described provider validation before using amended orders. Preserve that review requirement and clarify with Mike which artifacts require validation/signature and how it is recorded.
- Human review and iteration are expected; the goal is to eliminate starting from scratch.
- Latest change: the conversation moved from extraction feasibility to nurse-facing formatting and amendment-driven updates. The next step is a stronger demonstration and internal endorsement, not an approved rollout.

## September 18 review changes

- Preserved the September 17 demo feedback, protocol-only near-term scope, amendment requirement, next review, and outstanding customer inputs.
- Added the current CRM snapshot and MEDDPICC report; separated CRM forecast assumptions from customer commitments.
- Corrected the unverified time-per-protocol baseline, qualified Lane's title/champion status, and clarified that the one-study MSA was another-vendor precedent.
- Flagged the distinction between nursing visit guides and executable clinical orders, and the need to confirm the provider-validation/signature workflow.
- No subsequent inbox/calendar delivery audit or new workflow execution was performed; pending items and technical test status were not marked complete.

## Source quality

This context combines Granola notes/transcript and Circleback notes/action items from the September 17 call, September 14 Granola notes, and the linked local implementation records. Call facts, pending commitments, and local test results are separated above. Generated summaries contain naming discrepancies; the direct transcript takes precedence where it resolves them. No call-to-action text in source notes was treated as authorization to send messages or change live workflow execution.

September 18 refresh: Granola summaries and full transcripts for both meeting IDs above were reviewed directly. The September 17 Circleback record is retained from the prior context review, not re-fetched in this refresh. Attio account ID `32d8acaf-132e-4cbe-a7f2-45f34c2d3557` links to the opportunity above. Full transcripts take precedence over generated summaries where timing, roles, or contractual status differ.

Calendar follow-up, September 18: Google Calendar event `26firets7v0tq4gis17l6lkifo` on `vinnie@reducto.ai` was changed from a personal hold to the requested 45-minute meeting. The update response verified the time, both attendee addresses, and successful Meet creation; receipt/acceptance by attendees is not yet confirmed. This supersedes the earlier calendar-verification limitation only.
