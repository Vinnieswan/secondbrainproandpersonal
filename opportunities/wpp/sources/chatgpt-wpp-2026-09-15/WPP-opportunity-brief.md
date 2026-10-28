# WPP opportunity brief

Last refreshed: 2026-09-15 (America/New_York)

## Executive snapshot

WPP is evaluating Reducto as a potential replacement for parts of its internally built document-processing platform (referred to in email as **Docky**) and its fragmented OCR stack. The first use case is global accounts-payable invoice processing. The opportunity has a credible small initial land and unusually large expansion potential. On Sep. 15, Tom reactivated the evaluation and committed to send a representative invoice pack, country-level CSV schemas, and limited ground truth that evening.

**Stage:** discovery and NDA complete; evaluation handoff committed; awaiting receipt of test files.

**Champion:** Tom Kelshaw, Enterprise AI CoE Lead (he introduced himself in the call as Head of Enterprise AI).

**Immediate land:** roughly 50,000 documents/month.

**Expansion case:** up to roughly 80 million documents/year across workloads.

**Economic bar:** current all-in cost is about $0.04/page; target is low single cents/page. An internal Reducto deal-prep discussion connected the project to a stated $600M WPP expense-reduction initiative; this needs buyer validation.

**Current blocker:** receipt of the promised Sep. 15 test pack. Tom said he would send approximately 30–50 invoices, per-country/folder CSV schemas, and ground truth for at least one invoice, copying his product team. Reducto committed to build extraction pipelines within 48 hours of receipt and hold a results review the following week.

## Sep. 15 call update

- Tom attributed the delay to competing priorities, urgent CIO requests, and the product lead being away for approximately three weeks.
- The initial corpus is now more concrete: approximately 15 French, Spanish, and Dutch invoices already identified, plus 15–30 English invoices, for approximately 30–50 total.
- The target output is structured invoice fields feeding WPP's internal payment workflows. Important edge cases include invoices embedded in longer PDFs, regional tax terminology, and country-specific fields such as IBAN.
- Tom will provide a CSV schema by country/folder with field definitions and examples, plus ground truth for at least one invoice. The existing NDA covers the transfer.
- Firm commitments: Tom to send the pack and copy the product team on Sep. 15; Vinnie to build pipelines within 48 hours of receipt; both sides to review results the following week.
- Tentative: an in-person NYC meeting with Reducto's CEO in early October. Tom is normally in New York about two days per week, but October travel may constrain timing.

## Opportunity thesis

WPP processes tens of thousands of invoices per day across approximately 30 ERP and finance systems. The largest vendors are moving to structured e-invoicing, but the long tail spans 50,000+ vendors, many countries, multiple languages, and document formats that change frequently. WPP does not rely on conventional PO matching; its downstream logic uses an eight- or nine-point match that includes free-text business context.

Tom wants one centrally managed provider for mid- and long-tail documents, with support for multilingual and right-to-left text, multi-invoice PDFs, very long files, mixed document types, and structured outputs for agentic workflows. His preference is SaaS with zero data retention, multi-tenant API-key separation, and a cost model expressed per successfully processed invoice.

The strongest position for Reducto is not merely “better OCR.” It is a faster path to a maintainable global document layer that removes the need to keep engineering patches for the long tail. The main competitive alternative is WPP building and maintaining the solution itself over an estimated 6–12 months.

## Current environment and alternatives

- Azure Document Intelligence / Azure Foundry is the main modernized path in large markets.
- ABBYY and Tungsten remain as legacy systems in some markets; relevant contracts are expired or expiring.
- WPP is evaluating open-weight models including PaddleOCR, Qwen, and Baidu for predictable, high-volume formats.
- The internal approach uses frontier models and then generates deterministic code for repeatable formats (“generative crystallization”), but Tom described the long-tail result as layers of patches that require dedicated engineering.
- The main build-vs-buy question is whether Reducto can provide better reliability and a lower total cost than WPP's current stack while avoiding a 6–12 month internal build.
- WPP asked whether Reducto could use WPP's committed GCP, Bedrock, or Azure inference spend. Reducto's dedicated models do not support bring-your-own hyperscaler keys, so this is a known mismatch to manage.

## Evaluation shape

The Sep. 15 call converged on approximately 30–50 samples. About 15 French, Spanish, and Dutch invoices had already been identified, and Tom planned to add 15–30 English invoices. The broader evaluation requirements discussed across calls include:

