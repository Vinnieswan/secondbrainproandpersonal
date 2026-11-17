# WPP evaluation context

## Latest evaluation position — November 17, 2026

Read the [completed-call update](updates/2026-11-17-tom-call-update.md) and [source registry with screenshot observations](sources/2026-11-17-call-update.json). The September corpus/audit below is preserved history and does not measure this newer evaluation.

- Ryan presented 262 processed files from the approximately 1,900-file customer set, covering France, Netherlands, Spain, UK and India. The screen's self-scored critical-field figures were 97.6% Extract / 98.9% Deep Extract with schema rules, and 95.8% / 98.9% as returned. WPP validation, an accepted pass threshold and complete-corpus completion remain open.
- The separate 250-file coverage check explicitly has no answer key. Its 97% no-extraction-issue figure is 229/236 Deep Extract invoice/credit-note classifications; Extract is 213/235. Different classifications explain those denominators. This is not a payment automation rate, including 59 cases routed to humans by design.
- First-pass invoice detail and line-item accuracy on unseen formats is the primary criterion, cost/page is second, and setup/maintenance is lower priority. Tom will have the team compare the exact same invoices against Azure Content Understanding.
- Tom confirmed ERP reference values can be supplied. Ryan recommended calibration plus held-out validation; no customer-agreed sample count or scorer/date was established. The viewer has 12 open schema/output questions and 13 adjustments. WPP's product leads/SMEs must settle credit-note sign, discount/gross and withholding-tax behavior.
- Country-specific schemas are acceptable to WPP and reflect current operations. Ryan proposed separating the initial unified schema; labeled jurisdiction requirements and matched comparison settings remain needed.
- Tom wants a couple hundred additional Thai, Chinese, Japanese and Korean invoices for a Q1 2027 rollout. This directly updates the older language requirements below; receipt and results are not established.
- Technical co-owners: Shubhodeep Mukherjee (engineering/operations and Azure expertise), Lokesh Palaparthi (IDP product owner), Hemant Singh (rollout PM). Ryan is Reducto's ongoing technical contact; Vinnie will arrange their walkthrough.

