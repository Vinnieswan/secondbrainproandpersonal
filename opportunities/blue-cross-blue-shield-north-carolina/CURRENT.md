# Blue Cross Blue Shield North Carolina current context

<!-- snapshot:start -->
## Snapshot — as of 2026-12-11

- **Status:** active
- **Outcome:** open (an older Oct 26 "BCBS North Carolina" record is Closed Lost; the Q1 2027 New Business opportunity is open)
- **Stage / forecast:** 2. Scope (Salesforce Nov 20) · forecast category and amount not verified (not in Vinnie's Dec 4 Q4/Q1 forecast rows; earlier read showed James Gashi as owner, Omitted, $100K)
- **Next step:** Reconfirm with Steve around Dec 17–18, then run the pipeline review with the public-sample Split + Extract demo and ~100K pages/month cost model (C-0025) — due 2026-12-22
- **Last customer touch:** 2026-12-02 — Steve replied asking to move the review to Dec 22, out of office ~2 weeks ([email](sources/email/2026-12-02-pipeline-review-reschedule.md))
- **We owe them:** demo pipeline on public samples (seller says built; results not verified) and sliding-scale cost model (C-0025, partial)
- **They owe us:** acceptance of the Dec 22 invite (Steve and Ryan pending); architecture and business-vetting path
- **People:** Steve Fernandes (IT Solution Delivery manager; primary contact, champion not confirmed) · decision maker not confirmed · Ryan Clymer (Reducto SE)
- **MEDDPICC gaps:** economic buyer, metrics (no measured volume or review cost; 100K pages/month is a modeling assumption), decision process, paper process, champion
- **Risks:** UiPath IXP incumbent and AWS Textract; cost is the main driver; no real PHI samples allowed; Steve has limited capacity and says progress depends on architecture, procurement and a differentiated business case; Salesforce has two account records for the same company (primary [001fn00000edzBvAAI](https://reducto.my.salesforce.com/001fn00000edzBvAAI) owned by James Gashi, and bcbsnc.com [001fn00000elqJXAAY](https://reducto.my.salesforce.com/001fn00000elqJXAAY) holding Steve and the meeting activity), so activity and forecast can split; merging is a CRM task, not done
- **Newest source:** [Dec 3 dossier refresh](updates/dossier/2026-12-03T152600Z.md) · [Dec 2 reschedule email](sources/email/2026-12-02-pipeline-review-reschedule.md)
<!-- snapshot:end -->

## December 8, 2026 — Salesforce Next Step

Salesforce updated: NextStep (auto-log)

## December 3, 2026 — Dossier refresh

Steve is out of office about two weeks starting December 3 ([email](sources/email/2026-12-02-pipeline-review-reschedule.md)); the pipeline review is tentatively December 22, 3 p.m. ET, with Ryan and Steve still pending. The dossier now reflects the November 19 call: cost is the main driver, ~100,000 pages/month is a seller-proposed planning benchmark Steve called fair, only public-domain samples can be used (HIPAA/PHI), and architecture and business vetting are required. A Steve-supplied schema is a Gong summary claim not supported by the transcript. Suggested step: hold outreach until about December 17–18, then reconfirm December 22. [Change report](updates/dossier/2026-12-03T152600Z.md) · [Dossier](outputs/dossier/dossier.md).

## December 2, 2026 — Pipeline review moved to December 22

At [Steve’s request](https://mail.google.com/mail/u/0/#all/1a2385bcf4e43847), the [calendar event](https://www.google.com/calendar/event?eid=MXJqbWZoNTA5a2Q2aXM4bW5rMjhrdXQxNW4gdmlubmllQHJlZHVjdG8uYWk) moved from December 3 to December 22, 3–3:45 p.m. ET. Vinnie accepted; Steve and Ryan are pending. Use the same synthetic routing prep; no buyer sample or test commitment verified.

## November 25 advance prep for the original December 3 slot

[Vinnie sent the recap on November 23](https://mail.google.com/mail/u/0/#all/1a208feba16bdf39). [Live invite](https://www.google.com/calendar/event?eid=MXJqbWZoNTA5a2Q2aXM4bW5rMjhrdXQxNW4gdmlubmllQHJlZHVjdG8uYWk) originally showed December 3, 3–3:45 p.m. ET. At that point Vinnie and Ryan had accepted and Steve was pending; see the December 2 reschedule above. This supersedes the earlier draft and unverified-invite notes, not the open evaluation decision. No sample transfer, formal test or production commitment.

[Routing prep and printable synthetic packets](outputs/2026-11-25-dec3-routing-prep.md): confirm which work is same-shift versus overnight, compare the same target pages, and never attach a continuation date to a different encounter. HTML source and answer key saved; printed PDF and Studio/API performance unverified. The $500 versus $400 batch example is an internal list-rate model, not a quote or measured savings.

## Earlier account evidence

Updated November 17, 2026 with verified calendar and correspondence. Discovery findings remain sourced to November 3. [Current dossier](outputs/dossier/dossier.md).

## Deal state

Exploratory discovery completed. Steve needs compelling differentiation from UiPath and AWS Textract and has limited capacity alongside existing initiatives. No pilot, sample delivery, budget or purchase commitment. Last observed CRM snapshot, before the call: James Gashi owns opportunity 006an00000ygx4NAAQ; Meeting Set, forecast Omitted, $100,000, December 25 close. CRM not rechecked or changed.

## Buyer-confirmed workflow

Steve’s team implements IDP for medical records from providers/stakeholders; claims review is one of several processes. Mixed faxes can reach 1,000 pages. Priorities: splitting/classification, sparse-information retrieval cost, less manual grunt work, human decision-making and integration into existing interfaces. UiPath is primary across automated workloads; AWS Textract is another major tool; legacy Rapid Capture vendor spelling remains uncertain. UiPath IXP has improved setup speed to hours. Annual volume, measured review cost and buyer authority remain open.

Granola summary identifies Manager, IT Solution Delivery; Clay reported Sr. Manager; exact seniority is unverified. The call confirms team involvement, not budget authority.

## Agreed follow-up

Vinnie committed UiPath/Textract comparison collateral and workflows information. Reconnect agreed November 19, 2026 at 3 p.m. EST. Calendar invitation verified for November 19, 3–4 PM EST. Ryan Clymer accepted; Steve is needsAction as of November 17. Walkthrough sent November 4 and r-1 mini follow-up sent November 11; reading by Steve is unverified. November 13 sample-request draft remains unsent. No test or sample delivery commitment is assumed.

## Evidence and delivery

Full November 3 Granola transcript preserved under transcripts/meetings/granola/. Earlier October 26 Nooks transcript and mailbox gaps remain. This refresh is scoped to the call; public news and CRM were not rechecked. Prior desktop delivery receipt remains valid for the earlier version; this update’s Mac placement has not been verified. Private GitHub sync is verified separately.

## November 16 preparation update

[November 19 call brief](outputs/2026-11-16-nov19-call-prep.md) and [calendar/email evidence](sources/2026-11-16-call-prep-evidence.json) saved. Prioritize one consequential gap alongside existing UiPath/Textract work, existing-interface integration, and total processing plus reviewer cost per accepted packet. The parse-only price in seller correspondence is not an all-in quote. Full November 3 transcript reviewed; no new CRM/public-research refresh, outreach, pipeline execution or customer commitments.

## November 17 source check

- [November 16 timing reconfirmation](https://mail.google.com/mail/u/?authuser=vinnie%40reducto.ai#all/1a1e6629085342f5): Vinnie sent “Hi Steve- Just wanted to confirm this time slot still works for you this Thursday? -Vinnie” at 5:03 PM ET through the calendar thread. Sent status verified. This is an outbound question, not Steve confirming attendance.
- Calendar re-read November 17: November 19, 3–4 PM America/New_York remains scheduled; Steve needsAction, Ryan and Vinnie accepted. No later Steve reply found in the scoped mailbox search (Steve address, after November 15). Do not send another reconfirmation solely because the earlier prep predates this message.
- November 3 transcript explicitly names historical “Datum Rapid Capture,” alongside current UiPath/AWS Textract. Treat the historical vendor spelling as transcript-derived, not independently verified. UiPath and Textract are the two largest current footprints Steve asked to compare.
- His 1,000-page fax example is about cost proportional to the useful output: finding a member/claim ID on an unknown page may not justify processing the whole packet at per-page rates. No monthly-volume, actual reviewer-time or validated cost baseline was supplied. Human correction should stay near extraction/source evidence and fit existing systems, not introduce another interface.
- The handwritten-record demo/sample comparison and November 11 r-1 mini parse-price email are separate evidence. Never present the demo’s sample result as a mini-model benchmark or infer a full-pipeline price from parsing. The [demo-build Slack thread](https://reductoai.slack.com/archives/C08U6KF4AGM/p1793810599790599?thread_ts=1793761016.918129&cid=C08U6KF4AGM), read November 17, corroborates the builder-reported configuration: Deep Extract plus an instruction to use words above crossed-out text; historical list price $0.04/page. This is the builder’s report, not an independently rerun benchmark. It reports 7 correct / 2 near-miss / 1 incorrect fields for Reducto and 1 / 2 / 7 for Textract, applying the same near-miss rule. The 94% versus 44% paragraph result is a separate one-page sample metric, not BCNC accuracy, general performance or an r-1 mini result. Reconfirm current pricing/configuration before quoting or reproducing. The thread’s later visit-log report does not establish Steve viewed the page; an external open was described as likely a scanner, not verified human engagement.

Sources: [full November 3 transcript](transcripts/meetings/granola/2026-11-03-steve-fernandes.md), [calendar](https://www.google.com/calendar/event?eid=N21nZGJpZmJpbnBnZTV1NTA1bzlhNG9hZWogdmlubmllQHJlZHVjdG8uYWk), [November 4 email](https://mail.google.com/mail/u/?authuser=vinnie%40reducto.ai#all/1a1a798ed66dc48c). No outreach, draft changes, calendar changes, CRM updates or pipeline execution performed.

## November 18 readiness check

[Concise call brief](outputs/2026-11-18-morning-prep-refresh.md). November 19, 3–4 PM ET remains scheduled with Google Meet present. Ryan and Vinnie accepted; Steve needsAction. Scoped mailbox search found no later reply after Vinnie's November 16 reconfirmation. Keep exploratory scope, no sample/test commitment, focus on meaningful incremental gap and total cost per accepted packet. Full November 3 Granola transcript reread; no outreach or source-system change.

<!-- gong-archive-revision:3c45cb02000ed719e9f4eacfc04ee863411bc16c011865f0e647e2914ab6e141 -->
## November 19, 2026 — Gong archive evidence added

Preserved 1 verified matching call transcripts, dated 2026-11-19 through 2026-11-19. [Call index and coverage](transcripts/meetings/gong/INDEX.md) · [Dated source context and next steps](sources/GONG-CONTEXT.md).

Newly preserved or updated source: [Blue Cross NC + Reducto: Use Case Scoping & Test Success Criteria](transcripts/meetings/gong/3673016840248745460.md), provider date 2026-11-19T12:02:01-08:00.

Gong-generated historical summary: Vinnie from Reducto, along with Steve from bcbsnc.com, discussed optimizing high-volume document processing by splitting files and extracting specific data fields to reduce costs. Steve agreed to provide a schema for public domain medical records, and Vinnie committed to modeling a cost-benefit analysis based on a 100,000-page monthly benchmark. Both parties agreed to reconvene on December 3rd at 3:00 P.M. ET.

The full transcript is the primary evidence. This historical import does not supersede later emails or updates above, verify seller claims, or establish completion of proposed next steps.

## November 19 scoping call — primary transcript reconciliation

[Full timestamped Gong transcript](transcripts/meetings/gong/3673016840248745460.md), captured November 19 with all 20 available chunks verified. Steve prioritized high-volume, relatively simple extraction at defensible cost; he did not establish a numerical accuracy target or approve a purchase/pilot. At 25:53–27:29 he cautioned that internal architecture, procurement and a differentiated business case determine whether this progresses beyond him.

At 28:30–30:05 Steve said he cannot presently share real medical records because of sensitive health information. Reducto proposed using public-domain examples and assumed fields to build an illustrative splitting/extraction cost model; Steve agreed to that approach. The provider summary says Steve agreed to provide a schema, but the transcript does not establish that commitment. Do not turn the earlier request for samples/schema into an accepted buyer action.

At 30:23–30:53 Steve lacked exact volume counts and accepted 100,000 pages/month as a fair modeling assumption, not measured production volume; 10,000 ten-page packets was seller arithmetic. At 31:21–31:37 they agreed verbally to December 3 at 3 p.m. Eastern, and Vinnie said he would send an invitation. This archive has not verified that invitation was sent. The November 19 preparation notes above remain historical.

## November 20, 2026 — Salesforce MEDPICC refresh verified

Updated 2 Salesforce opportunity record(s) from available dated evidence, with unknowns explicitly identified; the fresh readback matched all planned field values. [Record-specific fields, sources and shared before/after audit](updates/2026-11-20-medpicc-sfdc-refresh.md). This receipt records CRM reconciliation, not new customer acceptance or a new buying commitment.

## November 25, 2026 — open-opportunity MEDDPICC verified

Updated 2 MEDDPICC narrative fields in Salesforce and verified them by read-back. [Field-level receipt and sources](updates/2026-11-25-open-medpicc-sfdc-refresh.md). Qualification gaps remain explicit; no new contract, buyer approval or technical acceptance is inferred.

## December 2, 2026 — Public samples and endpoints for the proposed demo

The November 19 call confirms the proposal to Split mixed provider records and Extract a few fields from the selected pages. Steve also described using a lower-cost exact text or pattern match for simple routing. The proposed public packet uses Blue Cross NC submission layouts and fictional hospital records and billing values. The [sample packet plan and API endpoints](outputs/2026-12-02-public-packet-and-endpoints.md) document the sources, proposed fields and measures. The packet and API configuration remain to be tested.