- English plus Thai, Arabic/right-to-left, Japanese, Mandarin, and Saudi government forms;
- multi-page and multi-invoice files;
- an invoice and statement of account combined in one file;
- large, messy, poorly scanned, and otherwise atypical invoices;
- volume scenarios in a spreadsheet for cost modelling.

Tom also committed to send per-country/folder CSV schemas with field definitions and examples, plus ground truth for at least one invoice. One labeled example is enough to begin, but it is not sufficient for a defensible benchmark; request ground truth for the full agreed evaluation set or a statistically meaningful subset before presenting accuracy claims.

Reducto is expected to create parse/split/extract pipelines, return confidence-aware structured outputs, and show reliability plus cost per successful invoice. WPP already maintains country/document schemas in Git, which should be requested as JSON where useful.

The evaluation charter is not yet defined. Before processing begins, align in writing on:

1. A balanced corpus that includes ordinary English documents as well as the hardest multilingual edge cases.
2. Ground truth and field-level acceptance thresholds.
3. Split, parse, and extract endpoints being compared on an apples-to-apples basis.
4. Reliability, straight-through-processing, and manual-review measures.
5. Cost per page, per document, and per successful invoice at initial and expansion volumes.
6. Zero-retention, tenancy, API-key, and production integration requirements.

## External contact map

| Contact | Confirmed role / context | Opportunity role | Engagement and next move |
|---|---|---|---|
| **Tom Kelshaw** — tom.kelshaw@wpp.com — +1 510 394 2141 | Enterprise AI CoE Lead in email signature; introduced himself as Head of Enterprise AI. Owns back- and mid-office AI/automation platforms and the AI CoE. | Champion, technical buyer, and architecture owner. High influence. | Re-engaged Sep. 15. Committed to send 30–50 invoices, country/folder schemas, and at least one ground-truth example that evening, copying his product team. Confirm receipt, then lock the results review and evaluation criteria. |
| **Nikhil Dongre** — v-Nikhil.Dongre@wpp.com | Exact title not confirmed; added by Tom “for continuity.” The `v-` address suggests a contingent/vendor identity, but that is not verified. | Immediate continuity owner while Tom is out. High near-term importance. | Make Nikhil a direct addressee, not only a cc. Ask him to name the sample-bundle owner and confirm a delivery date. |
| **Shubhodeep Mukherjee** — shubhodeep.mukherjee@wppmedia.com | WPP/WPP Media technology and automation stakeholder; exact title not confirmed in the source trail. | Hands-on executor for the sample bundle and likely technical evaluator. High importance. | Tom explicitly asked “Shubho” and Lokesh to get representative invoices to Reducto. Ask for corpus status and the technical owner for Docky integration. |
| **Lokesh Palaparthi** — Lokesh.Palaparthi@wpp.com | Member of the IDP product/engineering group; exact title not confirmed. | Data owner / technical evaluator. High importance. | Named in the initial build-vs-buy comparison and again in the Aug. 28 request to produce the bundle. Ask him to confirm source formats, current pipeline metrics, and schema repository access. |
| **Matthew Witt** — Matthew.Witt@wppmedia.com | Member of the IDP product team; a public profile confirms current WPP affiliation, but the exact title is not visible. | Product/evaluation stakeholder. High importance. | Tom named Matthew in the initial technical comparison; the unsent follow-up is addressed to “Matthew and Team.” Include him in the kickoff and ask who owns evaluation sign-off. |
| **Padmavati Shukla** — v-Padmavati.Shukla@wpp.com | Operational participant in the product team; exact title not confirmed. The `v-` address suggests a contingent/vendor identity, but that is not verified. | Data-preparation and privacy enabler. Medium-to-high importance. | Tom asked Padmavati to receive the raw sample set and anonymize/redact it using the same GCP Redactor method used for Dealdesk. Ask for redaction status and any policy constraints. |
| **Agnetha Webb** — Agnetha.Webb@wpp.com | Public sources list Category Director – Software at WPP. | Likely procurement/commercial path; involvement is not yet proven. Medium, peripheral for now. | Present on the initial thread, then dropped from later NDA messages. Re-engage only after Tom or the product team confirms procurement ownership. |

## Internal Reducto map