Viewer shown on screen: [WPP invoice viewer](https://apps.reducto.ai/external/wpp-invoice-viewer/). Actual viewer sharing, customer-ground-truth receipt and technical-team acceptance remain open.

## Historical September 28 requirements and audit

As of September 28, 2026. This is a requirements and evidence brief, not an accuracy certification. Current commercial context: [OPPORTUNITY_CONTEXT.md](OPPORTUNITY_CONTEXT.md).

**Audit update, later September 28:** [The completed baseline audit](audit-2026-09-28/WPP_PIPELINE_AUDIT.md) supersedes the pre-review status below. It examines all 29 PDF/output pairs, 128 source pages in the corpus, 45 extracted records, the live v3 configuration, and 29 supplied Parse exports. Material failures include repeated Kenshoo account balances in invoice amounts due, an unflagged Mitu remittance conflict, missing Google fee rows, incorrect tax/reference mappings, and incomplete market output contracts. The baseline is not ready for unattended matching/payment. No customer-approved all-field accuracy score exists. The original outputs and pipeline remain unchanged.

## Latest customer request

Tom's [September 25 email](https://mail.google.com/mail/u/?authuser=vinnie%40reducto.ai#all/1a0da95dc606e9d8) asks for correct extraction and sanitation/formatting so Finance can four-way match and pay with one click.

| Requested input or behavior | What needs to be demonstrated |
|---|---|
| Single-page invoice in one PDF | Complete header/line extraction and normalized output. |
| Multi-page invoice in one PDF | One invoice preserved across pages, correct totals and line continuation. |
| Multiple single-page invoices in one PDF | One output per invoice without merging invoices. |
| Multiple multi-page invoices in one PDF | Correct invoice grouping and page ranges. |
| Invoice + junk, or junk + invoice + junk | Ignore non-invoice content while retaining the invoice and its evidence. |
| ZIP containing any of the above | Show the actual unpack/orchestration path; a batch of PDFs manually submitted after unzip does not establish native ZIP endpoint support. |
| One-shot extraction into a set schema | Show the initial run separately from subsequent prompt/schema tuning. |
| Training/correction feedback loop | Show what a user corrects, how that correction is applied, how it affects subsequent runs, and whether it changes rules/schema/prompts or trains a model. |
| Minimum human intervention | Quantify straight-through processing and the residual review queue after agreeing risk/quality thresholds. |

Latest named languages: **Arabic, English, French, German, Spanish, Japanese, Vietnamese, Thai, Malay Bahasa, and Korean**. English must include different date formats and European decimal commas. Dutch is in the delivered corpus even though it is not in that latest ten-language list. Earlier Mandarin references do not establish it as a current committed test requirement.

The supplied folders establish FR/NL/ES market coverage and an additional edge-case set; they do not prove coverage of every requested language. No language-by-language accuracy review was conducted during this context build.

## Customer's architecture and market requirements

The [September 25 manifest](wpp-idp-invoiceexamples-260920/idp_invoice_schemas_by_market.json) is a customer-authored description of existing systems and target design. Its underlying design documents are cited by filename but were not separately supplied or retrieved. Treat their contents as reported by the manifest.

| Market/workflow | Current structure and important requirements | Evaluation implication |
|---|---|---|
| USA AP Digital | SQL-backed extraction; invoice number/amount/date, tax, vendor, remittance, email, credit, month of service, client, insertion order, CPE, campaign ID/description, PDF text and not-an-invoice flag. | Check required output fields and sanitation mappings; campaign/media identifiers matter beyond generic invoice headers. The manifest calls this a 15-field model but enumerates 16 entries including the classification flag; confirm the intended schema contract. |
| USA NMS / Xaxis | AI Builder; invoice number/date/amount, service month, campaign and insertion order; validation against Radia / Media Ocean. Manifest describes 90% extraction accuracy target and 90% confidence threshold. | Those numbers belong to this existing workflow, not an agreed Reducto pass threshold. Confidence scores are not automatically calibrated accuracy. |
| France IDPFR | Dataverse entities feeding Maconomy; IBAN checks against vendor master; tax/search rules for car leasing, artist certificate, encaissement/débit; invoice/order sanitation; duplicate check using invoice number, date year and supplier. | Separate extracting IBAN/tax evidence from validating against external master data. Test day-first dates and years: manifest reports prior date-parsing defects. |
| UK IDPUK | MediaOcean/MX Explorer, HARP SQL; six-way matching; unreliable supplier booking references; activity month and currency normalization; multi-line bookings and discounts. | Extraction must preserve line/booking context. Existing line extraction is an Azure Function; do not imply the Reducto demo has replaced the full matching workflow. |
| MENA IDP Lite | Excel and source PDFs in SharePoint for ITP scheduled ingestion; line items must sum to invoice total; variance alerts to AOC Support. Phase 1 excludes an IDP exception queue and master-data reconciliation. | JSON extraction is an intermediate artifact. Demonstrate an adapter only if built; show arithmetic validation and routing responsibility. Do not impose a generic Power Apps review queue on this market. |
| Netherlands | ReadSoft today; Google/Meta invoices can contain up to 171 orders, with only totals currently extracted. UBL 2.1 inbound; UBL 2.0 generation requested. EN 16931 export template is not used. | Prove line/order retention, and separately validate any UBL conversion. Current JSON export is not UBL compliance. |

Target design: a multi-tenant **Central Brain** with canonical `idp_invoice` and `idp_invoiceline` models and market overlays. The manifest describes tenant/market identifiers, explicit currencies, versioned extraction profiles and decision rules, field corrections, golden documents, matching, posting, and audit events. Structured e-invoices bypass extraction and enter the same downstream flow. The manifest explicitly says the standardized ERP-aligned schema is still a development requirement, not a delivered asset.

**Opportunity implication:** Reducto may become a replaceable extraction provider feeding this architecture. Do not position the merged demonstration schema as WPP's final canonical production schema or claim the rest of Central Brain has been implemented.

## Corpus and existing results

Read-only inventory verified September 28:

- 29 PDFs, all with different SHA-256 hashes: FR 5, NL 5, ES 5, edge-case folder 14.
- One customer JSON manifest. No separate CSV schema, expected-output gold set, or volume-model file found in the package.
- 29 clean output JSONs plus 29 output JSONs with citations, a summary CSV, and a ZIP export.
- Parse + Extract pipeline created September 28; Devin reports all 29 jobs succeeded. Field accuracy remains unreviewed in that thread.

The two similarly named Z3C PDFs are different files; do not deduplicate them by filename similarity.

| Output classification | Files | Meaning of the count |
|---|---:|---|
| invoice | 13 | Model-assigned class, not manually verified. |
| invoice_with_other_documents | 5 | Model-assigned mixed-content class. |
| multiple_invoices | 2 | Mazda returns 10 records; 42410598 returns 13. |
| credit_note | 4 | Includes two market-folder files not explicitly named “credit” in the filename. |
| statement_of_account | 3 | Zero invoice records. |
| purchase_order_or_confirmation | 2 | Zero invoice records. |
| **Total** | **29** | **45 invoice/credit-note records across the output arrays.** |

These are counts calculated from [the saved clean JSONs](wpp_idp_extract_results/values). None proves accuracy, recall, language support, or correct page boundaries.

A useful review question: the Z3C files are labeled “invoice hidden … amongst other junk” in their filenames, but the outputs use the generic `invoice` document type, with invoice page ranges. This may be an acceptable taxonomy choice or a classification mismatch. Resolve it against the actual pages and acceptance definition; do not repeat the blanket Slack assertion that every classification matches its filename as a verified result.

## Pipeline currently reported

[WPP IDP Invoices (Parse + Extract)](https://studio.reducto.ai/pipeline/k97abyr7qpjj32jjwxp5fssv798f8e2p).

Per [Devin's build thread](https://reductoai.slack.com/archives/C08U6KF4AGM/p1790614104010569): hybrid Parse; Extract v4; citations enabled; prompt handles FR/NL/ES labels, day-first dates and decimal commas. The customer manifest was converted into one extraction schema containing file classification, invoice arrays/page ranges, regional fields, tax lines and line items.

The local outputs corroborate the presence of extracted records and source-linked jobs. Studio configuration was not independently inspected in this context-gathering task. Returning page ranges inside JSON is not itself evidence of a separate Split endpoint, physical split PDFs, or guaranteed document-boundary accuracy.

## Suggested review and acceptance plan

The following is a proposal to agree with WPP, not an accepted test charter.

1. **Freeze the baseline.** Preserve the first run and exact schema/model settings. Score tuned runs separately, since Tom wants first-time performance on new invoices.
2. **Establish ground truth.** Ask the relevant market SMEs to label critical fields and invoice boundaries. Tom promised at least one reference invoice on September 15; the received package contains no separately identified ground-truth artifact. A single example cannot justify an across-market accuracy claim.
3. **Measure segmentation and rejection.** Score invoice count, page ranges, missing/merged invoices, credit notes, and false invoice positives on statements/orders/junk.
4. **Measure field quality.** Cover invoice ID, vendor, dates, currency, total/tax, IBAN, campaign/booking/IO fields and line items. Separate raw extraction, normalization, missing values, and incorrect confident values. Apply market-specific rules only where applicable.
5. **Measure downstream readiness.** Test arithmetic, duplicate-key formation, vendor/master-data checks and required schema mapping with WPP-owned reference data. Define which side implements each step.
6. **Show one correction end to end.** Correct a field or extraction behavior, rerun the same and a new similar invoice, and show versioning, evidence and regression behavior. Have product/SE validate any retraining or learning claims before presenting them.
7. **Cover missing languages and edge cases.** Agree priority markets and request representative files for the languages not demonstrated by the delivered set. A 29-file capability demo is not a production-generalization study.
8. **Measure economics.** Compare cost per successful invoice, including pages, extraction operations, retries, human review, infrastructure and maintenance. Measure latency/throughput against WPP's real operating window.
9. **Name the sign-off owner.** Agree thresholds, review date, next paid scope and commercial path with Tom and the IDP team.

Outstanding product/configuration questions: actual no-training and retention settings for WPP's org; API-key/tenant isolation; supported ZIP ingestion path; citation/confidence interpretation; feedback-loop mechanics; line/order scalability; NL XML and MENA Excel adapters; and current pricing at validated volume.
