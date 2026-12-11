# Mercor current context

<!-- snapshot:start -->
## Snapshot — as of 2026-12-11

- **Status:** active
- **Outcome:** won 2026-12-04 — $1.5M hosted renewal recommit (Chris and Kuai aligned combined usage at $1.5M, Nov 22); signed Dec 3 by CFO Kevin Shiau; Closed Won Dec 4 per #sales-wins (owner Grace Riley)
- **Stage / forecast:** renewal Closed Won $1.5M ARR, not net new (Dec 3 readback showed −$276,297 Net New ARR) · $250K VPC order form executed Dec 2 · Q1 expansion opp owned by Joe Orlich since Nov 30 · nothing in Vinnie's Q4/Q1 forecast
- **Next step:** none dated for Vinnie (he confirmed Dec 8, 10:42 AM ET that the open Mercor items are done). Engineering holds **Fri Dec 11, 10 AM–3 PM PT** for the on-prem onsite at Mercor (Raunak, Erica, Lijie, Joe, Alex; Vinnie not on it); Mercor's acceptance not seen (internal Slack, Dec 9)
- **Last customer touch:** 2026-12-07 — Vinnie sent Melissa the order form PDF in Slack Connect, 11:38 PM ET ([message](https://reductoai.slack.com/archives/C0CHFH2399S/p1796704737085719))
- **We owe them:** nothing on the tracked list. Vinnie confirmed Dec 8, 10:42 AM ET that the open Mercor items are done, including the signed copy to Melissa
- **They owe us:** nothing on the tracked list (C-0059 closed on the same confirmation). Their AWS account ID for ECR access is still unnamed in the Dec 8 refresh and is not a reminder item
- **People:** Joe Orlich is the new Reducto CSM (Grace, Dec 8) · Chris Setian (EM, Studio platform; renewal sponsor) · Kevin Shiau (CFO, signer) · Melissa Chin (procurement) · Kuai Yu (data acquisition eng lead, VPC buyer) · Drew Kringel (technical evaluator) · Keya Varia (data partnership)
- **MEDDPICC gaps:** expansion economic buyer, use cases and metrics not mapped. Dec 7 split: Arth owns the data-acquisition track (Kwai; PII today, anonymization next), Vinnie + Joe own the platform track (Chris, Satyan). Those follow-ups are not open reminders
- **Risks:** Parse R-1 rate mismatch ($4.25 in signed table vs $4 agreed) unresolved; VPC usage pooling toward the $1.5M commit is intended (Henry, Dec 9) but finance flags page 1 says "no minimum" and two Metronome contracts make tracking hard; known detractor from the past runaway-usage incident; Dec 7 on-prem kickoff not verified held; on-prem trails hosted on construction sheets (e.g. 0.810 vs 0.927 F1@0.5 on one sheet, mostly DeepSeek vs Terra; Dec 9 benchmark); OCR v4 and Parse Pro are not yet available on-prem (API work under way) and the on-prem R-1 fallback design has no owner; the in-house-only API path (no Luna Decisions/GCV) and Atlas on-prem are not ready, and the Mercor OCR image runs without TensorRT (about 4 vs 10 processes per GPU, bot answer), so v1 scope should be set before the onsite
- **Newest source:** internal Slack #internal-mercor / #team-fde-infra, Dec 10 (H100-only onsite plan; [refresh report](updates/dossier/2026-12-11T170700Z.md)) · earlier: [Dec 9 evidence](sources/slack/2026-12-09-onsite-finance-benchmark.md)
<!-- snapshot:end -->

## December 11, 2026 — on-prem onsite plan (internal)

[Refresh report](updates/dossier/2026-12-11T170700Z.md). Internal Slack, Dec 10 (Vinnie not on the onsite): Mercor's Applied Compute gives Reducto **H100s only**, so engineering rebuilt R-1, OCR v4 and the decider images for H100 FP8 and pushed them to ECR. Alex Quach's plan for the Dec 11 onsite is "get something working": use Mercor's own OpenAI-compatible DeepSeek and Luna through their LLM gateway instead of the Perplexity decider, and ship cost-optimized versions later. Lijie shared a "Reducto <> Mercor On-Prem Questions Answered" doc; Margaret flagged two items before it goes to Mercor: exact image digests (Q6) and legal confirmation of the third-party GPU hosting addendum (Q7, licensing). This partly settles the v1-scope risk in the snapshot; the licensing language is a new open item for the CSM/engineering side, not a Vinnie commitment.


## December 10, 2026 — daily refresh: onsite Fri Dec 11, commit pooling confirmed, on-prem benchmark

[Refresh report](updates/dossier/2026-12-10T040500Z.md) · [evidence](sources/slack/2026-12-09-onsite-finance-benchmark.md). Internal Slack, Dec 9: engineering blocked Fri Dec 11, 10 AM–3 PM PT for a Mercor office visit (Raunak, Erica, Lijie, Joe, Alex); Mercor is already testing the preinstaller in its AWS account; a deployment checklist and infra PR were created. Finance (Mark Terwilliger) asked whether VPC usage should count toward the $1.5M hosted commit, since page 1 of the VPC order form says no minimum; Henry confirmed pooling is intended and put hosted at roughly $1.4M of usage. A 7-page benchmark shows on-prem trailing hosted on construction sheets, mostly from DeepSeek vs Terra. Mercor separately offered Reducto ~500 handwritten training pages at ~$0.75/page. Nothing for Vinnie to send.


## December 9, 2026 — daily refresh: onsite proposed, on-prem gaps flagged

[Refresh report](updates/dossier/2026-12-09T141500Z.md) · [evidence](sources/slack/2026-12-08-onprem-package-and-onsite.md). Internal Slack on Dec 8: engineering found Thu Dec 10 / Fri Dec 11 (PT) windows for an onsite at Mercor and is sending Mercor's infra contact the package first; Prometheus is being stripped because Mercor uses Datadog; a Mercor-tagged OCR v4 1129b image was pushed. Flagged gaps: no in-house-only API path yet (Luna Decisions/GCV), Atlas not ready on-prem, and the OCR image runs without TensorRT (bot answer: about 4 processes per GPU vs about 10 in prod). Grace named Joe the new CSM; Drew Kringel created a self-serve account. Onsite not confirmed with Mercor; nothing for Vinnie to send.

## December 8, 2026 — Vinnie closed the open Mercor reminders

Vinnie confirmed in chat at 10:42 AM ET that he already sent Melissa the signed renewal copy and that all open Mercor items are done. Closed on that confirmation: C-0089, C-0078, C-0074, C-0073, C-0072, C-0059, C-0041, C-0010 and C-0090. He asked not to be reminded about them.

## December 8, 2026 — daily refresh: on-prem build progress

[Refresh report](updates/dossier/2026-12-08T150500Z.md) · [evidence](sources/slack/2026-12-07-onprem-build-progress.md). Internal Slack on Dec 7 evening shows the $250K VPC build moving: R-1, OCR v4 and DeepSeek images are in Reducto's ECR with handoff guides, and a full on-prem cluster test passed on a Reducto AWS test account. Still open: Mercor's AWS account ID (needed to grant ECR access), API work to run OCR v4 and Parse Pro on-prem, and an owner for the on-prem R-1 fallback design. None of this is a customer message; whether the Dec 7 kickoff was held is still unverified. Separately, a DocuSign "Completed" notice for a Mercor order form (Gmail `1a253f17c0de1841`) arrived at 11:37 PM ET, one minute before Vinnie sent Melissa the same-named PDF, which supports the C-0089 closure; which form it is was not checked.


## December 8, 2026 AM — order form sent to Melissa (Slack)

- Vinnie posted "Mercor.io Corporation - Reducto Order Form.pdf" to Melissa in the Slack Connect group DM on Dec 7, 11:38 PM ET. C-0089 closed (file not opened; executed status inferred from the name). [message](https://reductoai.slack.com/archives/C0CHFH2399S/p1796704737085719)


## December 7, 2026 evening — internal handoff: two tracks; Melissa asks for the executed contract

[Meeting note](../../internal/meetings/2026-12-07-mercor-handoff.md) · [Granola](https://notes.granola.ai/d/not_hn2nm1fd9epozb). Erin, Joe, Arth and Vinnie split Mercor growth into two tracks. Arth keeps the data-acquisition team (Kwai, main technical buyer): today PII recognition only, with more volume and document anonymization as the growth paths; eng may visit Mercor in person this week after the VPC deployment. Vinnie and Joe take the platform track with Chris (Satyan also named) and will follow up this week (C-0074). Arth loops them in on new data-team openings (C-0090). Internal plan, not customer-confirmed.

In Slack Connect, Melissa Chin asked Joe for a copy of the executed contract; Joe said he's getting a signed copy ([thread](https://reductoai.slack.com/archives/C0CHFH2399S/p1796688606597909?thread_ts=1796679398.551209&cid=C0CHFH2399S)) and asked Vinnie for it, and Vinnie said he'd get it to him ([DM](https://reductoai.slack.com/archives/D0CBAE5J04W/p1796684952964299)). Not seen sent (C-0089). Also in #internal-mercor, Jean asked for custom ocr-v4 and r-1 images for Mercor's Baseten deployment. Source: daily capture 9:30 PM sweep.


## December 7, 2026 refresh — renewal Closed Won in SFDC; on-prem kickoff set by Mercor

[Refresh report](updates/dossier/2026-12-07T141000Z.md) · [Slack evidence](sources/slack/2026-12-04-onprem-kickoff-and-closed-won.md). A Dec 4 4:52 p.m. ET #sales-wins post shows Grace's hosted renewal Closed Won at $1.5M ARR, resolving the stage mismatch below (Salesforce not read directly; still not net new). Mercor's Drew Kringel pushed to start the $250K VPC on-prem deployment; Arth looped in Raunak (CTO, leading; Sid OOO this week) and Mercor proposed a Monday Dec 7 11–11:30 kickoff (time zone unstated). Mercor added Karteek Paladugu and asked for preferred-approach docs first. Raunak's proposed model: Reducto manages the deployment inside Mercor's infra with scoped credentials (e.g., a sub-AWS account). A Sales→CS handoff (AE Arth, CSM Joe) is open, with its review booked Dec 7 10:45 a.m. PT; it asks how VPC consumption ties to the hosted renewal pool. Kuai Yu may be the "Kwai" in the planning note (unverified).

## December 4, 2026 — internal account planning (Vinnie, Joe, Grace)

[Meeting note](../../internal/meetings/2026-12-04-mercor-account-planning.md) · [Granola](https://notes.granola.ai/d/not_j1wasyx6mekz03). Post-renewal expansion plan: build use-case and team hypotheses (with Adit and Arth), validate with Chris, and multithread to Kwai (head of data acquisition engineering). Chirag Mahapatra (head of applied AI) is an influence contact via Adit. Joe will request a partnership meeting with Chris next week (Chris OOO); Vinnie plans an in-person sync with Arth in SF next week. R1 Mini plus router is the proposed cost-reduction angle. No hard usage caps exist; spike alerts are alert-only. These are internal hypotheses, not customer-confirmed facts.

## December 3, 2026 evening ET — $1.5M hosted renewal fully executed

**Executed:** [DocuSign completion and signed form](https://mail.google.com/mail/u/0/#all/1a23ebc7800e8c58) at 8:47 p.m. ET, signed by Kevin Shiau and Ibrahim Cisse. [Round 2 Level 2 approval](https://reductoai.slack.com/archives/C0B8QJ7796D/p1796347752639969) preceded [signature routing](https://reductoai.slack.com/archives/C0B8QJ7796D/p1796348484397779). No further routing or buyer nudge is due. Separate $250K VPC expansion is already Closed Won and is not this renewal.

**Signed economics supersede draft:** $1.5M annual minimum usage; 25% ($375K) quarterly advance before true-ups/prepaid credits, Net 30; 12 months from last signature, renewal in writing. Signed Pricing Table lists Parse R-1 $4.25 per 1,000 pages; §3 says then-current list rates after annual overage, unlike the preview's fixed $4 per 1,000. Ask Grace and Ibrahim to reconcile the difference internally with Mark before rate configuration or customer communication. The live paper is the source for this distinction, not the old draft.

**Open handoff:** [Deal Desk assigned Mark](https://reductoai.slack.com/archives/C0B8QJ7796D/p1796348890982819) Metronome contract/rates, Stripe invoice and no-train; completion not verified. At readback around 9:42 p.m. ET, [Grace's SFDC hosted renewal](https://reducto.lightning.force.com/lightning/r/Opportunity/006an00000xHFYGAA4/view) still shows Technical & Business Validation / Most Likely, $1.5M amount, –$276,297 Net New ARR, Dec 4 close and a September next step. Surface executed-vs-CRM mismatch, don't count $1.5M as net new, and leave entry/forecast policy to Grace and Finance. No CRM or billing change.

## December 3, 2026 — hosted renewal signer named; revised approval and routing still unverified

At 6:33 p.m. ET [Melissa Chin named Kevin Shiau](https://reductoai.slack.com/archives/C0CHFH2399S/p1796340811617659) as signer for the $1.5M hosted order form and asked that Procurement be copied. Kevin is CFO, `kevinshiau@mercor.com`; copy `procurement@mercor.com`. Melissa had given him a heads-up. [Joe confirmed](https://reductoai.slack.com/archives/C0CHFH2399S/p1796340636962499) this is the remaining form after the MSA and the separate $250K order form. Do not count the expansion/VPC execution as this renewal’s signature.

**Next:** Grace/Deal Desk should confirm fresh Level 2 approval applies to the exact revised buyer copy of Q-261123-A3UC. The [Round 2 preview](https://reductoai.slack.com/archives/C0B8QJ7796D/p1795549473884029) notes the amendment clears prior approval. Confirm quarterly advance and agreed overage ($4 per 1,000 pages for Parse-R; other products at table rates); if cleared, route through normal workflow and record the receipt. Scoped Slack/Gmail did not verify a newer approval or envelope. Do not resend earlier paper or nudge Melissa for a signer again. No routing, signature, CRM update, or change to service continuity performed.

## December 3, 2026 — daily refresh: VPC paper confirmed in register; hosted quote still round 1

The Deal Desk contract register (read-only, as of 14:36 UTC) shows a signed Mercor.io Corporation MSA dated 2026-12-02 plus an order form. The order form has a $250K platform fee, $0 usage commit, a 2026-12-02 to 2027-12-02 term and no auto-renew. This independently corroborates Ibrahim's execution report. Q-261123-A3UC is still round 1, "Approved · AE's next step", on the Nov 23 paper (annual advance, list overage, case study). It has no signer email, no envelope and no linked opportunity. The 4th reminder went out Dec 2. The revised Round 2 form was therefore never submitted or approved. The existing hosted form (to 2026-12-04, $29,750 paper commit) is registered as auto-renewing, and its Nov 4 cancel deadline has passed. The effect of a late recommit is unverified. [Report](updates/dossier/2026-12-03T152600Z.md) · [evidence](sources/deal-desk/2026-12-03-dealdesk-readonly-check.json).

## December 3, 2026 — VPC execution reported; hosted paper separate

[Ibrahim reported](https://reductoai.slack.com/archives/C0C6FRF1G4B/p1796262521804899) at 01:48 UTC that the MSA and VPC order form are fully executed; no independent envelope inspection. That does not resolve approval or signature of the separate hosted $1.5M paper Q-261123-A3UC below. [Joe told Mercor](https://reductoai.slack.com/archives/C0936UZS21M/p1796239250880509) it is exempt from the December 7 default-model migration: legacy Parse stays at current pricing for Parse, Extract and Split until the team confirms transition timing. No runtime change or new outreach verified.

## December 3, 2026 — buyer copy matches Round 2 preview, not original approval

Read the [Nov 24 customer DOCX](https://reductoai.slack.com/archives/C0CHFH2399S/p1795563476887769), [Round 2 preview](https://reductoai.slack.com/archives/C0B8QJ7796D/p1795549473884029) and [original approval record](https://reductoai.slack.com/archives/C0B8QJ7796D/p1795463736114549). The customer DOCX and Round 2 DOCX are byte-identical. The Nov 23 submitted DOCX differs: annual advance, list-rate overage and case-study clause, versus quarterly advance, $4.00/1,000 Parse-R overage and no case-study clause in the buyer copy. The later reminder references the original approval, and approval of the revised form was not verified. Melissa confirmed submission, not approval or signer; [Vinnie followed up Dec 2 at 8:56 p.m. ET](https://reductoai.slack.com/archives/C0CHFH2399S/p1796262999695269). Next: verify the exact revised approval and overage terms internally before routing; do not duplicate the nudge. Keep hosted recommit separate from VPC, data purchasing and expansion.

## November 30, 2026 — expansion transferred to Joe Orlich

At Vinnie's explicit request, changed only OwnerId on Mercor | Expansion | Q1 2027 (006an000011MTP5AAO) from Vinnie Vaswani (005fn000007yK7DAAU) to active Salesforce user Joe Orlich (005fn000008U6L7AAK; joe@reducto.ai). Fresh SOQL readback verified Joe as owner, $250,000 Amount, March 31, 2027 close, 1. Discovery and Most Likely. No renewal record was changed. Vinnie's complete 12-row Q1 query now yields cumulative Closed Won $0, Commit $0, Most Likely $0 and Best Case $705,000. [Request, write and verification receipt](updates/2026-11-30-owner-transfer.json).

## November 24, 2026 — round 2 preview awaits confirmation

[Deal Desk preview](https://reductoai.slack.com/archives/C0B8QJ7796D/p1795549473884029) for Q-261123-A3UC has not been submitted as of the checked thread. Exact attached DOCX reviewed: §2 has quarterly advance installments and end-of-quarter true-ups at table rates; §9 describes monthly in-arrears annual-commit overage at $4.00 per 1,000 Parse R-1 pages versus $4.25 per 1,000 in the table. Chris asked for table rates. Confirm the intended rate and reconcile timing and offsets so the same usage is not invoiced twice. The preview carries unused quarterly amounts forward within the term, applies unused prior prepaid credits from the first invoice, and includes a separate 30-day post-expiry notice. New entity/address and case-study removal were present. Confirm signer and clarify whether the table’s non-Parse products are in scope before routing. Vinnie owns confirmation; submission would reset Ibrahim’s level 2 approval. Grace leads buyer follow-up. No quote approval, amendment, or external send was performed in this check.

## November 24, 2026 — procurement feedback on the hosted $1.5M recommit

[Vinnie shared the hosted PDF](https://reductoai.slack.com/archives/C0CHFH2399S/p1795464638276099) November 23 at 3:10 p.m. ET. [Chris replied](https://reductoai.slack.com/archives/C0CHFH2399S/p1795512696777569) November 24 at 4:31 a.m. ET after Mercor’s internal review: bill the existing $1.5M annual minimum quarterly, apply order-form overage rates after consuming the annual commit during the term, correct the Mercor.io Corporation entity/address as supplied, and remove the case-study clause. These are buyer requests, not accepted terms. No later buyer response, named signer or procurement turnaround surfaced in the November 24 morning check. This is the active hosted paper, not the historical $2M broader proposal below.

[Vinnie's Deal Desk request](https://dealdesk.reducto.ai/q/Q-261123-A3UC) is the previously approved hosted Parse-only recommit. Deal Desk described an annual-in-advance Net 30 term with no auto-renewal, replacement of the prior form on signature, and credit for unused prepaid balance. Exact buyer PDF content was not independently extracted in this check. Review all four asks together against the buyer PDF; confirm schedule and credit application without assuming quarterly usage resets, per-row overage rates, entity against governing paper, and approval of the revision. [Grace’s separate proposal](https://reductoai.slack.com/archives/C0B8QJ7796D/p1795464367422159) is about list-rate/service continuity after expiration, not in-term overage, and has not been inserted; the notice period floated was a placeholder. Keep [Kauai's separate VPC order](https://reductoai.slack.com/archives/C0CHFH2399S/p1795453038832539) outside the hosted revision. Vinnie owns the review request and signature routing; coordinate with Grace and confirm signer and turnaround before routing. No amendment or buyer response was sent by this check.

## November 22, 2026 — project archive established

[Preserved account research](sources/project-folders/28ce6fb7-667c-4e82-8979-3edfd57c23b7/README.md) and its primary-source archive were produced by the ongoing Mercor opportunity chat. The source project reports December 4 renewal, a proposed $2M annual usage commitment and a separate $250K VPC fee, with neither execution established. These are attributed research findings; this persistence task did not independently refresh CRM or email. Its November 22 evidence takes precedence over earlier Gong proposals. The source task remains in progress and may add files.

The earlier Mercor conversation remains preserved in shared prospecting with a link from INDEX.md. Full current chat export is unavailable because its single turn exceeds read_thread limits; the available visible progress snapshot is retained with explicit coverage.

<!-- gong-archive-revision:b7f88dae235e531b8d7cb60fcb3757ccf44713458c8db329aa49c3efe4fda0f4 -->
## November 22, 2026 — Gong archive evidence added

Preserved 4 verified matching call transcripts, dated 2026-10-05 through 2026-11-20. [Call index and coverage](transcripts/meetings/gong/INDEX.md) · [Dated source context and next steps](sources/GONG-CONTEXT.md).

Newly preserved or updated source: [Vinnie / Keya](transcripts/meetings/gong/8294118726344366294.md), provider date 2026-11-20T12:04:41.973-08:00.

Gong-generated historical summary: Vinnie from Reducto discussed with Keyavaria the need for a deep-dive discovery session with Ronak regarding Reducto’s data requirements and model training. Vinnie agreed to inform Ronak that the upcoming renewal is not contingent on the Mercor sales opportunity. Keyavaria committed to resending a Slack invitation to the correct domain to facilitate further partnership discussions.

The full transcript is the primary evidence. This historical import does not supersede later emails or updates above, verify seller claims, or establish completion of proposed next steps.


## November 22, 2026 — completed opportunity research

Completed the requested cross-source project record: 233 preserved connector responses, 53 Notion pages, 35 Drive files, full available meeting text, customer/internal Slack history, email, current Salesforce records and proposal/legal files. The source project independently refreshed these systems. The current sent proposal is $2M annual consumption plus a separate $250K VPC platform fee, targeting December 4 renewal; neither signature was established. Salesforce records $213,127 net new ARR on the renewal and $250,000 on the separate expansion. Keya's November 22 email says the renewal should be unblocked and independent from Mercor selling data to Reducto; Chris/Melissa still need to confirm execution steps.

Priorities: obtain an execution plan from Chris/Melissa, finalize the usage form and revised platform paper, resolve deployment/security/benchmark acceptance, and keep data purchase discovery with Raunak separate. Grace said November 22 she would follow up; completion remains unverified.

Latest local research versions: [README.md](sources/project-folders/28ce6fb7-667c-4e82-8979-3edfd57c23b7/README.md) · [PROGRESS.md](sources/project-folders/28ce6fb7-667c-4e82-8979-3edfd57c23b7/PROGRESS.version-aba9ae57860506ec.md) · [OPPORTUNITY_CONTEXT.md](sources/project-folders/28ce6fb7-667c-4e82-8979-3edfd57c23b7/OPPORTUNITY_CONTEXT.md) · [sources/INDEX.md](sources/project-folders/28ce6fb7-667c-4e82-8979-3edfd57c23b7/sources/INDEX.md).

Coverage: the old signed-contract Drive link returned Not Found; the handwriting ZIP was unsupported; full current chat export remains unavailable, and a visible session record is preserved. No source-system writes, outbound messages or automations were performed. The private-repository copies are sanitized; source project originals remain intact.


## November 22, 2026 — customer counterproposal and November pace

Chris's 6:13 p.m. ET customer DM reports agreement with Kuai on a requested $1.5M commitment based on their combined estimated usage, and asks Reducto to draft an order form to finish contracting quickly. This is the latest customer counter to the $2M offer, not an executed deal or approval of its rate. [Customer message](https://reductoai.slack.com/archives/C0CHFH2399S/p1795389221102709).

The user-supplied October proposal image confirms Core $1.4M at $4.25/1K with $4 overage and Growth $2M at $3.50/1K with $3.25 overage and conditional rollover. Do not carry Growth pricing/rollover automatically into $1.5M. Confirm platform-fee treatment, rate, overage, rollover, effective term and signing path with commercial leadership and Chris/Melissa. No source-system write or customer reply was made.

Hex added 16,537,748 November 1–22 pages: approximately 751,716/day, 22.55M at a 30-day pace and 274.38M annualized; November 22 may be incomplete. This is 14.49% below trailing-90-day daily pace. Cause is unverified; future anonymization ramp must be separately qualified. [Usage thread](https://reductoai.slack.com/archives/C0ACZKZMPUH/p1795393358308439).

Against the previously read $1,786,873 baseline, $1.5M implies –$286,873 renewal net new ARR. If $250K platform remains additional, $1.75M combined implies –$36,873. Both fee treatment and final rates remain open; CRM has not been updated.

Latest project versions: [README.md](sources/project-folders/28ce6fb7-667c-4e82-8979-3edfd57c23b7/README.version-05731875048c79dc.md) · [LATEST_COMMERCIAL_UPDATE.md](sources/project-folders/28ce6fb7-667c-4e82-8979-3edfd57c23b7/LATEST_COMMERCIAL_UPDATE.md) · [PROGRESS.md](sources/project-folders/28ce6fb7-667c-4e82-8979-3edfd57c23b7/PROGRESS.version-1b9678e5e608a2e9.md) · [COMMERCIALS.md](sources/project-folders/28ce6fb7-667c-4e82-8979-3edfd57c23b7/COMMERCIALS.version-63c6a7c7d9dd94b2.md) · [sources/INDEX.md](sources/project-folders/28ce6fb7-667c-4e82-8979-3edfd57c23b7/sources/INDEX.version-94f4d959bcde94bb.md). The source archive now contains 236 connector responses plus the preserved user image and provenance.


## November 22, 2026 — internal sales dashboard supplied by user

User supplied an internal sales dashboard screenshot at 9:03 p.m. ET. It reports 75.6M pages over 90 days, $1,786,654 headline revenue ARR, $413,215 invoiced last 90 days, 53.2M 90-day credits, and 48% hosted margin over 28 days. Underlying queries were not accessed. The source image and extracted-value provenance are preserved.

75.6M / 90 × 365 = 306.6M annual pages; at $4.25/1K the usage value is $1,303,050, so Core still costs its $1.4M minimum, or $1.65M if the separate $250K VPC fee applies. Hex's 79.12M-page 90-day total also remains under Core minimum. The dashboard/Hex discrepancy affects utilization but not this fee result.

Keep headline revenue ARR distinct from pages, accrued revenue and invoiced revenue. Displayed 0.96 credits/page and $7.84/1K appear consistent with TTM values, not 90-day ratios. November 30 is explicitly an estimated billing-anniversary renewal; December 4 remains the working contract date. Owner/record-count and historical-chart differences also remain unreconciled.

Chris's $1.5M counter, unknown rate/overage/rollover/platform treatment and unsigned status remain unchanged. No source-system writes or outbound messages were made.

Latest project versions: [README.md](sources/project-folders/28ce6fb7-667c-4e82-8979-3edfd57c23b7/README.version-ca5f2e498ff4d5f3.md) · [DASHBOARD_RECONCILIATION.md](sources/project-folders/28ce6fb7-667c-4e82-8979-3edfd57c23b7/DASHBOARD_RECONCILIATION.md) · [COMMERCIALS.md](sources/project-folders/28ce6fb7-667c-4e82-8979-3edfd57c23b7/COMMERCIALS.version-6baa705c1832ece7.md) · [LATEST_COMMERCIAL_UPDATE.md](sources/project-folders/28ce6fb7-667c-4e82-8979-3edfd57c23b7/LATEST_COMMERCIAL_UPDATE.version-d898c59bc0bd4a59.md) · [PROGRESS.md](sources/project-folders/28ce6fb7-667c-4e82-8979-3edfd57c23b7/PROGRESS.version-9fb96626e22a9be2.md) · [sources/INDEX.md](sources/project-folders/28ce6fb7-667c-4e82-8979-3edfd57c23b7/sources/INDEX.version-e94f8ef67b44b9dd.md).


## November 22, 2026 — headline ARR explanation

The completed source chat explains headline ARR as the higher of annual commitment or trailing 90-day revenue annualized by 365/90, citing Finance methodology and its ARR data model. The displayed $1,786,654 implies $440,544.82 in 90-day revenue; this input was inferred, not independently verified. The displayed $413,215 invoiced total annualizes to about $1,675,816, so the underlying revenue measure and cutoff still require reconciliation. Core reprices page volume under proposed rates and is a different measure. This clarification does not change Chris’s $1.5M counterproposal, unsigned status or unresolved platform fee treatment. [Preserved conversation and cited sources](transcripts/codex/01a20608-dc87-7150-9bd0-e5acc977c1e0.md).

The four subsequent completed chat turns are now archived. The original research turn remains too large for full export; its source documents and prior snapshot remain preserved.


## November 22, 2026 — Chris reply draft revised

The user requested a Chris reply grounded in Grace/Joe feedback, then explicitly removed language implying an order form would be supplied or the requested commitment accepted. The final draft asks for projected annual page volumes by existing use cases and Kuai’s team, ramp timing, and which unit rate produced the $1.5M request. It distinguishes Core $4.25/1K from $3.50/1K tied to $2M. This is a draft only; no sent reply, accepted $1.5M terms or order-form commitment is established. [Preserved conversation](transcripts/codex/01a20608-dc87-7150-9bd0-e5acc977c1e0.md).


## November 22, 2026 — usage versus commitment analysis

The completed source chat’s illustrative analysis finds historical 306.6–320.9M annualized pages fit within original Core’s $1.4M minimum. A $1.5M usage commitment at $4.25/1K covers about 352.9M pages (10–15% headroom); at $3.50/1K it covers 428.6M (34–40%). Neither rate is agreed for the counterproposal. Original Core/Growth fee comparison crosses at about 479M pages, subject to the original assumptions. The analysis concludes historical usage alone does not establish a $2M requirement; future Kuai volume, unit rate and whether $250K platform is additional remain unresolved. These are source-chat calculations, not accepted terms, forecast changes or newly verified customer commitments. [Preserved analysis](transcripts/codex/01a20608-dc87-7150-9bd0-e5acc977c1e0.md).


## November 22, 2026 — usage-only clarification and ARR reconstruction corrected

The user explicitly clarified that $1.5M is for usage. This clarifies intended scope, not agreement to a rate or execution of either contract. The source chat reports the sales dashboard imports $1,786,654 from Finance FCT_ARR_DAILY_SNAPSHOT; Finance itself remained inaccessible behind separate sign-in. The user requested an explanation using the parsed screenshot.

The final correction states the parsed output cannot reproduce the exact headline: 53.2M credits at the latest invoice rate of $0.00850 annualizes to $1,833,922; $413,215 invoiced annualizes to $1,675,816. $440,544.82 qualifying 90-day revenue is only the implied input for the headline. The earlier approximately $16.5K late-August reconstruction was a back-calculated balance and did not verify underlying daily revenue. Preserve this correction over the earlier reconstruction; qualifying revenue rows, adjustments and cutoff remain unverified. [Full visible exchange](transcripts/codex/01a20608-dc87-7150-9bd0-e5acc977c1e0.md).


## November 22, 2026 — page-based reconciliation and annual term clarified

The user supplied Devin’s invoice-period page breakdown: rounded 30.7M, 27.0M and 16.3M pages, totaling 74M against $413,215.12 billed, approximately $5.584/1K realized pricing. Applying this historical average to Hex’s 320.9M annualized pages gives about $1.792M, near Finance’s $1.787M headline. This reconciles magnitude only: rounded pages, different periods and UTC invoice-cutoff limitations mean it does not verify Finance’s exact inputs. The separate all-credits-at-$0.00850 illustration using Hex’s 54,202,159 credits yields about $1.868M and remains assumption-dependent.

The latest explanation distinguishes 90-day observations from an annual commitment: $1.5M at $4.25/1K covers 352.9M annual pages, equivalent to roughly 87M over 90 days for comparison, not a contractual quarterly limit. This is about 10% above current Hex annualized pace. Chris’s rate and Kuai’s incremental forecast remain unconfirmed. No accepted terms or outbound action established. [User-supplied evidence and full visible exchange](transcripts/codex/01a20608-dc87-7150-9bd0-e5acc977c1e0.md).


## November 23, 2026 — incremental-volume hypothesis and clarifying drafts

The user clarified the concern is whether existing usage plus Kuai’s workload exceeds annual coverage and confirmed no actual Kuai volume estimate is available. The source chat reverse-engineered $1.5M: at $4.25/1K it leaves about 32M annual pages above the 320.9M existing pace; at $3.50 it leaves about 108M. Treat the idea that Chris added $100K for Kuai to original Core as a hypothesis only, not customer evidence. Original Core with $4 overage is distinct from a new $1.5M minimum at $4.25.

Internal and Chris-facing drafts ask for team-level annual page forecasts, assumed rate and ramp timing. The final Chris draft uses 353M annual pages and 32M headroom only as sizing references and reiterates that $3.50 was tied to $2M. Drafts are not verified sent messages, pricing acceptance or order-form commitments. [Preserved conversation](transcripts/codex/01a20608-dc87-7150-9bd0-e5acc977c1e0.md).


## November 23, 2026 — Mel coaching translated into Chris questions

Preserved the full available November 18 Vinnie/Mel 1:1 transcript and a [ten-question Chris draft](deliverables/2026-11-23-chris-deal-risk-questions.md). Mel’s Mercor-specific coaching focused on signer engagement, procurement, security confirmation and a feasible December 4 signature plan. The draft also incorporates the newer $1.5M usage request, unconfirmed rate/volume assumptions, separate VPC budget/review, technical acceptance and independence from data purchasing. These are questions to validate current state, not evidence that every possible issue is a blocker. No outbound message, accepted terms or executed agreement established.

## November 23, 2026 — Most Likely forecast categories verified

At Vinnie’s explicit request, changed Mercor - Renewal (006an00000xHFYGAA4) from Best Case to Most Likely and Mercor Expansion Q1 2027 (006an000011MTP5AAO) from Pipeline to Most Likely. Fresh Salesforce readback verified both and unchanged owners, stages, amounts and dates. Renewal remains owned by 005fn000007yMw5AAE with December 4 close; Vinnie’s expansion remains March 31, 2027. This classification does not establish accepted commercial terms. [Before/after audit and personal forecast impact](updates/2026-11-23-most-likely/update.md).

## November 25, 2026 — open-opportunity MEDDPICC verified

Updated 8 MEDDPICC narrative fields in Salesforce and verified them by read-back. [Field-level receipt and sources](updates/2026-11-25-open-medpicc-sfdc-refresh.md). Qualification gaps remain explicit; no new contract, buyer approval or technical acceptance is inferred.

## December 4, 2026 — renewal opportunity close-out (capture sweep)

- Jenny Ngo asked that the Mercor renewal opportunity be marked Closed Won with its close date reset (the next renewal gets a new opportunity); Vinnie replied "done" at 4:53 PM ET. Reported in Slack only; not verified by a Salesforce read-back in this sweep. [Group DM](https://reductoai.slack.com/archives/C0CPJ7BKKRB/p1796421189829209)
