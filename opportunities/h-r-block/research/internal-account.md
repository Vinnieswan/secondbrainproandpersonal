# H&R Block: internal account history and qualification

Research date: **2026-10-22**. Internal account intelligence, for Reducto planning. These are dated customer statements, CRM records, and internal notes; they do not establish present-day product capability, purchase intent, or customer-approved business metrics.

## Decision-relevant finding

This is an existing, paused evaluation, not a cold account. **Vinnie Vaswani is the current CRM account and opportunity owner.** The single matching opportunity found, **H&R Block Land**, is **6. Closed Lost**, with close date **September 2, 2026**, reason **Timing**. Bob Crawford's direct reply that day said the team could not devote enough time to evaluating Reducto while it worked through other items. He expressed interest in returning, but made no restart commitment. The last customer reply located is September 2; later September activity consists of seller outbound. [I1, I2]

The old evaluation progressed from parsing/extraction to an **Atlas/workflows demo delivered through API/webhook into H&R Block's existing experiences**. Calling it either a cold Atlas opportunity or exclusively an underlying-API trial would lose useful context. The demo was named **H&R Block — Multi-Doc Draft Return Assembler**. Bob wanted an aggregated, consolidated data payload and eventual ability for his team to understand and operate the workflow. He did **not** ask to move tax professionals into the spreadsheet interface. [I4, I6]

**Recommended next conversation:** Vinnie requalifies with Bob, asking what would make a tightly bounded document evidence/consolidation workflow worth revisiting, and requests Bob's help involving Mike Brown plus the owner of assisted-tax operating outcomes. Reuse the existing demo only after removing implied tax-calculation, tax-advice, or filing decisions from Atlas's scope. Do not automatically reopen the CRM opportunity, carry forward its amount, or represent the old October/November plan as a live commitment.

## Confirmed records versus commercial unknowns

| Item | Finding | Evidence and caveat |
|---|---|---|
| CRM account | H&R Block, hrblock.com; account record `02d4c978-4ab3-57a7-a3d8-fb7a66562be1` | Read from Attio 2026-10-22; company record `c2f2fa95-b8d1-4e9b-8f73-42a2d930fd1f`. |
| Account / deal owner | Vinnie Vaswani | Both records identify membership `447059fd-62c0-4cf1-99e1-ad2338cd8912`; workspace-member lookup resolves to Vinnie. |
| Opportunity | H&R Block Land, record `e2947e5c-7cbf-4f4d-93e8-de0dfcfe89c7` | Created June 29, first qualified July 14, 2026; inbound/referral source; stage Closed Lost; reason Timing; close September 2. [I1] |
| Historic opportunity amount | $400,000 | This is a seller-entered CRM opportunity/ARR estimate, corroborated by September 4 internal forecast. **Not a customer budget, validated spend, pricing agreement, or forecast for a revived opportunity.** [I1, I2] |
| Account tier | CRM says HOT | This is an existing CRM classification, not the researcher's current fit/urgency conclusion. Stale July next-step text and Best Case field remain on the closed-lost record. |
| Contractual status | NDA completed, confirmed by Nicole's December 1, 2025 email and subsequent discussions | July notes also mention prior legal approval of an MDA; agreement text and scope not reviewed. **No evidence of a signed order, production deployment, or completed security approval was found.** [I4, I7] |
| Primary technical contact | Bob Crawford | Engineering manager responsible for document extraction, self-described June 25; CRM primary contact. Role reconfirmation needed on re-engagement. [I3] |
| Decision / budget authority | Unverified | Bob said he needed director Mike Brown involved. Internal reviews explicitly questioned whether a successful POC would lead to purchasing. Mike's participation and signatory/budget authority are not established. [I4, I5] |
| Existing demo | Atlas custom multi-document workflow | July 30 customer demo, July 31 Atlas roadmap FDE list, August 7 Atlas engineering thread corroborate work. No customer-ground-truth evaluation result or acceptance report located. [I4, I6] |

## History

