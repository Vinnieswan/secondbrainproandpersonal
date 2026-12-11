# Servus Credit Union — workspace context

<!-- snapshot:start -->
## Snapshot — as of 2026-12-11

- **Status:** active
- **Outcome:** open
- **Stage / forecast:** 3. Technical & Business Validation · Q4 Best Case · $32,800 Net New ARR · CRM close 2026-12-23 (Salesforce, Dec 4). Dec 23 is now unlikely: Security chose full on-prem and the sponsor is out until Dec 21. Stage, close date and forecast not changed here; for Vinnie to decide
- **Next step:** Tell Mel and Dan that Security chose full on-prem and the Dec 23 close is out (C-0001) — due 2026-12-11. Boyan reply confirmed done. Then wait for Boyan's budget and Kubernetes check after he consults Rajat (out until Dec 21; C-0134, inferred due 2026-12-18)
- **Last customer touch:** 2026-12-11 — Boyan replied that Security recommended full on-prem on Dec 10, 9:15 AM ET ([evidence](sources/email/2026-12-11-boyan-security-recommends-on-prem.md)), answering Vinnie's 1:1 check-in sent Dec 10, 5:03 PM ET
- **We owe them:** the Mel and Dan update (C-0001). Boyan reply confirmed done by Vinnie at 2:19 PM PT (Gmail not re-read here). Approve Richard Parnell's Trust Center access request in Vanta (requested Dec 9; C-0122, not seen approved)
- **They owe us:** Boyan's budget/resourcing check and next steps after consulting Rajat (C-0134); any remaining Security questions (C-0055)
- **People:** Boyan Marinov (Director Capital and Balance Sheet Management, Treasury; business sponsor, conditional advocate; out until Dec 21) · Rajat (out Dec 11, back Dec 14; role not confirmed here) · Cuong (technical evaluator, Databricks) · Gary Leung (security) · Richard Parnell (architect) · decision maker and signer not confirmed
- **MEDDPICC gaps:** economic buyer, decision process, paper process, champion (conditional only), budget for on-prem
- **Risks:** the on-prem risk has happened: Security recommended full on-prem (Dec 10), Boyan was hoping otherwise and says Servus IT is new to Kubernetes, so budget, staffing and timing are now open; Dec 23 close is very unlikely with the sponsor out until Dec 21; internal Azure build is a credible alternative; competitor is Azure Copilot with Sonnet and our edge is slight, so it may become a price bake-off
- **Newest source:** Vinnie, Dec 11, 2:19 PM PT (log below) · [Boyan's reply, Dec 11](sources/email/2026-12-11-boyan-security-recommends-on-prem.md)
<!-- snapshot:end -->

## December 11, 2026, 2:19 PM PT — Boyan reply done; Mel and Dan update still open

Vinnie confirmed the reply to Boyan is done. Gmail was not re-read in this update, so the sent text was not checked here. He is still updating Mel and Dan that Security chose full on-prem and the Dec 23 close is out (C-0001).

Salesforce updated: NextStep (auto-log).

## December 11, 2026 — on-prem response strategy and two drafts (unsent)

At Vinnie's request, assessed his plan for answering Security's on-prem verdict and drafted a reply to Boyan and a new note to Muhammad: [strategy and drafts](outputs/2026-12-11-on-prem-response-strategy-and-drafts.md). The plan scored 7/10, with three fixes. First, approve Richard's Trust Center request (C-0122) before asking him for a call. Second, expect Hybrid to fail: our own Nov 25 answers confirmed no Canada-only processing, no Private Link and no SIEM export. So the call with Richard, Gary and Jingsong should find which requirements were mandatory, then offer an on-prem option where Reducto carries the Kubernetes operations. Third, keep the "small next to the value across use cases" argument for Muhammad and Rajat, not Boyan, because $125K on-prem is about four times the $32.8K deal. Gmail rechecked at about 1 PM ET: no newer Servus message. Nothing sent; CRM unchanged.

Later the same day, at Vinnie's request, both notes were saved as Gmail drafts and confirmed by read-back (DRAFT label): the reply to Boyan in thread `1a261fbade77b44c` (draft `r-1797070214131197798`, message `1a26690acfa1628a`, to Boyan.Marinov@servus.ca) and a new email to Muhammad (draft `r1163857094096466917`, message `1a26690afd656762`, to Muhammad.Shalwani@servus.ca, subject "servus + reducto: quick update and a visit"). The Muhammad draft still has the placeholder "[Daniel, title]" to fill in. Not sent.

Revised the Boyan draft at Vinnie's request (same draft ID, now message `1a26693cb5c82628`, read back). It now says on-prem isn't difficult once approvals are in place and Reducto has set it up for a number of customers (Vinnie's statement, not checked here). It also asks how Security views the Azure Copilot option running Sonnet without on-prem. Not sent.

Revised the Muhammad draft at Vinnie's request (same draft ID, now message `1a2669524fb7576a`, read back). The on-site goals now draw on the [Nov 3 1:1](transcripts/meetings/gong/6469135871897944105.md): hold the leadership session he proposed, with Rajat's treasury result as the opener; meet Kathleen Hurtubise, Robert Christiansen, Thomas Hatch and Dave Mukherjee; pick the next use case (Stride equipment leasing, wire applications, card back office); and frame it as a partnership. It now says "Alberta", not Edmonton, and offers early January in case he's already out for December, which he said in November he planned to be. Not sent.

Revised the Boyan draft again (same draft ID). The update was accepted, but a read-back at 2:30 PM ET showed the previous version, saved at 19:30:25 UTC with the quoted thread. That looks like the draft open in Gmail autosaving over the update, so **the Gmail draft still has the previous text**. The new text below is in the saved copy, and has to be re-applied once the draft is closed in Gmail. It now introduces Jingsong Wang as Head of Engineering, since Boyan hasn't met him: his team would stand up and support the deployment (Vinnie to confirm), and he answered part of Richard's questionnaire (IS-04, Dec 8). The note is also shorter. Not sent.

## December 11, 2026 — Lending volume estimate added to the dossier

At Vinnie's request, added "Estimated yearly lending volume" to the [dossier](outputs/dossier/dossier.md) §2. Servus publishes balances, not loan counts, so these are Reducto estimates from Q3 FY2026 balances and assumed loan sizes: about 25–45K new loans a year, and 60–90K credit decisions counting mortgage renewals and commercial annual reviews. Boyan's 5–10K financial statements a year is one slice of that. Unconfirmed by Servus; ask for application volumes and pages per file before using it in a business case. Deal state unchanged.

Later the same day, added "Estimated pages per loan and yearly page volume" to the same section: about 55–70 pages per credit decision and 2–6M pages a year (midpoint 3.5M) if every lending use case were captured, about 40 times the current 90K pages a year. Under the current proposal's structure that is roughly $65K–$145K a year (not a quote). Corrected the earlier "10–20 times" line, which compared document counts rather than pages.

## December 11, 2026 — Security recommended full on-prem

[Refresh report](updates/dossier/2026-12-11T170700Z.md) · [evidence](sources/email/2026-12-11-boyan-security-recommends-on-prem.md). Correction to the Dec 10 entry below: the 1:1 check-in was sent, not left in Drafts. Vinnie sent it to Boyan on Dec 10 at 5:03 PM ET (a 4:49 PM copy to an older address was blocked) and asked for 20 minutes on Dec 11 or Mon Dec 14. Boyan replied Dec 11, 9:15 AM ET: Security recommended **full on-prem** on Dec 10, which he said was not what he hoped for. He needs to check the budget and internal resourcing, noting Servus IT is new to Kubernetes. He is out today and all next week; Rajat is out today and back Monday; Boyan will consult Rajat next week. No meeting was agreed. This answers the Hybrid VPC question in C-0001 (on-prem, not Hybrid VPC) and makes the Dec 23 close unlikely. CRM stage, close date and forecast were not changed.


## December 10, 2026 — 1:1 check-in to Boyan drafted (unsent)

Vinnie decided to go to Boyan one-on-one now that the assessment's Dec 9 target has passed. Drafted a short note to Boyan only (no cc), asking for 20 minutes on Mon Dec 14 or Tue Dec 15 to hear where the assessment landed, whether Security needs anything else, and what happens between a positive result and a signature; it keeps the platform-fee advocacy line. [Draft](outputs/2026-12-10-boyan-1-1-check-in-email.md), saved to Gmail Drafts (message `1a261901e2a6d19b`). Not sent. Gmail showed no Servus reply after the Dec 8 questionnaire send at this check; Richard's Trust Center request (C-0122) had no approval seen in Slack.

## December 9, 2026 (evening) — Richard requested Trust Center access

[Refresh report](updates/dossier/2026-12-10T040500Z.md) · [evidence](sources/email/2026-12-09-vanta-trust-center-request.md). At 5:48 PM ET Richard Parnell asked Vanta for full access to Reducto's Trust Center ("I'm a prospective customer"). Devin's #trust-center triage recommends Approve and tagged Vinnie as owner. Not approved as of 11:05 PM ET. This is the security review moving the day after the questionnaire went back. Next: Vinnie or a Vanta admin approves, then tells Richard (C-0122).


## December 9, 2026 — Internal: Mel 1:1 on Servus

[Vinnie/Mel 1:1 note](../../internal/meetings/2026-12-09-vinnie-mel-1-1.md) ([Granola](https://notes.granola.ai/d/not_qsr833nqxlf677)). Internal view, not customer evidence: technical eval won vs Azure Copilot and Sonnet 5.5; the security review decides on-prem vs Hybrid VPC and its answer is expected by Fri Dec 11; ~$32K today, expansion (mortgage underwriting, auto financing) is the prize. Stays Q4 Best Case. Mel asked Vinnie to plan an on-site visit in Alberta with Daniel to meet the broader org and reduce dependence on Muhammad (C-0120).

## December 8, 2026 — questionnaire sent to Richard

The "Not yet sent to Servus" line in the Dec 8 PM entry below is wrong. Vinnie sent the completed security questionnaire to Richard Parnell at 3:55 PM ET on Dec 8, Gmail `1a25770cfd1f69f6`, thread "Re: Reducto + Servus: mapping architecture, ground truth and next steps". C-0092 is closed. Next is to wait for Richard and Security to review it, then book the security discussion (C-0055).

## December 8, 2026 PM — security questionnaire complete internally

Jingsong answered IS-04 (independent pen test May 2026 by Atredis Partners; scope included data separation and customer isolation). Devin's .docx in the thread now has all 20/20 answers, including Ryan's corrections (no static egress IPs for the storage firewall, US and EU residency only, org-scoped API keys, log retention split 12 hours / 30 days, ARN removed). TrustMeBot's later post still lists pending items and the shared Google Doc may be stale: use Devin's latest .docx. Not yet sent to Servus. [thread](https://reductoai.slack.com/archives/C0CLQ3UG4RX/p1796675880428279) (C-0092)


## December 8, 2026 AM — security questionnaire nearly complete (Slack)

- Devin filled the remaining Jingsong/Raunak items in the .docx; only IS-04 (pen-test scope) is pending for Jingsong, and the shared Google Doc lacks Devin's answers. Hybrid VPC supports BYO Bedrock/Vertex, not BYO Azure OpenAI. Ambar cleared Vinnie and Ryan to finalize. [thread](https://reductoai.slack.com/archives/C0CLQ3UG4RX/p1796707838998609?thread_ts=1796675880.428279&cid=C0CLQ3UG4RX) → C-0092

## December 8, 2026 — Boyan's reply is the latest touch

Salesforce logged an inbound from Boyan Marinov at 3:38 PM ET on Dec 7, subject "Re: Reducto + Servus: mapping architecture…". That is five minutes after Richard Parnell's 3:33 PM ET email, so it is the last customer touch. The body was not copied here. Richard's questions, and Ryan handling the answers, still stand.

## December 7, 2026 — Richard Parnell sent more security questions

Gmail recheck: Richard Parnell replied at 3:33 PM ET on Dec 7 (`1a2523622d9376ed`) with additional questions attached, some already answered below, and asked for the unanswered ones. Ryan is handling the answers. This resolves the triage conflict with C-0017: that item stays closed because the Dec 4 deployment reply to Boyan (`1a23f87b69d31870`) was sent. Richard's message is a new ask, not evidence the Dec 4 send failed.

## December 7, 2026 — triage: security answers due 10:15 AM Tuesday

Dec 7 evening triage lists security answers to Richard Parnell as due Tue Dec 8, 10:15 AM ET. This conflicts with the snapshot's "Dec 4 answers sent" line and with closed C-0017, whose evidence is the Dec 4 Gmail send `1a23f87b69d31870`. Gmail was not rechecked this pass, so the Dec 4 send is not undone.

## December 7, 2026 — Backfill from internal Granola meetings (Oct 1–Nov 18)

- Nov 9 and Nov 16: the competitor is Azure Copilot running Sonnet. Reducto has only a slight accuracy edge on these documents, so cost is likely to decide; risk of a price bake-off. Mohammed Shalwani is the champion. [not_1bjw6y1w7rciuw](https://notes.granola.ai/d/not_1bjw6y1w7rciuw) · [not_kqg3m4zrc30f5o](https://notes.granola.ai/d/not_kqg3m4zrc30f5o)

Source: internal meeting notes in `internal/meetings/`, captured in the Dec 7 backfill. These are internal readouts, not customer statements.

## December 7, 2026 — CRM amount reconciled: $32,800, not $80,000

The Dec 4 Salesforce readback shows Servus Credit Union Land (`006an00000xGpyAAAS`) at **$32,800**, Best Case, 3. Technical & Business Validation, close 2026-12-23 ([snapshot](../../shared/salesforce-updates/updates/2026-12-04-forecast/salesforce-snapshot.json)). That equals the $25,000 platform fee plus $7,800 usage (390K pages at $0.02) in the [Nov 24 cost curve](outputs/2026-11-24-cost-curve/README.md). The $80,000 / Jan 15, 2027 figures in the Nov 2 and Nov 16 entries below, and the "does not reconcile" point in today's [risk refresh](outputs/2026-12-07-key-risks-refresh.md), are superseded. The pricing is still an internal assumption, not customer-accepted terms.

## December 7, 2026 — key risks refreshed

[Refreshed risk list](outputs/2026-12-07-key-risks-refresh.md) updates the Nov 30 assessment with the Dec 2–4 evidence. Top risks: the Dec 9 Security Assessment may push toward on-prem, which changes price, timing and staffing; there is no verified line to Security before the verdict; the internal Azure build is still credible; the decision owner and signer are unknown; Dec 23 is a seller target; the schemas and Databricks flow are unfinished; and the CRM amount ($80K at the Nov 2 read) does not reconcile with the $25K + usage proposal. Gmail was disconnected, so no buyer reply after Dec 4 was checked. No outbound or CRM action.

## December 7, 2026 — correction: Boyan reply was sent December 4

Vinnie sent the deployment answers to Boyan (cc Cuong, Ryan, Yichuan, Gary, Quamran, Richard) on December 4 at 12:29 a.m. ET, Gmail message `1a23f87b69d31870`; original text in [the sent-email source](sources/email/2026-12-04-seller-deployment-answers.md). The December 3–4 entries below that call it an unsent draft are superseded. The sent text gives 1–4 weeks for on-prem stand-up after approvals and access (Sid's estimate was 1–3), and proposes 30 minutes with Servus Security on Dec 7 or 8 and 20 minutes with Boyan after the Dec 9 assessment. No reply or booking verified; Gmail was disconnected at the Dec 7 check. Still open: the Hybrid VPC fee report-back to Mel and Dan (C-0001) and unconfirmed support items (runbook, named engineer, managed-cluster price).

## December 3, 2026 — reply to Boyan's deployment questions drafted

[Unsent draft](outputs/2026-12-03-boyan-deployment-questions-reply-draft.md) answers Boyan's three Dec 2 questions from [Sid's complete Slack answers](sources/slack/2026-12-03-sid-deployment-timeline-thread.md). On-prem: 1–3 weeks to stand up once Servus has approvals and access, with approvals, Databricks integration and validation adding to the overall path. SaaS is fastest and limited mainly by integration; Hybrid VPC adds a short provisioning step. Kubernetes: hands-on setup support, with Servus owning maintenance unless it contracts Reducto separately. Not confirmed: a formal knowledge-transfer plan or runbook, a named engineer, or a price for managed cluster support. No send.

**December 4 revision:** at Vinnie's request, the draft now asks for 30 minutes with the Servus Security team on Dec 7 or 8, before the assessment ends, and 20 minutes with Boyan after Dec 9 to review the outcome and next steps. Answers go out by email; the calls are for shaping Security's deployment recommendation and finding the decision owner, signer and purchasing steps. No call booked, no send. The final text is in Gmail as reply-all draft r6392354117400436282 in thread 1a18520d16844a39 (To Boyan and Cuong; cc Ryan, Yichuan, Gary, Quamran, Richard), verified by read-back. [Receipt](sources/email/2026-12-04-boyan-deployment-reply-gmail-draft-receipt.json). Not sent.

## December 3, 2026 — Sid provided a conditional setup estimate

[Sid’s final estimate](https://reductoai.slack.com/archives/C0CP0DRSEBT/p1796326138309119) is 1–3 weeks for full self-hosted setup after approvals and access with an Azure environment ready, not contract to production. [Sid's setup/support reply](https://reductoai.slack.com/archives/C0CP0DRSEBT/p1796324381843999) says SaaS is quickest and buyer integration is the main variable; Hybrid adds provisioning, and the 15-minute example referred only to Hybrid provisioning. Reducto can help with Kubernetes setup; Servus would own ongoing cluster maintenance unless separately contracted. Confirm AKS staffing and handover, Databricks validation and production approval separately, and clarify the requirement that might rule out SaaS or Hybrid. Dec 9 still assessment target. Copy-ready explanation provided to Vinnie; no customer send verified.

## December 2, 2026 — Buyer targets December 9 security assessment

[Boyan's Dec 2 reply](https://mail.google.com/mail/u/0/#all/1a238bb07b4c6645) says Servus is clearing the path for Reducto and aims to finish Security Assessment on December 9. This is an assessment target, not purchase approval or a signature date. Security will recommend the deployment model and expects to send questions on what would make SaaS or Hybrid VPC acceptable. Boyan described SaaS/Hybrid as a fairly direct path; full on-prem adds internal infrastructure, timeline, staffing, skills and cost gates. He thanked Vinnie for the documentation access; individual reviewer access remains unverified.

Boyan asked for contract-to-production estimates for SaaS and full on-prem and for hands-on AKS implementation and knowledge transfer. Vinnie [already asked Sid and Ryan](https://reductoai.slack.com/archives/C0CP0DRSEBT/p1796249317193539); no engineering reply was visible at the December 2 check. The prior one-week estimate applies only to Hybrid setup, not overall production readiness. Separate environment provisioning, a validated Databricks workflow, and customer production sign-off; confirm who can support AKS, what they own and whether they can provide a runbook and hands-on handoff before promising dates or staffing.

## November 30, 2026 — Servus docs access reported; reviewer readback pending

In the [same-thread reply](https://mail.google.com/mail/u/0/#all/1a22e8e6abd6d924), Vinnie told Cuong he enabled on-prem and hybrid VPC documentation for the Servus organization and provided sign-in instructions for Cuong, Gary and Richard. This is a verified sent statement, not independent verification that the permission took effect or that the three reviewers opened the page. It supersedes the earlier unanswered access request below. Do not describe the access issue as resolved until the reviewers confirm or access is independently verified.

Vinnie also asked Boyan whether a preferred option emerged versus internal Azure, the expected Security Assessment timeline, and which decisions or approvals remain afterward. No buyer answer was visible at the November 30 check; see Boyan’s December 2 reply above. Do not infer vendor selection, security approval or a signature date.

## November 25, 2026 — missing Gmail draft recreated

User reported prior draft absent. Fresh Gmail thread and draft list confirmed it was missing; cause unknown. Created a NEW reply-all draft r-2755792207680758729, message 1a213780dffe626a, in existing Servus thread 1a18520d16844a39. Confirmed complete approved HTML followed by quoted reply history, DRAFT status, all intended recipients, and presence at top of Drafts on two separate reads. Not sent. Attachments still pending. This supersedes the prior draft identifier. [Receipt](sources/email/2026-11-25-boyan-gmail-draft-recreated.json). Browser inspection was unavailable due to executor symlink configuration; verification used Gmail tools.

## November 25, 2026 — Gmail reply-all draft verified

At user request, updated existing Gmail draft r1030564931405803645 in thread 1a18520d16844a39 with the complete approved recap and Ryan technical response. To Boyan; cc Ryan, Cuong, Yichuan, Gary, Quamran and Richard, matching current participants. Reply headers point to Gary's security-question message. Full HTML body, DRAFT status and thread verified by read-back. No send. Deck and recording files remain unattached. [Receipt](sources/email/2026-11-25-boyan-gmail-draft-receipt.json) · [Saved HTML](outputs/2026-11-25-boyan-gmail-draft.html).

## November 25, 2026 — complete combined Boyan follow-up

User approved the concise recap and requested Ryan's complete technical response be incorporated. [Latest unsent combined draft](outputs/2026-11-25-boyan-complete-followup-draft.md) includes the recap, Friday recommendation question, debrief proposal and full supplied technical substance. No source send, attachments or meeting booking performed; no buyer acceptance inferred.

## November 25, 2026 — concise Boyan recap draft

User approved the prior substance and requested a shorter call recap and next steps. [Revised unsent email](outputs/2026-11-25-boyan-friday-followup-recap-draft.md) references Ryan's prepared answers without reproducing them, asks what Boyan/Cuong plan to recommend Friday, and proposes a debrief. No customer response or outbound action established.

## November 25, 2026 — Friday follow-up and supplied technical answers

[Unsent follow-up draft](outputs/2026-11-25-boyan-friday-followup-draft.md) asks about the intended Friday recommendation and proposes a debrief. Ryan's full user-supplied technical answer is [preserved](sources/email/2026-11-25-ryan-hybrid-vpc-user-supplied.txt); source email status and customer acceptance were not independently verified. Draft preserves public Azure blob access, US processing/job metadata, retention exceptions, no Azure Private Link/SIEM feed, SCIM confirmation and internal-approval timing caveats. No attachments, external draft, send or calendar action performed. [Update](updates/2026-11-25-boyan-friday-followup-draft.md).

## November 25, 2026 — manager forecast review

[Call recap and manager assessment](outputs/2026-11-25-boyan-call-manager-review.md): Q4 upside, not commit; current judgment favors a slip. Boyan remains conditional, final authority and Purchasing timing are unknown, and Richard's security acceptance is open. Project budget and reasonable pricing support a real opportunity. Dec 23 is seller proposed. Fresh Gong at 24:33 says $7,800 usage, conflicting with the earlier Granola-based $700–$800 note; reconcile actual deck/scope. [Dated update](updates/2026-11-25-manager-forecast-review.md). No CRM or outbound change.

## November 30, 2026 — decision authority, signature and timing risks made explicit

[Exact decision/signature exchange and visible follow-up record](updates/2026-11-30-decision-signature-and-timing-risks.md). At 32:46 Vinnie asks who makes the final vendor decision; Boyan explicitly says he does not know and says organizational priorities can override his recommendation. At 37:40 Vinnie asks the steps to a signed agreement, Boyan defers to Cuong, and Cuong only identifies a likely move to Purchasing after SGAC, with subsequent steps unknown. No signatory is identified; do not imply Boyan was directly asked to name the signer. Decision authority and the path to signature are a major independent risk. Timing is also a major independent risk: no assessment completion or purchasing schedule is confirmed, a third-product evaluation could delay selection, and the one-year project horizon is not a buyer-committed purchase deadline. Establish the selection owner, spend approval, authorized signatory, purchasing steps, accountable owners and dates. These are discovery gaps, not new buyer commitments.

## November 30, 2026 — risk assessment and recommendation clarification

[Risk analysis and Boyan’s exact recommendation context](outputs/2026-11-30-key-risks-and-boyan-recommendation.md). Boyan says he cannot recommend from accuracy alone while the competing outputs are similar and technical-team answers are missing. His willingness to recommend Reducto if Azure needs six months or cannot meet Databricks needs is conditional; neither shortcoming is established. His ability to recommend and his lack of final authority are distinct. Treat him as an engaged business sponsor with conditional advocacy, not a validated committed champion. Main risks: security requirements may require separately scoped deployment/economics; internal-option total cost and delivery remain unproven; authority and process are unclear; schemas/integration are unfinished; assessment and procurement timing are unconfirmed. Next discovery should obtain a comparative remaining-work plan and security acceptance criteria, then establish Boyan’s recommendation and final approval owner. No new buyer commitment or source-system action.

## November 30, 2026 — latest-call and email account update

[Internal account update](outputs/2026-11-30-servus-account-update.md) drafted from the now-retrieved [complete available November 24 Gong transcript](transcripts/meetings/gong/9037099527904132160.md) and [original latest buyer messages](sources/email/2026-11-30-update-source-messages.md). The full Gong text supersedes the earlier coverage gap for this call; the earlier Circleback/Zoom limitation remains historical provenance.

Cuong describes his Databricks notebook test as working but inconclusive (12:08); another pass is required. Boyan estimates the financial-statement schema at 50–70% complete and says the credit-application schema needs significant work (28:17). Seller-proposed SaaS/Hybrid annual fee is $25K plus $0.02/page; Boyan welcomes the reduction and calls pricing reasonable (37:37), but no accepted commercial terms are evidenced. Speed could support a recommendation; Boyan explicitly remains an unbiased evaluator, final authority is unknown, and organization priorities can override his recommendation (31:19–33:26). December 23 was a seller-proposed target, not a buyer commitment. The November 25 written response refines setup to about a week of hands-on work after terms, with internal approvals setting the overall schedule; it is a seller estimate.

Boyan's November 27 email makes Security Assessment the next gate; Cuong's November 30 documentation-access request shows continuing diligence. Next steps: arrange approved access for Cuong/Gary/Richard, support assessment questions, validate the Databricks flow, confirm requirements for Canadian processing/private connectivity, and discover the assessment owner, timing and downstream decision/purchasing path. None of these steps has been executed by this task. No security approval, vendor selection or buyer-committed close date is established.

## November 30, 2026 — deployment-document access pending

[Cuong reported that he could not open Enterprise Deployment Options](https://mail.google.com/mail/u/0/#all/1a22d70903562126) and asked for himself, Gary Leung, and Richard Parnell to have access during the Security Assessment. [Platform notes](https://reductoai.slack.com/archives/C08P05JKAR0/p1795458729679979) describe an organization-level option covering the gated on-prem documentation. Before any change, have the authorized owner confirm the exact Servus organization, all three reviewers’ membership, and whether organization-wide scope is appropriate. If narrower sharing is needed, ask Ryan for an approved external copy of the specific document. The existing written security answers are separate. No access grant, recipient confirmation, or assessment date verified.

## November 27, 2026 — internal Security Assessment is the next gate

Boyan’s [November 27, 9:27 p.m. ET update](https://mail.google.com/mail/u/0/#all/1a21ffafc45f6d4b) confirms the materials helped Servus prepare its presentation. The next step is Servus’s internal Security Assessment, and any decision depends on its outcome. Servus may send security or architecture questions. No assessment date, vendor selection, or purchasing approval was stated. Keep the existing architecture answers ready for Ryan to validate if questions arrive; do not treat the seller’s December target as a buyer milestone.

### Evidence to have ready if Servus asks

- **Subprocessor retention:** In a [November 27 internal engineering reply](https://reductoai.slack.com/archives/C09UM59D9DY/p1795810434163409), Mark confirmed that Reducto’s DPA covers the zero retention Reducto has with its subprocessors. This confirmed that one point, not every item in the thread. If Servus needs contractual evidence, have Ryan get the current approved clause and confirm its applicable scope with Mark before quoting it.
- **Malware scan before processing:** If this is an acceptance criterion, verify in a buyer-approved test environment that Servus’s submission flow waits for a clean Defender verdict on the same blob and ETag (or immutable version) before releasing it. A pending, missing, error, unscanned or malicious result should hold submission. [Microsoft’s pre-processing guidance](https://learn.microsoft.com/en-us/azure/defender-for-cloud/defender-for-storage-configure-malware-scan#make-your-applications-and-data-flows-aware-of-malware-scanning-results) distinguishes upload from scan completion.
- **Splunk evidence:** If needed, trace a synthetic input read and scoped output write from a known UTC test window into [Azure Blob diagnostics](https://learn.microsoft.com/en-us/azure/azure-monitor/reference/tables/storagebloblogs), then have Servus confirm receipt in its Splunk workspace. Record the operations, status and correlation identifiers where available. This would verify customer-side storage logging, not a Reducto audit feed. No scan gate, diagnostics delivery or Splunk ingestion has been observed.

## November 25, 2026 — before sharing the Treasury deck

[Cost-basis reconciliation and council gates](updates/2026-11-25-cost-basis-and-council-gates.md). On the Nov 24 call, $700–$800 at 2¢/page implied 35K–40K first-year pages, versus the wider internal 390K/$7.8K usage model. Verify the presented deck, both scopes and written $25K deployment terms before sharing. The ~798K-page crossover uses the eight-file median and disappears under the same sample's aggregate per-page rate. Boyan's recommendation is conditional, Friday may lead to Purchasing or more assessment, and Dec 23 is a seller proposal. The buyer draft remains unsent and omits pricing.

## November 24, 2026 — Boyan discovery priorities

Vinnie explicitly states that Reducto’s vendor-of-choice status and whether Boyan/Cuong will recommend Reducto on Friday are unknown. [Saved questions and visible task record](outputs/2026-11-24-boyan-discovery-priorities.md) prioritize the recommendation, exact committee decision, final decision/spend authority, remaining technical/security acceptance, buy-versus-build rationale and urgency, procurement/legal/onboarding path, and a booked post-Friday checkpoint. Paper-process steps are proposed discovery, not established Servus requirements. No new buyer commitment or source-system change. Latest GitHub context was read; local execution/sync remained unavailable because the executor rejected the symlinked writable root.

## November 24, 2026 — median processing-cost comparison visual

Vinnie requested a presentation comparison of Azure's 5.13¢ median cost/page and Reducto's quoted 2¢/page. Created [standalone slide exports and a Claude Design prompt](outputs/2026-11-24-median-cost-slide/README.md), not an edit to the current presentation. The supported callout is 61% below the sample median of document-level rates. The readable footnote preserves Azure's 1.97¢ aggregate sample cost/page and excludes Reducto's annual fee/additional charges. It does not assert 61% lower total spend. [Transcribed screenshot observations and calculations](outputs/2026-11-24-median-cost-slide/calculations.json) preserve all eight data points; source costs are rounded. Earlier cost/deal evidence remains below.

## November 24, 2026 — Databricks/Copilot integration assessment and chart-slide prompt

Reviewed the complete [Devin Slack thread](sources/slack/2026-11-24-devin-databricks-thread.md) and verified the Microsoft/Reducto docs. [Assessment and corrections](outputs/2026-11-24-databricks-copilot-assessment.md): Copilot Studio/Power Automate has supported Databricks SQL and job-trigger routes. A per-record SQL INSERT path is not mandatory; a proposed storage-plus-job route can write Delta using Databricks compute. Existing entitlements, private networking, identity, and human review determine remaining effort. No Servus-specific timing or complexity advantage is measured. The proposed hosted Reducto route calls an external API from a Databricks job; it does not run entirely within Databricks. Avoid the unbalanced three-versus-eight-step comparison, unverified production references and unconditional same-day production claims.

Prepared the requested [Claude Design prompt](outputs/2026-11-24-cost-curve/claude-design-slide-prompt.md) to add one chart slide without altering existing colors, formatting or slide content. It preserves the illustrative $25K annual fee + $0.02/page curve and does not invent break-even. No deck or external messages were modified.

## November 24, 2026 — illustrative $25K annual-fee cost visual

Vinnie requested a presentation chart of total cost versus extracted pages, using a $25,000 annual platform fee. Created the [annual cost curve and vector exports](outputs/2026-11-24-cost-curve/README.md) at the previously discussed $0.02/page: $32,800 at 390k annual pages, $45,000 at 1M, $65,000 at 2M. The reduced fee is an illustrative requested assumption; approval, offer and customer acceptance are not established. Vinnie selected annual total cost as the comparison basis, but the internal solution's annual dollar amount is still pending. No break-even point is fabricated. The existing $50K historical discussion and earlier evidence remain preserved below.

## November 24, 2026 — call critique and today's presentation-review plan

[Critique of the November 23 call](outputs/2026-11-24-last-call-critique.md) · [November 24 call plan](outputs/2026-11-24-boyan-presentation-review-plan.md) · [Dated update](updates/2026-11-24-call-critique-and-presentation-prep.md).

**Next meeting:** November 24, **4:00–4:45 PM America/New_York**, confirmed in connected Granola calendar metadata. Invitees include Boyan, Cuong, Yichuan, Gary, Ryan and Vinnie; actual attendance is not established. Existing mailbox evidence records Boyan/Yichuan accepted and Quamran tentative. Boyan and Cuong are expected to present to the November 27 infrastructure committee; clarify whether its requested action is guidance, architecture validation, pilot authorization or vendor selection. No purchase approval is established.

**Coaching assessment:** the direct question about why Servus would choose Reducto and the follow-up with technical evaluators advanced discovery. Offering a lower price before resolving integration effort, operating costs and the fixed fee weakened the case. Reconcile USD, pages versus documents, included endpoints and fixed-fee terms in writing. At the discussed equal two-cent Split/Extract page rates, splitting does not inherently save money.

**Economics, conditional planning analysis:** Boyan's November 18 rough Treasury assumptions are 300k upfront pages and 90k annually, including financial statements and credit applications. At the discussed $0.02/page, usage would be $6,000 upfront and $1,800 recurring annually, or $7,800 combined. If $50K applies each year, combined year-one total is $57,800 and subsequent annual total $51,800 before extras. Fee recurrence, endpoint coverage, deployment applicability and inclusions remain unverified; these are not quotes or committed consumption. The eight-file financial-statement comparison does not establish credit-application economics or production acceptance. Broader funded workloads are not yet established.

**Today's proposed outcomes:** agree a target extraction / human validation / Databricks design with the architects and a named validation task; resolve mandatory deployment/security constraints with Gary; prepare a comparable total-cost view; identify Friday's exact decision and subsequent approval path. Ryan/Vinnie should prepare engineering-verified integration material and internally confirmed written terms. Proposed owners and dates must be agreed during the call. Current deck delivery remains unverified; the targeted fresh Gmail search returned seller drafts only.

**Evidence:** reviewed the existing [full available Gong transcript](transcripts/meetings/gong/4619916970314337916.md) and preserved all 39,517 exposed characters of an independently retrieved [Granola transcript](transcripts/meetings/granola/2026-11-23-testing-results.md), plus [fresh notes/calendar metadata](sources/granola/2026-11-24-testing-review-and-calendar.json). [Source registry and coverage](sources/2026-11-24-call-critique-evidence.json). No live CRM read/write, external communication, pricing approval or presentation edit occurred in this task. Earlier dated evidence remains below.

## November 3, 2026 — Muhammad executive briefing review

[Full available Gong transcript](transcripts/meetings/gong/6469135871897944105.md), 29,814 characters verified against all 19 source chunks. This is the customer review of the draft executive deck, not a completed broader executive session.

- **Expansion gate (19:54–23:26; 27:11):** Muhammad recommends broader leadership discussions after a successful Treasury POC with Rajat and Boyan. Rajat's visible sponsorship of a successful result is the proposed entry to wider Servus. Muhammad explicitly says expansion remains contingent on POC delivery; no rollout, budget or purchase is committed.
- **Stakeholders (22:26–23:26):** Muhammad identifies Thomas for data infrastructure, Kathleen for distribution-strategy triage and Robert for a large team with manual processes. These are his role descriptions, not verified signing authority. He also references Dave Mukherjee and business insights. Resolve names/titles before outreach.
- **Candidate workflows (12:00–13:00; 21:29):** equipment/Stride and credit-card backend processing are expansion possibilities. Muhammad reports roughly 70% of wire-application documents returning due to missing validation; this is an attributed estimate, not an audited baseline. His comments about protectionism are opinion, not established motive.
- **Deck direction (19:23–21:22; 25:08):** Vinnie will condense the deck and send it for Muhammad's review, targeting end of week or Monday November 9. Muhammad cannot review before next week and wants high-sensitivity customer examples such as Harvey. Delivery is not verified; retain the existing deck as a draft.
- **POC next step (23:26–25:08):** Vinnie proposes another one or two weeks and reconvening on exact success criteria/Databricks schema, with a possible 1,000–2,000-document test. These are seller proposals, not an agreed test volume or completion date. His report of Boyan's favorable current-liability feedback is secondhand in this call; ground truth, scorecard and acceptance remain open.
- **Commercials (19:54–20:17):** pricing has not yet been discussed according to this exchange. Previous CRM amounts/close dates remain seller forecasts.
- **Separate introduction (17:01–18:19):** Muhammad offers an introduction to David Raju, described by him as CEO of People's Trust; Vinnie welcomes it. Introduction completion and current external title are not verified, and this is not Servus expansion revenue.

Source transcription may contain name errors. The available text ends at 28:00 while provider duration is 1,947 seconds; all exposed chunks were preserved, but that does not establish complete audio coverage. No messages, CRM edits or outreach were performed by this sync. Earlier dated evidence remains below.

## November 2, 2026 late evening — executive PowerPoint created

Created the [editable executive PowerPoint](outputs/executive-deck/servus-document-infrastructure-working-draft.pptx) through Reducto Office, using the dossier, prior prompt and newly installed presentation-specific Reducto design skill. It contains 10 main slides, 6 appendix slides covering all 22 offering areas, and presenter notes for Adit and Vinnie. The supplied logo and embedded Roobert fonts are included. All slides were rendered and inspected; export integrity and object bounds were verified.

The [separate Muhammad review guide](outputs/executive-deck/muhammad-review-guide.md) supports choosing the executive audience, themes, relevant examples and agenda. The [source / verification ledger](outputs/executive-deck/author-source-ledger.md) records factual boundaries and the brand update from the earlier prompt. [Dated task update](updates/2026-11-02-executive-deck-created.md). Next: review with Muhammad and revise before Adit presents. No broader executive session, evaluation outcome or expansion project was confirmed by creating the deck.

## November 2, 2026 late evening — executive deck for Muhammad's feedback

Vinnie confirmed the active relationship with **Muhammad Shalwani, Head of Partnerships** and clarified the presentation goal: prepare **the first draft of the actual executive deck Adit and Vinnie will ultimately present**, then review it informally with Muhammad. Muhammad should help choose **the executive audience, themes and agenda**; the draft should be polished enough to circulate. Adit should present Reducto's product/vision and potential role as shared document infrastructure across Servus's use cases and business lines.

Created the [Claude Design prompt](outputs/2026-11-02-servus-executive-deck-claude-design-prompt.md), using the dossier and Reducto design guidance. It proposes ten core slides plus six appendix slides covering all 22 offering areas, separate reviewer notes/questions, draft speaking roles and a proposed 40-minute agenda. These are editable draft choices. The prompt is the deliverable; no slide deck or executive meeting was created. [Direction and source coverage](updates/2026-11-02-executive-deck-direction.md), [visible request/clarification capture](sources/session-history/2026-11-02-executive-deck-prompt.json).

## November 2, 2026 evening — business line dossier and live state reconciled

Created the [Markdown dossier](outputs/dossier/dossier.md) for all identified customer businesses, disclosed subsidiaries, partner offerings and institutional services: 22 offering areas, plus indirect interests and shared functions. Each has a proposed Reducto application, fixed Atlas workflow, document-agent task, benefit and validation measure. It applies Vinnie's supplied product model and distinguishes fixed orchestration from guaranteed identical AI outputs. Business-line expansion is proposed; the current Treasury/credit extraction use case remains the supported starting point. [Update and source coverage](updates/2026-11-02-business-line-dossier.md).

**New live evidence supersedes the older stage statement below:** Salesforce now reports **3. Technical & Business Validation**, amount 80,000 in unverified CRM currency, Best Case, expected close January 15, 2027. Economic-buyer/champion contact lookups remain empty. Vinnie owns the account/opportunity; Elliot Goldwater owns the four relevant existing contact records. [Fresh bounded CRM reads](sources/salesforce/2026-11-02-dossier-live-read.json). No CRM fields changed in this research.

**Calendar checked:** the November 3 Vinnie/Muhammad executive-briefing/roadmap event is confirmed for **1:30–1:45 PM America/New_York**. This is the current booked 15-minute slot, distinct from older email requests for 30 minutes; it does not establish a broader CEO session. [Calendar evidence](sources/calendar/2026-11-02-muhammad-event.json).

Ryan's [October 30 sent reply](sources/email/2026-10-30-ryan-configuration-reply.json) was freshly retrieved in full available plain text. V2 maps during extraction; V3 extracts printed lines then proposes a separate rules-based mapping step intended for Servus Databricks. Both are working drafts, not held-out benchmark wins. His hierarchy-agent idea is a proposal; Parse/Extract alone do not produce that hierarchy. Attachments were identified but not fetched. Ground truth completion, security approval, accepted scorecard and funded buyer remain unconfirmed.

Public research confirms conversion completed October 2–4 and distinguishes current partner-delivered insurance/trust/payment/workplace services from owned businesses. Registry operating scope, legacy Concentra-versus-Stride routing and indirect-interest workloads need validation. Source coverage is recorded without claiming complete live all-platform history or archive sweeps. [Registry](sources/research/2026-11-02-dossier-source-registry.json), [sanitized visible chat export](transcripts/codex/01a19f6b-3f3c-73da-889a-66ef9bc9b0de.md).

## November 2, 2026 — Salesforce MEDPICC and next steps verified

[Update report](updates/2026-11-02-medpicc-refresh.md) and [before/after source record](sources/salesforce/2026-11-02-medpicc-refresh.json). Updated Servus Credit Union Land, including all eight MEDPICC narrative fields, immediate next step/date, Mutual Action Plan and Deal Notes; all 12 changed fields verified by read-back. Next Step Date: November 3. Budget authority, qualified buying champion, security clearance, accepted scorecard and POC kickoff remain unconfirmed; their uncertainty is recorded.

Current Salesforce activity adds evidence beyond the older October 30 account notes: Ryan's configuration response was sent October 30 (Task 00Tan00001YWq5sEAD), and Vinnie's November 3 sponsor-discussion invite confirmation plus acceptance are logged (00Tan00001YR3QuEAL / 00Tan00001YSdGwEAL). These supersede the earlier unsent/unconfirmed status for those specific actions. No fresh calendar timezone verification was performed. Muhammad's direct signature identifies Head of Partnerships, correcting the older CRM CFO description. Azure Document Intelligence is the named comparison. Boyan's ground-truth progress update is expected in the first half of this week (November 2–4); no completed dataset or evaluation start is established. Stage remains 2. Scope.


## October 28, 2026 — proposed CEO vision session

Vinnie requested an [unsent email to Muhammad](outputs/2026-10-28-muhammad-ceo-vision-email.md) proposing a 30-minute session with Reducto's CEO about product vision, roadmap and broader document workflows at Servus. The draft positions Rajat's use case as a starting point and suggests business-logic-driven document review, lending support, memos and customer communications with human oversight. These are proposed possibilities, not confirmed implementation scope, product commitments or a booked meeting. The drafting chat relied on Vinnie's supplied context; no new customer email or meeting source was retrieved. [Conversation and coverage](transcripts/codex/01a183bb-4259-79d1-8b1a-1ad30bd253ee.md).

## October 28, 2026 — extraction schema and evaluation discussion

Source: [Boyan / Ryan — Reducto Extraction Schema Sync, noon Eastern](transcripts/meetings/gong/3741759506428605608.md). The complete available Gong text is preserved with speakers and timestamps. The October 28 archive backfill independently refetched this call and found three verified Servus calls; the earlier export remains archived. Participants: Boyan Marinov, Yichuan Cao, Cuong (Gong label “Clieu”), Ryan Clymer and Vinnie Vaswani. The absent security reviewer was referred to as Gary near the end; his approval is not established.

- **Evaluation scope:** Boyan described samples for 10 members: 11 credit applications and 19 financial statements (11:22–11:50). Ryan described two reusable schemas and no document-specific tuning; that is a seller statement, not measured validation (13:29). Boyan wants hands-on configuration access and development effort included in evaluation (07:30).
- **Proposed benchmark:** Boyan proposed ground truth for the initial 10 member examples and a separate 10-example holdout, comparing Reducto with Azure Document Intelligence (45:17–49:53). He explicitly said the process still needs internal technical-team agreement. Security is a gate; if both tools pass, he identified accuracy, time to output, functionality and product capability as comparison factors (48:17). No winner, approved POC start date or acceptance threshold was agreed on this call.
- **Mapping and architecture:** Servus wants existing financial-statement labels mapped to standard labels, with new labels flagged for review and approval (34:34–35:35). Ryan said the base API can use static mappings and flag new values; downstream approvals and schema updates require Servus logic or a separate Atlas design (39:21). Boyan proposed separate core API and Atlas evaluations (40:38). Atlas scope, cost and data handling remain open.
- **Volume and integration:** Boyan used approximately 50,000 existing documents as a planning example, followed by a live ingestion service feeding a database (41:23–43:46). This is not a contracted volume or forecast of recurring monthly usage. Databricks ingestion logic was described as Servus-owned for the API approach (26:31–27:14).
- **Security questions remain open:** The team asked about subprocessors, frontier-model use and future model changes (27:20–30:21). Ryan described feature-dependent subprocessors; Vinnie's later general retention/data-sharing statement did not resolve those specifics. Obtain written, feature-specific clarification for the security reviewer rather than treating the call as security approval. Atlas data retention/residency was explicitly identified as a separate consideration (38:13).

### Owners and next actions from the call

- **Boyan:** Review current outputs, prepare ground-truth Excel linked to source filenames, clarify mapping examples, align the internal evaluation plan, and return with a rough next-step timeline that week (44:24–45:17, 47:30, 50:12). No later completion is established here.
- **Ryan:** Provide two or three illustrative architecture diagrams; Boyan and Cuong accepted the offer (43:46–44:18). Send remaining schema questions and refine the schema after feedback (44:24).
- **Vinnie:** Share this and requested earlier recordings, plus the trust-center link, for the technical/security team (00:13–00:36, 51:40–52:03). These are recorded commitments; this sync did not send anything.
- **Servus technical team:** Review API versus Atlas architecture, confirm the evaluation method, obtain security review, and establish timing. Boyan planned to forward the Studio access email to Cuong and Yichuan (50:12–51:14).

Commercial terms, buyer/signing authority, approved success thresholds and a firm evaluation date remain unconfirmed by this call. Preserve the older business-driver and deadline evidence in the historical conversations below; this update does not replace it.

This index was assembled on 2026-10-28. It locates preserved work; it does not assert a newly verified deal status.

## Recent conversations

- [Refine Servus vision email](transcripts/codex/01a183bb-4259-79d1-8b1a-1ad30bd253ee.md)

- [Check Gong MCP transcript access](transcripts/codex/01a183ac-1eb9-7d42-be49-dd4615401a1c.md)

- [why is Servus considering Reducto in the first place?](transcripts/codex/01a17974-c75f-7831-9336-c1b9ffcced0a.md)
- [meetign with Rajat and Boyan today to kickoff the POC, they gave us a rough understanding of what they want the schema to look like. what do I need to find out to progress this deal? 

Act like you are a seasones sales leader coaching me on how to get the deal done](transcripts/codex/01a1693a-82a3-7eb0-a1cc-5766805d248a.md)
- [I am meeting with Arth Bora on my team. He is an engineer at Reducto and I invited him to the call on Friday with Rajat and Boyan. 

Please recap the opportunity so I can have bullet points to talk about and then provide me with things he should know to help prepare for this call. The customer will obviously need help with getting their schemas right and being able to confidently extract values from their docs, and Arth is the best guy for the job.](transcripts/codex/01a1648e-244f-7af1-8608-2d09e4b7d36f.md)
- [Clarify 50-75K file volume](transcripts/codex/01a0d9b8-cffc-7b01-8ce2-ed06592d80c5.md)
- [Create Servus one-pager prompt](transcripts/codex/01a0d8b7-4c76-71c1-8f8a-1ac753acce9f.md)

## Next update

Read the latest dated account materials and evidence, reconcile changes, then maintain the current status, decisions, open questions and next steps here. Preserve supporting emails and full available meeting transcripts separately.

<!-- gong-archive:begin -->
## October 28, 2026 — Gong archive evidence added

Preserved 3 verified matching call transcripts, dated 2026-09-24 through 2026-10-28. [Call index and coverage](transcripts/meetings/gong/INDEX.md) · [Dated source context and next steps](sources/GONG-CONTEXT.md).

Latest source: [Boyan / Ryan - Reducto Extraction Schema Sync](transcripts/meetings/gong/3741759506428605608.md), provider date 2026-10-28T09:00:51-07:00.

Gong-generated historical summary: Vinnie and Ryan from Reducto, along with Boyan from Servus, discussed a potential proof of concept for document extraction. The parties agreed to conduct a comparative evaluation against Azure Document Intelligence once security requirements are met. Boyan committed to providing ground truth data for 20 files to facilitate this assessment, while Vinnie agreed to share Reducto’s Trust Center documentation.

The full transcript is the primary evidence. This historical import does not supersede later emails or updates above, verify seller claims, or establish completion of proposed next steps.
<!-- gong-archive:end -->

<!-- planner-report:2026-10-28-evening -->
## October 28, 2026 — evening planner report (secondary evidence)

The planner reports the noon meeting occurred and that security gates the technical evaluation. Boyan is to provide ground truth and timing; Trust Center/recordings and pricing/Atlas/Harvey follow-through were still listed as open. [Preserved report and source excerpts](sources/slack/2026-10-28-evening-planner-report.md). The full recap is archived in shared daily planning; these reports do not replace independently verified account evidence.

<!-- planner-report:2026-10-29-morning -->
## October 29, 2026 — morning planner report (secondary evidence)

The planner reports security and commercial follow-through still open, and directs open security reviews to Ibra following Palis's departure. This routing statement is secondary evidence. Ryan's separately preserved email directly confirms he sent the mapping-architecture follow-up and requested ground truth; it does not establish security approval, agreed commercial terms or an accepted accuracy threshold. [Preserved report](sources/slack/2026-10-29-morning-planner-report.md).

<!-- meeting-prep-archive:2026-10-28 -->
## October 29, 2026 — dated meeting preparation preserved

The October 28 preparation packet preserves pre-meeting discovery questions and a historical capital-reporting demo. It explicitly says that demo does not implement the borrower-specific changes in the meeting agenda. The later full Gong transcript and Ryan’s follow-up email provide more recent direct evidence. [Preserved account section](sources/meeting-prep/2026-10-28-preparation-report.md).

<!-- direct-email:1a18520d16844a39 -->
## October 29, 2026 — Ryan’s mapping follow-up verified

[Ryan’s email to Boyan, Cuong and Yichuan, October 28 at 8:47 PM Eastern](sources/email/1a18520d16844a39.md) directly confirms the follow-up message and an architecture PDF attachment. Its text describes an Azure-to-Databricks flow with cited bronze output, silver mapping-table resolution and reviewer-approved labels. This is Ryan’s proposed architecture; the attachment contents and implemented system were not inspected.

He asks whether the proposed 95% target measures extracted values alone or mapping too, and whether the reference should be the printed statement or analyst spreads. He requests the standard-item hierarchy and approval owner, regulatory-capital collateral categories, and confirmation of consolidated annual-sales scope. Ground truth should use one row per statement or application, with required fields as columns, plus unseen held-out files. His email describes the prior 30 files as tuned on; retain that seller description without treating it as independent verification of tuning methodology. No customer response, accepted threshold, security approval or evaluation start date is established by this one-message thread. Full returned plain-text and HTML bodies are preserved; PDF attachment metadata is retained and attachment bytes remain a coverage gap.

## October 29, 2026 — Muhammad reply and proposed discussion times

The [direct email thread](sources/email/1a183be91069b22e.md) verifies that Vinnie sent the broader-document-strategy invitation on October 28 at 2:22 PM ET. The sent message proposed a 30–45 minute CEO session and a short agenda discussion beforehand; the earlier 30-minute draft remains historical. Product vision and possible additional workflows remain seller proposals, not agreed implementation scope.

Muhammad Shalwani replied October 29 at 9:28 AM ET, asking to connect the following week and requesting time options. He also said it would help to advance the existing use case before the broader meeting, so it can serve as a POC for that conversation. This supports a next discussion, not a confirmed CEO session or completed POC.

Vinnie's October 29 email at 12:33 PM ET has Gmail's SENT label and offers November 2 at 9:00–9:30, 11:00–11:30 or 2:00–2:30, and November 3 at 9:00–9:30, 12:30–1:00 or 2:00–2:30, all **MST**. No slot acceptance or invite appears in the three returned messages. Availability was not independently rechecked by this sync. The [draft](outputs/2026-10-29-muhammad-mst-options.md) contains the same six options with different surrounding wording.

Both three-page chat views are preserved: six visible ChatGPT messages and seven Codex execution messages. They are two views of the same scheduling conversation. The full available plain-text and HTML email bodies are saved separately with source IDs and timestamps. No new email, calendar invitation or source-system update was made by this sync.

## October 29, 2026 — recording links requested for external sharing

Vinnie requested all Servus Gong recordings with meeting titles and dates in a single customer-shareable link. A fresh archive account lookup and untruncated cross-check by account, title and participant email returned the same three calls: September 24, October 20 and October 28. [Verified list and sharing status](outputs/2026-10-29-gong-recordings.md). These are internal Gong URLs; external customer access remains unverified and no external collection was created. Gong connectors are read-only, and browser sharing controls were unavailable in this session. No email was sent and no Gong sharing settings changed. The next step is to generate and verify Gong external-share URLs, then package them in one customer-facing link. Existing complete available transcripts remain preserved.

<!-- planner-report:2026-10-29-evening -->
## October 29, 2026 — evening planner report (secondary evidence)

The planner reports strategy-session options sent and security, recordings and commercial follow-through still open. The already preserved sent scheduling thread separately supports the proposed options; it does not establish slot acceptance. Trust Center delivery, external recording access, security approval and pricing/Atlas/Harvey completion remain unverified. [Preserved report](sources/slack/2026-10-29-evening-planner-report.md).

## October 30 — Muhammad scheduling reply

[Full email](sources/email/2026-10-30-muhammad-scheduling.md): Muhammad requested Tuesday 12:30–1:00 PM, wrote “MST,” and flagged Alberta timezone changes. The archived scheduling chat interprets this as November 3, 1:30–2:00 PM New York time; this sync has not independently verified the timezone guidance or a sent/accepted invitation. Quoted October 29 reply asks to advance the existing use case before a broader meeting. No calendar or email changes made.

## October 30 — Boyan technical follow-up received

[Direct email, 12:11 PM Eastern](sources/email/1a18d95358c38c0e.md) clarifies that Servus owns approvals in Databricks and annual-sales business rules. Current scope is feasibility and architecture discussion, not building the full approval process. Boyan asks whether existing files can seed a proposed hierarchy, how contextual debt classification and standard_item_id/match_type/mapping_note are configured, and to see the actual configuration. Collateral priorities are value, type, collateral–facility relationships (including many-to-many), total lending secured by each collateral item and LTV. Label scoring may need flexibility unless Servus supplies an explicit mapping table; this does not establish tolerance for incorrect extracted values.

Boyan promises a ground-truth progress update in the first half of next week, not a completed dataset. Inline example images remain uncollected. The [proposed Ryan response](outputs/2026-10-30-ryan-reply-draft.md) is an unsent draft; implementation/configuration claims remain for Ryan to validate. No security approval, accepted scoring threshold or completed configuration delivery is established.

## November 2, 2026 — customer recording page published

Vinnie supplied external Gong share URLs for the three previously verified calls (September 24, October 20 and October 28). A [customer-facing recording page](https://servus-reducto-recordings-2026.reducto-5675.chatgpt.site) was published successfully with public link access, containing only meeting titles, dates and those supplied URLs. [Deliverable and provenance](outputs/2026-11-02-gong-recordings-customer-link.md). This resolves the October 29 collection-link blocker. It does not establish delivery to the customer, verified playback, link expiry or a changed Gong access policy. No message was sent. The page HTML and exact URL/date mapping were checked, and local preview returned HTTP 200; browser layout and Gong playback remained unverified due to tool limitations.

<!-- gong-archive-revision:dde68ae3c767ed4931833215c31926f0de9accabfa4c042fd649f85adc99f441 -->
## November 3, 2026 — Gong archive evidence added

Preserved 4 verified matching call transcripts, dated 2026-09-24 through 2026-11-03. [Call index and coverage](transcripts/meetings/gong/INDEX.md) · [Dated source context and next steps](sources/GONG-CONTEXT.md).

Newly preserved or updated source: [Vinnie/Muhammad discuss Reducto Exec Briefing and Roadmap](transcripts/meetings/gong/6469135871897944105.md), provider date 2026-11-03T10:32:19-08:00.

Gong-generated historical summary: Vinnie from Reducto, along with Muhammad from Servus, discussed leveraging Reducto’s document automation platform to address manual operational inefficiencies. Muhammad confirmed that expanding their partnership is contingent upon the successful completion of the current proof of concept with Rajat and Boyan. Vinnie agreed to refine his presentation deck for Muhammad’s review, focusing on high-sensitivity use cases to demonstrate potential value across Servus.

The full transcript is the primary evidence. This historical import does not supersede later emails or updates above, verify seller claims, or establish completion of proposed next steps.


## November 4–6, 2026 — Financial Statement validation narrowed; source files pending

[Boyan’s Nov. 4 email](sources/email/2026-11-04-boyan-ground-truth-and-schema.md) narrows deeper validation to **Financial Statements** to prevent scope creep. He reports two completed source-of-truth files and says a Financial Statement mapping file plus the two source-of-truth files will be sent through Servus Secure File Transfer. The protected-transfer notices confirm a message was issued but the files themselves were not accessible in this cloud refresh; no customer documents were downloaded or added.

Boyan proposed additional schema fields for assurance level, audit opinion, matching status, constrained match types, source headings/section/type, inferred context, and final-total operator. Ryan’s Nov. 5 response says V4 uses the Nov. 4 data model and matches both supplied keys; that remains a seller assertion pending joint, field-level validation. No holdout result, agreed threshold, accepted scorecard, security approval, or POC completion is established. [Dated refresh report](updates/dossier/2026-11-06T140026Z.md).

<!-- gong-archive-revision:7c66e7da4d022b1bcb2b640b283dc8d34391d97d337f0b6c20a44e947fc1fb77 -->
## November 9, 2026 — Gong archive evidence added

Preserved 5 verified matching call transcripts, dated 2026-09-24 through 2026-11-09. [Call index and coverage](transcripts/meetings/gong/INDEX.md) · [Dated source context and next steps](sources/GONG-CONTEXT.md).

Newly preserved or updated source: [Servus <> Reducto: mapping and validation working session](transcripts/meetings/gong/1184223782039180158.md), provider date 2026-11-09T08:00:20-08:00.

Gong-generated historical summary: Vinnie from Reducto, along with Boyan from Servus, discussed security protocols and the evaluation process for document extraction pipelines. Vinnie confirmed Reducto’s zero data retention policy, and the parties agreed to conduct an apples-to-apples comparison of Reducto and Azure-based models using a set of 5 to 10 financial statements by the following week to determine the optimal solution for Servus.

The full transcript is the primary evidence. This historical import does not supersede later emails or updates above, verify seller claims, or establish completion of proposed next steps.


## November 16, 2026 — forecast call reconciled against Salesforce

Salesforce read verifies Servus Credit Union Land (`006an00000xGpyAAAS`): $80,000 Amount, Best Case, 3. Technical & Business Validation, close January 15, 2027 (next-quarter date, not Q4). Vinnie reported in the November 16 internal forecast call that the evaluation had started and schema optimization was ongoing. He described expansion introductions through Muhammad Shalwani as conditional on success in the initial use case. His claim that internal tests slightly beat the named Azure/Sonnet comparison and that cost could decide the outcome is seller-reported, not a customer-validated result, accepted scorecard or purchase commitment. The transcript's exact model naming is unverified; confirm the actual comparison stack before repeating it externally.

[Original transcript excerpt and Salesforce snapshot](sources/2026-11-16-forecast-reconciliation.md).

## November 17, 2026 — validation inputs and decision gates reconciled

Boyan's November 13 email identifies eight completed financial-statement KEYs as current test truth and says he sent Mapping v4 with a Standard Item Definitions tab. Ryan's November 16 reply acknowledges the eight keys but says the mapping file received was v3 without that tab, requesting v4 before validation. No newer Servus email or secure-transfer notice was found in exhausted targeted Gmail searches through this review; receipt via other channels remains unverified, so do not call v4 definitively outstanding.

Ryan reports configuration dated November 13, viewer Version 8, 166 standard items plus PROPOSE_NEW/NOT_APPLICABLE, updated period/operator conventions and approved wording examples. These are seller implementation claims, not independently validated outputs. The emailed Studio link is reported open until November 20, superseding the older November 17 link; live link access was not tested.

Ryan proposes a shared dataset/scorer/processing stage, explicit PROPOSE_NEW scoring and repeated runs or recorded variation. No customer agreement to these precise practices or completed comparative result was found. Boyan hopes to source ten more borrowers; their arrival is unverified. After validation, Boyan sees possible further document testing, internal Azure, or Reducto, subject to wider stakeholder views. This is not a selected vendor or committed purchase.

Next: internally confirm v4 receipt and Definitions tab incorporation, then align scoring and validation timing with Boyan/Quamran. Preserve the initial financial-statement scope and avoid representing proposed comparison practices as agreed criteria. [Evidence and original message excerpts](sources/email/2026-11-17-validation-inputs-review.md).


## Nov 17 timing and cost clarification
Boyan's Nov 9 target was final testing in week of Nov 16, not fixed start/end dates or a purchase decision. Nov 13 still sourcing ten new borrowers. Copilot Studio/Sonnet 5.5 is meeting-recorded comparator; exact model ID unverified. Quamran's stated 51 credits × $0.01 conflicts with stated $0.05/file; economics need validation. [Detailed evidence](sources/email/2026-11-17-timing-comparator-cost-clarification.md).

## November 17, 2026 — timing and cost follow-up sent

Gmail SENT verifies Vinnie's follow-up at 10:55:14 AM Eastern. It addresses Boyan, with Ryan in To and Boyan, Cuong, Yichuan, Gary and Quamran in Cc. The email asks whether additional statements arrived and when testing starts/ends, expresses excitement and proposes accuracy plus full-workflow cost comparison. The removed question about Ryan receiving v4/Definitions is absent. No subsequent Servus reply found in the exhausted November 17 account-domain Gmail search. Timing, comparative economics and evaluation acceptance remain open. No duplicate follow-up is needed; await the response. The sent model/pricing wording is preserved as correspondence, not independently verified product economics. The earlier internal v4-receipt uncertainty remains historical, but do not reintroduce the removed v4 question in customer follow-up. Prior January 15, 2027 / $80,000 Best Case Salesforce snapshot remains unchanged and is not a customer commitment.

[Original sent email and verification coverage](sources/email/2026-11-17-sent-testing-timing-cost-followup.md).


## November 17, 2026 — Boyan replied at 11:47 AM ET: costs now explicit evaluation criterion

This supersedes the earlier same-day “no subsequent reply” status. Boyan is still waiting on ten new statements, with no start/end dates committed. He asks for exact dollar cost per evaluation statement, any costs beyond per-page pricing, the meaning of billing credits, and a check of 2–3 existing statements. He says v4 went to Vinnie shortly after the eight-key package; Ryan receipt/application remains unverified. Two Nov13 protected-transfer notices were found, but file contents were not accessible in this connector review.

Read-only Studio confirms the Nov13 pipeline uses Parse plus deep Extract with citations. Its exposed APIs do not provide billable-page/job-credit ledgers or account rates; exact sample costs remain unverified. Next: internally retrieve/confirm v4, obtain the account rate card and completed-job debits, then provide a like-for-like cost breakdown without conflating trial credits and production terms. No new processing or customer communication performed. [Original new email, verification and gaps](sources/email/2026-11-17-boyan-cost-request.md).


## November 17, 2026 — 4:30 PM ET cost-analysis commitment sent

Vinnie's SENT email commits to calculating dollar costs from completed-job usage under proposed pricing: first 2–3 of the existing eight statements, then the ten new evaluation files. He states the currently allocated credits are for testing; treat this as his communicated position, not independent billing verification. He asks whether the approximately 50,000 backfill means documents or pages, the page counts and PDF/spreadsheet mix, and expected monthly Treasury volume. Preliminary pricing would separate backfill from ongoing usage and explain inclusions/additional fees. No price or delivery date is committed.

No newer Servus response was found in exhausted targeted Gmail searches. Action: obtain actual job usage and applicable proposed rates before giving dollar figures; available Studio tools do not expose a billing ledger. Customer volume answers and ten new statements remain pending. No duplicate acknowledgment or cost claim should be sent. [Original sent message and verification coverage](sources/email/2026-11-17-sent-cost-analysis-commitment.md).


## November 18, 2026 — historical access risk checked

Devin's Nov11 report said Gary Leung had signed up twice without joining the Servus workspace. No later membership confirmation was found; current access is unverified, not a confirmed ongoing blocker. Verify internally before the next round if Gary needs to run tests. Historical 20-page aggregate usage is not a job-level billing ledger and cannot price the promised sample analysis. Latest customer evidence still has ten new statements pending; no duplicate chase is warranted. [Dated evidence and coverage](sources/slack/2026-11-18-access-and-billing-check.md).


## November 18, 2026 — 10:23 AM ET: eight phase-2 statements reported sent

Boyan reports sending eight new phase-2 financial statements and requests per-document cost/time to JSON, same outputs as before, and extraction red flags; Servus will produce the same. A 10:06 ET secure-transfer notice exists, but requires sign-in; actual contents and processing are unverified. This supersedes “ten files still pending” as current customer status: eight reported sent, not ten verified received.

His rough Treasury pricing assumptions now mean **20,000 upfront documents / 300,000 pages**, then **6,000 annual documents / 90,000 pages**: upfront 10k FS at 10pp and 10k credit applications at 20pp; ongoing 3k of each annually. PDFs/Word, no spreadsheets. These replace the old 50k assumption for planning, not committed consumption; other-area expansion is aspirational. Read-only Studio still shows the Nov13 Parse r-1 + deep Extract/citations configuration; no phase-2 runs or exact costs are verified. Next: authorized secure retrieval, freeze configuration/definitions, capture actual job billing and timestamps, and produce per-file evidence. No login, upload, run, outreach or price promise performed. [Original request, volume arithmetic and practical checklist](sources/email/2026-11-18-phase2-eight-statements.md).


## November 18, 2026 — phase 2 validation evidence

Boyan supplied eight phase-two financial statements via protected transfer and asked Reducto to record per-statement cost alongside the evaluation. The source email is preserved at [2026-11-18 Boyan phase 2 financial statements](sources/email/2026-11-18-boyan-phase-2-financial-statements.md). The protected transfer’s file contents were not accessible in this cloud run, so no document-level results, metrics, or completion are inferred. This is material progress in the validation process, not a purchase commitment.


## November 20, 2026 — Phase 2 technical handoff reported; pricing open

[Ryan's 10:46 a.m. ET technical handoff](https://reductoai.slack.com/archives/D0C826PRVT8/p1795189581882689) reports eight Phase 2 statements (192 input pages), one run per file using the shared configuration, and 2.3–3.4 minutes to JSON per file (2.9 minutes average; files ran concurrently). He reported a combined CSV, per-file JSON with citations, draft answer-key workbooks and a November 20 mapping fix in Downloads → “Phase 2 statements · Nov 18” in the existing Servus viewer. The viewer was previously shared with Boyan; live access and artifact contents were not independently verified. The seller's printed-total tie-out is not a customer-validated accuracy score.

The targeted Gmail check found no delivery reply or matching draft after [Boyan's request](https://mail.google.com/mail/u/?authuser=vinnie%40reducto.ai#all/1a18520d16844a39). No outreach was sent. Approved Servus rates, billable units and completed-job debits, currency, and any combined Parse/Extract charges remain unverified. Do not turn input pages or public rates into a customer quote. This summary omits individual statements and their artifacts.

## November 20, 2026 — Salesforce MEDPICC refresh verified

Updated 1 Salesforce opportunity record(s) from available dated evidence, with unknowns explicitly identified; the fresh readback matched all planned field values. [Record-specific fields, sources and shared before/after audit](updates/2026-11-20-medpicc-sfdc-refresh.md). This receipt records CRM reconciliation, not new customer acceptance or a new buying commitment.


## November 20, 2026 — user-directed pricing draft (conversation evidence)

The [completed draft conversation](transcripts/codex/6b00b7a4-848c-83ea-8013-fbfbdaf3f0c6.md) records Vinnie correcting the requested Extract rate from $2 to **$20 per 1,000 pages ($0.02/page)**. Boyan’s quoted rough Treasury assumptions are 10,000 ten-page financial statements plus 10,000 twenty-page credit applications upfront (300,000 pages, $6,000), then 3,000 of each annually (90,000 pages, $1,800); combined first-year arithmetic is $7,800. This is a user-directed draft estimate, not customer acceptance or verified billing/debits; currency, additional charges and contractual terms are not established here.

The source chat reports updating the existing Gmail reply draft with the breakdown and per-file costs, without sending. This is later than the earlier no-draft check above. Draft contents/send status were not independently queried by this persistence task. Full supplied technical details and the formatting-only chat’s two views are preserved in the conversation archive; extraction performance remains seller-reported, not independently tested here.


## November 20, 2026 — Phase 2 handoff email sent

[Gmail SENT receipt](https://mail.google.com/mail/u/?authuser=vinnie%40reducto.ai#all/1a1fae86ecb4a6d5): Vinnie emailed Boyan November 20 at 4:41 p.m. ET, sharing the Phase 2 results and viewer location, providing a preliminary first-year Treasury usage estimate exclusive of the deployment-dependent platform fee, and asking whether the target with Quamran still held or had shifted. Sent status and message body verified November 20 at 5:42 p.m. ET; customer receipt, independent validation, and timing confirmation are not established.

The sent version gives a per-file cost formula, not the individual dollar costs requested. Applicable Phase 2 billable units, job debits, rate and currency remain unverified. The estimate is not billed usage or accepted commercial terms. This supersedes the earlier no-reply/unsent status, not Ryan's technical handoff.


## November 20, 2026 — Boyan acknowledged Phase 2 handoff; evaluation next steps

[Boyan's Gmail reply](https://mail.google.com/mail/u/?authuser=vinnie%40reducto.ai#all/1a1fb3328222c4a5) at 6:03 p.m. ET, verified at 6:44 p.m. ET, acknowledges the results and estimates. Quamran produced Servus's internal-model outputs. Boyan plans to produce eight answer keys to score both outputs and present the findings internally Friday, November 27. He expects guidance on next steps, not necessarily a decision. The answer keys, completed scoring, and any outcome remain unverified.

Boyan requests an early-week discussion and asks whether Hybrid VPC supports Azure or is AWS-only, and for the annual platform fee to include in the internal presentation. Deployment support and the applicable fee are unconfirmed. Next: verify both internally before making a customer commitment. This records the reply without changing the earlier sent handoff or conducting outreach.


## November 20, 2026 — comparative validation milestone

Boyan confirmed Servus has internal model results and will produce eight KEY files to score both outputs. The team plans an internal findings presentation next Friday, which may provide guidance rather than a final decision. He asked whether Hybrid VPC can be implemented in Azure and requested an early-next-week touchpoint on that question and annual platform cost. [Original email](sources/email/2026-11-20-boyan-internal-results-and-key-files.md). This is a buyer-confirmed evaluation and planning milestone, not a purchase approval or confirmed meeting.


## November 21, 2026 — testing-results sync confirmed

Boyan accepted the “Servus<>Reducto Sync on Testing Results” invitation. The acceptance confirms the meeting only; no internal-review outcome, purchase decision, or new file delivery was stated. [Source](sources/email/2026-11-21-boyan-testing-results-sync-accepted.md).


Quamran Hasan accepted the testing-results sync on November 22. This confirms participant attendance only; no decision, result or added commitment was stated. [Source](sources/email/2026-11-22-quamran-testing-results-sync-accepted.md).

<!-- gong-archive-revision:ee1bf79ac1fd43f135ef447f98a984f90db409f770a5da31d9ace1bccbbf52f5 -->
## November 23, 2026 — Gong archive evidence added

Preserved 6 verified matching call transcripts, dated 2026-09-24 through 2026-11-23. [Call index and coverage](transcripts/meetings/gong/INDEX.md) · [Dated source context and next steps](sources/GONG-CONTEXT.md).

Newly preserved or updated source: [Servus<>Reducto Sync on Testing Results](transcripts/meetings/gong/4619916970314337916.md), provider date 2026-11-23T13:30:02-08:00.

Gong-generated historical summary: Vinnie from Reducto, along with H, Muhammad and Boyan from Servus, discussed the performance and cost-effectiveness of Reducto versus Sonnet 5.5 for document extraction. The parties agreed to review a presentation deck tomorrow at 4:00 PM ET to address Databricks integration and pricing structures before Boyan and Kuang present the findings to an IT committee this Friday.

The full transcript is the primary evidence. This historical import does not supersede later emails or updates above, verify seller claims, or establish completion of proposed next steps.


## November 23, 2026 — results parity, architecture and commercial gates

[Full available 30-minute call](transcripts/meetings/gong/4619916970314337916.md) preserved and verified against all 16 source chunks. At 02:37–04:40 Boyan describes strong outputs on both sides, with a minor internal-model advantage; accuracy is not the decisive differentiator. Databricks integration, security and the extraction → human validation → database workflow require architecture review by Kwong and Yixuan. At 18:54 he calls integration mandatory and says final validation remains open; seller statements that integration is possible are not completed acceptance.

At 05:27–07:46 Quamran corrects internal cost to roughly $0.40–$0.60 per document, not the earlier five-cent figure. At 15:34 Boyan compares eight documents averaging 24 pages: usage costs are roughly similar overall, with Reducto favorable on short files and unfavorable on the 89-page file. This is a small sample, not total cost of ownership. Quamran says orchestration makes internal costs nonlinear (20:30). The spoken model version is preserved as source wording, not independently verified product identity.

Vinnie reiterates $20/1,000 pages and says the rate persists beyond year one (08:04–09:44); the discussed pricing is explicitly USD (11:25–11:30). These are seller statements, not an executed contract. The $50K flat/platform fee is challenged at 22:01–23:25; deployment-specific terms need a clear written proposal. Boyan notes splitting at the same two-cent page rate does not save money (13:16), so savings must not be assumed.

Friday November 27 is a technical/business committee presentation for infrastructure direction, not a confirmed purchase. Boyan and Kwong expect to present; Muhammad says he will not attend. At 27:57–29:30 the team agrees to a November 24, 4 p.m. ET deck/integration review, with Kwong, Gary and Yixuan to be included; invitation delivery and attendance remain unverified. Next steps: add the Databricks integration slide, clarify three deployment options and fixed fees, review roadmap and sample economics, and equip the presenters. No vendor selection, budget approval or signature is established.


## November 24, 2026 — presentation-review responses verified

The November 23 testing-results call is independently evidenced by the preserved Gong/Circleback meeting record and Gmail recording notifications. The earlier detailed findings remain current: in the tested set, Servus described broadly comparable output quality and aggregate costs; architecture, Databricks integration, deployment/security and fixed-fee treatment remain decision gates. No selection, budget approval or purchase commitment is established.

For the scheduled November 24, 4:00–4:45 p.m. ET presentation/integration review, **Boyan Marinov and Yichuan Cao accepted** the invitation, while **Quamran Hasan is tentative**. These are calendar responses, not proof of attendance or an outcome. The review is intended to prepare Boyan and Kwong for the November 27 technical/business committee discussion; it does not itself establish a committee decision. [Preserved mailbox evidence](sources/email/2026-11-23-testing-results-and-presentation-review.md).

## November 24, 2026 — fixed-fee interpretation clarified

The follow-up critique explicitly corrects its earlier confidence: the platform fee drew scrutiny and Muhammad welcomed revised pricing, but the evidence does not establish that the fee blocks purchase. The amount, value explanation and negotiation flexibility remain separate possibilities; Databricks integration is still a must-have. An internal request to Dan and Mel for fee flexibility is drafted, not approved or sent. Boyan and Muhammad are described as advocates rather than validated champions. [Full critique and revision conversation](transcripts/codex/6b059e76-7218-83ea-af97-e889dccf50e0.md).

## November 24, 2026 — sample economics and integration positioning

The [preserved presentation conversation](transcripts/codex/6b059e76-7218-83ea-af97-e889dccf50e0.md) calculates $3.78 across 192 pages from eight rounded screenshot rows: 1.97 cents per page weighted, versus 5.13 cents median document-level rate. The median is not a universal usage rate. The $25,000 annual platform fee plus $0.02/page chart is illustrative, not approved pricing; internal annual total cost and break-even remain unknown.

The same source conversation records a full Devin Slack-thread review and documentation checks: Copilot/Power Automate can trigger Databricks jobs as well as SQL; Reducto hosted extraction is an external API call from a notebook. Three-versus-eight-step comparisons cover different scopes. Private networking, permissions, review workflow and production reliability require validation on both sides; implementation savings remain unmeasured. These are attributed source-chat findings, not a new integration test. The [internal-stack clarification](transcripts/codex/01a20e9c-6add-7d11-ba4c-4735e7048ba6.md) retains uncertainty about exact Sonnet version and Azure DI role.

## November 24, 2026 — median scenario interpretation corrected

The [presentation conversation](transcripts/codex/6b059e76-7218-83ea-af97-e889dccf50e0.md) explicitly clarifies that the roughly 798K-page break-even assumes the document-level median is a flat rate; it is only a hypothetical sensitivity scenario, not a validated forecast or customer cost threshold. Applying that median to the actual 192-page sample would imply $9.86 versus the observed $3.78. Five of eight documents were under both 10 and 20 pages, totaling 36 pages (18.75% of pages); Reducto processing was approximately 70% cheaper on those five, offset by higher cost on longer files. Future economics require production document mix and measurable implementation/operating benefits; the proposed $25K fee remains unapproved.

<!-- gong-archive-revision:afc8909c88b7b447f216a5e535e0d06ae08941254c49b56d37296ce789be605f -->
## November 25, 2026 — Gong archive evidence added

Preserved 7 verified matching call transcripts, dated 2026-09-24 through 2026-11-24. [Call index and coverage](transcripts/meetings/gong/INDEX.md) · [Dated source context and next steps](sources/GONG-CONTEXT.md).

Newly preserved or updated source: [Servus Credit Union<>Reducto Presentation Review](transcripts/meetings/gong/9037099527904132160.md), provider date 2026-11-24T13:00:26-08:00.

Gong-generated historical summary: Vinnie from Reducto, along with Boyan, Gary and Cuong from Servus, discussed deployment strategies, security integration, and cost structures for document processing. Vinnie confirmed a reduced annual platform fee of $25,000 and committed to providing documentation on hybrid VPC security and Databricks integration. The team plans to finalize their vendor recommendation following an upcoming internal council meeting.

The full transcript is the primary evidence. This historical import does not supersede later emails or updates above, verify seller claims, or establish completion of proposed next steps.

## November 24, 2026 — completed presentation review: proposal and decision gates

[Full 44-minute presentation review](transcripts/meetings/gong/9037099527904132160.md) preserved with all 23 source chunks verified. At 18:42–20:41 Vinnie offers a $25K annual platform fee for SaaS and hybrid VPC, superseding the earlier hypothetical-only status as a seller proposal; Boyan appreciates it, but no executed agreement is established. At 37:05–37:37 Boyan identifies a dedicated project budget and calls pricing very reasonable; he does not confirm a budget owner or buying commitment.

At 31:19–35:35 Boyan remains an unbiased evaluator and has not selected Reducto. He needs internal implementation timing and Databricks answers; final decision authority remains unknown. SGAC requires a formal comparative evaluation; a third Databricks option or standard assessment template may delay the process. At 38:03–40:40 purchasing follows approval, but owners and timing are unknown. December 23 is a seller-proposed signature target with conditional optimism, not a committed close date.

At 28:17 Boyan estimates the financial-statement schema only 50–70% complete; credit applications need substantial work. At 29:39–30:52 hybrid setup timing remains a follow-up: 30 days is a seller estimate, not an accepted delivery commitment. At 26:15 Boyan challenges the eight-file sample size; the median-derived break-even remains a hypothetical scenario. At 41:20–43:06 private-network/security answers require written engineering confirmation; seller descriptions of allowlisting and managed identity are not verified architecture acceptance. Gary reports deployment-page access failure at 43:30. Follow-ups: security questions from Richard via Gary, confirmed networking and setup guidance, slides and both call recordings, and access repair. No outbound actions were performed by this archive sync.


## November 24, 2026 — presentation review held; written security review opened

The 4:00–4:45 p.m. ET presentation review occurred: Zoom records a 45:38 session with Vinnie, Ryan, Boyan, Cuong, Yichuan and Gary (plus the notetaker). Gmail recording notifications independently identify it as a 44-minute call. The available Circleback transcript contains only the opening exchange, and Zoom exposed neither a recording nor a transcript with read permission in this refresh; no substantive meeting outcome is inferred from attendance, notifications, or seller drafts.

Immediately after the meeting, **Gary Leung, Information Security Risk Lead | Cybersecurity**, sent ten written questions attributed to **Richard, Servus security architect**, covering secure enterprise ingestion; Entra ID/Conditional Access/SCIM/RBAC; OAuth client credentials; Azure Private Link/private endpoints/IP allowlisting; encryption; Canadian data residency; zero data retention and subprocessors; third-party models/training; malware and prompt-injection safeguards; and Splunk ES audit logs. This makes security/integration diligence an active explicit gate alongside Databricks integration and commercial structure. The message asks for written answers; it establishes no security approval, deployment choice, Canada-residency commitment, or product capability. [Original customer email](sources/email/2026-11-24-gary-security-architecture-questions.md).

The planned November 27 technical/business committee presentation remains a decision-process milestone, not a confirmed selection or purchase. No customer reply or source-system change was made by this refresh.

## November 25, 2026 — open-opportunity MEDDPICC verified

Updated 8 MEDDPICC narrative fields in Salesforce and verified them by read-back. [Field-level receipt and sources](updates/2026-11-25-open-medpicc-sfdc-refresh.md). Qualification gaps remain explicit; no new contract, buyer approval or technical acceptance is inferred.


## November 25, 2026 — deck and written security response sent

Vinnie sent Boyan and the active Servus technical/security group the evaluation deck plus November 23 and November 24 call-recording links. The message states that the evaluation now turns on integration, security, overall cost and project-support speed, and reports that Cuong’s initial Databricks test showed the proposed flow working but needs another validation pass. These are seller statements; Servus has not accepted the flow, the deck, any pricing, or the security responses.

The same sent message puts concrete diligence boundaries on the table: it says Hybrid VPC is not Canada-only processing, does not use Azure Private Link or API IP allowlisting, and has no malware scan, embedded-instruction filter, or SIEM/audit-log export. It presents Full VPC as a separately scoped path for all-private or Canada-only processing. These are material architecture/security questions to validate with the appropriate teams, not confirmed product commitments or a deployment recommendation. It also describes a **discussed** $25K annual SaaS/Hybrid VPC platform fee plus usage; the fee is unapproved and not a customer agreement. [Preserved sent message, attachment manifest and boundaries](sources/email/2026-11-25-sent-deck-and-security-response.md).

The files were retained in Gmail; no Drive route was invented and no attachment content was represented as reviewed. The November 27 SGAC discussion remains a decision-process milestone, not an outcome.


## November 27, 2026 — internal security assessment is the decision gate

Boyan confirmed the information supplied by Reducto was helpful in Servus’s internal presentation. He states that the **next step is an internal Security Assessment** and that **any decision will depend on how that goes**. Servus may return with additional security or architecture questions. This supersedes any implication that the SGAC presentation itself could decide the opportunity: the security assessment is now the explicit gating process. No assessment result, chosen architecture, approved pricing, timeline, budget, vendor selection, or purchase commitment is stated. [Original buyer update](sources/email/2026-11-27-boyan-security-assessment-next-step.md).

## November 30, 2026 — Enterprise Architecture requests deployment documentation

Cuong Lieu, Solution Architect in Servus Enterprise Architecture, requested access to Reducto’s on-prem deployment-options documentation for himself, Richard Parnell, and Gary Leung for “additional research on the deployment models.” This is direct evidence that architectural/security diligence is active within the stated Security Assessment. It does not establish that the documentation was received or reviewed, a Hybrid VPC or Full VPC choice, technical acceptance, security approval, or a purchase decision. A later sent seller reply says access was granted, but that claim was not independently verified and no permissions were changed in this refresh. [Preserved customer request and boundary](sources/email/2026-11-30-cuong-deployment-documentation-access.md).

## November 30, 2026 — Boyan status clarification draft

Prepared an [unsent reply](outputs/2026-11-30-boyan-status-clarification-email.md) thanking Boyan for his November 27 update, with exactly three bulleted questions: group preference between Reducto and internal Azure; security assessment timing; remaining decisions or approvals after a successful assessment. Re-read the original Gmail thread and full available November 24 Gong transcript. No new buyer preference, approval, assessment date or commitment is inferred. No Gmail draft created and no email sent. Existing Servus merge conflicts were reconciled by preserving both account-history branches, retaining the latest archive check and keeping the shared transcript body intact.


## December 2, 2026 — softened direct email drafted

Prepared an [unsent direct email to Boyan](outputs/2026-12-02-boyan-softened-direct-email.md) proposing a brief call on next steps, assessment support and timing, with email as an alternative. Reframed the user's discount-advocacy rationale as internal alignment on proposed pricing and support. This is a seller draft; no new buyer timing, decision, pricing approval or implementation commitment is established. [Visible task-local session record](transcripts/codex/2026-12-02-boyan-softened-email-session.md). No email sent or external draft created.


### December 2 correction — retain advocacy and leadership reporting

Vinnie clarified that he did advocate for the annual-platform-fee reduction and needs a status update for leadership. The [revised unsent email](outputs/2026-12-02-boyan-softened-direct-email.md) explicitly retains both facts and asks for Servus’s current thinking and expected timing. This supersedes the earlier advice to omit advocacy. No customer commitment or pricing approval inferred; no email sent.

December 2 wording refinement: user requested softer leadership-update language. The unsent draft now says more context would help Vinnie keep leadership in the loop, retaining discount advocacy. No change to buyer facts or outbound status.

## December 2, 2026 — Servus narrows path to Reducto, pending Security Assessment

Boyan says Servus has narrowed its focus to clearing the path for a Reducto implementation, starting with the Security Assessment, and is aiming to finish that assessment by **December 9**. The assessment will recommend the deployment model. Boyan describes the route as comparatively direct if it recommends SaaS or Hybrid VPC; a full on-prem recommendation requires Servus to validate infrastructure viability, build timing, internal costs and resourcing, address knowledge gaps, and resolve Kubernetes (AKS) support and knowledge-transfer needs before it can commit. Boyan also cites a **$125K annual on-prem platform fee** as an internal consideration; it is not a Reducto quote, customer acceptance, or approved budget.

Security will contact Reducto with questions focused on making SaaS or Hybrid VPC acceptable. Servus asked for rough contract-to-production timing for full on-prem and SaaS, plus availability of Kubernetes engineering and hands-on knowledge transfer for on-prem. The email is material buyer evidence of conditional Reducto momentum, but it does not establish a selected model, completed assessment, security approval, contract, or purchase commitment. [Original buyer update and boundaries](sources/email/2026-12-02-boyan-security-assessment-deployment-path.md).

## December 4, 2026 — seller supplied requested deployment-path context

In response to Servus’s December 2 questions, Reducto’s sent reply describes a **seller-stated** 1–4 week on-prem (AKS) stand-up once Servus has the requisite Azure access and approvals; it says SaaS is fastest and Hybrid VPC follows with a short Azure provisioning step. It says internal approvals, Databricks integration and validation remain on the production path for every model. The reply also offers hands-on Kubernetes implementation and knowledge transfer, while stating Servus would maintain the cluster after go-live unless a separate agreement covers that work. It offers, but does not schedule, a security-team discussion before the assessment wraps and a post-assessment review. These are not buyer acceptance, a committed delivery date, a contracted support obligation, or scheduled meetings. [Preserved seller response and boundaries](sources/email/2026-12-04-seller-deployment-answers.md).
