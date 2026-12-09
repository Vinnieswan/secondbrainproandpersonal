# LevyLaw Firms — workspace context

<!-- snapshot:start -->
## Snapshot — as of 2026-12-09

- **Status:** active
- **Outcome:** won 2026-09-02 — annual order ($25K platform + $23K usage commit) for PII redaction via Deep Extract, after POC on Levy's own documents; expansion now open
- **Stage / forecast:** existing customer (contract 2026-09-02 to 2027-09-01) · expansion: 5M pages at $0.02 ($100K usage) presented Dec 4, not accepted · not in the Dec 4 Q4/Q1 forecast
- **Next step:** none dated — Vinnie sends Thomas the exact Parse credit figure once Billing finalizes it (C-0065)
- **Last customer touch:** 2026-12-04 — reconnect call with Thomas and Ryan ([transcript](transcripts/meetings/gong/3190208704851706963.md)); outbound follow-up sent 2026-12-09, no reply yet ([email](sources/email/2026-12-09-thomas-followup-sent.md))
- **We owe them:** exact Parse credit figure (C-0065); field-level normalization / Ryan's enum example, 4–5M pricing in writing, and the invoice page/credit breakdown (C-0005). The /extract request went out 2026-12-09 (C-0031 closed)
- **They owe us:** rollout and 12-month consumption forecast before any 5M commitment (C-0069; Vinnie offered Mon Dec 14 or Wed Dec 16, 11 AM ET); switch from /pipeline to /extract; pay remaining invoices this month after the credit is applied (C-0030). Invoice B0NVJ9VC-0003 is $7,795.28 and due 2027-01-01. The ~$18.4K overdue figure is unverified
- **People:** Thomas Michael (President; champion and economic buyer) · Nabyl Bennouri (Rosewood Advisors, implementation partner) · technical owner on Levy side not confirmed beyond Thomas
- **MEDDPICC gaps:** expansion metrics (annual volume unconfirmed), expansion paper process, Deal Desk approval of 4M/5M pricing
- **Risks:** Parse overbilling continues until Levy switches to /extract (Dec charges were still accruing as of Dec 8); credit approved in principle and told to Thomas, amount not final; unpaid invoices and possible API cutoff; volume tied to unbuilt Zendesk rollout
- **Newest source:** [Dec 9 follow-up to Thomas, 11:49 AM ET](sources/email/2026-12-09-thomas-followup-sent.md)
<!-- snapshot:end -->

## December 9, 2026 — follow-up sent to Thomas

Vinnie sent "LevyLaw<>Reducto Followup" to Thomas Michael at 11:49 AM ET (cc Erica Penrod and Ryan Clymer), Gmail `1a25bb5f974583da` ([source](sources/email/2026-12-09-thomas-followup-sent.md)). He told Thomas the extra Parse credit is approved and that Billing is still finalizing the amount, which he will send. The email attaches `levylaw_extract_request.json` and explains the switch off /pipeline (C-0031 closed). It does not include Ryan's enum example, the 4–5M pricing options, or the page/credit breakdown, so C-0005 stays open, and the credit amount stays open on C-0065. He asked Thomas to pay the remaining invoices this month once the credit is applied (C-0030 still open) and asked again for the Zendesk volume forecast, offering Monday Dec 14 or Wednesday Dec 16 at 11 AM ET (C-0069 still waiting). No reply as of retrieval.

## December 8, 2026 evening — Parse totals posted; /pipeline still billing

Samuel Rutka posted the reviewed Sep–Nov Parse totals to Mark in #deal-desk (7:13 PM ET), checked in Snowflake: 100% of Levy's usage is the /pipeline setup. He flagged that the pipeline is still running: $376.61 charged in December so far, and Levy needs to switch off /pipeline ASAP. Credit decision now with Mark. [message](https://reductoai.slack.com/archives/C0B8QJ7796D/p1796775232120079?thread_ts=1796674370.697859&cid=C0B8QJ7796D) (C-0065, C-0031; C-0087 closed)

## December 7, 2026 — hold the payment nudge

Hold the nudge on C-0030 until Samuel confirms the credit amount (C-0087). Invoice B0NVJ9VC-0003 is $7,795.28 and due Jan 1, 2027. The ~$18.4K Sep–Nov figure in the Dec 3 note is unverified. No Salesforce stage change.

