# WPP opportunity context

## Latest opportunity position — November 17, 2026

Today's completed call supersedes the September snapshot below. Read the [November 17 call update](updates/2026-11-17-tom-call-update.md) and [current summary](CURRENT.md) for active decisions, owners and next steps.

Tom Kelshaw confirmed corporate budget ownership; Matt owns media funding, with one combined deal intended. WPP prefers a paid pilot, then spend growing with actual rollouts and reviews about every six months. No paid order, pilot term or approved amount was agreed. Shubhodeep Mukherjee is the key Media Automation engineering/ops and Azure evaluator; Lokesh Palaparthi owns IDP and reports to him; Hemant Singh manages rollout for Tom.

The next gate is a technical walkthrough and WPP review against ERP ground truth, including the same invoices through Azure Content Understanding and additional Thai/Chinese/Japanese/Korean samples. Reducto's presented 262-file run and self-scored metrics are not customer acceptance.

Tom wants a vendor decision before Christmas, subject to media-team confirmation. Year-end signature is explicitly uncertain; procurement capacity, finance and vendor security assessment remain. Q1 2027 platform-v4 implementation is the business timing. MSA review is now directly customer-confirmed; execution is not established.

Vinnie owns arranging the team walkthrough and first-pass pricing; Ryan owns the viewer handoff and technical work. Tom will mobilize data/SME review and check the contracting route with Matt. Individual deadlines and next meeting remain to be agreed.

Commercial reference: the November 16 Salesforce read was $150K / Scope / Most Likely / December 17. This remains internal forecasting evidence, not a customer promise. The call used approximately 10M invoices / roughly 10M pages for pricing exploration, without a committed annual quantity. Tom's current rough Azure estimate is about $0.04/page, to validate with Shubhodeep.

## Historical September 28 snapshot

Last verified: September 28, 2026, America/Chicago. Source key and retrieval boundaries: [SOURCES.md](SOURCES.md). Technical requirements: [EVALUATION_CONTEXT.md](EVALUATION_CONTEXT.md).

## Current position

WPP is evaluating Reducto for the extraction layer in its global accounts-payable platform, including replacing parts of Docky and its open-source document libraries. Tom Kelshaw wants reliable first-pass extraction across changing vendor formats and markets without his team continually maintaining custom fixes. The opportunity is now at initial evaluation output, awaiting validation and a customer readout.

**Later September 28 audit update:** [Baseline review](audit-2026-09-28/WPP_PIPELINE_AUDIT.md) now identifies material payment-field, line-detail, and schema-mapping defects across the PDFs, Parse exports, and extracted outputs. Invoice discovery and several multi-page totals work well, but do not present the run as schema-complete or payment-ready. Next technical work is correction plus a scored SME gold-set review; customer acceptance and the correction-loop demonstration remain open. The pre-audit discovery evidence below remains useful history.