| Contact | Role in this opportunity | Recommended use |
|---|---|---|
| **Vinnie Vaswani** — vinnie@reducto.ai | Account owner | Own external follow-up, qualification, evaluation charter, and mutual action plan. |
| **Adit Abraham** — adit@reducto.ai | Executive deal-strategy support | Help frame the evaluation so WPP tests both representative English volume and hard multilingual cases; pressure-test the build-vs-buy story. |
| **Melanie Goelz** — melanie@reducto.ai | Sales leadership and prior WPP context | Help determine whether this is Tom's project or a CEO/CIO-mandated initiative. Internal discussion indicates she has prior WPP deal experience from Box. |
| **Elliot Goldwater** — elliot@reducto.ai | Deal-review sponsor | Keep the opportunity visible as a strategic logo and resolve pricing/coverage decisions. |
| **Solutions engineer — TBD** | Technical evaluation owner | Assign before the sample bundle arrives; own ground truth, pipeline build, benchmark report, and cost model. |

## Qualification gaps and risks

1. **The promised evaluation inputs are not yet confirmed received.** Tom committed on Sep. 15 to send 30–50 invoices and schemas that evening; execution now depends on the handoff landing as promised.
2. **Ground truth is too thin for a full benchmark.** Tom promised at least one labeled invoice, which is useful for schema calibration but not enough to establish field-level accuracy across countries and formats.
3. **The results review is not yet calendar-confirmed.** Both sides agreed to meet the following week, but the exact date and attendees remain open.
4. **Decision process is unknown.** WPP's evaluators, approvers, procurement owner, budget source, and contracting entity are not mapped.
5. **Mandate is unverified.** The $600M reduction initiative is useful context from internal deal prep, but the link from that initiative to this project needs buyer confirmation.
6. **Hard-document selection bias.** A corpus made only of Thai, Arabic, Mandarin, and highly damaged files could misrepresent performance across the full workload.
7. **Build-vs-buy remains live.** Tom believes open-weight models could enable an internal solution in 6–12 months.
8. **Committed-cloud-spend mismatch.** Reducto cannot consume WPP's hyperscaler inference commitments through BYO keys.
9. **Expansion path is unmapped.** The 80M/year ceiling is credible as a workload estimate, not yet a qualified initial purchase.

## Recommended next actions

1. **Confirm receipt of Tom's handoff.** Verify the invoice count, language mix, CSV schemas, product-team recipients, and ground-truth coverage. If it did not arrive on Sep. 15, follow up immediately against his explicit commitment.
2. **Assign a solutions engineer and start the 48-hour build clock on receipt.** Record the exact receipt time, prepare the secure workspace, and build country-aware extraction pipelines.
3. **Schedule next week's results review now.** Include Tom and the copied product stakeholders; clarify who owns technical acceptance and the pilot decision.
4. **Turn the test into a written evaluation charter.** Agree field-level accuracy, split/embedded-invoice handling, straight-through-processing and review thresholds, latency, cost per successful invoice, and enough ground truth to support the claims.
5. **Use the readout for commercial discovery.** Confirm volume scenarios, executive mandate, decision makers, procurement path, budget, security review, current contract expirations, and the route from the 50K/month land to broader workloads.
6. **Explore the early-October NYC meeting separately.** Treat it as tentative until Tom's travel and the Reducto CEO's availability are confirmed.

## Evidence notes

- In the Aug. 31 Gmail snapshot, the main thread contained 15 items and the Aug. 31 follow-up was still labeled `DRAFT`; Tom's Sep. 15 Granola call now supersedes that stale engagement status.
- No messages from Matthew, Lokesh, Shubhodeep, Padmavati, or Nikhil were found after Aug. 28.
- The Granola and Circleback records independently describe the same Aug. 5 meeting, attendees, use case, scale, stack, economics, and next steps.
- Circleback internal deal-prep transcripts added the 50K/month initial land, the 6–12 month internal-build alternative, the $600M initiative context, and the need to map the decision process.
- Public-role enrichment is intentionally limited. Unknown titles are labeled unknown rather than guessed.
- Granola meeting `c0633672-0e26-48cc-a116-ea162305f3db` records the Sep. 15 reactivation call, the narrowed test-pack composition, country-specific schemas, handoff timing, 48-hour pipeline commitment, and next-week review.

See [WPP-source-index.md](WPP-source-index.md) for links and source IDs, and [WPP-contacts.csv](WPP-contacts.csv) for an importable contact table.