| Date | Evidence | Meaning |
|---|---|---|
| Oct 2025 | CRM records first company interaction October 14; Nicole Chang and Nathan Rigney calendar activity October 31 | Prior connection predates current seller's June engagement. Detailed October conversation not reviewed. |
| Dec 1–4, 2025 | Nicole thanked Adit and Mark for completing the NDA, requested a discussion about running tests, and said she would coordinate with Nathan and Bob and bring examples | Real prior evaluation interest and a warm product/research path. Not proof testing happened. [I7] |
| Mar 5, 2026 | Annabeth's email says she briefly connected with Bob and the team was heads-down in tax season; proposed May reconnection | Seasonality had already delayed evaluation once. Seller recap, not a direct customer message. [I7] |
| Jun 25, 2026 | Customer call with Bob, Vinnie, Adit, Annabeth | Existing Azure stack, long-tail document opportunities, asynchronous assisted channel fit, and multi-document ambition discussed. [I3] |
| Jul 6, 2026 | Adit emailed Chris Linderwell, citing a16z's relationship and Vinnie's Bob conversation | A separate product-level entry was attempted. No reply located. [I8] |
| Jul 30, 2026 | Bob viewed the custom mock workflow with Vinnie, Adit, and Abhi | Preferred consolidated structured payload, API/webhook, existing UI; director involvement and QA/security path needed. [I4] |
| Aug 5, 2026 | Vinnie/Melanie internal reviews | Need to qualify whether efficiency/cost is an urgent measurable business problem; Bob is an operator, Mike potentially stronger sponsor; purchase path unknown. [I5] |
| Aug 6, 2026 | Bob cancelled planned joint session and said he would find times for himself and Mike | The planned director meeting is **not evidence Mike attended**. [I1] |
| Aug 21, 2026 | Internal forecast moved H&R Block to Q4 | Seller forecast, not customer timeline commitment. [I2] |
| Aug 31–Sep 14, 2026 | James Gashi sent parsing/structured-data outreach to multiple H&R Block contacts; Vinnie sent Sep 3 dinner invitations | Coordinate account touches; these emails are outbound activity, not verified engagement. [I9] |
| Sep 2, 2026 | Bob: “we're going to have to pause for now while we work through other items.” Vinnie asked whether priority or bandwidth changed and proposed a one-hour scoping session | Latest direct customer status located. No response to the scoping offer located. CRM closed lost for timing that day. [I1] |
| Sep 4, 2026 | Vinnie's forecast marked H&R Block $400k Closed Lost | Corroborates CRM disposition. [I2] |
| Oct 19, 2026 | H&R Block included in Vinnie's broad target-account enrichment request | Indicates current targeting, not renewed customer engagement. [I10] |

## What the customer actually said about the workflow

### June 25: working incumbent, meaningful but bounded gap

The meeting notes and transcript support these **customer-reported facts as of June 25**:

- Bob manages the engineering team responsible for document extraction. Earlier Reducto contacts had been in product and research.
- H&R Block uses **Azure Document Intelligence primarily, plus Azure Content Understanding**. H&R Block had worked directly with Microsoft's product team, supplied training documents, had favorable pricing, and could escalate issues directly.
- The system works and reduces manual entry. It was designed around stateless, single-document extraction. Do not claim they lack OCR or have no document automation.
- W-2s were described as a solved/common case. W-2s and 1099s are important in the mix; consolidated brokerage statements containing multiple 1099 types are more difficult. K-1s occur but were explicitly **not high-volume** for this team. Pay stubs and bank statements were not commonly submitted in the discussed consumer-tax workflow.
- Accuracy was the first concern, processing time next. Bob reported approximately **nine seconds average extraction in the prior tax season**, and said Content Understanding sometimes took **25–30 seconds**, less predictably. These are customer-reported timings, not an independently measured benchmark.
- DIY has tight latency and cost constraints; Bob said **one or two minutes would be unacceptable** for DIY. Assisted has asynchronous flows: online interview, document upload/submission, then a tax-professional turnaround SLA, allowing processing over minutes. No exact negotiated Reducto latency SLA was established.
- The aspiration is to submit all documents, assemble an initial return data set, and free tax professionals for review and consultation. Bob also explicitly cautioned that **not all necessary client information comes from documents**.

**Transcript correction:** The generated summary compresses DIY latency to “cannot exceed ~30s.” The actual transcript does not establish a 30-second hard ceiling; it distinguishes observed 25–30-second extraction times from unacceptable one-to-two-minute DIY processing. Similarly, “not done because of prioritization” is incomplete: Bob also identifies document complexity and missing non-document client information. [I3]

