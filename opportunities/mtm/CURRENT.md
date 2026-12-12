# MTM — workspace context

<!-- snapshot:start -->
## Snapshot — as of 2026-12-11

- **Status:** active
- **Outcome:** open
- **Stage / forecast:** expansion of an existing customer (won 2025-12-04). Salesforce "MTM | Renewal | Q4 2026" is the CSM's: $40,194, close 2026-12-31, 1. Discovery, forecast Omitted (read 2026-12-09 2:25 PM ET). Not re-staged here
- **Next step:** Renewal: CSM owns it; Vinnie not tracking — MTM's Enterprise response due 2026-12-15 (C-0107; CSM follows up). Transit: on the Dec 11 call Vinnie said he would send the reviewed three-agency (Access, RIPTA, MTS) schema to Amanda McAtee and Aaron Ammon by the afternoon of 2026-12-11 and keep them posted in the Teams channel; not yet seen sent ([Gong transcript](transcripts/meetings/gong/3552135990722174108.md))
- **Last customer touch:** 2026-12-11 — "MTM <> Reducto Connect" transit call with Amanda McAtee and Aaron Ammon ([Gong transcript](transcripts/meetings/gong/3552135990722174108.md)); before that 2026-12-09 "Enterprise Contract and Updated Pricing" call ([transcript](transcripts/meetings/granola/2026-12-09-mtm-reducto-enterprise-contract-and-updated-pricing.md))
- **We owe them:** handed to the CSM 2026-12-09 (C-0106 quote and rate card, C-0109 Deal Desk, C-0108 quiet-account check, C-0016 proposal and the unsent Dec 2 recap, C-0066 transit pipeline, C-0094 driver's-license pipeline, C-0032 Teams channel). Vinnie not tracking
- **They owe us:** an internal discussion and a response on Enterprise, expected 2026-12-15 (C-0107; Katie Germano, Jeff Took, Amanda Roth, Max Kostovetski; no named owner). CSM follows up. Transit: Amanda McAtee to gather form requirements for the other agencies (MTM works with 11), no date
- **People:** Amanda Roth (Dir. Product Mgmt, claims & billing; likely champion, unconfirmed) · Max Kostovetski (sr architect; wants Enterprise controls, security sooner) · Jeff Took (Dir. Procurement) · Katie Germano (Amanda's manager, first call Dec 9; approver not confirmed) · Amanda McAtee + Aaron Ammon (transit) · Sean McNeilly + Steve Preston (credentialing) · Grace Riley (CSM, opp owner) and Shahaf (Reducto) · economic buyer not confirmed
- **MEDDPICC gaps:** economic buyer and amendment signer (2026 paper signed by Heather Pekar), champion unconfirmed, pain not quantified, VPC/security review scope, volumes for transit and credentialing
- **Risks:** MTM says it spent only about $2,500 on usage on top of the $31,500 fee (our own Dec 8 billing read was $393.70 in the contract year; the two are not reconciled) and the commit is $8,694; Enterprise is +$18,500 a year for SSO and RBAC with no stated pain or deadline; today's $31,500 Growth fee is above the $25,000 Growth list; term ends Dec 31 and auto-renews at Growth if MTM does not move; Vinnie deprioritized 2026-12-09; CSM owns the renewal; Vinnie not tracking. Salesforce on this opp is blank and not updated (owned by the CSM)
- **Newest source:** [Dec 11 transit call, Gong transcript](transcripts/meetings/gong/3552135990722174108.md) · [Dec 9 call transcript](transcripts/meetings/granola/2026-12-09-mtm-reducto-enterprise-contract-and-updated-pricing.md) · [Dec 9 call prep with Deal Desk dry runs](outputs/2026-12-09-prep-enterprise-pricing-call.md) · [account brief, Dec 8](account-brief.md)
<!-- snapshot:end -->

## December 11, 2026 (12:30 PM ET call) — transit Connect held

_Granola notes also saved: [note](transcripts/meetings/granola/2026-12-11-mtm-reducto-connect.md). As of 5:45 PM PT no sent schema email to MTM is found in Gmail; tracked as C-0137 (Vinnie)._

[Gong transcript](transcripts/meetings/gong/3552135990722174108.md) (full, imported by the Gong sync at 1:08 PM ET; 11 minutes). Vinnie with Amanda McAtee and Aaron Ammon (MTM transit).
- **Use case:** forms filled out for transit agencies, each with agency-specific questions on top of common fields (name, address, date of birth). MTM works with 11 agencies; more than three will use it, number at launch unknown. The earlier blocker was multi-page applications arriving out of order; question-and-answer extraction mapped into Mobility Direct solves it, per Amanda.
- **Shown:** one schema covering Access Services, RIPTA and MTS forms, including a RIPTA four-by-two checkbox table built as an array. Vinnie recommended adding a classify or split step that routes each form to an agency-specific schema before scaling past three agencies.
- **Agreed:** Vinnie to have the schema reviewed once more and send it by the afternoon, then continue in the Teams channel. Amanda can get the other agencies' requirements. Aaron said adding every agency is not required; MTM can test field mapping on its side. Amanda still has Reducto credentials.
- Vinnie opened by apologizing for the delay and mentioned the Enterprise conversations with procurement; nothing new on the renewal.
- Not established: who on the Reducto side sends the schema (the transit pipeline item C-0066 is assigned to the CSM), volumes, a timeline.

## December 11, 2026 — transit Connect accepted

[Refresh report](updates/dossier/2026-12-11T170700Z.md). Amanda McAtee accepted today's 12:30 PM ET "MTM <> Reducto Connect" (Gmail `1a265fa5abe6c4f9`; calendar shows Aaron Ammon still needsAction). Before the call Vinnie asked Devin in #vibe-coding (9:03 AM PT) to check the "MTM Applications – Org-Routed MD Labels" schema against Amanda's emailed requirements (three orgs with different form questions, e.g. Access and RIPTA); Devin found three gaps (RIPTA healthcare providers 1–3, split first/last name, Access travel options). Amanda's email itself was not found in Gmail by this run, so its date is not recorded here. The call outcome is not yet captured.


## December 10, 2026 — first daily dossier refresh

[Refresh report](updates/dossier/2026-12-10T040500Z.md). The Dec 8 [account brief](account-brief.md) is now the refresh baseline. One open item: the Fri Dec 11, 12:30 PM ET transit "Connect" (created by Vinnie Dec 8, attendees Amanda McAtee and Aaron Ammon, not yet accepted) is still on Vinnie's calendar after C-0066 moved to the CSM. Hold it with Grace, hand it over, or reschedule. Also, Dec 9: MTM IT allow-listed microsoftapps.reducto.ai; Grace sent the remaining Entra steps and asked for the tenant ID (C-0032, CSM).


## December 9, 2026 (after the call) — Debrief with Grace and handoff

[Debrief note](../../internal/meetings/2026-12-09-mtm-small-account-pricing-grace.md) ([Granola](https://notes.granola.ai/d/not_mky5ealkb4x169), 5 minutes; account inferred from timing and figures). Vinnie and Grace agreed to let MTM come back rather than push; SSO/RBAC alone doesn't justify Enterprise, shifting the fee into usage was rejected; if MTM returns, advocate through Deal Desk at renewal. Grace takes over once MTM responds. In DM Grace asked Vinnie to send the materials and info from the call first; Vinnie said he'd send a note from the airport ([DM](https://reductoai.slack.com/archives/D0BD8A10M7S/p1796842583336769)). Not seen sent.

## December 9, 2026 — Vinnie deprioritized MTM

Vinnie deprioritized 2026-12-09; CSM owns renewal; Vinnie not tracking.

## December 9, 2026 (1:30 PM ET call) — Enterprise contract and updated pricing

[Transcript](transcripts/meetings/granola/2026-12-09-mtm-reducto-enterprise-contract-and-updated-pricing.md) (full Granola transcript) · [Gong transcript](transcripts/meetings/gong/747538550128968472.md) (full, imported 2026-12-09 evening; consistent with the facts below, nothing new). Vinnie and Grace Riley with Max Kostovetski, Amanda Roth, Jeff Took and Katie Germano (Amanda's manager, first time on a call).
- **Pricing shown (Vinnie):** Growth today is $31,500 platform fee plus $8,694 commitment at $0.02 per credit ($40,194); Enterprise is $58,694, an $18,500 yearly difference, commitment unchanged. MTM asked whether Enterprise's $50K is a cap; Vinnie said no, platform fee is fixed and usage above the commitment is pay-as-you-go. A credit equals a page; rates are per endpoint (Extract $0.02, Parse $0.01, Split $0.02 per page) and apply to QA, UAT and production. Enterprise adds SSO, role-based access control, unlimited Studio seats and a dedicated Teams support channel; hybrid VPC could be supported later (not offered today).
- **Customer (MTM):** an MTM attendee said they have spent only about $2,500 on usage on top of the $31,500 fee (our Dec 8 billing read was $393.70 for the contract year; not reconciled). SSO and RBAC confirmed as what matters. Max: no set timeline, sooner is better for security, and the security team would want to look at VPC. Katie wants an internal conversation, since this was her first look. Jeff: MSA, SLA, DPA and BAA are in place, so only the order form changes, "very minimal". Katie asked for the quote shown on screen; Vinnie agreed to send it and the rate card. MTM expects to respond early next week.
- **Not said on the call:** an economic buyer, approver or signer; a specific pain beyond wanting SSO and RBAC as use spreads; any competitor; a deadline.
- **Per internal review (Vinnie and Grace, right after the call; internal, not saved):** let MTM come back rather than chase; Grace takes over the account once they respond and the handoff is confirmed; any discount or Enterprise fee waiver would go to Deal Desk, with MTM's usage far below the commit as context; Vinnie to keep Grace honest if MTM goes quiet.
- **Salesforce:** not updated. The opportunity is owned by Grace Riley, not Vinnie, so the skill allows proposals only; the proposed Next Step, MEDDPICC text and call-log Task are in the [auto-log](../../shared/salesforce-updates/auto-log/2026-12.md) as Pending.
- **Commitments (for the Chief of Staff to enter):** Vinnie sends MTM the quote, deck and rate card (due 2026-12-09); MTM responds on Enterprise (expected week of Dec 14); Vinnie pings Grace if MTM has not responded by 2026-12-16; close C-0016's "bring a sourced Enterprise price to the Dec 9 call" part on evidence.

## December 9, 2026 (AM sweep) — deck and pricing sent to Grace

At 10:59 PM Dec 8 Vinnie sent Grace the [renewal deck](https://claude.ai/artifact/YYVNqsrg4qz7dwiauThzvh) in DM with where he landed: renew as is (Growth) $31,500 + $8,694 = $40,194, matching her renewal opp; Enterprise $50,000 + $8,694 = $58,694 (+$18.5K), level-1 approval; commit kept flat because MTM uses ~$1–1.5K/yr, leaving room for transit and credentialing. No reply from Grace by 9:00 AM. [DM Grace](https://reductoai.slack.com/archives/D0BD8A10M7S) (C-0016)

## December 8, 2026 (late evening) — Dec 9 renewal deck built

Six-slide deck in Claude Slides with the Reducto Design System: [deck](https://claude.ai/artifact/YYVNqsrg4qz7dwiauThzvh) · [source copy](outputs/2026-12-09-mtm-renewal-deck-source/). It compares a Growth renewal ($31,500 + $8,694 = $40,194) with Enterprise ($50,000 + $8,694 = $58,694), keeping the commitment and the $0.02/credit rate unchanged, per Vinnie's read in the [Devin thread](https://reductoai.slack.com/archives/C0ACZKZMPUH/p1796237222427849). The feature slides come from the [Pricing Source of Truth](https://www.notion.so/reductoai/Reducto-Pricing-Source-of-Truth-40d4a78a1c878151964cfb123b7a9868) (Notion, unverified, last edited Nov 24): Enterprise adds SSO/SAML, RBAC, dedicated on-call with a custom SLA, custom concurrency, VPC/on-prem options and a custom MSA. The deck marks cost centers, team budgets, audit tools and automated provisioning as "Confirming"; none is verified. Holding $0.02/credit on Enterprise is under the Enterprise R1 list ($12 vs $10 per 1K pages), so it needs Deal Desk approval with the fee. The deck is private and has not been shared with Grace or MTM. (C-0016)

## December 8, 2026 evening — usage run rate vs commit (Devin)

Devin, from Snowflake billing events matched to Metronome, at MTM's $0.02/credit: 7-day run rate $2,139/yr (~144K pages/yr), 30-day $1,743/yr, 90-day $1,029/yr — usage is ramping (~2× the 90-day pace) but far under the $8,694 annual minimum. Contract-year usage (Feb 11–Dec 8) is $393.70, ~4.5% of the commit. Vinnie's read for the renewal: keep the current commit with the Enterprise fee attached. [thread](https://reductoai.slack.com/archives/C0ACZKZMPUH/p1796237222427849) (C-0016)

## December 8, 2026 PM — origin of the $31,500 fee (Devin)

Devin, from the signed Order Form in Salesforce: $31,500 is the old $35,000 Growth platform fee less 10%; the Hosted API minimum was also cut 10% ($9,660 → $8,694) and 10 SE hours waived. MTM needed Growth for the BAA, ZDR, priority support and 15 seats. Signed Feb 10–11, 2026 (Heather Pekar; Mark Terwilliger); run originally by Adit with Myles Hook after a July 2025 trial. Per a June 22 email in Salesforce, the fee was paid through AWS Marketplace. No record explains the 10% discount; Adit or Mark would know. [thread](https://reductoai.slack.com/archives/C0ACZKZMPUH/p1796765527386419?thread_ts=1796237222.427849&cid=C0ACZKZMPUH). Grace said she emailed MTM a product update at 10:47 AM. (C-0016)



## December 8, 2026 (evening) — Dec 9 call prep; contract and price sourced from Deal Desk

[Prep](outputs/2026-12-09-prep-enterprise-pricing-call.md). Deal Desk `lookup_account` (ac_sNyaCs4A7T6) shows the signed 2026 paper: Growth order form with MSA, SLA, DPA and BAA; signed Feb 10–11, 2026; term Jan 1–Dec 31, 2026; auto-renews; platform fee $31,500 (list $35,000) + annual minimum $8,694 = **$40,194, which is the Salesforce renewal amount**. $0.02/credit, 15 seats, monthly in arrears; signer Heather Pekar; contact Myles Hook (no longer at MTM per Dec 2 call). Dry-run quotes (not saved): Growth renewal as is = $40,194, flagged as above the $25,000 Growth list; Enterprise at list = $50,000 + $8,694 = $58,694, level-1 approval. Supersedes the unsourced figures in the [Dec 8 pricing draft](outputs/2026-12-09-pricing-proposal-draft.md). Enterprise features beyond SSO (RBAC, cost centers, budgets, audit) are not verified. (C-0016)

## December 8, 2026 — account context built; MTM sidebar section created

Vinnie asked for an MTM sidebar section and full account context. Created the "MTM" section in the Claude sidebar and registered `mtm` in `migration/accounts.json` and the chat-export aliases so chats and Gong calls file here. Pulled 5 Granola meetings, the Gong call archive, 6 customer email threads and Salesforce into [account-brief.md](account-brief.md), [transcripts/meetings/](transcripts/meetings/) and [sources/email/](sources/email/).

New facts that change the picture:
- MTM has **four** document workloads: live ambulance claims (Amanda Roth), transit/MobilityDirect (Amanda McAtee, Aaron Ammon), credentialing in MTM Link (Sean McNeilly, Steve Preston; 2,000–3,000 driver's licenses/month plus background checks), and a June MTM Link handwritten-forms thread. [Oct 27 notes](transcripts/meetings/granola/2026-10-27-reducto-credentialing-touchbase.md)
- **Transit is stalled on Reducto's side.** Amanda McAtee sent the field spec Oct 23; Vinnie promised the pipeline by Oct 26–27, apologized Nov 13, then offered Friday Dec 4. No meeting or pipeline since; she followed up Nov 2, Nov 13, Nov 30. [thread](sources/email/2026-08-18-mtm-connect-transit-amanda-mcatee.md) (C-0066)
- Joseph's Aug 17 internal read: lifetime invoiced ~$33K, annual minimum $31K, older plan at 2¢/credit — an AI summary, to confirm with Grace. Grace's renewal opp is $40,194. [notes](transcripts/meetings/granola/2026-08-17-vinnie-joseph-sync-on-mtm.md)
- The Dec 2 recap to Jeff Took is confirmed still unsent (Gmail drafts, Dec 8). Grace sent MTM the December product update the same day.
- Salesforce: original win 2025-12-04 (Adit, $0 recorded); renewal opp has no Next Step and forecast Omitted.

## December 8, 2026 — pricing proposal drafted; price still unapproved

[Draft](outputs/2026-12-09-pricing-proposal-draft.md) for the Wed Dec 9, 1:30–2:00 PM ET call. Not approved and not sent. Structure is a platform fee plus a 12-month cross-endpoint credit pool. The year-1 working figure is Grace's Salesforce amount, $40,194, and it needs Deal Desk / Grace sign-off. [Chat record](transcripts/grok/2026-12-08-pricing-proposal-draft.md). (C-0016)

## December 7, 2026 — folder opened for the Wednesday pricing call

No MTM folder existed. Wednesday Dec 9, 1:30–2:00 PM ET, with Amanda Roth, Max Kostovetski, Jeff Took (procurement), Grace and Shahaf. Usage given for that prep: 5,064 pages in October, 6,966 in November, 16,520 year to date, 53% Extract / 44% Parse. BAA is signed. Asks on the call: SSO/Entra ID, RBAC, cost centers, budgets and audit. The Enterprise price is not sourced. The Dec 2 recap draft to Jeff Took is unsent. (C-0016)

<!-- gong-archive-revision:b5d0e89938b2da448022b526df05a5f3d601ec5e00b30e2d2bc47e2298da12dd -->
## December 9, 2026 — Gong archive evidence added

Preserved 5 verified matching call transcripts, dated 2026-06-11 through 2026-12-09. [Call index and coverage](transcripts/meetings/gong/INDEX.md) · [Dated source context and next steps](sources/GONG-CONTEXT.md).

Newly preserved or updated source: [MTM<>Reducto Enterprise Contract and Updated Pricing](transcripts/meetings/gong/747538550128968472.md), provider date 2026-12-09T10:30:35-08:00.

Gong-generated historical summary: Grace and Vinnie from Reducto, along with Jeffrey, Katie and Max from MTM, discussed transitioning MTM to an enterprise plan featuring SSO and RBAC. Vinnie proposed an updated order form increasing the annual platform fee to $50,000, and the parties agreed to follow up early next week after the MTM team conducts an internal review of the proposal and rate card details.

The full transcript is the primary evidence. This historical import does not supersede later emails or updates above, verify seller claims, or establish completion of proposed next steps.

<!-- gong-archive-revision:4683622a2848fc010b9d06d66eae54b28771d0de4febc1190713de13a2c013ae -->
## December 11, 2026 — Gong archive evidence added

Preserved 6 verified matching call transcripts, dated 2026-06-11 through 2026-12-11. [Call index and coverage](transcripts/meetings/gong/INDEX.md) · [Dated source context and next steps](sources/GONG-CONTEXT.md).

Newly preserved or updated source: [MTM <> Reducto Connect](transcripts/meetings/gong/3552135990722174108.md), provider date 2026-12-11T09:29:50-08:00.

Gong-generated historical summary: Vinnie from Reducto, along with Amanda and Aaron from MTM, discussed scaling their document extraction process to accommodate 11 agencies. Vinnie recommended implementing a classification endpoint to improve efficiency, and he committed to delivering the current build for testing by the afternoon. The parties agreed to utilize a Microsoft Teams channel to facilitate ongoing support and future schema development.

The full transcript is the primary evidence. This historical import does not supersede later emails or updates above, verify seller claims, or establish completion of proposed next steps.