**Latest customer action:** Tom sent the invoice ZIP, JSON field manifest, and explicit demo requirements on September 25 at 5:00 p.m. Chicago / 6:00 p.m. New York. **Latest internal action:** on September 28, Devin reported processing all 29 PDFs and exported JSON outputs; the local workspace contains 29 corresponding result files. No reviewed accuracy score or customer acceptance was found. [Customer handoff](https://mail.google.com/mail/u/?authuser=vinnie%40reducto.ai#all/1a0da95dc606e9d8), [pipeline thread](https://reductoai.slack.com/archives/C08U6KF4AGM/p1790614104010569).

| Commercial field | Verified value and interpretation |
|---|---|
| Opportunity | WPP Land; Attio opportunity ID `691c93bd-5bd5-4dc7-be5e-a7b3191bd64e` |
| Stage / forecast | 2. Scope / Best Case |
| Value / incremental ARR | $50,000 / $50,000; baseline ARR $0 |
| CRM close date | December 17, 2026; customer-confirmed buying deadline not established |
| Contract term | Annual, as recorded in CRM; no signed commercial contract found |
| Source | Inbound / Form; Tom submitted June 18 through the Growth pricing contact flow |
| CRM hygiene | Next step remains “07/13- First Meeting”; notes still say “08/10- Getting NDA Signed.” Both are stale. |
| Account | “Shubhodeep Mukherjees Organization”; Standard / freemium rate card, one user, $0 lifetime invoiced in the retrieved account snapshot |
| NDA | Reducto signed August 20; WPP countersigned copy returned August 28 |
| Next meeting | None found after September 15 in the primary connected calendar searches through February 2027 |

Source: live Attio opportunity/account/form reads captured in [evidence](sources/2026-09-28-evidence.json), [NDA completion](https://reductoai.slack.com/archives/C0B8QJ7796D/p1787929798187099), and calendar search. A separate Attio `deals` record called “Wpp” is Freemium / $0; it is the product account record, not the $50K sales opportunity. Do not substitute it for WPP Land.

## Customer objective and business pain

Tom owns back- and mid-office AI automation and the Enterprise AI CoE. He is rebuilding a central document-processing product, initially for AP. Invoices arrive through global inboxes, are extracted and deduplicated, and feed approximately 30 ERP/finance systems. The long tail includes 50,000+ vendors with changing formats, languages, tax conventions, and business-context fields. Tom described the existing approach as repeated engineering patches; the largest vendors' structured e-invoices cover much of the predictable volume. These are customer-reported operating facts, not independently audited volumes. [August 5 discovery](https://notes.granola.ai/d/15f5dd41-a737-4a52-b0c5-c64814139cb4).

His latest user story is:

> “As a Finance payer, I want all invoices (even new) to have the correct data extracted and sanitized/formatted, so that I can 4-way match and pay with one click.”

The September 25 email asks for one-shot extraction into a set schema, a clear training/correction feedback loop when human intervention is unavoidable, and multilingual coverage. It is the best current guide for the demo. [Latest requirements](https://mail.google.com/mail/u/?authuser=vinnie%40reducto.ai#all/1a0da95dc606e9d8).

**Sales implication:** demonstrate correct, normalized data entering WPP's payment workflow, with source evidence and a credible correction path. Extraction alone does not prove vendor-master validation, matching, duplicate detection, ERP posting, or one-click payment. Those boundaries must be explicit in the readout.

## Scale, economics, and alternatives

| Figure | Evidence and how to use it |
|---|---|
| 15–50K pages | June 18 inbound-form volume bucket. Cadence is not stated in the retrieved form. Do not label this monthly. |
| Tens of thousands of documents/month | Customer-described realistic initial ramp in August discovery. |
| Approximately 50K documents/month | Vinnie's August 7 internal characterization of the initial land; reconfirm with Tom by market and average pages/document. |
| Up to approximately 80M documents/year | Customer-discussed expansion ceiling across workloads. Not initial purchase volume or a commitment. |
| Approximately $0.04/page | Customer's current all-in processing TCO; target is low single cents/page. |
| Cost per successful invoice | Tom's preferred commercial comparison. Platform fee plus consumption was acceptable in principle. |
| Approximately 1M documents/month | Historical discussion point for volume economics, not an agreed order quantity or price tier. |

Sources: [discovery](https://notes.granola.ai/d/15f5dd41-a737-4a52-b0c5-c64814139cb4), [internal August 7 discussion](https://circleback.ai/meetings/WWEqWUKXz7ZmETxWsL6gw?tab=transcript), and CRM form snapshot.

The competitive set is predominantly **WPP's own build and existing stack**: Azure Document Intelligence/Foundry, legacy ABBYY and Tungsten, Docky/open-source components, and experiments with PaddleOCR, Qwen, and Baidu. The new customer manifest additionally names ReadSoft in the Netherlands and AI Builder in the US NMS/Xaxis workflow. Internal deal prep reported Tom's estimated 6–12 months to build internally; treat that as a historical reported estimate, not an agreed implementation schedule.

WPP's “generative crystallization” approach starts with costly models, then generates deterministic scripts for repeatable formats. It can work for predictable volume but adds maintenance across the long tail. Reducto's opportunity is to reduce that maintenance, exception handling, and time to deployment while proving total cost on the same workload.

No current negotiated Reducto rate, minimum commitment, discount, approved budget, or quantified ROI was found. August sales-call credit examples are historical and should not be reused as a current quote. Request invoice volumes, page distribution, endpoint usage, retry rates, human-review effort, and success definition before pricing. The $600M expense-reduction initiative appears in internal deal prep and prior research; its direct sponsorship of this purchase remains unconfirmed.

The original inbound form also mentioned **PDF/PPTX/XLSX media plans**. This is a credible expansion-discovery topic, but it is outside the delivered invoice evaluation and has no qualified volume or owner yet.

## Stakeholders and ownership

| Person | Verified involvement | Current opportunity interpretation |
|---|---|---|
| Tom Kelshaw — tom.kelshaw@wpp.com | Enterprise AI CoE Lead in signature; introduced himself as Head of Enterprise AI. Initiated evaluation, introduced IDP team, sent latest samples and requirements. | Primary sponsor and champion candidate. Strong technical influence; budget authority and internal approval influence still need validation. |
| Matthew Witt — Matthew.Witt@wppmedia.com | Named with Lokesh in original build-vs-buy comparison; recipient of follow-ups. | Product/evaluation stakeholder; exact title and sign-off authority unknown. |
| Lokesh Palaparthi — Lokesh.Palaparthi@wpp.com | Asked to prepare samples and compare Reducto with WPP's Azure build; named again August 28. | Technical/data stakeholder; integration and acceptance ownership to confirm. |
| Shubhodeep Mukherjee — shubhodeep.mukherjee@wppmedia.com | Asked with Lokesh to provide representative files; CRM account is named for him. | Likely hands-on evaluator; exact title and ownership need confirmation. |
| Padmavati Shukla — v-Padmavati.Shukla@wpp.com | Original owner for GCP Redactor anonymization step. | Data-preparation/privacy participant; title and employment type unconfirmed. |
| Nikhil Dongre — v-Nikhil.Dongre@wpp.com | Added August 28 “for continuity.” | Continuity stakeholder, not automatically a confirmed decision maker. |
| Agnetha Webb — Agnetha.Webb@wpp.com | Included in initial email; absent from later NDA CCs. | Possible commercial/procurement contact. Historical imported research labels her Category Director – Software; current title and role in this purchase were not reverified. |

Sources: [initial introduction](https://mail.google.com/mail/u/?authuser=vinnie%40reducto.ai#all/19fd46de9b3827ba), [continuity handoff](https://mail.google.com/mail/u/?authuser=vinnie%40reducto.ai#all/1a048949092dae00), [CRM snapshot](sources/2026-09-28-evidence.json). The latest September 25 message was addressed only to Vinnie; do not assume the wider team has seen the latest results.

Internally, Vinnie owns the account and external commitments. Devin built/exported the September 28 pipeline. A named solutions engineer accountable for accuracy review has not been established in the retrieved evidence. Mark Terwilliger handled NDA review/signature, with Ibrahim supporting review. Adit, Elliot, and sales leadership provided internal deal strategy. The earlier project attributes prior WPP/Box experience to Melanie; the retrieved transcript labels that speaker generically, so treat the person attribution as inherited context.

## Evaluation status and commitments

The local package contains **29 PDFs**: five each in FR, NL, and ES folders, plus 14 edge-case PDFs. It contains one descriptive JSON manifest and no separate ground-truth or volume-model file. The manifest explains market schemas and target architecture; it is not a ready-to-load Reducto extraction schema. [Package](wpp-idp-invoiceexamples-260920), [manifest](wpp-idp-invoiceexamples-260920/idp_invoice_schemas_by_market.json).

The September 28 pipeline uses hybrid Parse and v4 Extract with citations, per Devin's report. It produces file classification, invoice arrays/page ranges, header fields, tax/line items, and selected regional fields. There are 29 clean JSONs and 29 citation-bearing JSONs locally. The clean outputs contain **45 invoice/credit-note records**, including 10 for Mazda and 13 for 42410598; five non-invoice files have empty invoice arrays. These are output counts, not validated ground truth. [Studio pipeline](https://studio.reducto.ai/pipeline/k97abyr7qpjj32jjwxp5fssv798f8e2p), [local results](wpp_idp_extract_results).

On September 15, Vinnie committed to build within 48 hours of receiving files and proposed a next-week review. The actual sample receipt was September 25 and the visible pipeline completion was September 28, roughly 67 hours later. Do not claim the 48-hour commitment was met; no intervening completion evidence was found. The original review timing is obsolete and needs resetting. Circleback summaries differ between wanting testing started and wrapped up by September end; treat this as urgency to reconfirm, not a verified hard procurement deadline. [September 15 call](https://notes.granola.ai/d/c0633672-0e26-48cc-a116-ea162305f3db).

## Security and legal context

Tom expressed a preference for SaaS hosting, zero retention, and separate API keys by client/process. He asked whether Reducto could consume WPP's committed GCP, Bedrock, or Azure inference spend via BYO keys; the historical answer was no because Reducto uses its own document models. Reconfirm current product configuration before making new commitments. [Discovery](https://notes.granola.ai/d/15f5dd41-a737-4a52-b0c5-c64814139cb4).

The UK-law NDA objection was resolved with a US/New York version. Internal review ultimately accepted the US terms as-is and Mark signed on August 20; WPP's countersigned version was posted August 28. The earlier survival-term redline was withdrawn. This is completed deal history, not an active legal blocker. Mark then asked whether the shown organization was WPP's so he could add it to “no train”; this thread contains no confirmation that the setting was applied. Verify org identity, no-training, retention, and access settings with the technical owner. [Complete legal thread](https://reductoai.slack.com/archives/C0B8QJ7796D/p1786460409956739).

The local NDA file is 120,494 bytes, matching the smaller Reducto-signed artifact rather than the later 162.3 KB countersigned Slack attachment. Use the August 28 email/Slack attachment as the execution reference; the local filename alone does not establish both signatures. No legal re-interpretation or signed-PDF content audit was performed here.

## Qualification and remaining risk

| Dimension | What is established | Still needed |
|---|---|---|
| Pain | Variable invoice formats, fragmented tooling, costly maintenance and exceptions. | Baseline manual-review rate, hours, payment delays, and error cost. |
| Metrics | Approximately $0.04/page TCO and cost-per-successful-invoice preference. | Agreed success definition, field-level targets, throughput/latency, realized savings. |
| Economic buyer | None confirmed. | Budget holder, approval authority, funding source. |
| Decision criteria | One-shot structured extraction, sanitation, mixed-file handling, correction loop, multilingual coverage. | Written acceptance rubric and language/market priorities. |
| Decision process | Technical sample evaluation underway. | Named scorer, product sign-off, comparison baseline, dates, route to pilot/purchase. |
| Paper process | NDA executed. | Commercial entity, procurement, security review, DPA/order form and approvers. |
| Champion | Tom has mobilized people and supplied materials. | His internal business case, influence, and access to the economic buyer. |
| Competition | Internal build, incumbent OCR, open-weight models. | Current benchmark, renewal deadlines, budget comparison, other paid vendors. |

The main near-term risk is presenting an attractive extraction demo without proving the fields, market rules, feedback loop, and acceptance criteria that determine payment readiness. The main commercial risk is mistaking a large potential workload for a qualified purchase. The September delays also show constrained customer bandwidth and reliance on Tom.

## Recommended next actions

These are proposed actions, not new customer commitments or messages already sent.

1. **Vinnie + named SE:** review the 29-file outputs, agree which fields require customer validation, and request ground truth plus priority language samples. Preserve the first-pass run separately from tuned results.
2. **Vinnie + Tom:** arrange the results review with Matthew, Lokesh, Shubhodeep, and the actual technical acceptance owner. Cover extraction quality, sanitation, boundaries, correction loop, integration responsibility, and cost per successful invoice.
3. **SE/product owner:** verify no-training/retention for the correct WPP organization and demonstrate the actual supported feedback workflow. Distinguish prompt/schema changes, customer review, and model retraining.
4. **Vinnie + Tom:** confirm initial market, paid volume, budget owner, evaluation pass criteria, commercial process, and customer-backed decision date. Separately explore the media-plan use case and broader volume expansion.
5. **Vinnie:** refresh stale CRM next steps after the readout plan is concrete. Suggested factual note: “NDA completed Aug 28. 29-PDF pack and market manifest received Sep 25. Initial pipeline/results produced Sep 28; field accuracy and customer acceptance pending. Next: agree gold set, feedback-loop demo, and results review.” No CRM fields were changed during this context build.

An early-October NYC meeting with Reducto's CEO remains a tentative idea from September 15, not a scheduled event.

## Opportunity timeline

| Date (customer history uses New York dates) | Event |
|---|---|
| Jun 18 | Inbound sales form: invoices and media plans; 15–50K-page bucket. |
| Jun–Jul | Initial meetings moved; Tom cited a July 30 deliverable. |
| Aug 5 | Completed discovery; Tom introduced IDP product team and requested complex invoice samples. |
| Aug 6–11 | Benchmarks sent; NDA became prerequisite; governing-law issue raised. |
| Aug 7 | Internal deal prep: roughly 50K/month initial land versus up to 80M/year, build-vs-buy, qualification and corpus-selection concerns. |
| Aug 20 | US NDA approved internally and Reducto-signed copy returned. |
| Aug 28 | WPP countersigned NDA returned; Nikhil added for continuity; Docky replacement framing. |
| Aug 31–Sep 9 | Sent follow-ups to team and Tom. Prior project incorrectly retained the Aug 31 message as a draft. |
| Sep 15 | Scoping/reactivation call; approximately 30–50 samples, country schemas and limited ground truth promised; 48-hour build and next-week review discussed. |
| Sep 16, 18, 25 | Vinnie followed up for materials. |
| Sep 25 | Tom delivered ZIP/manifest and explicit demo requirements. |
| Sep 28 | Devin built Parse + Extract pipeline and exported 29 result sets. Context refreshed; no customer readout or scored acceptance found. |