### July 30: an Atlas workflow with embedded delivery

The seller demo used fictional taxpayer documents: W-2, mortgage 1098, 1099-INT, 1099-R, consolidated brokerage 1099. It illustrated upload, classification, extraction, grouping by taxpayer, reconciliation, tax calculations, draft Form 1040, and review routing. **This was a seller-created mock workflow with assumptions, not a production customer workflow or proof of tax accuracy.** Demo sample values and counts must not become account metrics.

Bob's requested outcome was **structured data** loaded into H&R Block's own data structures and downstream systems. He preferred APIs because H&R Block already has experiences for displaying the information; a webhook at workflow completion was useful. He was interested in starting with common forms, expanding coverage incrementally, and learning how his team could operate the workflow themselves. [I4]

Current process, as described in the discussion: Azure extraction feeds data into tax-preparation software; tax professionals review/validate, find gaps, and ask the client for missing information. Tax-law validation already exists as rules/warnings in the preparation environment. This is **not evidence H&R Block has no tax-calculation engine**, nor does a low-confidence extraction necessarily mean tax-law invalidity. Bob could not confirm an active initiative to reduce all tax-pro flags. [I4]

Testing needed security review before integration. Bob suggested a **QA setup without real client data** because data leaving H&R Block receives scrutiny. **Bob was to send security-review information; Reducto would respond.** One generated action list reverses that ownership. No completed review was found. [I4]

Bob said late October is generally when they try to wrap up changes, with November possible. That was a **July planning discussion**, later superseded by September's pause. As of October 22, it supports urgency to establish the real window, not a promise to launch before next season. [I1, I4]

## Initial relationship map

| Person | Verified relationship / role | Path and limitation |
|---|---|---|
| Vinnie Vaswani, Reducto | CRM account and opportunity owner; led June–September activity | Coordinate all account work through existing ownership. |
| Bob Crawford, H&R Block | Said he was in engineering and managed the document-extraction team (June call); primary technical contact. This was not a literal Engineering Manager title statement. | Warm relationship, but explicitly paused. October 26 audit: Technology Manager is provider-reported, not primary-confirmed. Operator/technical evaluator; no verified budget authority. [I1, I3] |
| Mike Brown, H&R Block | Bob's director, named by Bob July 30 | Bob expected efficiency, execution time, and solution/operational costs to matter. His own priorities, role title, participation, budget and signature authority remain unverified. Request an introduction through Bob. [I4] |
| Nicole Chang, H&R Block | Coordinated testing/NDA activity in direct Dec 2025 replies; this describes actions, not a coordinator job title. | CRM LinkedIn: https://www.linkedin.com/in/nicolechanghc729. October 26 audit: Director, AI Strategy & Partnerships is provider-reported with conflicting secondary wording; current formal title needs primary confirmation. [I7] |
| Nathan Rigney, H&R Block | Included in original testing thread and October 2025 calendar activity | CRM LinkedIn: https://www.linkedin.com/in/nathanrigney. October 26 audit: Director of Product Management corroborated by HomeLight and Clay; current title not employer-confirmed, exact remit and authority unverified. [I7] |
| Christopher (Chris) Linderwell, H&R Block | Adit sent July 6 executive outreach, James followed up Aug–Sep | October 26 audit: February 11, 2026 company release and official bio confirm Vice President of Consumer Tax Products. Prefer company wording over longer CRM-enriched VP/GM variant. Public sources use Chris. No reply found in historical account search. [I8, I9] |
| Adit Abraham, Reducto | Prior investor-linked introduction; June/July customer calls; July 6 Linderwell outreach | Warm executive path, but no evidence any particular H&R Block executive endorsed Atlas. [I3, I8] |
| Annabeth Lin, Reducto | Earlier trial coordination and June reactivation | Useful source for original NDA, samples and trial history. [I7] |
| Abhi Arya, Reducto | July 30 workflow technical participant; Atlas demo support | Reuse knowledge of the existing workflow and its integration assumptions. [I4, I6] |
| Melanie Goelz, Reducto | Internal qualification reviews August 5 | Explicitly identified urgency, business metrics and purchasing-path gaps. [I5] |