## December 7, 2026 PM — Parse credit request sent to Billing; principle approved
Vinnie posted the credit request in [#deal-desk](https://reductoai.slack.com/archives/C0B8QJ7796D/p1796674370697859) at 3:12 PM ET (Sep–Nov Parse credit against open invoices; November $2,429.55 as fallback). Mark Terwilliger approved the principle of crediting the excess Parse usage and asked Samuel Rutka and support to confirm the Sep/Oct/Nov amounts before committing to the full credit. Mark also asked that Levy pay its outstanding invoices after the credit and raised API deactivation, since they are over two months overdue. Vinnie replied that Levy will pay and he will make sure of it. No credit amount is final and nothing has gone to Thomas yet. Commitments: C-0065 (partial), C-0030, C-0087 (waiting on Samuel). Source: daily capture PM sweep.



## December 7, 2026 | Internal Parse credit request drafted

[Draft internal note](outputs/2026-12-07-internal-parse-credit-request.md) asks Billing/Deal Desk to credit Sep–Nov Parse charges against open invoices. The charges came from the Reducto-built `/pipeline` setup; November is $2,429.55, and Sep/Oct amounts are still to be pulled by Billing. The fallback is a November-only credit. Nothing sent; credit not approved. Gmail connector was disconnected, so whether the Dec 4 customer follow-up went out was not rechecked.

Customer [follow-up draft to Thomas](outputs/2026-12-07-thomas-followup-draft.md) written assuming the credit is approved (Vinnie's instruction; approval not in evidence). It has placeholders for the credit amount and how it is applied. Covers billing math, the `/extract` JSON, the enum example, 5M/$0.02 pricing, a spot-check, and the forecast ask. Not sent; no Gmail draft created.

## December 4, 2026 afternoon ET — /extract migration package ready; Granola note filed

The SE (via Devin, 2:32 PM ET) confirmed Levy's production /pipeline is a plain Parse → Deep Extract flow that can move to a single POST /extract call, with a validated request JSON and a draft customer email in [Vinnie's Devin DM](https://reductoai.slack.com/archives/D0BMPDETSN9/p1796412773268169). Caveats: /extract returns no `result.parse`, and the alpha `v3-lite` override was left out. The SE also sent Vinnie the enum example for the follow-up ([DM](https://reductoai.slack.com/archives/D0C826PRVT8/p1796412972607939)). Nothing has been seen sent to Thomas yet. Granola notes for the call: [2026-12-04-levy-law-firms.md](transcripts/meetings/granola/2026-12-04-levy-law-firms.md). Call scorecard: [coaching](../../shared/call-coaching-and-feedback/scorecards/vinnie/2026-12-04-levy-law-firms-3190208704851706963.md).

## December 4, 2026 — completed reconnect call (full transcript verified)

[Full available transcript](transcripts/meetings/gong/3190208704851706963.md): 18 contiguous source chunks, 30,732 characters, 00:04–36:39. Thomas confirms standalone Parse output is unnecessary for the discussed redaction workflow (06:11–07:23); Ryan still needs to inspect the deployed pipeline before confirming migration details. Vinnie promised an emailed physical-page/credit breakdown and an internal credit review; no credit approval or production migration is established.

At 28:48–34:23, Vinnie presented 5M pages at $0.02/page ($100K annual usage, platform fee separate). Thomas preferred a January budget-year start but explicitly conditioned volume on pipeline rollout and a forecast with Nabyl; this is not an accepted $100K commitment. Ryan demonstrated enum normalization at 34:34–35:40 and promised the code example. Zendesk-to-CLS extraction/classification remains partly built, with 10–15 intended document workflows. Seller statements about model migration, prices and billing are call evidence, not independently verified product or invoice facts. In particular, the generated summary’s November bill figure should not be treated as a verified dollar amount.


## December 4, 2026 midday ET | Slack bullets for Ryan from the Parse thread

Drafted [Slack bullets](outputs/2026-12-04-ryan-slack-bullets.md) for Vinnie to send Ryan before the 2 p.m. call, using the [internal Parse vs Extract thread](sources/slack/2026-12-02-parse-vs-extract-thread.md).

- /pipeline bills Parse separately, and /extract includes it at $0. We can't change this on the pipeline; Thomas's code has to switch.
- Thomas's 164,474 portal count reconciles: 80,985 Parse pages, billed as 161,970 agentic units.
- The credit request ($2,429.55 for Nov, plus Sep/Oct) is undecided.
- Run rate is ~1.9–2.2M pages/yr via pipeline, or ~1.0–1.1M Extract-only.
- Whether Thomas needs the parsed output is still open; Joseph recalls he wanted to keep it.
- Not verified: Devin's run-rate estimates and the r-1 Parse default on Dec 7.
- Nothing was sent by Claude.

## December 4, 2026 | 4M/5M package options modeled (internal)

Vinnie proposed 4M pages at $0.025 and 5M pages at $0.02 per page, against the current $0.04 Deep Extract rate. [Comparison](outputs/2026-12-04-volume-pricing-options.md): both are a $100K usage commit, so 5M beats 4M at every volume; re-ladder or drop 4M before showing. Break-even vs $0.04 is 2.5M pages/yr; the current pace is ~1.0M/yr without Parse (~2.0M with it). Define which products the rate covers (Standard Extract is already $0.02). Deal Desk approval, platform fee, overage, pages vs documents and the v4c pricing experiment are unverified. Nothing quoted or sent.

## December 3, 2026 evening ET | Friday meeting and batch question

[Friday at 2 p.m. ET](https://www.google.com/calendar/event?eid=NWU5NGplYWU1NjNvMXNiaDZpMzcwa280dmwgdmlubmllQHJlZHVjdG8uYWk) stays on: Thomas, Ryan and Vinnie accepted; Joseph and Nabyl declined. Use [Vinnie's existing brief](https://docs.google.com/document/d/1IYBG5bsn7KCOaIqok39frQ-ElA-y4X55iEw_KCfKlrw/edit). Ask Thomas who owns integration and whether any downstream consumer needs standalone Parse output before changing production. If Nabyl owns it, agree a handoff and one approved test.

[Product docs](https://docs.reducto.ai/reference/credit-usage) list eligible async Standard Extract batch jobs with a 12-hour completion window; Deep Extract is excluded. For court notices, have Ryan verify the actual mode, tolerance for turnaround and output equivalence. Billing should verify contract eligibility before quoting savings. Separate from November billing or a possible credit. No config, meeting or billing change.


## December 3, 2026 | Ryan invited to Friday call; brief prepared

Thomas [accepted](https://mail.google.com/mail/u/0/#all/1a23d102adfa3031) the Dec 4 2:00–2:30 p.m. ET invite; Joseph [declined](https://mail.google.com/mail/u/0/#all/1a23d28dc700b2fa) and suggested adding Ryan. The live invite lists Ryan and Nabyl pending; Thomas accepted and Joseph declined. The earlier Joseph-overlap agenda is superseded. [One-page call brief for Ryan](outputs/2026-12-03-ryan-call-brief.md) ([Google Doc](https://docs.google.com/document/d/1IYBG5bsn7KCOaIqok39frQ-ElA-y4X55iEw_KCfKlrw/edit) · [Claude doc](https://claude.ai/artifact/8VY2BkGLwcB1DoExXJGbaP)). Contract register: active, $25K platform + $23K usage commit ($48K), 2026-09-02 to 2027-09-01; about $12.1K of usage commit consumed through November (estimate from invoices). About $18.4K open across Sep–Nov invoices per Slack billing thread. 4M/5M package figures not found in checked sources. No outreach sent.

## December 3, 2026 | Friday 2 p.m. Zoom now booked

[Vinnie created the Dec 4 2:00–2:30 p.m. ET invite](https://www.google.com/calendar/event?eid=NWU5NGplYWU1NjNvMXNiaDZpMzcwa280dmwgdmlubmllQHJlZHVjdG8uYWk) with Thomas, Joseph and Nabyl. Invite responses are pending; Thomas had proposed 2 p.m. in email. This supersedes the earlier unbooked status. Joseph has a separate overlap until 2:15. Suggested agenda: open with the corrected November count and unchanged total; when Joseph is available, trace the deployed pipeline and validate the allowed court-notice event values on approved examples. Confirm who will review any credit before committing. No customer billing correction appeared in scoped Sent; copy-ready wording was provided. No invite or outreach was sent by this check.

## December 3, 2026 | Buyer reconciles portal count; configuration and credit open

[Thomas’s 8:47 a.m. ET invoice reply](https://mail.google.com/mail/u/0/#all/1a23c294ec318a11) reports 164,474 November product-page counts, exactly 80,985 Agentic Parse + 80,631 Deep Extract + 2,858 Standard Extract. [Corrected Parse metering](https://reductoai.slack.com/archives/C0ACZKZMPUH/p1796229504990929) is 80,985 × $0.03 = $2,429.55; 161,970 was weighted legacy units, not pages. Usage remains $5,711.95 and total $7,795.28 before any credit. Thomas believes he calls a Reducto-built Studio pipeline and requested a configuration change and a credit. Before any change, have Joseph verify actual deployed pipeline/version and billed steps on an approved request and check output equivalence; have Billing evaluate eligibility, separate from gross Parse spend. Copy-ready correction provided to Vinnie, not sent. No configuration or billing action taken.

## December 3, 2026 | Friday 2 p.m. counterproposal not booked

[Thomas proposed Friday Dec 4 at 2 p.m. ET](https://mail.google.com/mail/u/0/#all/1a23999af4031fb0) in reply to the technical follow-up. Vinnie was free; Joseph was busy 2:00–2:15 p.m. and free afterward in the checked window. No reply or invite verified. Consider offering 2:15–2:45 p.m. ET if Joseph is needed for the full call; customer availability at that time is not confirmed. Keep November’s invoice clarification separate from future volume pricing and the approved-example test for court-notice event types. No outreach or booking performed.

## December 2, 2026 | Invoice explanation and court-notice follow-up sent

Vinnie [sent the invoice breakdown](https://mail.google.com/mail/u/0/#all/1a238acd2774746d) at 4:32 p.m. ET. The amount is unchanged but the sent Parse line needs a correction: [Agentic Parse was 80,985 physical pages at $0.03 per page](https://reductoai.slack.com/archives/C0ACZKZMPUH/p1796229504990929), totaling $2,429.55, not 161,970 pages at $0.015. The invoice is still $7,795.28. Copy-ready wording provided privately to Vinnie; no corrected email sent or found at check time. Mark agreed with the billing reasoning and advised SE validation before a workflow change.

The [separate technical email](https://mail.google.com/mail/u/0/#all/1a238b3ff9c95a12) went out at 4:40 p.m. ET. Vinnie offered Friday December 4 at 1:30 or 3 p.m. ET with Joseph and referenced 4M- and 5M-page packages; no accepted slot, pricing figures or test result verified. Before relying on the claimed empty fallback, have Joseph test exact and variant wording, unmapped events, conflicting notices and blank fields using approved examples. Verify raw text, citation, canonical label and manual-review routing; do not create a scheduling record from an unresolved case.

## December 2, 2026 | Earlier invoice reconciliation

[Thomas asked about invoice B0NVJ9VC-0003](https://mail.google.com/mail/u/0/#all/1a236ed8ca178533) and Vinnie replied at 9:26 a.m. ET promising an explanation. Forwarded invoice: $7,795.28 = $2,083.33 platform + $5,711.95 usage (571,195 credits at $0.01; no added conversion fee). [Corrected internal metering breakdown](https://reductoai.slack.com/archives/C0ACZKZMPUH/p1796229504990929): Deep Extract 80,631 pages/$3,225.24, Agentic Parse 80,985 physical pages/$2,429.55, and Standard Extract 2,858 pages/$57.16. Disregard the earlier doubled Parse page count; the dollar total is unchanged. Finance confirmed Extract rates earlier; acknowledgment of the full endpoint breakdown did not appear in the checked thread.

Proposed next technical check: Joseph compares the existing workflow to direct Deep Extract on identical approved input and schema, verifying both output and billed steps. If the separate Parse step is unnecessary and metering holds, the same November base would model $5,365.73 before any other adjustments; not a refund or a measured saving. Corrected reply provided to Vinnie privately, not saved to Gmail or sent to Thomas. The court-event follow-up and historical payment status are separate.

## December 1, 2026 — Finance confirms order-form extraction rates

[Mark’s Metronome check and Devin’s invoice-line review](https://reductoai.slack.com/archives/C0B8QJ7796D/p1796163335591929) agree: Extract $20 and Deep Extract $40 per 1,000 pages, matching the linked [signed order form](https://drive.google.com/file/d/1NqDu5-LK3xc1ckQjlp9BX1fpvlvv1_zE/view?usp=drivesdk). Disregard the earlier Deal Desk blended-rate estimate; the reason for its calculation is a hypothesis, not a change to billing. Studio’s unpaid status, actual remittance, expansion and batch terms remain open. The buyer-call recap says 4–5M **pages/year**; Vinnie used **docs** internally. Confirm the unit with Thomas before modeling or quoting. No pricing or payment action taken.

## November 30, 2026 — Thomas rejoined later; billing and field normalization

Thomas [asked to reconnect at 3:34 p.m. ET](https://mail.google.com/mail/u/0/#all/1a22e2a47b2d1e20), after the 3 p.m. no-show documented below. A [separate Granola capture](https://notes.granola.ai/d/7d569794-f360-42bd-aa47-389d67aafa9e) verifies Vinnie, Thomas and Nabyl speaking in the later call, with captured dialogue 3:38:57–4:09:48 p.m. ET after the closing segment became available. Joseph attended the earlier call; participation in the later call is not confirmed. The original Gong recording covers the earlier occurrence, not this reconnect.

- **Court notices:** Zendesk already sorts inbound mail. In the separate court-notice Extract workflow, Thomas wants the JSON to return one exact allowed event type (for example, hearing/trial/arbitration) from varied wording. The result creates a record in his attorney scheduling application. This is field normalization, not whole-document classification; the destination was corrected from the earlier S3/email discussion. The distinct task of linking a notice to a case remains separate. Start with the existing Extract path and a fixed-list field test against agreed examples; compare a lightweight second step only if needed. Confirm review behavior for ambiguous cases. No implementation or accuracy verified.
- **Billing and expansion:** Thomas saw invoices marked unpaid in Studio, not separate notices. Payment setup, balance and cause remain unverified; possible duplicate calls are a hypothesis. Vinnie said he would check billing and explore volume pricing as more workflows launch. Thomas estimated roughly 10,000 pages/month for court notices already flowing through Extract, not necessarily incremental; 4–5 million pages/year is his broader future estimate, not a commitment or verified forecast. Compare API redaction with the existing approach before claiming savings. No quote, renewal, approval, new meeting or payment action.
- **Cost options from the closing segment:** Thomas and Nabyl said processing latency is not a bottleneck. Nabyl asked about batch economics; Vinnie said he would check whether batch pricing applies to Extract and whether a lower-cost Extract option fits. Do not extend a Parse discount to Extract, quote an unverified option, or claim accuracy parity. Compare on the same inputs and validate actual metering under the signed agreement.
- **Next step:** Vinnie said he would consult Joseph/the team on the simplest technical approach and get back by Tuesday morning, Dec 1. In the close he also included pricing for the 4–5 million annual-page scenario in that follow-up; there was no quote or customer commitment. [Gmail draft](https://mail.google.com/mail/u/?authuser=vinnie%40reducto.ai#all/1a22e4894dd85b46) saved and verified unsent in the actual reconnect thread, to Thomas with Joseph and Nabyl copied. Requests the allowed labels and redacted examples with expected output.

## November 30, 2026 — reconnect held briefly without Thomas

[Granola capture](https://notes.granola.ai/d/85b7bfcd-dc2e-4ac7-98fb-24f63be2f0ea) (15:00 ET scheduled; discussion ended about 15:11 ET) verifies Vinnie and Joseph connected with Nabyl Bennouri of Rosewood Advisors. Thomas Michael did not join. No billing or usage reconciliation, demo, new terms, or new date was agreed. Nabyl will check with Thomas for a time that works for both; Vinnie and Joseph can coordinate once they hear back. No post-call draft or send: the intended buyer discussion did not take place.

Nabyl described a distinct post-extraction use case: classify selected extracted text against a fixed label set, even when the label is not written in the source document. The label then drives downstream routing, for example to object storage or an outbound email. Treat this description as Nabyl’s account, pending confirmation with Thomas. For the rescheduled discussion, confirm what input they can supply, the exact labels, the destination rules, what falls to manual review, and which approach supports the intended input. No specific endpoint behavior, feature entitlement, or integration was independently verified in this call. Keep the open billing questions separate.

## November 30, 2026 — later Thomas call: field normalization

This later [Granola call](https://notes.granola.ai/d/7d569794-f360-42bd-aa47-389d67aafa9e) is the call Vinnie meant in his Slack-recap request, correcting the earlier source selection. Thomas and Nabyl clarified: Zendesk already sorts inbound mail into roughly ten document buckets. Reducto extracts fields; the new need is semantic normalization of an extracted property into a fixed lookup value returned in JSON. Court appearance notices are the first use case (~10K pages/month, eight extracted fields, ~30 fixed event types). Structured data creates appearance records in Thomas’s existing attorney scheduling app. Preferred: allowed values and normalization inside Extract; a lightweight second step is acceptable. Thomas said above 80% accuracy would be acceptable for this mapping; latency is flexible. Implementation remains unverified. Vinnie committed to checking with Joseph/team by December 1 morning. Thomas estimated total usage could reach 4–5M pages/year as more extraction flows launch; this is a customer projection, not a verified billable volume. Vinnie also committed to investigate unpaid portal invoices and pricing; card failure/cause is unconfirmed, extraction batch discount and cheaper-model availability were questions to verify. [Full available transcript](transcripts/meetings/granola/7d569794-f360-42bd-aa47-389d67aafa9e.md). [Correct Slack recap](outputs/2026-11-30-thomas-field-normalization-slack-recap.md).


## November 30, 2026 — recorded classification use case

[Full call transcript](transcripts/meetings/gong/6647967942469300988.md): Nabyl attended with Vinnie and Joseph; Thomas did not join despite being invited. Nabyl described classification after extraction using Levy-provided context and fixed labels; the label text need not appear verbatim in each document. Labels trigger downstream actions in Levy’s system, including bucket storage routing or emails. Exact labels, examples and integration rules remain unspecified. Vinnie said all features were enabled and expressed confidence in supporting the use case; no technical test was performed. Nabyl will speak with Thomas and return availability for a follow-up. Billing was not resolved or substantively discussed in this call. [Slack-ready recap](outputs/2026-11-30-classification-slack-recap.md).


## November 30, 2026 — billing and classification call booked

[Thomas confirmed 3 p.m. ET by email](https://mail.google.com/mail/u/0/#all/1a22d059dc876217), and Vinnie sent the [November 30, 3–3:30 p.m. ET invite](https://www.google.com/calendar/event?eid=Nm92dml1aWt1aHJkOHFtN2s3aWMyN2k0M3IgdmlubmllQHJlZHVjdG8uYWk) with Joseph Hartono and optional Nabyl Bennouri. Guest calendar RSVPs remain pending; attendance not yet verified. The older confirmation draft is superseded; do not send it. For the call, obtain invoice IDs and a Finance reconciliation owner, then agree the exact labels and when to route ambiguous case matches for review. Score category errors separately from incorrect case links. Payment status and production accuracy remain unverified.

## November 28, 2026: Monday billing and classification call proposed

Vinnie’s [November 25 sent reply](https://mail.google.com/mail/u/0/#all/1a213fd54c284b9b) proposed Monday, November 30 at **3 p.m. ET** for Thomas Michael’s billing, usage and classification questions. The November 28 review of the thread, scoped mailbox and calendar found no buyer confirmation or event. Treat it as proposed, not booked. Friday’s reminder repeated the proposal; the separate [confirmation draft](https://mail.google.com/mail/u/0/#all/1a21d1847802ff8d) is unsent. Recheck the thread and calendar before using it; do not duplicate it. The finance reconciliation and classifier plan below remain relevant if the call is confirmed.

## November 25, 2026: payment setup check and case-routing test

**Finance:** [Debbie’s September 3 vendor setup email](https://mail.google.com/mail/u/0/#all/1a0678ad7f865e33) requested documents for compliance and payment processing, including a vendor payment setup form. She followed up October 2; [Vinnie expected to return the packet October 5](https://mail.google.com/mail/u/0/#all/1a0fdb7e84806756). The five-message thread and scoped Gmail checks show no completed return or activation receipt; portal or offline completion remains possible. Have Finance check vendor activation and remittance routing alongside invoice IDs, credits and payment status. No evidence this caused the unpaid labels. Thomas’s November 24 request still has no later reply in the original thread as of this check.

**Joseph’s proposed test:** In the [July discovery](https://notes.granola.ai/d/39ddf755-825b-47c1-beb5-db746650f953), Thomas described filing inbound documents that may lack his internal file number by classifying, extracting secondary attributes, then looking up the case. At the time, unreliable extraction/lookup kept reviewers in the workflow; current review rates are unknown. His 98–99% aspiration was for getting the category right, not for correct case linking. Ask for the fixed labels and file-versus-packet scope. Use three approved examples: correct label with unique case (route only under agreed rules), correct label with two plausible cases (review, never auto-link), and an out-of-scope document (review). Score category accuracy, wrong auto-links among auto-routed items, and review rate/time separately. The three cases demonstrate routing behavior; use a larger representative labeled set for any accuracy estimate.

**Label-only control:** In the [prior pricing call notes](https://mail.google.com/mail/u/0/#all/1a05ae271421ca23), Thomas described roughly ten inbound routes, with extraction needed only for some, such as judgment or hearing documents. Confirm the current categories and route owner with Thomas and Nabyl. Have Joseph add one approved category that should route using only its label, with zero Extract calls and no required downstream field lost. On a representative sample, measure the eligible share, actual Extract calls, missed required fields and manual review separately. [Classify-first routing](https://docs.reducto.ai/workflows/chaining-endpoints) supports the test design, not a savings claim. Keep the established redaction workload and the contract-meter check separate. No test run or customer outreach.

**Keep savings internal:** [Extract behavior](https://docs.reducto.ai/extract/overview#input-required) confirms a prior Parse job reference skips repeat parsing. [Current list pricing](https://docs.reducto.ai/reference/credit-usage#extract-endpoint) already includes the internal parse in Extract or Deep Extract; [legacy metering](https://docs.reducto.ai/reference/legacy-credit-usage#extract-endpoint) differs, and the signed Levy rate card controls. Trace one approved production-equivalent file’s job and usage, check whether redaction needs its own Parse output, and reconcile against the signed meter. Do not quote the 40% hypothesis as savings. No outreach, payment action, settings change or demo run.

## November 24, 2026: billing, usage and classification call requested

[Thomas Michael asked for a quick call](https://mail.google.com/mail/u/0/#all/1a20eab0c59c3fbb). He sees invoices marked unpaid, says volume is growing with more coming, and wants classification against a fixed list of labels. No later reply or invite was verified. Vinnie already requested [internal usage analysis](https://reductoai.slack.com/archives/C0ACZKZMPUH/p1795542564857289). Parse and Extract can count the same inputs, so summed endpoint counts are not unique documents or payable units. Before quoting a balance or overage, reconcile invoice IDs, remittances or credits, contract usage units, and the overage rule with Finance.

[Classify](https://docs.reducto.ai/classify/overview) takes named categories with natural-language criteria and returns the best match. Ask for Thomas’s list and whether he needs one label per file or multiple labels inside a packet. For a small approved test, include an out-of-set sample to check a defined review category rather than assume unknown documents will be rejected automatically. [Joseph knows the production redaction setup](https://mail.google.com/mail/u/0/#all/1a082896ea66ef8c). No customer outreach or commercial changes were made in this check.

**Usage check to run before discussing savings:** [Internal invoice analysis](https://reductoai.slack.com/archives/C0ACZKZMPUH/p1795546080929019) suggests checking for duplicate parsing, not that it happened. Have Joseph trace one approved file: identify whether Extract receives the original file or an existing Parse job ID, whether the separate Parse output is needed, and which operations meter on that contract. Reuse can avoid a second parse where applicable; it does not remove the original Parse charge. Do not quote the internal percentage until the workflow and actual metering are verified.

This index was assembled on 2026-10-28. It locates preserved work; it does not assert a newly verified deal status.

| File | Purpose |
| --- | --- |
| [Levy-Law-opportunity-memory.md](Levy-Law-opportunity-memory.md) | Existing account work; check its date and sources |

## Recent conversations

- [Find Thomas document volume](transcripts/codex/01a0e924-c13d-7732-9932-a8b8c39b8791.md)
- [Polish Thomas vendor follow-up](transcripts/codex/01a0626b-f588-7432-a545-6eca17c1df08.md)
- [Write Thomas follow-up email](transcripts/codex/01a05a30-ee18-7ce1-a3ad-698533655f43.md)
- [Recap call and proposal use cases](transcripts/codex/01a05862-95aa-78f0-9bb8-9624ba91523d.md)
- [Build Levy Law Firm context](transcripts/codex/01a04344-2094-70f3-bccf-5f5d82747254.md)

## Next update

Read the latest dated account materials and evidence, reconcile changes, then maintain the current status, decisions, open questions and next steps here. Preserve supporting emails and full available meeting transcripts separately.

<!-- gong-archive:begin -->
## October 28, 2026 — Gong archive evidence added

Preserved 5 verified matching call transcripts, dated 2026-07-31 through 2026-08-31. [Call index and coverage](transcripts/meetings/gong/INDEX.md) · [Dated source context and next steps](sources/GONG-CONTEXT.md).

Latest source: [LevyLawFirm<>Reducto Pricing](transcripts/meetings/gong/9034724588872959070.md), provider date 2026-08-31T12:30:26-07:00.

Gong-generated historical summary: Vinnie and Joseph from Reducto, along with Thomas from Levy Associates, discussed pricing for Reducto's Deep Extract service, with an initial proposal of $59,200 annually for 900,000 pages, which Thomas found too high for redaction alone. After clarifying that the platform fee and credits could be used across all Reducto endpoints (Deep Extract, Parse, Classify, Extract), Thomas expressed interest in a reduced monthly commitment of around $4,000, viewing it as a worthwhile investment for broader document processing needs and future growth. The call concluded with Reducto agreeing to send an agreement for the adjusted pricing, pending Levy Associates' vendor onboarding and infosec review.

The full transcript is the primary evidence. This historical import does not supersede later emails or updates above, verify seller claims, or establish completion of proposed next steps.
<!-- gong-archive:end -->

## November 20, 2026 — Salesforce MEDPICC refresh verified

Updated 1 Salesforce opportunity record(s) from available dated evidence, with unknowns explicitly identified; the fresh readback matched all planned field values. [Record-specific fields, sources and shared before/after audit](updates/2026-11-20-medpicc-sfdc-refresh.md). This receipt records CRM reconciliation, not new customer acceptance or a new buying commitment.

<!-- gong-archive-revision:4d694093ef1ea09d931c2d3e1e944f1589e9be26e185ba6d69b053c35e9361fc -->
## December 1, 2026 — Gong archive evidence added

Preserved 6 verified matching call transcripts, dated 2026-07-31 through 2026-11-30. [Call index and coverage](transcripts/meetings/gong/INDEX.md) · [Dated source context and next steps](sources/GONG-CONTEXT.md).

Newly preserved or updated source: [Reducto<>LevyLaw Firms Reconnect](transcripts/meetings/gong/6647967942469300988.md), provider date 2026-11-30T12:02:53-08:00.

Gong-generated historical summary: Joseph and Vinnie from Reducto, along with Nabyl from Levy Associates, discussed the implementation of document classification and downstream routing workflows. Vinnie confirmed that Reducto can support these requirements, and Nabyl committed to coordinating with Thomas to schedule a follow-up meeting to finalize the details.

The full transcript is the primary evidence. This historical import does not supersede later emails or updates above, verify seller claims, or establish completion of proposed next steps.

<!-- gong-archive-revision:dfde8bb0e78da2e9e196f865b1eec622fd4d6458e9761d7a6cc43b9d904f393a -->
## December 4, 2026 — Gong archive evidence added

Preserved 7 verified matching call transcripts, dated 2026-07-31 through 2026-12-04. [Call index and coverage](transcripts/meetings/gong/INDEX.md) · [Dated source context and next steps](sources/GONG-CONTEXT.md).

Newly preserved or updated source: [Reducto<>LevyLaw Firms Reconnect](transcripts/meetings/gong/3190208704851706963.md), provider date 2026-12-04T10:59:25-08:00.

Gong-generated historical summary: Ryan and Vinnie from Reducto, along with Thomas from Levy Associates, discussed migrating Thomas to a more efficient extraction endpoint to resolve billing discrepancies. Vinnie proposed a new annual contract for 5,000,000 pages starting in January to reduce costs, while Ryan demonstrated how to normalize model outputs. Vinnie committed to investigating credits for previous overcharges and providing a detailed billing breakdown.

The full transcript is the primary evidence. This historical import does not supersede later emails or updates above, verify seller claims, or establish completion of proposed next steps.
