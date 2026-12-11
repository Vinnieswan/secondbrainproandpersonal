# DHL — workspace context

<!-- snapshot:start -->
## Snapshot — as of 2026-12-11

- **Status:** active
- **Outcome:** open
- **Stage / forecast:** DHL + Land (Supply Chain): Stage 3 Technical & Business Validation · Best Case · Salesforce read at about 11:25 AM ET Dec 9 shows $49,092 and close 2027-02-12 (changed at 11:21 AM ET Dec 9 from $100K / 2026-12-15 by Vinnie's Salesforce login, not by this debrief; stage and forecast category unchanged); GF NZ & Fiji and GSC Americas are Stage 1, Omitted, $100K each
- **Next step:** DHL testing starts the week of Dec 14; Vinnie sets up the Teams channel once DHL whitelists Reducto (C-0104) and joins the DHL EAF call with Pramod, Wed 2026-12-16 9:00 AM ET (James) — due 2026-12-16
- **Last customer touch:** 2026-12-09 — DHL<>Reducto Testing Plan and Criteria with Filipe and Alexandre ([transcript](transcripts/meetings/granola/2026-12-09-testing-plan-and-criteria.md))
- **We owe them:** the deck (C-0102) and SLA/support documentation (C-0103), both due 2026-12-10; a Teams channel once DHL whitelists Reducto (C-0104); a 12-month cost projection after testing shows the extraction rate (C-0105, around 2026-12-18); the readout is still unbooked (C-0018)
- **They owe us:** larger test batch (Filipe sent a sample to Alexandre); Teams whitelisting of Reducto; Filipe's onboarding timeline from his infrastructure call; value-added analysis; written agreement on gates and scoring (not confirmed)
- **People:** Filipe Franco (Continuous Improvement and Innovation Lead, DHL Supply Chain; technical owner and champion in progress, promoted Reducto only internally so far) · Alexandre Toshio (DHL; runs testing, works through the holidays) · Christine and Christoph (Filipe's escalation stakeholders; authority not stated) · economic buyer not identified
- **MEDDPICC gaps:** economic buyer, legal/signer/paper path (InfoSec and IT onboarding about 6 months), agreed written success criteria, dated signature path
- **Risks:** IT Services onboarding about 6 months and InfoSec not done by end of January; Filipe's onboarding workload; poor-quality test documents; UiPath IXP classification public preview week of Dec 14 makes an apples-to-apples comparison possible; technical win expected early January, not Dec 18
- **Newest source:** [Dec 9 call transcript](transcripts/meetings/granola/2026-12-09-testing-plan-and-criteria.md) · [Gong recording transcript](transcripts/meetings/gong/5971975637738515567.md)
<!-- snapshot:end -->

## December 11, 2026 — weekly review: Dec 10 deliverables sent

The daily to-do for Dec 11 records the deck and SLA/support documents sent to Filipe on Dec 10 at 4:22 PM ET (C-0102, C-0103 closed), and Gmail Sent shows a "Recording access" email to Filipe (cc Alexandre). The Dec 9 review outcome (Q4 vs January, success criteria, cost per transaction) is still not recorded as given to the team (C-0003, C-0018, C-0081).

## December 11, 2026 — Todd (GF NZ & Fiji) re-engagement email drafted; not sent

At Vinnie's request, drafted a [follow-up to Todd](deliverables/2026-12-11-todd-reengage-followup.md) to get him back on a call. Gmail shows the Nov 19 walkthrough email was **sent** (2:57 PM ET, James Cc), with no reply from Todd as of Dec 11. The Nov 19 entry below says "saved in Gmail drafts"; the send supersedes it.

Link problem: on Dec 11 the Nov 19 link redirected to apps.reducto.ai/external/dhl-dgf-nz/ and returned 404 signed out, and Arth's share.reducto.ai/dhl-customs-clearance/ page needs a Cloudflare Access sign-in. Todd may never have been able to open the walkthrough. The draft leads with a fixed link, which must be produced and tested before sending (C-0039). It offers a test on Todd's own clearances in place of the customs reference he asked for (none is verified), and proposes Dec 15 or Dec 16 at 3:30 PM ET. Not sent, no Gmail draft, no CRM change.

## December 9, 2026 — Internal read after the testing-plan call

Ryan and Arth (group DM during the call) framed DHL as a small, simple land leading to a larger agents story, and expect RFP-threshold process and slow movement ([thread](https://reductoai.slack.com/archives/C0CB86YMGBF/p1796829562674149)). Vinnie to Ryan afterwards: "a great Q1 opp" ([DM](https://reductoai.slack.com/archives/D0C826PRVT8/p1796830498590229)). In the 1:1 Mel said not to count on a December close given the European holiday shutdown ([note](../../internal/meetings/2026-12-09-vinnie-mel-1-1.md)).

## December 9, 2026 — DHL<>Reducto Testing Plan and Criteria (call with Filipe and Alexandre)

Full transcript: [Granola, Dec 9](transcripts/meetings/granola/2026-12-09-testing-plan-and-criteria.md). Vinnie, Ryan and Arth for Reducto; Filipe and Alexandre for DHL. 10:00 AM ET, about 32 minutes.

- **Gates and test:** Filipe's nine mandatory gates were reviewed; he built them to find differentiators versus DHL's current vendors. About 98% is accuracy on outcomes, not confidence; 30 seconds is inbound warehouse throughput. POD split is the differentiator; the only critical field is the POD number; delivery notes, packing lists and invoices are secondary. All European languages. Volume basis about 1.268M pages a year. No written agreement on the gates or scoring was confirmed.
- **Problem and competition:** IXP cannot classify or split for this use case today; UiPath told Filipe classification goes to public preview the week of Dec 14. Filipe compares against IXP only (ABBYY Vantage excluded). Test documents are often irrelevant or poor and collection runs through one DHL person.
- **Timeline and process:** testing can start the week of Dec 14 (Alexandre coordinates, works through the holidays). Filipe prefers a technical win decision in early January; Dec 18 is too short notice. After that: Filipe's value-added analysis, Christine and Christoph, procurement, InfoSec (CISO, data compliance and privacy, product owner). IT Services handles vendor onboarding, typically about 6 months; InfoSec will not finish by end of January. Procurement is simpler and multi-vendor is fine.
- **Pricing:** structure walked through (platform fee by deployment plus per-page split and extraction, blended rate TBD after testing). Filipe prefers SaaS and ruled out on-prem; hybrid not preferred. No terms agreed. Filipe asked about consulting and onboarding fees and was told they are part of the service; he asked for SLA and support details.
- **Next steps:** Vinnie sends the deck and SLA/support documentation; Teams channel once DHL whitelists Reducto. Not set on the call: a readout date, written gates, a signer, or a close date.
- **Not supported by the transcript** (Chief of Staff summary items left out or labelled): Hybrid $50K figure; the "about $53–54K a year" total (an internal estimate from the 10–15% extraction example, not said on the call); "Q2 realistic" (inferred); sending written gates and an early-January readout invite.
- Salesforce updated: Next Step, Customer_Problem__c, Success_Measures__c, Economic_Buyer_Notes__c, Buyer_Requirements__c, Decision_Process__c, Paper_Process__c, Champion_Notes__c, Competition_Notes__c, and call Task 00Tan00001j7NilEAE (auto-log). Amount and Close Date were not written by this debrief; Salesforce showed $49,092 and 2027-02-12 after a change at 11:21 AM ET by Vinnie's login (per Chief of Staff, Vinnie's view: Q1 close, amount from the land deal).

### Same call, Gong recording (imported by the hourly Gong sync)

[Full available Gong transcript](transcripts/meetings/gong/5971975637738515567.md) · [source](https://us02-20917.app.gong.io/call?id=5971975637738515567). All 16 contiguous archive chunks preserved, 25,610 characters, with speakers and timestamps. This does not establish that the recording contains the entire meeting.

Filipe prioritized European POD splitting and the POD number (08:28–12:52), with poor/irrelevant samples still slowing testing. He plans to compare against IXP, not ABBYY Vantage (13:34–15:31). He wants to coordinate testing next week and aim for an early-January technical win decision (17:22–18:18); the proposed December readout was not confirmed. The transcript's seller reference to February at 16:53 is retained verbatim and is not treated as an agreed date.

Filipe performs value analysis before internal stakeholder alignment, procurement and infosec. He said end-January infosec completion is not expected and cited IT onboarding that can take six months, while explicitly needing to learn the actual process/timing (19:39–25:57). This is not a six-month committed schedule or a confirmed January signature. Existing forecast fields have not been changed.

Vinnie presented split at slightly under $0.02/page, extraction at $0.02/page, and $25K annual SaaS platform fee. Filipe preferred SaaS for onboarding/support reasons. Extraction share and total consumption remain to be established; pricing discussion is not accepted ACV (25:57–29:38). Vinnie owes the presentation and SLA/support details; Ryan/Vinnie proposed Teams and Filipe prefers it, with whitelisting still pending (30:06–31:31). No send or setup completion is established.


## December 8, 2026 — Original success criteria docx saved

At Vinnie's request, Filipe's Nov 30 "Reducto Success Criteria - POC.docx" is now in the repo: [original](sources/email/2026-11-30-reducto-success-criteria-poc.docx) and [full text with provenance](sources/email/2026-11-30-reducto-success-criteria-poc.md). Rechecked against the deck: the "POC gates" section lists nine mandatory pass/fail conditions "regardless of the overall score", matching slide 2. The 16 capabilities feed an overall score that the document does not define; ask Filipe on Dec 9 how it is scored. Critical capabilities #1 (parsing) and #10 (evaluation and regression) count toward that score, not the gates.

## December 8, 2026 — MAP and pricing slide revised for the Dec 9 call

At Vinnie's request ([deck notes](deliverables/2026-12-09-dhl-poc-plan-and-pricing.md)). MAP: a shared-goal line to fill in live ("European POD processing live in EU production by ____ because ____"); a security, DPA and EU data-residency review row (date open, DHL Security + Reducto); a Dec 17 budget-owner row (DHL: ____); the Dec 17 readout now reads pass / fail against all 9 success gates; the bigger test batch is owned by Antonella (via Filipe); the Dec 21–23 paper and signature rows are replaced by one target-signature row whose date DHL sets. The two-week plan on slide 2 now ends with the same TBD signature. Pricing: the Hybrid VPC card says "VPC Deployments only"; the BAA line was removed from the SaaS card. On-Prem stays $250K. Not shared with DHL.

## December 8, 2026 — Feature lists moved onto the pricing slide

At Vinnie's request, the two "What's included" slides were removed. Each platform fee card on the pricing slide now lists what it includes, in his wording. SaaS ($25K): Zero Data Retention Agreement, Business Associate Agreement, Premium Rate Limits and Priority Requests, Priority Slack/Teams and Email Support, EU/AU Data Residency Endpoints, Unlimited Studio Seats. Hybrid VPC ($50K) and On-Prem ($250K): everything in SaaS plus VPC and On-Prem Deployments, Role-Based Access Control, SSO and SAML Authentication. The deck is now six slides. The governance watch from the entry below still applies: RBAC and SSO are shown only on the Hybrid VPC and On-Prem cards. Not shared with DHL.

## December 8, 2026 — Feature slides added to the Dec 9 deck

At Vinnie's request, two "What's included" slides were added after pricing. They use the plan features on [reducto.ai/pricing](https://reducto.ai/pricing) as read on 2026-12-08, with volume discounts left out. Slide 1: core platform, parsing, extraction and scanning features, the same for every option. Slide 2: Growth-plan features shared by all three options, and the Enterprise extras for Hybrid VPC and On-Prem. The slide says SaaS is on the Growth plan, from the Deal Desk ($25K is the Growth fee). Watch: per the pricing page, role-based access control and SSO, which DHL's governance criterion #14 needs, are Enterprise-only. So SaaS on Growth may not meet that criterion. Not shared with DHL.

## December 8, 2026 — On-Prem platform fee on the deck raised to $250K

At Vinnie's request, the pricing slide's On-Prem annual platform fee changed from $125,000 to $250,000. That is still below the Deal Desk floor of $350K, so it needs approval before any order form. SaaS ($25K) and Hybrid VPC ($50K) are unchanged. Not shared with DHL.

## December 8, 2026 — Deck rebuilt in Claude Slides; pricing now Split + Extract

At Vinnie's request, the Dec 9 deck was rebuilt as a [Claude Slides deck](https://claude.ai/artifact/Daa7zfZ3Tj2LThuDGHfdt4) in the Reducto Design System ([notes](deliverables/2026-12-09-dhl-poc-plan-and-pricing.md)). It has a title page, a gates-and-plan slide, an editable MAP table, a separate pricing slide and a two-slide appendix. Pricing is now unit costs for Split ($0.019/page) and Extract ($0.020/page) only, per Vinnie, with the three platform fee options underneath. This supersedes the Reducto Office deck and its Parse/Extract figures in the entry below. The old exported .pptx was removed from the folder; it stays in git history. Not shared with DHL.

## December 8, 2026 — POC plan and pricing deck for Dec 9; not shared

A [three-slide Reducto Office deck](deliverables/2026-12-09-dhl-poc-plan-and-pricing.md) was built at Vinnie's request. It covers the nine gates, a two-week MAP (Dec 9 → signature Dec 23, all dates proposed) with DHL owners left blank to fill in live, and the 16-criterion appendix. Proposed pricing: Parse $0.009/page and Extract $0.016/page (Quote Builder dry-run ladder rates, Growth/Hosted), plus one annual platform fee: SaaS $25K, Hybrid VPC $50K, On-Prem $125K. Vinnie chose to keep On-Prem at $125K on the slide even though the Deal Desk floor is $350K, so it needs Deal Desk approval before any order form. Also open: Enterprise-tier Parse is $0.0108 on the ladder, and Split ($0.019 ladder) isn't shown. Nothing quoted to DHL yet.

## December 8, 2026 — Dec 9 testing-plan prep; recommend telling L03 Q1

[Prep](outputs/2026-12-09-prep-testing-plan-criteria.md) for the Wed Dec 9, 10:00–10:30 AM ET call. Draft only; nothing sent. Recommendation: tell L03 Q1 after the call, unless Filipe confirms a named signer with budget, a signature before Dec 23 before the POC finishes, and a contracting path measured in days. C-0003 and C-0018 are open in `commitments/open.md`; the prep transcript thought they were missing. [Chat record](transcripts/grok/2026-12-08-call-prep-testing-plan-criteria.md).

## December 8, 2026 — DHL EAF meeting is a different opportunity

"DHL EAF <> Reducto" is booked Wed Dec 16, 9:00–9:30 AM ET. James Gashi organized it with Pramod Bagalwadi, about customs documents, and Vinnie attends as product expert. Pramod's recorded remit is Value Added Services in Middle East and Africa, not the Supply Chain Land deal (Filipe, Dec 9), not GF NZ and Fiji, and not GSC Americas. The snapshot next step is unchanged.

## December 8, 2026 — Salesforce Next Step

Salesforce updated: NextStep (auto-log) — Dhl | Global Forwarding | NZ & Fiji, Dhl | GSC Americas | Q1 2027

## December 7, 2026 — use-case blurb sent to Arth

Arth asked in the Slack group DM for a use-case blurb. The reply was sent in that DM at 10:15 PM ET. Arth has no roster code. This does not change the Dec 9 customer agenda. The earlier "drafted, not sent" line is superseded.

## December 7, 2026 — MAP drafted for the Dec 9 call; not shared

A Mutual Action Plan Google Doc was created for the Dec 9, 10:00–10:30 AM ET call with Filipe Franco and Alexandre Toshio. [Doc](https://docs.google.com/document/d/11ASErmUA0PVXk_Da-xxuYC1MMXhnH59AJlCUQ4CFQko/edit). Not shared with DHL. It covers a shared goal; Filipe's nine Nov 30 POC gates plus cost per document, all marked to confirm on Dec 9; eight milestones from criteria sign-off (Dec 9 proposed) to a decision, with the other dates TBD; and open questions on the sign-off owner, procurement and EU residency. Doc Agents are optional only if time permits. Call agenda: success criteria, timeline, and what is needed for the technical win to proceed. A Slack prep note to Ryan and Arth (group DM; neither has a roster code) with that agenda was drafted and not sent. Before the call: fill the proposed milestone dates, decide whether to remove an internal name from the test-data row, and share the MAP on the call. (C-0018)

## December 7, 2026 — Salesforce Next Step

Salesforce updated: NextStep (auto-log)

## December 7, 2026 — forecast readout: Q1 unless Dec 9 shows a path
Per internal review ([Weekly Enterprise Forecast](https://notes.granola.ai/d/not_2el069zkuad6io), [note](../../internal/meetings/2026-12-07-weekly-enterprise-sales-forecast.md)): DHL stays $100K Best Case for now, ~1M pages (Split + Extract), no SLIP steps started. Dan: move it to Q1 unless the Wednesday Dec 9 review confirms a clear path to a December close. Vinnie owes a firm Q4 answer by Wednesday (C-0003, due firmed to 2026-12-09). ABM All Hands the same day cited DHL among deals with momentum because of senior engagement. No Salesforce write (internal meeting only).


## December 7, 2026 — Backfill from internal Granola meetings (Oct 1–Nov 18)

- Oct 9: the first evaluation was Extract-only; the NDA was signed within 24 hours. [not_53ijc5d1c152f1](https://notes.granola.ai/d/not_53ijc5d1c152f1)
- Nov 3: the blocker is consensus and politics across business units; let Filipe coach on navigating them. [not_no1imrdlgzoefh](https://notes.granola.ai/d/not_no1imrdlgzoefh)
- Nov 18 1:1 with Mel: the deal came bottom-up through the Supply Chain head of AI. Map that contact's personal win before the Dec 9 review (C-0081). [not_cispz3pdl1lc95](https://notes.granola.ai/d/not_cispz3pdl1lc95)

Source: internal meeting notes in `internal/meetings/`, captured in the Dec 7 backfill. These are internal readouts, not customer statements.

## December 3, 2026 — North America comms paused; Europe meeting unchanged

[Vinnie agreed with James](https://reductoai.slack.com/archives/D0BR0J27A4S/p1796310061243369) to pause DHL North America communications. This does not pause the December 9 Europe Supply Chain POC discussion: 10–10:30 a.m. ET / 4–4:30 p.m. CET, Filipe/Ryan/Vinnie accepted and Alexandre/Arth pending per live Calendar. The December 2 LATAM event acquired a Zoom link after the earlier entry below, but no named buyer participation or usable buyer transcript was verified. Keep LATAM, North America and Europe work separate.

## December 1, 2026 — DHL Global Forwarding LATAM: confirm how to join

[December 2, 2–2:30 p.m. ET / 4–4:30 p.m. Buenos Aires](https://www.google.com/calendar/event?eid=MGZvMGFoMXA3amhzOGYyN2IwNzU4NTUzZGwgdmlubmllQHJlZHVjdG8uYWk), separate from Supply Chain. Vinnie accepted; Javier Tavella and James are pending. Calendar says to use a video link, but the current event has no location, conference link, or URL in its description. No separate current link surfaced in scoped Gmail/Slack checks. Ask James whether a link was sent or add one through the organizer only with authorization; do not reuse an unverified prior link. No outreach or calendar edit made.

## December 1, 2026 — Supply Chain: December 9 review and European POD baseline

[Booked for December 9, 10–10:30 a.m. ET / 4–4:30 p.m. CET](https://www.google.com/calendar/event?eid=NzE2cnEycmpobm5zbGhkamNjdXNvbGJuaHQgdmlubmllQHJlZHVjdG8uYWk). Filipe, Ryan and Vinnie accepted; Alexandre pending. This supersedes the December 2 proposed Supply Chain times; Javier’s LATAM call and Bernardo’s Global Service Center discussion are separate.

[Filipe’s December 1 estimate](https://mail.google.com/mail/u/0/#all/1a2326917943575e): 317,000 European POD documents/year (230,000 C&R, 12,000 Transport, 75,000 KBL), averaging four pages, or 1.268M initial OCR pages/year and about 105,667/month. Some Transport PODs approach 90 pages. Packing List/Invoice volume, retry frequency, pass rate and approved rates are unknown. These are buyer estimates, not usage or pricing.

Test worksheet: stratify by family and length, oversample long Transport packets and weight production estimates back to agreed mix; keep a blind holdout. Per attempt record pages, elapsed time by stage and end to end, accepted/rejected output, retry stage and billed units. Cost per accepted document = all agreed Parse/Split/Extract charges including failed runs and retries divided by accepted documents; model human review separately. Clarify if the warehouse P95 timer includes queueing and writeback and which corpus it applies to; confirm EU production residency and a scorer. No test or quote delivered.

**Separate Atlas campaign:** In the [December 1 internal planning discussion](https://notes.granola.ai/d/not_oh1o64qq93qp20), DHL was included in the five-account focus. For Bernardo, ask for the technical owner and a walkthrough of one residual manual exception after existing split/loading. Check whether the forwardable presentation was already sent; do not assume adoption, buyer commitment or delivery.

## December 1, 2026 — Supply Chain: buyer-authored POC gates reviewed

Read all four pages of Filipe’s [November 30 attachment, “Reducto Success Criteria - POC.docx”](https://mail.google.com/mail/u/0/#all/1a22cd1674295399). These are DHL’s proposed test requirements, not Reducto results or a signed acceptance plan. The attachment lists nine mandatory gates: zero fabricated critical values; at least 98% critical-field accuracy and split-boundary accuracy; at least 95% classification and 90% blind-layout performance; stage-level traceability and recovery; P95 at or below 30 seconds end to end for the agreed WMS/warehouse scenario; clear production-vs-roadmap boundaries; and EU data residency for production processing of DHL EU data. The cost metric is per successfully processed document including Parse, Split, Extract and retries. In the [November 13 technical call](transcripts/meetings/gong/8094787638443108287.md), Filipe tied speed specifically to warehouse staff waiting on WMS output and asked to understand and operate the process themselves.

Suggested alignment with Filipe, Alexandre and Ryan: agree on the warehouse timer boundaries, packet classes and denominators, a development set and separate blind holdout, the ground-truth scorer, what counts as a successful output and how retries are counted. Get the POD and Packing List/Invoice page mix and verify residency for the actual deployment, including human review if relevant. No figures quoted, runs executed, gates passed or new meetings booked. The [November 30 reply](https://mail.google.com/mail/u/0/#all/1a22e81ba3660446) proposed December 2 at 11 a.m. or noon ET, but neither time appeared as a booked Filipe event in this check.

## November 30, 2026 — DHL Supply Chain: POC criteria and commercial discussion

[Filipe shared a success-criteria attachment](https://mail.google.com/mail/u/0/#all/1a22cd1674295399), asked to revisit cost per transaction and commercial dependencies, and said Antonella can provide a larger test batch. Attachment contents were not reviewed in this update. In the [same-thread reply](https://mail.google.com/mail/u/0/#all/1a22e81ba3660446), Vinnie asked for separate monthly page estimates for POD and Packing List/Invoice and proposed Wednesday, December 2 at 11 a.m. or noon ET for 30 minutes with Filipe and Alexandre, with Ryan. No later buyer confirmation in that thread; times are proposed, not booked by this evidence.

Before presenting a cost per transaction, align on the transaction definition, page mix, evaluation batch and how success will be scored; do not infer agreed rates or a passed POC. This is Supply Chain, not the separate Dec 2 Global Forwarding LATAM call.

## November 20, 2026 — latest earnings initiatives summarized

Prepared [eight initiative bullets](deliverables/2026-11-20-latest-earnings-key-initiatives.md) from the November 5 Q3 call’s accessible transcript and official CFO presentation, with division labels and direct citations. [Source coverage](sources/2026-11-20-latest-earnings-initiatives-evidence.json). Earnings context includes AI/productivity, continued cost discipline, DGF profit conversion and specialized/digital capabilities, integrated data-center logistics, industrial Express and selective growth investment. Corporate priorities are not Ivan’s verified KPIs or operating gaps. Public transcript is partial; no full audio review claimed. No outreach or source-system change.

## November 20, 2026 — question 3 grounds gap discovery in other-team findings

At the user’s request, the [active question 3](deliverables/2026-11-20-ivan-four-executive-questions.md) now names accuracy across document formats, regional requirements and manual-review costs heard from other DHL teams, then asks which, if any, remain a gap in Ivan’s operation. These are attributed hypotheses to validate, not established Ivan/DGF operating problems. Questions 1, 2 and 4 and their purposes remain unchanged. Prior wording retained in sources/review-revisions/. No new customer facts, commitments or outreach.

## November 20, 2026 — final executive questions and short rationale

Saved the [final four questions with purpose](deliverables/2026-11-20-ivan-four-executive-questions.md): earnings-linked business priority; existing iCAP/solution coverage; remaining gap; evidence required for a worthwhile comparison. User clarified that question 3 must identify a gap and that the four questions cover the whole meeting rather than require immediate adjacency. This supersedes earlier suggestions to turn question 3 into a buying-process or evaluation-worthiness question. The original other-team/regional-gap wording in question 2 is replaced by a current-approach question to avoid duplicating question 3. Prior wording retained under sources/review-revisions/.

Question 4 now conditionally asks what a comparison must prove. Its timing depends on whether a meaningful gap emerges. No newly established customer facts, commitments, workflow focus, outreach or source-system changes.

## November 20, 2026 — rationale for executive questions 3 and 4

User retains both questions and asks why they were selected. [Rationale and timing](updates/2026-11-20-ivan-questions-3-4-rationale.md): question 3 lets Ivan define evaluation-worthy value from his existing-capability objection; question 4 establishes validation criteria after a gap emerges. Suggested conditional wording for question 4 avoids prematurely seeking an evaluation. Active four-question wording unchanged; optional refinement not yet adopted. No new customer evidence or commitments.

## November 20, 2026 — question 1 names the earnings-call speaker

The [active questions](deliverables/2026-11-20-ivan-four-executive-questions.md) now open with a paraphrase attributed to Melanie Kreis, Group CFO, from the November 5 Q3 call: continued cost discipline and AI productivity. The question then asks broadly about Ivan’s productivity/cost priority. [Sources and attribution](updates/2026-11-20-ivan-attributed-earnings-opener.md). No document-workflow restriction restored; questions 2–4 unchanged.

## November 20, 2026 — executive questions broadened after user feedback

User found question 1 too document-specific and question 3 too leading. The [active four questions](deliverables/2026-11-20-ivan-four-executive-questions.md) now open with Ivan’s broad productivity/operating-cost priority and ask openly what makes a new solution worth evaluating. [Reasoning and user feedback](updates/2026-11-20-ivan-question-refinement.md); [prior wording retained](sources/review-revisions/2026-11-20-ivan-questions-v1.md). Qualify document relevance after learning his priorities. This supersedes the earlier total-cost-as-unique wording; no new customer facts or commitments.

## November 20, 2026 — four executive questions grounded in latest earnings

Prepared [four pointed questions](deliverables/2026-11-20-ivan-four-executive-questions.md) for Ivan’s skeptical 30-minute call: cost-per-shipment priority, any residual document/regional gaps, whether better total economics qualifies as unique value, and the improvement needed to justify an owner-led comparison. [Source register and coverage](sources/2026-11-20-ivan-latest-earnings-question-evidence.json).

Latest completed earnings event is November 5 Q3 2026. Official CFO slides frame AI as a productivity driver enabling growth without proportional resource increases; the accessible call-transcript portion reiterates DGF conversion improvement. Corporate results are context, not Ivan’s targets. The public transcript is partial and third party; no full audio/Q&A review claimed. Other-team findings remain hypotheses for his operation. Preserve the original product/primitives presentation and Arth’s user-described DHL pipeline; do not impose RFQ as the use case. No outreach, calendar/CRM changes, measured capability claims or customer commitments.

Next: ask the first three around the demonstration; use the fourth to establish whether any comparison is warranted, its threshold and process owner. A no-fit finding remains possible.

## November 20, 2026 — Ivan attendance-confirmation reply prepared

Prepared a [ready-to-copy reply agenda](deliverables/2026-11-20-ivan-attendance-confirmation-email.md) acknowledging existing capabilities and proposing current-process discovery, the DHL-specific pipeline/document-agent walkthrough and a cost/quality/review-effort fit discussion. User says Arth created the DHL-specific pipeline and agents; no new run or capability validation performed. The copy mentions Adit's intended participation and asks Ivan to confirm attendance.

[Live email/calendar evidence and complete available relevant email text](sources/email/2026-11-20-ivan-attendance-confirmation-evidence.json). Calendar remains November20, 2–2:30 PM Eastern; Ivan needsAction, while Adit, Arth, Vinnie and James accepted. The original thread still has Ivan's November16 differentiation reply as its newest customer message; a bounded to/from search after November18 returned no newer messages. Scheduled status is not attendance confirmation. No Gmail draft or message created, updated or sent; no calendar change.

## November 20, 2026 — high-level Ivan brief for Adit

Prepared a concise [CEO meeting brief](deliverables/2026-11-20-adit-ivan-meeting-brief.md) from the user's draft: current-tool differentiation objection, HappyRobot partner connection, remaining manual document work and one qualified next-step objective. Omitted geographic remit in the copy because the saved customer signature says USA while the draft says Americas. Qualified the proposed indirect-usage claim: HappyRobot's use of a Reducto document subset does not establish DHL-specific traffic. Broad document-processing discovery remains the agenda; RFQ intake is not a qualified central use case. Draft only; no message to Adit or other source-system action.

## November 19, 2026 — user restores original product deck and locks primitives slide

The user rejected the RFQ-led DGF rewrite, explicitly liked the original document-primitives slide and requested retaining the earlier deck with limited DGF-focused edits. This supersedes the earlier eight-slide restructuring and RFQ-intake emphasis. RFQ was the assistant's hypothesis from investor material, not a need Ivan qualified. Keep RFQ as background/question only; it must not drive the presentation.

The active [Claude Design prompt](deliverables/2026-11-19-ivan-dgf-claude-design-prompt.txt) now restores the original eight-slide order and product narrative, locks the original primitives slide completely unchanged, preserves the company overview and exact DSC feedback, and limits DGF adaptation to audience labels and selected freight-document examples. [Explicit version](deliverables/2026-11-19-ivan-dgf-claude-design-prompt-v2-original-preserved.txt) · [Evidence and source hashes](sources/2026-11-19-original-deck-reset-evidence.json). The original GSC PDF remains the design/content source; the newly supplied DGF PDF is retained as the rejected rewrite under sources/decks/2026-11-19-dgf-rejected-redesign/.

Restore the benchmark/cost and Atlas capability slides rather than substitute a hypothetical RFQ demonstration or empty comparison worksheet. Retain material factual qualifications in concise footnotes: benchmark recall is not a universal straight-through threshold, and component/batch rates are not a full workflow price or live-flow SLA. Preserve GSC/DGF/DSC boundaries. No deck was edited; revised prompt and private context only.

## November 19, 2026 — Claude Design prompt for Ivan DGF

Saved the complete [copy-and-paste prompt](deliverables/2026-11-19-ivan-dgf-claude-design-prompt.txt) and [source-linked version](deliverables/2026-11-19-ivan-dgf-claude-design-prompt.md). It requests a separate eight-slide DGF adaptation for Ivan while preserving the attached deck's design. Slide order: DGF cost opportunity, RFQ/booking initiative context, existing company overview, separately attributed DSC feedback, document component within the current architecture, illustrative RFQ preparation, illustrative shipment enrichment and cost/quality comparison with an owner/sample/review-date close.

The prompt explicitly removes GSC/Bernardo audience framing, keeps GSC/DGF/DSC distinct, preserves quotation attribution, and separates DHL corporate metrics from proposed Reducto contributions. HappyRobot's actual DHL routing and Ivan's US scope/targets remain unverified. Generic financial/loan examples and the universal 99% straight-through claim are removed in the requested future version; no invented performance or savings values. The prompt uses the PDF and two investor screenshots as references. Prompt only: no deck edited, no Claude/Office session opened, no outreach or source-system change.

## November 19, 2026 — division framing corrected after user clarification

The user clarified that GSC is a different division. The attached GSC/Bernardo deck is a reference to adapt for the original Ivan/DGF call-preparation objective; it is not evidence that GSC owns DGF's investor initiatives. [Corrected Ivan/DGF adaptation](deliverables/2026-11-19-ivan-dgf-deck-adaptation.md). The [GSC critique](outputs/2026-11-19-gsc-deck-critique.md) and [GSC-only copy](deliverables/2026-11-19-gsc-recommended-slide-copy.md) now explicitly separate GSC priorities from adjacent DGF context. Original review versions are retained under sources/review-revisions/2026-11-19-gsc-dgf-correction/.

For Ivan: change the cover/audience to DGF and Ivan, use the RFQ and booking initiatives as DGF context, qualify his US scope and actual capability gap, and show a document component fitting the current architecture. GSC's man-hour priority and incumbent details are not Ivan's confirmed facts. DSC feedback remains separately attributed evaluation proof. HappyRobot's DGF relationship does not establish its GSC presence or the exact DHL-to-Reducto route. No original deck edit or source-system change; this correction supersedes the earlier cross-division framing.

## November 19, 2026 — supplied GSC deck reviewed against investor AI initiatives

Reviewed all eight pages of the user-supplied DHL GSC PDF, text-extracted and individually rendered/viewed, plus the supplied November investor screenshots (printed pages 38 RFQ and 39 booking/enrichment). [Full slide critique](outputs/2026-11-19-gsc-deck-critique.md) · [Proposed replacement copy](deliverables/2026-11-19-gsc-recommended-slide-copy.md) · [Evidence register](sources/2026-11-19-gsc-deck-review-evidence.json) · [Unchanged input archive](sources/decks/2026-11-19-gsc-review/MANIFEST.json).

Corrected after the user's division clarification: keep GSC, DGF and DSC separate. For GSC, replace generic examples with a process-owner-confirmed GSC queue and its own baseline; DGF investor programs are adjacent context only. The separate Ivan/DGF adaptation uses the investor initiatives directly while qualifying his US remit. HappyRobot's GSC involvement and the exact DHL-to-Reducto route remain unverified. Earlier review wording is superseded by the dated division correction.

Primary checks confirm the benchmark's 99.6% row recall but do not establish a universal 99% straight-through threshold. Mini Parse/batch price is a component rate; eligible batch has a published completion window rather than a seconds-level promise. Cost the actual endpoint path, including remaining review/rework/support, without charging parsing again where included. Proposed slide copy and comparison measures are recommendations only. Original PDF and screenshots are preserved by hash; no deck edit, email/draft update, sharing or source-system change. This attachment is available for critique but is not verified byte-identical to the deck shown November 18.

## November 19, 2026 — Ivan KPI and cost-reduction point of view

Prepared the [KPI and cost brief](research/2026-11-19-ivan-kpis/IVAN-KPI-BRIEF.md), [source register](sources/2026-11-19-ivan-kpi-evidence.json) and [conversation-ready analysis](deliverables/2026-11-19-ivan-blanco-kpi-cost-brief.md). Likely personal measures are hypotheses: total cost per accepted transaction, paid-hour productivity, first-pass quality/rework, turnaround and technology cost/reliability. DHL explicitly uses Business Process Optimization for comparable BPO roles; Ivan's exact remit and targets remain to be confirmed.

Fresh primary evidence verifies HappyRobot as a DGF partner through Tim Robertson and DHL's Digiweek post, extending older public DSC-only context. Adit's September recap supports a subset of HappyRobot documents going to Reducto; it does not establish the DHL data route. November investor materials already describe agentic booking/enrichment (2.5m annual requests, 70+ fields, reported 40% productivity gain), so qualify remaining manual work and incremental improvement over the current stack. Corporate/example numbers are not Ivan baselines or Reducto outcomes.

Cost model is illustrative: 100k packets × 3 minutes = 5,000 hours; USD40/hour yields USD200k gross capacity value before delivery costs. Actual cash savings require changed spending and must avoid double counting, including prior automation benefits and internal service charges. No actual price, savings, US volume, customer KPI, budget or commitment established. Full profile fetch blocked; public job-post/customer-email evidence used. Local/private repository work only; no outreach or source-system changes.

## November 19, 2026 — Ivan agenda and intended call outcome

Prepared a [high-level 30-minute agenda and ideal outcome](deliverables/2026-11-19-ivan-blanco-call-agenda.md) for November 20, 2–2:30 PM Eastern. Fresh Gmail confirms Ivan's November 16 differentiation objection; live Calendar matches the scheduled time. Recommended objective: identify one meaningful gap in his U.S. IT/BPO document operations and secure support for a focused comparison, with a named owner, representative samples, agreed measures and a dated decision step. These are proposed outcomes, not customer commitments; attendance, workflow ownership, budget and purchase intent remain unverified.

[Source register and coverage](sources/2026-11-19-ivan-agenda-evidence.json) · [Full available relevant email text](sources/email/2026-11-19-ivan-agenda-thread.json). Targeted Gong, Granola and one Circleback connection returned no Ivan matches; no new meeting transcript available. Keep DSC, GSC and NZ findings separately qualified. No outreach or source-system change.

## November 19, 2026 — Todd landing-page follow-up saved in Gmail drafts

At the user's request, updated the existing customs follow-up draft to Todd, retaining James Cc, with the [user-supplied walkthrough](https://apps.reducto.ai/aYAtgx1G-xcO4Nw78YeeAA). [Saved email](deliverables/2026-11-19-todd-landing-page-followup.md) · [Source, prior draft and verified receipt](sources/email/2026-11-19-todd-landing-page-draft.json).

The email connects replacing Manila entry and shortening broker checks to the proposed nine-page packet walkthrough, source citations, cross-document checks and preparation report with broker sign-off. It uses the confirmed five-minute-to-30-second goal, distinguishes broker capacity from reduced spending, retains the open customs-reference request and asks for the evaluating-team introduction. User describes public court-record example documents, not DHL files.

Readback verifies To Todd, Cc James, exact subject/body and DRAFT status. **No email sent.** Link verification remains limited: unauthenticated HTTP returned 404; browser access was unavailable. Draft retains supplied URL and description; verify access before sending. No workflow, CRM or calendar changes.

## November 19 — Ivan join-route correction

The November 20, 2–2:30 PM ET invitation **does contain a Zoom link**, hosted by James. The Calendar connector omits the conferencing block; the earlier missing-link alert was incorrect. Source invitation body verified. Vinnie, Adit and James now accepted; Ivan/Cherrica still needsAction. No newer customer confirmation found in bounded search. Existing four-call prep already addresses Ivan's differentiation concern through gap discovery and matched-document comparison. No new conference or outreach needed on the basis of the connector omission. [Source and correction](sources/email/2026-11-19-ivan-join-route-correction.md).


## November 18, 2026 — preserve-deck insertion prompt

Saved a [copy-and-paste Claude Design prompt](deliverables/2026-11-18-dhl-feedback-slide/CLAUDE-DESIGN-INSERTION-PROMPT.txt) at the user's request. It adds exactly one quote slide after the company overview labeled THE BUSINESS while preserving all existing slides, including the DHL problem slide. Verified all three quotations against the saved register; attributions, demo/POC scope and source details are retained. This is prompt content only; no deck edit or external action.

## November 18, 2026 — DHL feedback-slide quotes

Prepared [three verified quotes and Claude Design brief](deliverables/2026-11-18-dhl-feedback-slide/CLAUDE-DESIGN-BRIEF.md) from Antonella Di Costa’s October 22 demo feedback (forwarded by Filipe October 28), Filipe’s November 6 regional-team report, and Alexandre’s November 6 results-review reaction. [Evidence and full-source coverage](deliverables/2026-11-18-dhl-feedback-slide/EVIDENCE.json): five relevant email threads/52 messages, seven full Gong calls and nine full DHL-labelled Granola records, with provider overlap and no-show/ambient limitations. Quotes remain scoped to Supply Chain demo/POC feedback; no production acceptance, quantified savings or GSC validation inferred. Named reviewer of anonymous business feedback remains unidentified. No outreach, deck editing or source-system change.

## November 18, 2026 — Todd desired state clarified: 30 seconds total

User confirms the intended scenario is **five-minute review reduced to 30 seconds total**, as Todd explicitly stated. The preceding 4.5-minute scenario was the assistant's misinterpretation, not a new user/customer requirement. At 75,000 clearances and NZ$60/hour, the desired-state model releases **5,625 hours/year**, worth **NZ$337,500/year** (approximately EUR180k using Todd's rough conversion), with 625 review hours remaining. Full removal of the separate EUR80k Manila cost produces approximately **EUR260k gross annual economic opportunity before delivery costs**. Capacity is not automatically cash savings; actual avoided spend and delivery costs remain unvalidated. [Corrected Devin brief](deliverables/2026-11-18-todd-chandler-landing-page/DEVIN-BRIEF.md) · [Arithmetic](deliverables/2026-11-18-todd-chandler-landing-page/SAVINGS.md) · [Preserved correction audit](sources/2026-11-18-todd-review-interpretation-correction.json). No outreach or page publication.

## November 18, 2026 — Bernardo opening problem slide

Prepared [ready-to-paste Claude Design brief](deliverables/2026-11-18-bernardo-problem-slide/CLAUDE-DESIGN-BRIEF.md) for one opening slide before the existing EY reference deck's first slide. It frames DHL GSC's proposed accuracy/cost tradeoff through manual checking, error-driven rework and AI-processing expense, with total cost per correctly processed packet as the evaluation measure. This is a discussion hypothesis for Bernardo, not confirmed pain or quantified savings. Exact remit, baseline and quality standard remain unverified; Todd NZ figures and Filipe DSC economics were excluded. [Evidence and reference](sources/2026-11-18-bernardo-problem-slide-evidence.json). No deck edit, outreach or source-system write.

## November 18, 2026 — Todd savings model and Devin landing-page brief

[Ready-to-paste Devin brief](deliverables/2026-11-18-todd-chandler-landing-page/DEVIN-BRIEF.md) · [Detailed savings breakdown](deliverables/2026-11-18-todd-chandler-landing-page/SAVINGS.md) · [Calculator inputs/formulas](deliverables/2026-11-18-todd-chandler-landing-page/SAVINGS-MODEL.json) · [Dated outcome and limits](updates/2026-11-18-todd-savings-landing-page.md).

Todd's approximate NZ baseline reconciles to **6,250 broker hours/year and NZ$375,000 of review labor value**, plus **€80,000/year** of Manila processing cost. At his aspirational 30-second average review, the full-volume scenario releases **5,625 hours/year**, valued at **NZ$337,500** (approximately **€180,000** using Todd's own rough conversion). With full Manila cost removal, combined gross annual economic opportunity is approximately **€260,000 before delivery costs**. Broker capacity is not cash savings unless spending changes; finance must also validate the avoidable portion of the internal shared-service charge. No verified price, net savings, payback, POC or performance commitment.

The handoff includes 3-, 2-, 1- and 0.5-minute review scenarios, cash-realization and cost sensitivity, retained broker sign-off, proposed CargoWise handoff and the unresolved customs-reference request. Fresh Gong text exactly matches the preserved full transcript. Bounded Gmail refresh still shows the customs follow-up as DRAFT, with no newer substantive customer reply in the returned results. Page draft only: no publication, outreach, CRM or workflow change. Separate from DSC, GSC and other-country economics.

## November 18 — 10:42 AM ET reminder and demo expectation
James [emailed Bernardo](https://mail.google.com/mail/u/?authuser=vinnie%40reducto.ai#all/1a1ef52e58e07e2f) that a tailored bills-of-lading/clearance-document demo is being prepared, and referenced yesterday's NZ discussion. This raises the demo expectation but is not evidence of a rehearsed live workflow or customer samples. Current calendar stays **today3–3:30 PM ET with Zoom**; Bernardo needsAction, James/Vinnie accepted. No newer customer reply found.

The [full Nov6 build thread](https://reductoai.slack.com/archives/C08U6KF4AGM/p1793985106248959) corroborates the API runs and explicitly says **Atlas was not invoked**. Use the [original customer share link](https://apps.reducto.ai/pTmJ09lGfS1230BK7PfgcA), not the canonical /external URL when sharing externally: the builder says the canonical URL requires Reducto access and temporary share expires **November20**. Expiry is builder-reported, not a fresh metadata check. Yesterday's page loaded; today's web-fetch could not retrieve it. Stale Nov11 11:30 CTA remains unverified as corrected.

**Before the call:** rehearse the exact route with James and distinguish a walkthrough of precomputed API results from a live Atlas execution. Correct obsolete CTA through the authorized page owner if re-sharing; don't send another customer reminder automatically. If no customer samples, clearly label the public court packet. NZ use-case findings can open a question, not establish GSC's economics, requirements or buying path.

[Message, calendar status, complete build-thread evidence and limits](sources/email/2026-11-18-bernardo-demo-expectation.md).


## November 17 evening — Bernardo GSC readiness and existing demo
**Current call: Wednesday November18, 3–3:30 PM ET, with Zoom.** Bernardo proposed this time himself; RSVP still needsAction. James and Vinnie now accepted. Do not call customer attendance confirmed.

James sent the [GSC customs packet page](https://apps.reducto.ai/external/dhl-gsc-americas/) on November6 and9. The current page depicts public Brazilian plywood-to-US court documents (not DHL records), claims 176 extracted values, seven passing checks and five broker-review flags. Use it to anchor questions on Bernardo's actual queue, required cross-document checks, exception owner and receiving system, not as customer validation.

**Important demo limits:** the page explicitly states the Atlas workflow compiles but has **not been invoked on Atlas**; its displayed Parse/Split/Extract job IDs were not audited in this check. Do not present it as a live Atlas execution. Its prominent **November11, 11:30** call-to-action is stale; current meeting time is November18 at3 PM. No page edit or new demo run performed.

Propose a matched-packet comparison measuring review minutes/entry, useful flags, missed issues and total processing-plus-review cost. Confirm country/jurisdiction and operational scope before transferring US example checks. Todd's NZ manual-entry economics are not Bernardo's baseline, and Filipe's DSC POC is not this team's buying process.

[Original email excerpts, calendar/ICS and rendered-page evidence](sources/email/2026-11-17-bernardo-page-readiness.md).


## November 17, 2026 — Todd Chandler customs discovery and call critique

[Detailed critique and recommended next conversation](outputs/2026-11-17-todd-chandler-call-critique.md) · [Full available transcript](transcripts/meetings/circleback/2026-11-17-todd-chandler.md) · [Source/coverage register](sources/2026-11-17-todd-call-review-evidence.json).

**DGF New Zealand:** Todd confirms manual Manila entry into CargoWise. Cost is first priority; brokers currently check/sign every file. His phased goal is to replace offshore entry first and shorten checking only as confidence develops. Rough customer estimates are €80,000/year offshore cost, 75,000 clearances/year and five minutes checking each (6,250 hours; about NZD375,000 of effort at his NZD60/hour assumption). His €250,000–€300,000 combined estimate is not validated savings, budget or Reducto deal size. Thirty-second review remains aspirational.

**Competition and next step:** iCAP and an unnamed NZ/Australia-specific alternative under trial in Australia. Todd explicitly asks for comparable customs-preparation implementation history. Vinnie committed to information/relevant freight examples; reference scope/shareability remain unverified. Todd plans to check with the team and arrange a discussion; evaluator names, date, integration, acceptance measures, funding and post-test decision remain open. No approved POC or buying commitment.

**Seller assessment:** useful business discovery and tailored customs demo; long product/POD explanations delayed economics. The reference concern needs a direct evidenced answer, and the next conversation needs named evaluators, a date and an agreed decision. Assess removable offshore spend separately from later broker capacity. Keep broker sign-off explicit and qualify the CargoWise handoff. These are recommendations, not customer commitments.

The existing follow-up remains a Gmail draft in the bounded same-day readback. A primary-calendar Todd search through November 30 returned only this meeting, with coverage limitations recorded. No email, calendar, CRM or workflow change was made. Keep this separate from Filipe's Supply Chain POC.

## November 17, 2026 — Javier declined today's slot

Verified 2026-11-17T17:36:44.623Z: Javier Tavella declined the November 17, 2:30–3:00 PM ET invitation. Decline email received at 12:19:12 PM ET; full invite.ics is METHOD:REPLY with PARTSTAT=DECLINED, blank COMMENT, and the original event UID/time. It contains no explanation or counterproposal. The live event remains **confirmed**, with Vinnie as organizer and James/Vinnie accepted. This is an attendee decline, not proof the event was cancelled or the opportunity lost.

No replacement was found in targeted Gmail since November 16, a DHL calendar search through November 30, or a Javier calendar search through December 17. Coverage is bounded; no explanation is established. Keep the prepared LATAM brief for a future discussion, but do not rely on Javier attending this slot. Suggested next action for the seller: ask whether he wants another time and what works; no outreach or calendar change performed in this check.

[Evidence](sources/email/2026-11-17-javier-decline.md).


## November 17, 2026 UTC — relationship and demo-share clarification

James's November 13 SDR readout reports that Ivan knows Bernardo. Treat this as an acquaintance lead only, not a shared reporting line, budget or buying process. Suggested neutral question: **“How, if at all, do your team and Bernardo's team coordinate on document workflows or technology evaluations?”** Keep each workstream independently qualified until the customer explains the connection.

James's November 11 email to Ivan contains the replacement demo landing-page link. The complete build thread reports its expiry as **November 30 at 2:58 PM ET**, not the original link's November 18 expiry. Delivery of the replacement URL is verified; expiry is attributed to the build-agent report, and current link access/actual expiry metadata were not retested. Do not generate an expiry alert for Ivan's emailed demo based on November 18. This correction does not extend Ryan's separate DSC pipeline shares or the Gong recording share.

[Source text and verification limits](sources/email/2026-11-17-ivan-bernardo-relationship-demo-share.md).


## November 16 late evening ET — reschedules verified (checked 2026-11-17T04:42:29.568Z)

- **Ivan: Friday November 20, 2–2:30 PM ET.** James emailed at 10:39 PM ET that he had rescheduled the call and sent an updated invitation at 10:40 PM. The live calendar matches. Ivan, Vinnie, Adit and Cherrica are **needsAction**; James is accepted. This supersedes Tuesday noon and the earlier tentative Friday options. Do not carry forward Adit's acceptance of the old slot or describe Ivan's attendance as confirmed.
- **Bernardo: Wednesday November 18, 3–3:30 PM ET.** The live calendar now matches his counterproposal, superseding 2–2:30 PM. Bernardo and James are **needsAction**; Vinnie is accepted. The connector does not identify who changed this event.
- Both events have calendar status `confirmed`, which does not mean all attendees accepted. No newer customer reply was found in the bounded Gmail search; RSVP remains pending.
- Ivan's differentiation objection remains active: he says most capabilities already exist internally and buying requires something uniquely missing. Use gap discovery and a matched-document comparison, not an unsubstantiated uniqueness claim. Keep this separate from Filipe's Supply Chain POC.
- No outreach or calendar changes were made in this verification pass. Recheck Adit's availability/participation for the new Friday slot before relying on CEO attendance.


## Historical snapshot: November 16 early evening ET — superseded scheduling

Ivan's November 16, 6:38 PM ET email supersedes the November 17 noon plan: he cannot attend Tuesday and prefers a 30-minute Friday call. His signature confirms CIO, VP BPO USA, DHL Global Forwarding. He says most presented capabilities already exist internally and buying would require a unique missing capability; treat this as gap/differentiation discovery, not a qualified purchase. No Friday appointment agreed. Calendar still shows Tuesday noon at this check.

Bernardo's November 16, 7:35 PM ET COUNTER invitation proposes Wednesday November 18, 3–3:30 PM ET instead of 2–2:30 PM. Vinnie and James are free 3–3:30 PM at this check, but the calendar remains at 2 PM. No acceptance, reschedule or outreach performed. No newer James email about either change was found.

Friday November 20 availability checked for Vinnie, Adit and James: 11–11:30 AM or 1–1:30 PM ET are candidate common-free windows; Ivan's availability is unknown. Recheck before offering or booking. For Ivan, replace the generic tour with: what stack/workflows already work; which exceptions or documents remain costly; which quality, total cost or integration threshold would justify evaluation; then one matched comparison on his documents. Do not claim uniqueness before evidence. Keep Adit's involvement deliberate and separate this discovery from Filipe's Supply Chain POC.

[Source evidence and options](sources/email/2026-11-16-evening-ivan-bernardo-changes.md).


## November 16, 2026 — latest-call deal-risk review

Reviewed the November 13 Gong call (8094787638443108287; newest DHL call returned) and November 13 Recording access email thread, retrieved November 16. Ryan's 10:13 AM ET email confirms both configured pipelines were sent, with one-week share availability and duplication/API/EU-endpoint instructions. This supersedes the earlier delivery-unverified status only; actual recipient access, duplication and testing remain unverified. Filipe requested the recording for two colleagues helping judge the tool and success criteria; their identities and authority remain unqualified. Vinnie's reply supplied a 30-day recording share (token omitted from archive).

The two DSC cases remain in technical evaluation. Criteria/alignment expected November 16–20; November 23–27 offsite may slow progress. No accepted numeric criteria, review date, economic buyer, funded operation or purchase trigger established. Principal seller assessment: POC-to-purchase qualification, incumbent economics, and technical acceptance/ownership gaps. Separate DGF/customs preparation does not validate DSC deployment. Search of DHL-domain email November 14–16 returned no newer DSC criteria reply; this is bounded mailbox coverage, not proof of no other communications.

[Status and visible session record](updates/2026-11-16-latest-call-deal-risks.md) · [Full available Gong transcript](transcripts/meetings/gong/2026-11-13-8094787638443108287-latest-status-review.md) · [Relevant email text](sources/email/2026-11-16-recording-access-followup.json).


## November 16, 2026 — Javier Tavella LATAM customs meeting preparation

[Role, inferred KPIs, DHL alignment, economics and demo plan](outputs/2026-11-16-javier-tavella-meeting-brief.md) · [30-minute agenda](outputs/2026-11-17-javier-tavella-agenda.md) · [Source/coverage register](sources/2026-11-16-javier-tavella-prep-evidence.json).

User reports meeting Javier tomorrow and explicitly directed that James's prior framing not guide preparation. Public appointment reporting dated December 23, 2025 identifies LATAM customs brokerage/CDZ leadership, previously CDZ/IRF for Spanish-speaking South America. Direct LinkedIn fetch unavailable; exact current personal scorecard, P&L and vendor/budget authority remain unverified. Saved roster's earlier 2026 story wording is superseded for this article's publication date only; original notes remain intact.

KPI hypotheses: customs contribution/profitability; accepted entries per staff-hour and cost per accepted entry; complete-packet-to-broker readiness; first-pass quality; profitable customs growth; country adoption/reuse. Tie to official AI-powered customs/service-center transformation and divisional 35% GP-to-EBIT conversion (2030, mid-cycle assumption) and +30% productivity (2030 vs 2024), never as Javier's personal targets. Illustrative 10,000 entries x four minutes releases about 667 hours/month; no actual benefit claimed.

Proposed call: diagnose one country before a focused extraction/reconciliation/review demo, then qualify economics and one country/workflow/owner/sample/metric for a follow-up test. Retain local customs professional judgment; NZ charge logic is not LATAM validation, and current example cases are not approved entries. This is preparation, not agreed customer scope or commitment. Calendar event is November 17, 2:30–3:00 PM ET; Javier's RSVP remains needsAction. Relevant seller emails/calendar preserved as historical context, not verified customer pain. No outreach, calendar edit, CRM change or demo mutation performed.

## November 13 2026 — brief for Dan Teller

[Updated native Google Doc](https://docs.google.com/document/d/1-kqpihlKZzrHsLmh2aUSc8JEP_EOhuoWw3BwoMijOWk) created at Vinnie’s request; latest live user edits retained and two-page native PDF export checked.

User requested the knowns/unknowns section at the top; the revised two-page brief now leads with it immediately below the title block. A subsequent user revision makes it specific to deal qualification: customer validation, buying team, decision/purchase path and deal size/timing. Latest revision preserves Vinnie’s live edits and separates confirmed facts from qualification gaps under distinct What we know and What we don’t know headings.

[Two-page opportunity overview](deliverables/2026-11-13-dan-opportunity-brief/DHL%20opportunity%20overview%20for%20Dan.docx) · [Readable copy](deliverables/2026-11-13-dan-opportunity-brief/DHL%20opportunity%20overview%20for%20Dan.md) · [Requirements and evidence](deliverables/2026-11-13-dan-opportunity-brief/EVIDENCE.md).

Created at Vinnie's request from Dan's November 12 transcript and project context through today's completed technical discussion. Dan explicitly requested knowns/unknowns; Vinnie's accepted proposal also covers status, work, contacts and BUs targeted with James. The spoken source says James, correcting the generated summary's Jamie. Full available manager-call transcript retained separately (37,296 characters through 31:30).

Direct Gmail reread verifies Filipe's November 6 positive regional POD feedback and operational rules; Ryan's changes remain seller-reported. Final technical acceptance, economics, buyer/funding, legal/security and first deployment remain open. Brief carries the October 30 forecast snapshot as dated metadata, not a buying commitment. Proposed next step is for Dan to join a criteria/decision conversation; no meeting or action was assigned to him as agreed. Word copy opened in Reducto Office; no email/Slack delivery, CRM or calendar change performed.

## November 13, 2026 — completed technical discussion and next steps

[Completed-call update](updates/2026-11-13-technical-discussion.md) · [Full available transcript](transcripts/meetings/granola/2026-11-13-technical-discussion.md) · [Provenance/coverage](sources/2026-11-13-granola-technical-discussion-evidence.json).

Granola's completed source now covers all 50,248 characters through 47:57 and supersedes the coverage limits of the four live excerpts of this same event. The two-case DSC POC remains in technical evaluation, without accepted numeric criteria or a buying/rollout commitment.

Filipe confirms both global-team-owned pipelines and region-owned self-service/citizen-development use cases. DMS integration applies to some workflows; extraction alone applies to others. He prioritizes independent configuration, source-file/stage traceability, recovery without repeating completed work, generalization to unseen documents, confidence trends and warehouse response time. Original-file correlation/recovery and monitoring ownership remain unproven; a historical Airbus 30-second example is not a current pilot target.

**Customer next step:** Filipe will consolidate criteria, seek more business scenarios and return with information/alignment next week (November 16–20). He expects an offsite in Bangalore November 23–27 may slow progress. **Reducto next step:** Ryan committed to share the configured pipelines with Alexandre after the call, enabling exploration and a possible Spanish/EMEA demonstration; delivery/access and any meeting are unverified. Ryan offered a rough inbound-document processing estimate. Alexandre's further exploration is expected, not a dated independent commitment.

Numeric rates, test volume/duration/site count and a results-review date remain unagreed. Generated-note suggestions of 100–200 PODs, 1–2 sites, approximately two weeks and zero unflagged errors are not spoken customer commitments. Budget, economic buyer, first deployment volume/date, legal/security completion and post-POC decision remain open. Positive feedback is not acceptance. DGF/customs work remains separate; no outreach or CRM/calendar change performed.

## November 12, 2026 — genuine public approval-example search

[Source findings](deliverables/2026-11-12-nz-customs-workflow/atlas/approval-source-search/README.md) · [Candidate registry](deliverables/2026-11-12-nz-customs-workflow/atlas/approval-source-search/candidate-registry.json). The user requested documents that would return Approved and clarified **genuine public documents only**. No complete public packet was verified as approval-ready. Seller-published US-to-NZ invoice 6908 was downloaded and visually checked; matching packing/transport documents and reviewed assessment evidence remain missing. Other candidates were unverified examples, outside the NZ-import route, templates or inaccessible originals.

Atlas MCP confirmed that non-S01 cases initialize with an empty assessment, so uploads alone cannot pass existing valuation/classification/charge gates. No synthetic transaction packet, source-fact change, invented review flag or forced outcome was created. The existing 15-source/12-case demo and separate regression tests remain unchanged. This is a bounded search finding, not proof that no qualifying public packet exists.

## November 12, 2026 — Todd Chandler: KPIs, money and demo discussion

[Todd-specific meeting brief](outputs/2026-11-12-todd-chandler-kpi-demo-economics.md) · [Role/source coverage and inference boundaries](sources/2026-11-12-todd-chandler-kpi-evidence.json) · [Visible discussion](transcripts/codex/2026-11-12-todd-chandler-kpi-session.md).

User requested financial value and inferred Todd-specific KPIs. Public indexed LinkedIn places Todd at DGF in New Zealand and Fiji, but exact title/personal scorecard remains unavailable. Country-leader hypotheses prioritize EBIT vs budget, profitable growth/conversion, productivity/cost per case, customer service/retention and billing/cash. No actual target or compensation metric asserted.

Demo recommendation: diagnose the current document-to-broker bottleneck, show extracted invoice/packing/transport fields, source-grounded exception checks and review handoff, then ask which operating step/time is removed. Validate local economics with operations/finance on representative NZ cases. Time released is capacity unless spending changes; new profit requires demand and incremental contribution, with no double counting of labor removal and reuse. Customer delay costs and working-capital release are separate from DHL profit. The 10,000 cases/month x six-minute example is illustrative only. No customer baseline, savings, next meeting, authority or commitment established. Current expanded customs demo remains held/rejected preparation awaiting review, not clearance or customer acceptance.

## November 12, 2026 — agent decisions, DHL reports and broader customs demo

[Live Atlas workflow](https://workflows.reducto.ai/workflows/dhl-global-forwarding-nz-customs-preparation-real-documents-scenarios) · [Expanded runbook](deliverables/2026-11-12-nz-customs-workflow/atlas/expansion/README.md) · [Decision register](deliverables/2026-11-12-nz-customs-workflow/atlas/expansion/review-register.md) · [QA evidence](deliverables/2026-11-12-nz-customs-workflow/atlas/expansion/qa-summary.json).

Added formula evidence gates, a structured customs-assessor agent, a final formula enforcing gates and line coverage, and a DHL-logo Edit report before professional review. Broadened the active demonstration to 15 source PDFs, 12 curated cases and 100 goods lines, including cosmetics, pistachios, timber, spirits, watersports goods and eyewear. The seed URL returned 404 and was excluded; split-source page mappings and originals are retained. Original foreign destinations remain visible.

All twelve cases completed the agent and native Edit steps and await human review: 11 held and one rejected current preparation (spirits outside the ordinary-goods ruleset), with no approvals and complete agent line coverage. All 70 native regression fixtures and 27 independent Python financial tests pass; final graph/execution checks report zero failures. The formerly unused retained draft now hosts the separate executable synthetic regression workflow. S01 remains the labeled NZD 978.30 hypothetical estimate. This is DGF demonstration work, not customer acceptance or government release.

Native PDFs were generated, but their actual filled layout remains unverified: download handoff returned HTTP 400 and browser verification was unavailable. The branded blank template was rendered and checked. Full native rows, configurations, source evidence, untruncated exports, test results, report references and visible chat history are retained. Automatic reruns/email intake remain off; no filing, payment, release, CRM update, outreach or public share occurred.

## November 12, 2026 — DGF versus DSC and regional MD meeting brief

[Revenue comparison and regional meeting brief](outputs/2026-11-12-dgf-vs-dsc-regional-md-brief.md) · [Financial calculations and source coverage](sources/2026-11-12-dgf-vs-dsc-evidence.json) · [Visible session record](transcripts/codex/2026-11-12-dgf-vs-dsc-session.md).

Latest 9M 2026 external revenue shares are 22.3% for the reported Global Forwarding division (including road freight) and 21.5% for Supply Chain, using EUR 65.445bn Group revenue. FY2025 external shares were DGF alone 16.2%, DGF + Freight 20.9%, and DSC 21.3%. Do not confuse total segment revenue including internal sales with consolidated revenue contributions, or treat the 2026 broad segment as standalone air/ocean DGF.

Recommended MD discovery focuses on customs readiness, shipment-desk capacity, billing completeness/cycle time and repeatable country deployment. DHL's published 30% productivity target by 2030 vs 2024 provides business context, not an expected Reducto result. Local bottlenecks, volumes, incumbent systems, savings and buying authority remain unverified; regional angles are hypotheses. Existing customs demo is demonstration evidence awaiting broker validation, and DSC evaluation/costs remain separate. No new meetings, customer commitments, source-system changes or outreach established.

## November 12, 2026 — native Atlas customs demo built and run

[Live Atlas workflow](https://workflows.reducto.ai/workflows/dhl-global-forwarding-nz-customs-preparation-real-documents-scenarios) · [Runbook and exact limits](deliverables/2026-11-12-nz-customs-workflow/atlas/README.md) · [QA evidence](deliverables/2026-11-12-nz-customs-workflow/atlas/qa-summary.json).

Continued the attached handoff through the available Atlas MCP. Eight original PDFs form six curated cases, with cited extraction of 59 principal priced invoice rows, deterministic packet checks and manual broker review. All source rows completed, all six cases await broker review, graph validation has no issues and the final overview has no failed nodes. The six invoice totals and total quantities match visible source values. A classifier correction and general transport-prompt refinement recovered the bill's container/seal outside blank dedicated boxes without manual overrides.

Twenty-five synthetic native financial fixtures matched the independent Python Decimal reference; the original 20 Python tests pass. S01's explicit NZ what-if estimate is NZD 978.30. Original China, Singapore and US routes are preserved; no actual NZ charges were asserted. Five cases remain invoice-only. Atlas S06 is the prior SK05 candidate packet, distinct from the handoff's excluded electronics S06; independent packet provenance/linkage and the scanned bill identifier need review. Real NZ packets and original mug/laptop documents remain missing. Classification, origin preference, valuation, additional costs and broker acceptance remain open.

This is a DGF demonstration, separate from DSC acceptance or a customer commitment. Automatic reruns/email intake are disabled; no customs filing, payment, release, CRM change, outreach or public share was performed. Native configuration, untruncated CSVs/rows, originals, selected citations and visible chat history are preserved. The unused empty validation draft was retained after automatic approval review rejected irreversible deletion without explicit cleanup authority. Earlier Atlas-unavailable notes below describe the superseded cloud handoff.

## November 3, 2026 — executive hypotheses rebuilt from business economics

[Full executive POV and ranked cases](outputs/dhl-contact-map/EXECUTIVE-POV.md) · [Primary-source registry](sources/2026-11-03-executive-hypotheses-evidence.json) · [Devin update](outputs/dhl-contact-map/HYPOTHESES-UPDATE.md) · [Update ZIP](outputs/dhl-contact-map-hypotheses-update.zip).

Replaced twelve generic automation ideas with four ranked business hypotheses: customs filing readiness; usable shipment-desk capacity and operating margin; completion-to-correct-invoice/cash timing; and GPAM delivery cost for a second country. The webpage and generated report share an executive POV, role-to-KPI table, causal chains, value formulas, evidence/assumptions, discovery data, stop criteria and executive messages. GPAM and Customs views focus the same portfolio.

DHL’s October 16 preliminary Q3 release and H1 report ground the profitable-growth framing; disclosed divisional figures include road freight and are not country baselines. The call’s GPAM/operating-sponsor/country map remains adviser-attributed. Atlas was a mock demonstration in the saved call; production workflow actions and comparative accuracy/speed/cost claims require proof. No savings, volumes, pilot approval or budget inferred. All 17 existing checks passed. This source update is ready for Devin; it has not been verified on the live deployment.

## November 3, 2026 — organization hypotheses addition

[Update handoff](outputs/dhl-contact-map/HYPOTHESES-UPDATE.md) · [Updated preview](outputs/dhl-contact-map/preview/desktop.png). Added three top-of-page views for Global Forwarding, GPAM and Customs, with four hypotheses and country-manager/CIO/CEO problem statements in each. The user reports Devin has deployed the original app; this addition is tested source code for Devin to apply to that deployment. Existing call notes and access settings should be preserved.

## November 3, 2026 — SDR contact-map code ready for Devin

A [complete ZIP package](outputs/dhl-contact-map-package.zip) now includes the source, prebuilt UI, 123-contact snapshot, reference exports, previews and deployment handoff. The extracted package passed all 12 unit/API checks.

[James’s contact map](outputs/dhl-contact-map/README.md) and [deployment handoff](outputs/dhl-contact-map/DEVIN-HANDOFF.md) package the 123-contact roster with the November 2 Emon/Iman call. Each snapshot separates affiliation, actual recorded scope, reason to contact, a working hypothesis, a discovery question and source evidence. All eight GPAM routes and ten GSC contacts remain included; 49 supported affiliations, 70 to verify and four newer employers remain distinct.

The responsive React/TypeScript interface includes search/filters, an interactive organizational model, original protected diagrams, shareable person links, CSV export and a call list/notes/follow-up plan that persists on the server across devices. A Node 24 service and Dockerfile support internal deployment with SSO-proxy or password access and durable SQLite storage. Tests passed for data/affiliation rules, protected APIs, concurrent edit conflicts, desktop/mobile accessibility and notes surviving a container restart. This is source code and a deployment handoff; the internal URL is not live. No new provider calls, CRM changes or outreach occurred. The DSC test evidence and the incomplete country-leadership census remain unchanged.

## November 3, 2026 — Global Forwarding leadership research including GPAM

[All 123 contacts](research/2026-11-03-leadership-hunt/leadership-contacts.csv) · [Excel workbook](research/2026-11-03-leadership-hunt/prospecting-sheet.xlsx) · [Notes for every person](research/2026-11-03-leadership-hunt/person-notes.md) · [GPAM notes](research/2026-11-03-leadership-hunt/gpam-person-notes.md) · [Execution receipts and limits](research/2026-11-03-leadership-hunt/README.md).

The user authorized every contact, explicitly replaced the prior skill and required Nooks only without another approval request. Email and phone enrichment requests succeeded for all 123, including all eight GPAM entries and ten GSC contacts. This Nooks-only phase updated 123 existing records, created zero and reported no failures/refusals. Nooks readback exposes 90 primary emails: 85 DHL-group-domain values and five outside-domain review values; 33 are blank. Mailbox validation was not run. Phone values and asynchronous field outcomes are not exposed by this Nooks connector despite successful requests.

All 123 have evidence-linked person notes; detailed context comes from public and original meeting evidence because Nooks exposes no biography endpoint here. Its backend supplier is not reported and no direct Deepline run is claimed. Earlier-provider artifacts are historical only; known prior email writes retain provenance. No outreach was initiated.

Current-role filtering supports 49 employer matches, leaves 70 unverified and identifies four departures. The 250-jurisdiction leadership checklist remains incomplete; five regional CEOs and four CIO routes are supported, with NORAM CIO, all-country CIO/VP coverage, overall GPAM group leadership and some GSC center roles unresolved. This work does not change the separately documented DSC testing facts.

## November 3, 2026 — customer testing review (10:30 AM EST)

[Detailed update and evidence](updates/2026-11-03-testing-next-steps.md) · [Full available transcript](transcripts/meetings/granola/2026-11-03-testing-next-steps.md).

Filipe confirmed priority fields: order number, item/article code, description and quantity; units, batch and expiry are optional. Reducto provides extracted output for this POC; DHL handles WMS comparison. Duplicate-barcode and missing-separator rules require business confirmation. Filipe will send fields and seek business answers; Ryan will send the questions. Friday November 6 was agreed in principle to structure the test, with no booking or acceptance thresholds established. Written follow-up delivery, budget and commercial/legal qualification remain unverified. Exact demo accuracy metrics in the generated notes remain summary-only pending inspection of test evidence. Prior dated context below is preserved.

## November 3, 2026 — diagrams tied to the November 2 transcript

[Illustrated screenshot/transcript map](updates/2026-11-03-emtiaz-emon-screenshot-transcript-map.md) · [Full transcript with screenshot pointers](transcripts/meetings/granola/2026-11-02-emtiaz-emon-screen-linked.md) · [Original parse, images and provenance](sources/meetings/screenshots/2026-11-02-emtiaz-emon/README.md).

All seven pages in the user's Reducto parse are matched to Granola stills at transcript positions **22:02, 33:43, 33:53, 34:13, 37:23, 37:33 and 39:43**. Native capture timestamps are aligned to the first timed speech at 23:59:36.193 UTC, rather than the attachment list's first-screenshot offsets. There is no continuous video in this evidence.

The drawings distinguish divisions (page 1), management layers and a separate India CEO example (pages 2–4), and DGF functions (pages 5–7). GPAM is the application/software group Emon describes serving Customs, Finance and other functions. His later 41:42–43:02 explanation distinguishes that technology group's role, the operating VP and country adoption. Those statements remain attributed adviser context.

Visual corrections: page 2's GSC box is detached; the selected cid parse reading resolves to CIO through the next screenshot and speech; page 4's duplicate VPs label becomes Directors in a separately retrieved frame ten seconds later. The 10 different box is a placeholder for an approximate function count, not a department. These screenshots add source context without establishing new buyer authority, budget or evaluation progress.

## November 2, 2026 — Emtiaz Ahamed Emon account intelligence

[Detailed context and recommendations](updates/2026-11-02-emtiaz-emon-context.md) · [Full available transcript](transcripts/meetings/granola/2026-11-02-emtiaz-emon.md) · [Source coverage](sources/2026-11-02-granola-emtiaz-emon-evidence.json). **G-DHL-20261102-EMON** is an advisory conversation with the existing DGF contact, not a DSC buying or acceptance decision.

- **Account motion:** keep DSC, DGF/iCAP and GSC distinct. Emon describes central/global teams supplying solutions to country operations with independent systems and adoption decisions. A DSC evaluation does not establish DGF adoption, shared permissions or a global rollout.
- **Buying map:** Emon emphasizes the functional VP who needs the business outcome, alongside the application group that buys/supplies the tool. He considers Kristin the right DSC entry but says VP approval above her is needed; title, budget and signature authority remain to be verified. He identifies Sandeep's document-management/automation remit, DGF customs as an attractive separate route and Frank as an influential GSC target. Granola notes identify Frank as Frank Schüler; current remit/title were not independently checked.
- **Adoption risk:** Emon anticipates resistance from local in-house tool owners and back-office service teams. This is his interpretation, including his comments about Justin Chia; it does not establish anyone's motivation or invalidate technical questions.
- **Demo:** show standardized headers/line-item tables, field-level bounding-box evidence, layout variation with one schema and an exception/human-review path. Candidate fields include product/goods description, product number, gross/net weight, UOM, package count, price and possibly HS code. These are adviser suggestions; obtain Filipe's actual required schema.
- **Downstream fit:** use the DHL public WMS API portal as preparation for a clearly labeled mapping example. Actual WMS provider, endpoint/message direction, required fields and formats remain unknown in this conversation. Raw tables or example JSON do not prove integration or WMS matching.
- **Deployment:** Emon recommends on-premises and customization for European stakeholders; EU data residency is a separate capability. Confirm the specific customer's requirements and supported delivery terms. His suggested hosting premium and $5K-to-millions expansion story are opinions, not approved pricing, budget or forecast.
- **Competition:** Emon's DataCap/Azure judgments are unverified and not scoped to the DSC sample evaluation. They do not supply Filipe's unstated reason for limited Azure exploration or establish a DHL-wide policy.
- **Recommended follow-through:** Vinnie/Ryan prepare normalized, cited outputs and verify the receiving-system contract; Vinnie qualifies the operating VP/budget path and first region. Consider a WMS practitioner/consultant and separate DGF/customs/GSC discovery; no hiring, spend or outreach was initiated.

Existing evidence remains controlling: October 28 separator/first-page barcode requirements; October 29 qualified internal results, not customer acceptance; and the [October 30 refresh](updates/2026-10-30-medpicc-refresh.md), which records an accepted November 3, 10:30–11:00 AM ET review. That calendar status was not rechecked here. Warehouse output, volumes, acceptance, legal/security and commercial qualification still need resolution. The API-only DSC test has not become an agreed Atlas or integration project. No new DGF NDA/sample progress was established.

The original generated notes and all 114,138 characters of available transcript are preserved separately. Earlier dated sections below remain historical. This task made no Salesforce or other source-system changes.

## October 29, 2026 — commercial coaching with Mel (3:30 PM ET)

[Call recap and actions](outputs/2026-10-29-mel-sync-dhl-recap-and-actions.md) · [Full available transcript](transcripts/meetings/granola/2026-10-29-mel-vinnie-quick-sync.md) · [Source coverage](sources/2026-10-29-granola-mel-evidence.json). **G-DHL-20261029-MEL** is an internal seller/coaching conversation, not a customer call.

- **Momentum and expansion:** Vinnie reports Filipe is gathering use cases from regional colleagues in Japan, Malaysia and Italy; standardizing fragmented regional solutions is a potential expansion rationale (17:08; 21:00). Regional engagement does not establish a global rollout commitment.
- **Business outcome:** Vinnie describes document/barcode IDs supporting customer shipment visibility in MySupplyChain (18:16–20:00). Filipe's perceived priority is delivering the same capability at lower operating cost. Do not presume direct margin uplift, revenue leakage or a verified KPI/target; these were seller interpretations and coaching prompts.
- **Business-case direction:** Mel recommends quantifying processing, people, time and productivity; compare the total cost with UiPath/other approaches, use substantiated comparable customer examples, and prove one operation before considering wider DHL rollout (21:34–23:57). Operating spend, volume, savings target and deadline remain unknown; 10 million pages was hypothetical.
- **Price conflict retained:** Vinnie's uncertain ~12¢/page recollection at 17:50 does not supersede Filipe's direct October 27 **4–8¢/page across vendors including IT services**; standalone UiPath price and currency remain undisclosed/unconfirmed. No measured savings claim is established.
- **Next meeting:** Vinnie says Filipe mentioned next Tuesday while waiting for another use case. Mel agrees to join; Vinnie is to put it on the calendar (24:04–24:16). This means **November 3, 2026**, not the generated notes' “Tuesday, October 29.” Time, attendees and booking remain unconfirmed.
- **Vinnie's follow-through:** arrange the review and include Mel; investigate public operating-cost evidence for the relevant function; prepare a quantified cost-reduction case with comparable customer examples; fill the missing economics with Filipe or the relevant operations/finance owner.

**Revantage context added at the user's request:** the same call's 0:35–16:50 discussion is now captured in the [expanded recap](outputs/2026-10-29-mel-sync-dhl-recap-and-actions.md#revantage-details-discussed). Vinnie reported no reply/testing signal from Edward; an ideal start date and measurable urgency had not been agreed. The intended comparison with Databricks and Karan's “hands-off-the-wheel automation” goal belong to Revantage. Next steps were a light one-to-one check-in, checking the earlier call for urgency and researching the possible Blackstone connection. Completion remains unverified; the [Revantage account record](../revantage/outputs/2026-10-29-mel-sync-context-and-actions.md) remains separate.

**Coaching to carry into DHL:** slow down to an agreed customer pace, summarize goals before instructions, use concise follow-ups with linked technical detail and clear sender ownership, and handle sensitive progress checks individually. Support independent evaluation while establishing success measures, business value, decision-makers and sign-offs. These are internal recommendations, not new DHL customer commitments.

The earlier Ryan sample-results review remains in force with its technical qualifications. Samples and initial POD split/ID requirements are already received; warehouse output, acceptance, volumes, legal/security and buying-decision gaps persist. This call adds no DGF/iCAP facts.

## October 29, 2026 — internal POD results review with Ryan (2:54 PM ET)

[Full available transcript](transcripts/meetings/granola/2026-10-29-ryan-pod-split-barcode.md) · [Original generated notes](sources/meetings/2026-10-29-ryan-pod-split-barcode-notes.md) · [Evidence and coverage](sources/2026-10-29-granola-ryan-evidence.json). **G-DHL-20261029-RYAN** is internal Reducto discussion about DSC, not a new customer agreement.

- **Scope:** split at separator pages into variable-length POD packets, then extract the barcode ID from each packet's first page (0:48–1:30; 8:21–8:44). The October 28 customer email remains authoritative; an image alone does not satisfy the required ID output.
- **Ryan-reported progress:** splitting worked and 37 of 39 numbers were extracted; two returned an unreadable value (8:59–9:20; 10:31; 15:05–15:34). This is not independently validated ground-truth accuracy or customer acceptance. Ryan also identifies a wrong digit in a displayed example (4:10–4:30); reconcile that with the count before claiming an accuracy percentage.
- **Proposed fallback:** provide barcode image regions/bounding boxes for a conventional decoder, on exceptions or all barcodes. Implementation, recovery rate, final PDF handoff and downstream integration are unverified. Ryan cautions that more expensive extraction cannot reliably recover illegible printed digits.
- **Commercial direction:** emphasize consistent handling of varied scans and cost per POD/transaction using representative packet sizes and comparable total costs (17:46–18:39). Ryan prefers presenting Split; Parse plus customer-side rules was discussed, not selected or validated.
- **Tentative pricing:** 2.5¢ and 2.7¢ per page discussed; generated notes map these to Split V2 (split) and V3 (split + extract). Ryan attributes the V3 figure to his agent and defers pricing to Vinnie (16:54–17:08). Verify currency, included stages and billed pages before quoting. Ryan thinks Extract charges for all pages supplied, not automatically only the first page (16:05). No approved quote or measured saving against the customer's all-in 4–8¢ baseline is established.
- **Next:** Vinnie intends to arrange a customer review next week; Monday/Tuesday means November 2–3, but date and attendees are unconfirmed. Ryan offers a visual walkthrough (11:32–11:39; 18:44–18:50); delivery is unverified. “Felice”/“Philippe” transcript variants should not create new contacts or prove two attendees.
- **Still open:** warehouse fields/output, acceptance criteria, volumes/page mix, legal/security approval and buying decision. Azure Functions was hypothetical; the speculative Azure-stack comment does not override Filipe's October 27 statement that they were not exploring Azure much for these use cases. DGF/iCAP remains separate.

This advances the prior status to **SE-reported sample results** only. Earlier dated evidence is preserved. No email, calendar, CRM or source-system change was made.


## October 28, 2026 — POD requirements received (1:04 PM ET)

Filipe forwarded Antonella's clarification: split the supplied multi-document PDF at separator pages into variable-length POD packets, then extract the barcode ID from the first page of each packet. The barcode is approximately bottom left, independent of document name/type. DHL automation will match the ID to DocID and other TMS metadata. [E-DHL-20261028-POD](sources/email/2026-10-28-filipe-pod-requirements.md).

This resolves the initial sample's POD identifier and split-rule question. It does not establish completed splitting/extraction, a PDF-return mechanism or downstream integration. Broader no-separator cases remain a separate possible extension. Warehouse fields/output, acceptance criteria, volumes, comparable pricing, agreement/security status and the buying decision remain open.

The [revised owner-based next-steps email](outputs/2026-10-28-filipe-next-steps-pod-requirements.md) acknowledges received requirements and assigns implementation to Vinnie/Ryan. It proposes Friday October 30 for warehouse requirements and Friday/early next week for review; neither is agreed. Draft only; no email, calendar or CRM change. Earlier dated sections below remain historical.

## October 28, 2026 — samples received; follow-up draft

- **Confirmed:** Filipe sent Case 1.zip and Case 2.zip on October 27 at 12:55 PM ET and said missing details would follow. [Original email](sources/email/2026-10-27-filipe-files-received.md).
- **User-reported progress:** Vinnie says initial parsing pipelines are built and table results look strong. This session did not inspect outputs or establish measured acceptance, completed POD splitting or WMS-ready integration.
- **Next:** obtain POD identifiers/naming rules and warehouse must-have fields plus example outputs; validate splitting/row completeness; agree separate acceptance criteria and owners; prepare pricing with volume assumptions; confirm agreement/security status and the next buying decision.
- [Suggested follow-up and internal action list](outputs/2026-10-28-filipe-follow-up-draft.md) is **unsent**. Proposed requirements deadline October 29/30 and proposed Friday/early-next-week meeting are not customer commitments.
- DGF/iCAP remains distinct. This supersedes older DSC sample-delivery-pending statements, not unrelated historical facts.

[Recovered cloud work and original deliverables](RECOVERED-WORK.md)

This index was assembled on 2026-10-28. It locates preserved work; it does not assert a newly verified deal status.

| File | Purpose |
| --- | --- |
| [ACCOUNT-POV.md](ACCOUNT-POV.md) | Existing account work; check its date and sources |
| [DEVIN-DHL-POD-LANDING-PAGE-PROMPT.md](DEVIN-DHL-POD-LANDING-PAGE-PROMPT.md) | Existing account work; check its date and sources |
| [MEETING-PREP-2026-10-07.md](MEETING-PREP-2026-10-07.md) | Existing account work; check its date and sources |
| [NEXT-STEPS.md](NEXT-STEPS.md) | Existing account work; check its date and sources |
| [OPPORTUNITY.md](OPPORTUNITY.md) | Existing account work; check its date and sources |
| [README.md](README.md) | Existing account work; check its date and sources |
| [SOURCES.md](SOURCES.md) | Existing account work; check its date and sources |
| [TIMELINE.md](TIMELINE.md) | Existing account work; check its date and sources |

## Recent conversations

- [Update opportunity and recap call](transcripts/codex/01a17e78-8e9b-7305-a33d-e361e90ab0fd.md)
- [Find meeting objectives](transcripts/codex/01a17dd0-be3d-7685-873f-24731ee370f9.md)
- [Map DHL’s business structure](transcripts/codex/01a17a01-180c-771d-8df9-9476363d30df.md)
- [&#x20;Filiped received these questions from a Junio Solutions Architect. Please help me answer them\
\
Thanks for this. Questions:

- about tech stack, has Reducto been compared against existing tech stack to see what more it can offer? (e.g Image2PDF, XBU Document AI, etc.)
- What is the expected scope / features provided of Reducto? (Other then extraction from e2e document processing perspective there is a need for approval workflows, metadata storage, file storage, retrieval, dashboard / reporting functions)](transcripts/codex/01a16135-ce76-7211-bacf-4e7a92feab5e.md)
- [Review Filipe call and accuracy](transcripts/codex/01a15b04-ebf1-7721-8424-380b094e5d7f.md)

## Next update

Read the latest dated account materials and evidence, reconcile changes, then maintain the current status, decisions, open questions and next steps here. Preserve supporting emails and full available meeting transcripts separately.

## October 28, 2026 — follow-up format preference

Vinnie requested a shorter next-steps checklist instead of the prose email. [Preferred checklist draft](outputs/2026-10-28-filipe-next-steps-checklist.md) retains owners, output requirements, splitting/schema validation, WMS fit, acceptance criteria, pricing and legal status. It omits the earlier-email-forwarding sentence. This is an unsent draft; no mailbox, CRM, calendar or deal-status change was made. The prior prose draft remains historical.

<!-- gong-archive:begin -->
## October 28, 2026 — Gong archive evidence added

Preserved 3 verified matching call transcripts, dated 2026-08-31 through 2026-10-12. [Call index and coverage](transcripts/meetings/gong/INDEX.md) · [Dated source context and next steps](sources/GONG-CONTEXT.md).

Latest source: [Reducto <> DHL POC Discussion](transcripts/meetings/gong/886163057532245826.md), provider date 2026-10-12T06:59:46.1-07:00.

Gong-generated historical summary: Vinnie and Nikhil from Reducto discussed potential use cases for their platform with Kristin and Filipe from DHL. They agreed to prioritize intelligent document extraction as a starting point, with RFQ evaluation to follow. The meeting was abruptly ended and moved to a new link due to concerns about external note-takers and the absence of an NDA.

The full transcript is the primary evidence. This historical import does not supersede later emails or updates above, verify seller claims, or establish completion of proposed next steps.
<!-- gong-archive:end -->

<!-- planner-report:2026-10-28-evening -->
## October 28, 2026 — evening planner report (secondary evidence)

The planner reports the POC follow-up was sent, the first-page barcode rule is explicit, and initial pipelines are built with promising table results. Inputs and acceptance criteria were still listed as pending. The sent message was not independently re-read in this sync. [Preserved report and source excerpts](sources/slack/2026-10-28-evening-planner-report.md). The full recap is archived in shared daily planning; these reports do not replace independently verified account evidence.

<!-- planner-report:2026-10-29-morning -->
## October 29, 2026 — morning planner report (secondary evidence)

The planner describes the overnight DHL activity as a reaction acknowledging the prior message, with no new request, and advises waiting for substantive inputs or acceptance criteria. The reaction itself was not independently retrieved here; preserve the earlier directly sourced POD requirements and keep unresolved scope and acceptance questions open. [Preserved report](sources/slack/2026-10-29-morning-planner-report.md).

## October 29, 2026 — CEO update draft preserved

The user explicitly requested a DHL-specific update after correcting an initial portfolio-wide response. The [preserved draft for Adit](outputs/2026-10-29-ceo-update.md) describes the two POC workflows, received samples, user-reported promising table results, cost comparison with UiPath, and pending warehouse requirements, volumes and acceptance criteria. October 30 inputs and a Friday/early-next-week review remain proposed, with no confirmed meeting or customer commitment established by this archive.

The draft reports an NDA signed, security questionnaire submitted, POC agreement with DHL legal, and a $100K best-case January 15 opportunity. Those statements are attributed to the originating chat's Salesforce/source review; this sync did not independently re-read live CRM/legal status or verify that follow-up requests were sent. Budget, final buyer and production decision timing remain unqualified. Existing dated primary emails and the distinction between an unsent draft and a sent message remain intact. The two-page history contains nine visible messages; its initial portfolio-wide response is historical conversation, not DHL account evidence. No CEO delivery is verified.

## October 29, 2026 — Economics response for Mel and sent follow-up verified

Preserved the [response for Mel and later wording revision](outputs/2026-10-29-mel-dhl-economics.md) with the [complete available two-page conversation](transcripts/codex/01a1884d-5aaf-71a7-ba69-cbffd5a030d3.md), eight visible messages. No delivery to Mel is verified.

The already archived full October 27 Granola transcript contains 51,240 characters. At 18:37–19:29, Filipe quotes **4–8 cents per page across UiPath, ABBYY and Microsoft AI Builder**, including an IT-services component, and declines to disclose UiPath's standalone rate. Currency, the individual cost components, production volumes and total support-program cost remain unconfirmed. At 31:19–32:21 he cautions against treating savings as a direct DHL margin improvement. The draft's 15-page calculation is illustrative, not a measured cost saving.

The [October 28 customer follow-up](sources/email/2026-10-28-vinnie-sent-poc-follow-up.md) was independently retrieved with Gmail's SENT label, dated 2:09:01 PM ET, addressed to Filipe with Alexandre and Ryan copied. This resolves the earlier uncertainty about whether this specific checklist follow-up was sent; earlier unsent draft files remain historical. The sent message asks for warehouse fields/WMS output, monthly volumes and page counts, and proposes October 30 inputs and a Friday/early-next-week review. It does not establish customer acceptance or a confirmed review meeting. Full available plain-text and HTML bodies are saved, including quoted history, with access secrets redacted; the inline image was not fetched.

Five referenced Drive Markdown copies exactly match preserved local sources, including the full call transcript and POD-requirements email. [Evidence registry and coverage](sources/2026-10-29-economics-evidence.json). DGF/iCAP evidence remains distinct from the current Supply Chain evaluation; no source-system edits or messages were sent by this sync.

## October 29, 2026 — Azure scope clarification

The [latest clarification for Mel](outputs/2026-10-29-mel-dhl-economics.md) preserves Filipe's October 27 statement at 19:29 that they are not exploring Azure tools much for these automation use cases. He did not explain why. Microsoft AI Builder is among the tools discussed, so this does not establish a broader Microsoft objection or a company-wide Azure rejection. Cost, complexity and security are not established reasons. The complete conversation now has ten visible messages; no delivery to Mel is verified.

## October 29, 2026 — desktop publication verified

The authorized desktop sync published all 12 locally saved DHL import files and merged concurrent repository updates without discarding either side. Remote head 3d89d06718cb6d2eab2470e39aaadfc47cc4e512 was verified at 20:56:59 UTC. The originating session’s upload blocker is resolved for these files. The full available Granola text remains 24,492 characters, with its final source utterance explicitly incomplete. Both [ChatGPT conversation](transcripts/codex/6ae3ad82-b884-83e8-be5f-7a2aa956b067.md) and [Codex execution history](transcripts/codex/01a1895d-cf09-70ca-9f8a-1663ff4d40eb.md) are preserved; they are two views of the same task, not separate meetings. Technical and commercial qualifications above remain unchanged.

<!-- planner-report:2026-10-29-evening -->
## October 29, 2026 — evening planner report (secondary evidence)

The planner reports Filipe expects inbound-process detail Friday October 30 and case-1 volume detail Monday November 2, and advises waiting for inputs. The underlying customer message was not retrieved by this sync, so these dates remain secondary reporting. Preserve the direct POD requirements, earlier sent request and qualified internal sample/economics reviews; no confirmed review booking or acceptance is newly established. [Preserved report](sources/slack/2026-10-29-evening-planner-report.md).

## October 30 — later user-directed forecast update

The [Find my Stage 0 opportunities conversation](../../shared/salesforce-updates/transcripts/codex/01a18e09-331d-700c-b218-b04c3b30f0c1.md) records Vinnie requesting DHL Land at December 15, 2026 and Best Case. The originating assistant reports verification in Salesforce with Stage 2 — Scope. This is attributed execution evidence; this archive sync did not query or modify CRM. Forecast and date are seller-directed fields, not customer purchase commitments.

## October 30 — verified Salesforce MEDDPICC and next-step refresh

Read back in Salesforce: 2. Scope, $100,000, Best Case, close 2026-12-15. Next step: 11/3 10:30am ET: Vinnie/Ryan review POD split/barcode results with Filipe; bring cost-per-delivery visual. Confirm case-1 volumes, case-2 samples/required rows, acceptance scorecard, legal status and business/budget owner. Next-step date 2026-11-03 is the planned action date; see evidence for confirmed versus proposed meetings.

All eight MEDDPICC narrative fields and source notes were refreshed; buyer/champion contact lookups remain blank where qualification is unverified. This dated refresh supersedes older current-status statements in this file while preserving their history. [Full updated fields and sources](updates/2026-10-30-medpicc-refresh.md). [Shared forecast handoff](../../shared/salesforce-updates/updates/2026-10-30-medpicc-forecast/forecast.md): Gong submission remains blocked because this session has no Gong write/browser capability.

<!-- gong-archive-revision:7738dc805c9647898096081322d5e75138fa7b06a9dea9e59894df83228fd530 -->
## November 3, 2026 — Gong archive evidence added

Preserved 4 verified matching call transcripts, dated 2026-08-31 through 2026-11-03. [Call index and coverage](transcripts/meetings/gong/INDEX.md) · [Dated source context and next steps](sources/GONG-CONTEXT.md).

Newly preserved or updated source: [Reducto<>DHL Sync on Testing and Next Steps](transcripts/meetings/gong/6511499625375207817.md), provider date 2026-11-03T07:30:06-08:00.

Gong-generated historical summary: Melanie, Vinnie and Ryan from Reducto, along with Filipe from Dhl, discussed technical requirements for a warehouse management system integration and data extraction strategies. Filipe committed to providing specific data points for testing, and the participants agreed to hold a follow-up meeting on Friday to structure the testing phase and define the scope for a potential full-scale business deployment.

The full transcript is the primary evidence. This historical import does not supersede later emails or updates above, verify seller claims, or establish completion of proposed next steps.

## November 3 — Gong version of today's customer call archived

The custom Gong archive exposed today's call after the 11:09 AM EST check. [Full Gong transcript](transcripts/meetings/gong/6511499625375207817.md) contains 28,936 characters verified against all 18 contiguous source chunks. This is a second provider rendering of the [same Granola meeting](transcripts/meetings/granola/2026-11-03-testing-next-steps.md), not a second customer event. The earlier dated review remains the operative interpretation; no new acceptance or commercial commitment is inferred from the duplicate recording.

<!-- gong-archive-revision:fb4674d020df1889acf22595384908b94af5565e94d5d4df0ac186e4c5f48f0f -->
## November 7, 2026 — Gong archive evidence added

Preserved 5 verified matching call transcripts, dated 2026-08-31 through 2026-11-06. [Call index and coverage](transcripts/meetings/gong/INDEX.md) · [Dated source context and next steps](sources/GONG-CONTEXT.md).

Newly preserved or updated source: [Reducto <> DHL | Results Review & Questions](transcripts/meetings/gong/1113456684597104921.md), provider date 2026-11-06T07:31:07-08:00.

Gong-generated historical summary: Ryan from Reducto discussed API functionality, document splitting, and barcode extraction strategies with Alexandre. They agreed that validating barcode data through both parsing and bounding box decoding is a viable strategy. Ryan introduced the Atlas platform for workflow management, and Alexandre expressed interest in exploring this tool to consolidate data extraction and exception handling into a single system.

The full transcript is the primary evidence. This historical import does not supersede later emails or updates above, verify seller claims, or establish completion of proposed next steps.

## November 10, 2026 — Internal status reply drafted

Preserved a [succinct reply to Art](deliverables/2026-11-10-art-status-reply-draft.md) describing barcode-based proof-of-delivery splitting and inbound delivery-note line-item extraction. The user has no specific rationale for Art’s help yet and intends to ask Ryan whether support is needed. Draft only; no send or new technical acceptance established by this archive.

## November 11 — Global Forwarding expansion preparation

User reported an upcoming Todd Chandler meeting with SDR James, focused on bills of lading and customs automation. [Preserved workflow proposal](deliverables/2026-11-11-global-forwarding-customs-workflow.md) covers document extraction and cross-document reconciliation feeding existing customs systems. This is separate from GSC; no validated bottleneck, buyer commitment or confirmed Todd remit is established.

## November 12 — preserved November 11 preparation

[Customs demo proposal](deliverables/2026-11-11-nz-customs-demo-proposal.md) narrows the fictional NZ shipment to T-shirts, mugs and laptops, with a deliberate quantity mismatch. This is source-chat research, not a built demo or verified tariff implementation. [Ivan Blanco follow-up](deliverables/2026-11-11-ivan-blanco-meeting-followup-draft.md) is an unsent draft based on the user’s DHL Global Services meeting report; suggested benefits are hypotheses, not buyer-confirmed outcomes.


## November 12, 2026 — NZ customs demo implementation

[Build and exact limits](deliverables/2026-11-12-nz-customs-workflow/README.md). User requested 5–6 real shipment cases in Reducto Atlas plus customs duty, GST and fee logic. Five original public apparel invoices were imported into a new Studio Parse/Extract pipeline; their actual destinations are China or Singapore, and matching packing/transport documents remain unavailable. A sixth electronics candidate was excluded after import errors/404; no synthetic documents were substituted as real shipment evidence.

Implemented a deterministic, source-linked NZ customs calculator and packet checks with 20 passing financial/exception tests, plus a separately labeled NZ what-if example. Actual source routes are preserved; origin preference, valuation, freight, classification and additional fees require evidence. All five Studio extraction jobs completed successfully with stored results; actual extracted values have not been exported/read back, so accuracy is not validated. The connected MCP exposes Studio, not Atlas workflow tools; native Atlas creation and compute/review binding remain blocked pending the requested connection. No customs filing, payment, release, public share or customer communication occurred.


## November 12, 2026 — Atlas A01 preparation approval and unmarked packet

Native Atlas is now built and verified; this supersedes the earlier dated connection/build blocker above. [Current result and audit](deliverables/2026-11-12-nz-customs-workflow/atlas/approval-packet/README.md). The user authorized an authored realistic approval packet and explicitly prohibited synthetic labels or watermarks on document pages. All new pages are unmarked; fictional provenance stays in the manifest and Atlas case metadata. This supersedes the earlier public-documents-only constraint for this new example.

Case A01 passed the evidence gates, agent assessment and final coverage guard: 3 goods lines approved for preparation, with NZD 1,793.59 statutory charges. The profile uses fictional, configuration-authorized review inputs bound to exact source records and printed facts; it does not assert a real broker review. The workflow now has 18 source PDFs, 13 cases, 103 goods lines and all three outcomes (1 approval, 11 holds, 1 rejection). All 13 Edit reports completed without errors and remain at required human review. Auto-run/email are disabled; no filing, payment or release occurred.

Delivered a four-page matching invoice/packing/air-waybill/worksheet packet plus an editable DHL review PDF rendered from verified Atlas fields. The native Edit binary remains in Atlas; its metadata was verified, while the local report was visually and logically checked separately. Eleven independent financial/control comparisons and seven source-binding tests passed; workflow validation has no issues. General invoice extraction was corrected to keep separately billed, explicitly excluded freight/insurance prose out of the goods table. Preserve the profile provenance and preparation-only scope in the demonstration.


## November 13, 2026 — Filipe live technical discussion (partial user transcript)

[Live-call questions](outputs/2026-11-13-filipe-live-call-questions.md) · [Original supplied excerpt](transcripts/meetings/user-provided/2026-11-13-technical-discussion-live-excerpt.txt) · [Coverage/provenance](sources/2026-11-13-live-technical-discussion-evidence.json).

Filipe explicitly prioritizes independent DHL configuration/maintenance, stage visibility, source-file correlation and failure recovery without repeating completed work; he cites loss of file correlation in an ABBYY hot-folder process. He wants technical criteria informed by existing tools and keeps the two POC use cases in focus. Suggested follow-through is a measurable self-service/trace/recovery test, an incumbent benchmark on representative unseen samples, explicit verification ownership and an agreed sign-off/next-decision path. These are recommendations, not accepted criteria. The excerpt ends during a clarification about training; no final meeting outcome, tested recovery capability, price, new scope, budget or commitment is established. DSC remains separate from the DGF customs demonstration.


## November 13, 2026 — implementation ownership hypothesis

The user suspects Filipe will enable other teams to use the tool rather than personally implement each deployment. This remains unconfirmed. [Implementation questions](outputs/2026-11-13-filipe-implementation-ownership.md) recommend tracing the path from tool approval to the first deployment, identifying the builders and production owner, distinguishing shared-service versus regional configuration, and agreeing Reducto support and reusable onboarding material. No new scope, stakeholder authority or customer commitment established.


## November 13, 2026 — regional ingestion/service vision verified

User prompted rechecking the prior call. November 3 at 13:36–18:28 confirms Filipe's team is working toward repeatable processing between varying regional entry/exit systems while regions retain document management systems (DMS). DHL Link is the integration engine; My Supply Chain is the end-user interface. Melanie's ingestion/data-accuracy wording is a seller recap. This supports a shared-service interpretation, but does not establish Reducto selection or global deployment. [Verified architecture and implementation questions](outputs/2026-11-13-filipe-implementation-ownership.md#prior-call-verification-prompted-by-the-user).


## November 13, 2026 — updated live technical excerpt: overfitting and monitoring

[Updated interpretation/questions](outputs/2026-11-13-filipe-live-call-update-v2.md) · [Verbatim second excerpt](transcripts/meetings/user-provided/2026-11-13-technical-discussion-live-excerpt-v2.txt) · [Coverage](sources/2026-11-13-live-technical-discussion-evidence-v2.json).

Filipe clarified training means supplying example documents for traditional extraction training. He asks about optional stages and their costs, overfitting beyond prompt-tuning samples, and a reference dataset becoming unrepresentative. He specifically wants confidence trends over time as an operational warning; his percentage examples are illustrative, not measured accuracy or verified output fields. Ryan discusses chained stages, held-out testing, evaluation tooling and work-in-progress/future monitoring ideas. No formal test plan, thresholds, numeric confidence availability, dashboard/alert feature, recovery proof or acceptance is established. The excerpt ends mid-answer. This strengthens the reusable-service operating interpretation without establishing a funded global rollout or expanding the agreed two-case POC.


## November 13, 2026 — global plus regional pipeline ownership clarified

[Latest interpretation](outputs/2026-11-13-filipe-live-call-update-v3.md) · [Verbatim third excerpt](transcripts/meetings/user-provided/2026-11-13-technical-discussion-live-excerpt-v3.txt) · [Provenance](sources/2026-11-13-live-technical-discussion-evidence-v3.json).

Filipe confirms an envisioned model combining global-team-owned pipelines and region-owned self-service extraction use cases. His team may implement global offerings for regions but would not own every pipeline; he explicitly considers citizen development. Global service cost and hours may motivate regional independence (Taiwan is his illustrative example). DMS/My Supply Chain integration applies to some workflows; other use cases need extraction only. This supersedes the earlier unresolved either/or ownership question, without establishing approval, funded rollout or product selection. Ryan says confidence is provided but no background monitoring is running; schema and feature availability remain unverified. Next qualification: what the two-case POC must prove for independent regional use, intended builder skills, enablement/support and the approval path.


## November 13, 2026 — warehouse response-time requirement raised

[Latest call interpretation](outputs/2026-11-13-filipe-live-call-update-v4.md) · [Verbatim fourth excerpt](transcripts/meetings/user-provided/2026-11-13-technical-discussion-live-excerpt-v4.txt) · [Coverage](sources/2026-11-13-live-technical-discussion-evidence-v4.json).

Filipe asks for review/correction before downstream continuation and indicates the existing API execution options may let DHL assemble that path. He asks warehouse processing time so workers can obtain WMS comparisons/deviations without waiting. His 30-second target belongs to a historical Airbus example, not an agreed current requirement. Ryan provides rough latency/batch/pricing statements and describes Atlas as early/US-hosted; no SLA, commercial terms or customer acceptance verified. Clarify current end-to-end timing with the warehouse owner, representative page/line mix and peak load; distinguish extraction time from upload, WMS and review. Current extraction-only POC boundary remains unless explicitly changed. Job ID/webhook explanations partly address tracking but do not demonstrate full source correlation or stage recovery.

<!-- gong-archive-revision:d4a2621bcaa92c1be179baadafe3fe34d53f4949b21d415d9766f8600e505c87 -->
## November 13, 2026 — Gong archive evidence added

Preserved 6 verified matching call transcripts, dated 2026-08-31 through 2026-11-13. [Call index and coverage](transcripts/meetings/gong/INDEX.md) · [Dated source context and next steps](sources/GONG-CONTEXT.md).

Newly preserved or updated source: [DHL<>Reducto Technical Discussion](transcripts/meetings/gong/8094787638443108287.md), provider date 2026-11-13T05:00:40-08:00.

Gong-generated historical summary: Vinnie and Ryan from Reducto, along with Filipe and Alexandre from Dhl, discussed technical requirements for a document extraction Proof of Concept. Ryan demonstrated Reducto’s pipeline capabilities, including configuration and evaluation tools, while Filipe confirmed he would consolidate success criteria and reconnect with the team next week to align on expectations before his upcoming travel.

The full transcript is the primary evidence. This historical import does not supersede later emails or updates above, verify seller claims, or establish completion of proposed next steps.


Gong import clarification (November 13, 2026): this is a second provider transcript of the same call already preserved from Granola, not a new meeting. The spoken closing places criteria alignment next week (November 16–20), before travel; the generated Gong key-point reference to follow-up after travel is not authoritative. Existing transcript-based recap remains controlling.

## November 16, 2026 — four-call preparation and RSVP refresh

[Nov 17–18 call/deal preparation](outputs/2026-11-16-four-call-prep.md) and [live source register](sources/2026-11-16-four-call-prep-evidence.json) cover Ivan, Javier, Todd and Bernardo, keeping Forwarding/customs/service-center discovery separate from Supply Chain evaluation. Todd has accepted the current Nov 17 3:30 PM ET invitation; Ivan/Javier/Bernardo remain needsAction. Adit accepted Ivan's noon call. Ryan's Nov 13 pipeline-link email is verified, resolving the earlier send-verification gap without proving customer access or use. No outreach, calendar/CRM edit or new demo run. All proposed metrics and next decisions remain recommendations, not agreed scope.


## November 17, 2026 — morning call readiness

[Live calendar/RSVP refresh and focused call objectives](outputs/2026-11-17-morning-prep-refresh.md). Javier remains pending today at 2:30 PM; Todd accepted 3:30 PM; Bernardo remains pending tomorrow at 3 PM. Javier/Todd connector event details expose no join link: verify actual join route, without assuming no link exists in native calendar. No outreach or source-system change.


## November 17 — join-route correction

Javier and Todd invitations contain Zoom links for today's current slots. Earlier Calendar connector omission is not a missing invitation link; readiness concern resolved at source level. No newer replacement/cancellation found in bounded search, and no call joined. [Source verification](sources/email/2026-11-17-join-route-verification.md).


## November 17 — completed Todd NZ customs discovery

[Customer priorities, cost estimates, next steps and draft receipt](updates/2026-11-17-todd-customs-discovery.md). Todd confirmed manual Manila-to-CargoWise entry, cost-led replacement goal, and need for customs-prep references before a team comparison. Estimated costs are not proven savings; broker sign-off remains required. Follow-up saved unsent to Todd with James copied; old scheduling chase preserved. No POC approval or calendar commitment. Separate from DSC evaluation.


## November 18 — Todd customs reference research

[Internal reference leads and sharing limits](sources/2026-11-18-customs-reference-leads.md). Baker Tilly has dated seller-reported customs audit/reconciliation use and September usage evidence, but current deployment/outcomes and external reference permission remain unverified. Green Worldwide is a historical evaluation lead with a canceled SE ticket, not a proven implementation. Public customs cookbooks illustrate synthetic technical examples, not customer track record. Todd's reference request remains open; no outreach or draft change.

<!-- gong-archive-revision:3bc507b599d1d63e7eb8fe11b4ac61c7639fc9f03901df87e3becf7c0f047c18 -->
## November 18, 2026 — Gong archive evidence added

Preserved 7 verified matching call transcripts, dated 2026-08-31 through 2026-11-17. [Call index and coverage](transcripts/meetings/gong/INDEX.md) · [Dated source context and next steps](sources/GONG-CONTEXT.md).

Newly preserved or updated source: [DHL NZ & Fiji <> Reducto | Cutting Manual Review](transcripts/meetings/gong/4724601423656866180.md), provider date 2026-11-17T12:35:07-08:00.

Gong-generated historical summary: Vinnie from Reducto, along with Todd from Dhl, discussed automating customs document processing to reduce manual labor costs and improve accuracy. Todd agreed to consult with his team regarding the project's status and facilitate an introduction to Vinnie, who proposed a proof of concept to compare Reducto’s capabilities against other solutions currently under evaluation for the New Zealand and Australia markets.

The full transcript is the primary evidence. This historical import does not supersede later emails or updates above, verify seller claims, or establish completion of proposed next steps.

## November 18, 2026 — U.S. customs workflow replicated in Atlas

[U.S. workflow and validation](deliverables/2026-11-18-us-customs-workflow/README.md) · [Four public product references](deliverables/2026-11-18-us-customs-workflow/SOURCE-CATALOG.md).

At the user's request, duplicated the NZ preparation workflow into a separate U.S. version with the same 17 nodes, per-item agent decisions, DHL-branded report and manual broker review. Replaced the NZ tax assumptions with reviewed U.S. HTS, additional-duty, MPF/HMF, valuation and evidence controls in USD. Four dutiable product examples are a cotton pullover, cotton T-shirt, ceramic mug assortment and polyester backpack, documented by three official public CBP rulings. These are classification references, not actual complete shipment packets.

The three cases extracted four goods, generated three native Edit report files and reached manual review without node failures. All four goods correctly held for missing shipment and entry-specific review evidence; none is represented as a genuine approved shipment. The 22 financial fixtures passed both locally and natively; 14 gate and nine final-guard controls passed locally, plus ten independent Decimal monetary comparisons. Generated report binaries were not retrieved for final visual/editability QA; source pages and the reused template were inspected. The original NZ workflow and 18 original source rows were verified intact after removing copied NZ rows from the new U.S. source table only.

This is a user-directed demonstration, not a DHL acceptance, agreed POC expansion, actual duty assessment, customs release or production deployment. Real entry packets and current dated classification/origin/remedy/valuation/product/fee reviews remain necessary before preparation approval. No filing, payment or outreach; automatic runs and email disabled. Keep separate from the Supply Chain extraction POC and Todd's still-open customer reference request.


## November 18 — completed Bernardo GSC discovery

[Verified call context and follow-up preparation](updates/2026-11-18-bernardo-gsc-discovery.md). Bernardo prioritized automation/man-hours and reported existing document splitting/enrichment; incumbent and accuracy remain unverified. He will ask internally for the appropriate OPEX/process owner. Follow-up saved unsent with written Supply Chain examples, but the promised exact presentation remains missing and is visibly marked before-send. No duplicate, no send, no agreed POC or next meeting. Full Granola transcript preserved; keep GSC separate from DSC/NZ.

<!-- gong-archive-revision:7da00eaa1d7f8bba6f21c5151007fccf9b1ceb2eca5b6a7184644c9045652754 -->
## November 18, 2026 — Gong archive evidence added

Preserved 8 verified matching call transcripts, dated 2026-08-31 through 2026-11-18. [Call index and coverage](transcripts/meetings/gong/INDEX.md) · [Dated source context and next steps](sources/GONG-CONTEXT.md).

Newly preserved or updated source: [DHL GSC | Reducto - Cutting Manual Review](transcripts/meetings/gong/9154717036725235003.md), provider date 2026-11-18T12:03:04-08:00.

Gong-generated historical summary: Vinnie from Reducto discussed his company’s agentic document platform with Belondon, focusing on automating document processing and reducing human hours within DHL Supply Chain. Belondon confirmed his interest in the technology and requested that Vinnie share the presentation for further internal evaluation, noting he would consult with colleagues to identify the appropriate technical stakeholder for potential future collaboration.

The full transcript is the primary evidence. This historical import does not supersede later emails or updates above, verify seller claims, or establish completion of proposed next steps.


Gong import clarification (November 18, 2026): call 9154717036725235003 is the Bernardo GSC discovery already captured from Granola, not an additional meeting. The provider summary labels the workstream Supply Chain; retain the verified GSC distinction and the existing transcript-based November 18 recap. This import adds a complete available second-provider transcript and does not establish a new POC, meeting or completed follow-up.

<!-- gong-archive-revision:5782394c20953353a71169dc32e80a7fc219ba3995be62e7cc9325ec68150fcf -->
## November 20, 2026 — Gong archive evidence added

Preserved 9 verified matching call transcripts, dated 2026-08-31 through 2026-11-20. [Call index and coverage](transcripts/meetings/gong/INDEX.md) · [Dated source context and next steps](sources/GONG-CONTEXT.md).

Newly preserved or updated source: [DHL <> Reducto | Cutting Manual Review Time](transcripts/meetings/gong/371763455396960734.md), provider date 2026-11-20T11:00:10-08:00.

Gong-generated historical summary: Arth, Vinnie and Adit from Reducto, along with Ivan from DHL Global Forwarding, discussed Reducto’s agentic document platform and its potential application for automating customs and freight workflows. Ivan confirmed that while he is not currently seeking new vendors due to existing integrations, he agreed to maintain contact and may reach out if specific process gaps arise that align with Reducto’s capabilities.

The full transcript is the primary evidence. This historical import does not supersede later emails or updates above, verify seller claims, or establish completion of proposed next steps.


## November 20, 2026 — Ivan DGF meeting outcome (full Gong evidence)

[Full transcript](transcripts/meetings/gong/371763455396960734.md). Ivan identifies himself as North America DGF CIO covering USA/Canada. At 35:45–38:40 he says current document-processing and reconciliation needs are covered by integrated vendors/internal agents; adding another integration is a burden. No active evaluation, POC or purchase was agreed. He may return if an existing agent cannot be improved or a new process emerges; staying in contact is permitted. At 38:51 Adit promises a leave-behind summary; delivery is not verified. This outcome supersedes pre-call hypotheses about an active Ivan workflow gap, without changing other DHL divisions’ opportunities. Demonstrated features, implementation examples and pricing remain seller statements, not verified DHL deployment or measured savings.


**November 20, 2026 — Ivan Global Forwarding leave-behind prepared (unsent).** The [Gmail reply draft](https://mail.google.com/mail/u/?authuser=vinnie%40reducto.ai#all/1a1fab2ebbfb02cf) was read back as DRAFT, message `1a1fab2ebbfb02cf`, draft `r-3788565609161139911`, reply to the original Ivan agenda thread. The draft summarizes the illustrated customs and shipment reconciliation workflows, source citations and integration into existing reviewer tools. It acknowledges no active priority and asks for no action now. No deck or unverified external asset was included; no email was sent. This is DHL Global Forwarding, separate from the Bernardo/GSC and Todd workstreams.

**November 26, 2026 — North America Global Forwarding handoff.** Gmail recheck confirms the linked post-call message is DRAFT; the earlier link was the sent pre-call agenda, not delivery evidence. Adit promised the leave-behind at 38:51; delivery from his account remains unverified. Check the existing internal handoff before anyone uses the draft. If it is still needed, answer Ivan’s questions on resolving conflicting cited values (21:32) and feeding corrections back (23:49) using Arth’s 2,400 versus 2,280 pieces example (20:24). Show both source citations, name who would adjudicate under DHL’s rules, and describe retaining the original values, evidence and reviewer disposition. Validate any proposed instruction change on separate approved examples before rollout. This is suggested framing for Adit and Arth, not a verified DHL workflow, evaluation, or performance claim. Do not conflate with DSC, GSC or LATAM. [Call](transcripts/meetings/gong/371763455396960734.md). No draft edit or send.

## November 20, 2026 — Salesforce MEDPICC refresh verified

Updated 3 Salesforce opportunity record(s) from available dated evidence, with unknowns explicitly identified; the fresh readback matched all planned field values. [Record-specific fields, sources and shared before/after audit](updates/2026-11-20-medpicc-sfdc-refresh.md). This receipt records CRM reconciliation, not new customer acceptance or a new buying commitment.

## November 25, 2026 — open-opportunity MEDDPICC verified

Updated 1 MEDDPICC narrative fields in Salesforce and verified them by read-back. [Field-level receipt and sources](updates/2026-11-25-open-medpicc-sfdc-refresh.md). Qualification gaps remain explicit; no new contract, buyer approval or technical acceptance is inferred.


## November 30, 2026 — Filipe criteria and evaluation reply

Filipe supplied proposed criteria, requested commercial/dependency and transaction-cost discussion, and reports Antonella can provide more samples. [Draft reply and evidence](updates/2026-11-30-filipe-evaluation-reply.md) asks for a date this week to align testing/evaluation and commercials. No criteria/terms accepted or meeting booked; attachment not reviewed. Draft only; no email sent. Sync blocked by existing merge conflicts.

November 30 reply revision: asks Filipe for expected monthly page volumes for POD and Packing List/Invoice to inform the transaction-cost discussion. No volumes or prices established; draft only.

<!-- gong-archive-revision:3f9ff56bfe21183907fc28df4b1b440bb2b0dbd65a7860fa8c39e56682963737 -->
## December 9, 2026 — Gong archive evidence added

Preserved 10 verified matching call transcripts, dated 2026-08-31 through 2026-12-09. [Call index and coverage](transcripts/meetings/gong/INDEX.md) · [Dated source context and next steps](sources/GONG-CONTEXT.md).

Newly preserved or updated source: [DHL<>Reducto Testing Plan and Criteria](transcripts/meetings/gong/5971975637738515567.md), provider date 2026-12-09T07:01:08-08:00.

Gong-generated historical summary: Ryan, Vinnie and Arth from Reducto, along with Alexandre and Filipe from Dhl, discussed the success criteria and testing timeline for a proof of concept focused on proof of delivery documents. Filipe confirmed a preference for a SaaS deployment model and agreed to establish a Microsoft Teams channel to coordinate testing efforts with Alexandre, aiming for a decision by early January.

The full transcript is the primary evidence. This historical import does not supersede later emails or updates above, verify seller claims, or establish completion of proposed next steps.