**Data-quality caution:** Attio has a separate H&R Block company entry with domain **hrblock.net**, including a Mike Brown record. Do not merge it with Bob's director or use the address as verified. The primary account here is **hrblock.com**. A broad fuzzy account search also returned an unrelated company; it was excluded.

## Open questions before reviving an opportunity

1. Has the September bandwidth constraint changed? What work displaced the evaluation, and is that work now the incumbent solution for the proposed gap?
2. Is the public assisted/consultative initiative connected to Bob's team and Mike's remit? Who owns its throughput, customer experience, and document readiness metrics?
3. What client information remains absent from documents, and what authoritative questionnaire or case data would define completeness? Which checks are administrative versus tax judgments?
4. Which long-tail cases create actual extra review/re-contact work today? Ask for a de-identified, representative evaluation set plus an untouched holdout, not just hard examples picked to favor Reducto.
5. What are current error and correction rates, preparation/review minutes, client re-contact counts, turnarounds, and cost per completed case? None were validated in the research.
6. Is there a reason to use Atlas workflow authoring and orchestration, or does the engineering team only want a replacement extraction endpoint? Can the supported Atlas API/webhook contract meet their existing-system requirements?
7. What exact late-2026 change freeze and testing/security milestones remain possible after the pause? If unavailable, what bounded non-production evaluation or next-cycle planning is worthwhile?
8. Has the NDA/security-review state changed? Can QA synthetic data answer enough, and what additional controls are required for eventual real client packets?
9. Who can fund and approve a production purchase, and what happens if the pilot passes? Is the $400k legacy estimate useful at all? Treat it as unqualified until re-established.
10. Have Nicole, Nathan, Chris, or other outbound targets replied through channels outside the sources searched? Confirm before launching parallel ABM touches.

## Source register

| ID | Source, date | Link / record locator | What it supports |
|---|---|---|---|
| I1 | Bob/Vinnie email thread, Aug 4–Sep 2, 2026; Attio records read Oct 22 | [Latest customer pause, Sep 2](https://mail.google.com/mail/u/?authuser=vinnie%40reducto.ai#all/1a06246210da6cd8); [Vinnie's follow-up](https://mail.google.com/mail/u/?authuser=vinnie%40reducto.ai#all/1a062a2f671642c8). Attio opportunity `e2947e5c-7cbf-4f4d-93e8-de0dfcfe89c7`, account `02d4c978-4ab3-57a7-a3d8-fb7a66562be1`. Connector did not return a direct Attio record URL. | Closed-lost status, timing objection, cancelled director call, latest attempted restart. |
| I2 | Internal weekly forecasts, Aug 21 and Sep 4, 2026 | [Aug 21 forecast](https://reductoai.slack.com/archives/C0BMY7VU84X/p1787346876862019); [Sep 4 forecast](https://reductoai.slack.com/archives/C0BMY7VU84X/p1788549491410249) | Q4 slip then closed lost; historic CRM value. |
| I3 | H&R Block connect, Jun 25, 2026; notes and **full transcript read** | [Granola meeting](https://notes.granola.ai/d/955af9cf-3625-4649-8a49-87d9350f73c7); [seller follow-up email](https://mail.google.com/mail/u/?authuser=vinnie%40reducto.ai#all/19f008eff66c711b) | Current Azure stack, forms, channel economics/latency, multi-document aspiration and limitations. Transcript preferred over compressed summary. |
| I4 | Reconnect on Workflows, Jul 30, 2026; notes and **full transcript read**; Attio note | [Granola meeting](https://notes.granola.ai/d/fbda0523-1e29-4b1c-802b-520dfa539557); [Circleback original linked by CRM note](https://circleback.ai/meetings/B6AykyZGT4L0LLDM20I5n). Attio note `7fe22799-4d14-4c3c-a247-6470b1345034`, created Jul 30. | Customer requested payload/API/webhook; demo scope versus desired result; Mike, security and historical seasonal target. |
| I5 | Internal qualification reviews, Aug 5, 2026 | [Vinnie / Mel 1:1](https://notes.granola.ai/d/dc6b1713-3ddd-42ec-8d25-973c299d3b55); [Pipeline Review Round 2](https://notes.granola.ai/d/be539db5-bee1-4040-b9d5-af15f842ddaa) | Internal judgment about unresolved pain, authority, purchase path and baseline metrics. Not customer promises. |
| I6 | Atlas roadmap review Jul 31; Atlas engineering thread Aug 7, 2026 | [Roadmap/FDE reference](https://reductoai.slack.com/archives/C0A70783Y1X/p1785522811133729); [Atlas demo engineering thread](https://reductoai.slack.com/archives/C0B49U3NQD6/p1786127582160009) | Existing Atlas/demo investment and workflow name; not production adoption. |
| I7 | H&R Block Next Steps emails, Dec 1–4, 2025; Mar–Jun 2026 | Attio mailbox `99e68c69-0082-4aa2-9ef0-e77dcbcb1e9d`, Dec 1 email `56845d53-6161-4abe-adae-3b3e30ee42e6`; Jun 11 thread `71abe341-e45e-4a9c-815c-aef645611baa`. Full contents read; connector supplied no mail permalink. | Nicole/Nathan/Bob prior relationship, NDA completion, historic seasonal delay, trial assistance offered. |
| I8 | Adit to Chris Linderwell, Jul 6, 2026 | Attio mailbox `d130930b-9e0d-476f-b3b6-15cfcd59e6e2`, email `10752a74-f2e0-460f-993c-1950b94031c5`. Full email read; connector supplied no mail permalink. | Adit/investor path and product outreach attempt. Claims in seller email are seller positioning, not customer admission. |
| I9 | Attio hrblock.com email metadata, read Oct 22, 2026 | Two pages, 74 email records, latest Sep 14. James/Vinnie outbound across product, engineering and AI contacts; historical customer replies separately read. | Touch history; metadata summary not treated as customer statement or title verification. |
| I10 | Public Slack enrichment request, Oct 19, 2026 | [Target account list](https://reductoai.slack.com/archives/C0BU4KV1FUP/p1792451483995619) | Current target list membership only. |

## Search coverage and limits

- **Attio:** company full-text search H&R Block; exact linked account/opportunity reads; opportunity search returned one matching opportunity; owner resolved through workspace members; company/account/opportunity notes searched (one company note, zero account/opportunity notes); hrblock.com email search paginated through **74 records to has_more=false**; selected primary emails read. Contact searches for Bob/Nicole/Nathan/Chris/Mike. CRM data may be incomplete or stale and fuzzy search can return unrelated names.
- **Gmail:** searches included hrblock.com senders/recipients and aliases H&R Block, HR Block, H and R Block. Full June–July and August–September customer threads read. Search after September 14 for these terms plus Block Advisors returned zero messages. Block Advisors / waveapps.com search also returned zero. A zero result does not prove no relationship elsewhere.
- **Granola:** broad all-date H&R Block/Bob/Mike/document-evaluation search; four relevant detailed meetings read; full June 25 and July 30 transcripts read. Internal summaries distinguished from customer conversations. No later direct H&R Block customer meeting located by this search.
- **Slack public channels:** H&R Block, HR Block, hrblock.com and Block Advisors searches. Non-bot H&R Block search returned five results; HR Block one; hrblock.com and Block Advisors none. Relevant Atlas thread read in full. Initial bot-inclusive results contained noisy visitor/enrichment activity, not treated as relationship evidence. Private channels and DMs were not searched.
- **Gong:** entity discovery attempted for H&R Block account/deal/workspaces; returned **“This feature is not enabled for your account.”** No Gong content could be reviewed.
- **Circleback:** original July 30 notes were read through the Attio-synced note and linked source; no direct Circleback-wide search was necessary after full customer transcripts were available in Granola. This is not an exhaustive search of every meeting system.
- Drive/Notion product and account searches are handled separately in the project research. No messages were sent, CRM records changed, or customer files uploaded.

## Maintenance

On new evidence, append a dated event and source, then update current status above. Preserve the September pause, old forecasts, and transcript corrections as history. Confirm whether re-engagement changes urgency, owner, workflow scope, and supported delivery mode before changing the recommended entry point. Do not infer progress merely from scheduled meetings, seller follow-ups, or recurring CRM timestamps.
