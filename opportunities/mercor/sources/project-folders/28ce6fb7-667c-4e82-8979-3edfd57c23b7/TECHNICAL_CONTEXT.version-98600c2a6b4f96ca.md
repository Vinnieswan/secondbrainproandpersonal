# Mercor technical evaluation and deployment

**Evidence through November 22, 2026.** Mercor is buying reliable word and region localization for an anonymization pipeline. The strongest buying evidence is the customer's rerun of its own evaluation and Kuai's written intent to proceed with a VPC deployment. Performance and cost must be tied to the final routed configuration.

## Workflows and requirements

Existing Studio workflows extract text from XLS/XLSX, DOCX, PDF, CSV, and other files for evaluations and long-running agentic work. In October, Chris described mostly asynchronous processing, about 50% single-page files, and p90 length of 14 pages. He did not describe a simple batch ETL pipeline, so ordinary batch-queue discounting may require application changes. Migration discussion included API v2 to v3 before moving to r-1. The September packet said traffic was still on legacy Parse. [October 5 call](https://us02-20917.app.gong.io/call?id=1406846120929124712)

For the newer workflow, Mercor performs **parse/OCR → PII detection → identity/entity resolution → pseudonym generation and redaction**. Reducto supplies content and geometric locations; Mercor's surrounding pipeline uses those locations. Their LlamaParse configuration was **Agentic Plus with small text enabled**. Logan said cost and quality could justify replacement, and described a 100GB company as a typical delivery size. This is strong workflow evidence, not a commitment to purchase a complete Reducto anonymization agent. [Customer thread](https://reductoai.slack.com/archives/C0936UZS21M/p1794256276922479)

| Requirement | Why it matters | Evidence/status |
| --- | --- | --- |
| Word boxes on every page | A missed identifier can survive redaction | Explicit customer request and primary evaluation dimension |
| Tight box accuracy and coverage separately | Large boxes can over-mask; missing words leak identity | Mercor requested both IoU-based F1 and coverage |
| Construction/CAD plans, tiny and rotated text | Dense sheets and annotations defeat ordinary parsing | Specialized construction route built and evaluated |
| Watermarks and text in figures | Names can appear in stamps, seals, logos, and images | OCR rerun on high-resolution figures plus watermark handling |
| Typed image/mark boxes | Downstream logic needs logo/signature/seal/stamp/handwriting types | Non-construction typed outputs delivered November 16 |
| Faces | Customer explicitly asked for face boxes | No final delivered acceptance found |
| Scans and handwriting | Additional 20-document hard set supplied | Need representative production acceptance |
| Reproducible single configuration | Customer questioned manual tuning and curated runs | Seller said one endpoint routes automatically; freeze exact build |
| VPC operation and external-call visibility | Private data, procurement, and security review | Architecture overview and egress disclosure requested |
| Throughput and all-in cost | Existing GPU capacity and vendor alternatives affect total economics | Route-specific measurements remain necessary |

The Validation PRD counted 51 logos, 28 stamps, 7 signatures, and roughly 440 addresses in a 100-document evaluation set and identified image-region coverage as Mercor's key need. It frames product opportunity; those counts are not an approved SLA or procurement acceptance threshold. [Validation PRD](https://app.notion.com/p/4154a78a1c87808a9208efbdd67bf918)

## Evaluation chronology and customer validation

Mercor shared 120 internal benchmark documents on November 11, followed by 20 difficult scan/handwriting documents. Subsequent descriptions reference a 100-document blind set, 120-document full runs, 60 construction documents, 60 non-construction documents, seven labeled pages, and hundreds of pages within multipage construction files. These are distinct denominators and must remain attached to each result.

| Evaluation | Result | Interpretation |
| --- | --- | --- |
| Mercor expert-labeled pages, November 13 | F1 at IoU 0.5: **0.46 → 0.93** | Customer-reported before/after Reducto improvement |
| Same customer report, IoU 0.9 | **0.34 → 0.61** | Stricter geometry; curated package differs from full-run result |
| Mercor blind judge on 100-document set | **128 of 148 crop wins for Reducto, 7 for LlamaParse** | Remaining 13 outcomes not specified in that message |
| Seller seven-document comparison | Reducto won 6/7 at IoU 0.7 and 5/7 at IoU 0.9 | Small labeled set; render mismatch affects strict scores |
| Seller PAIR/ParseJudge message | Reducto 8.18 versus LlamaParse 6.68 | Later viewer/deck data used 8.13; preserve discrepancy |
| November 19 DeepSeek construction optimization | About 90% F1 at 0.5, 60% at 0.9, 92.4% coverage | Internal engineering report; not new customer acceptance |

Primary customer evidence: [Drew's November 13 report and questions](https://reductoai.slack.com/archives/C0936UZS21M/p1794608576997979). The earlier output package and scorer are in the [Data Anon thread](https://reductoai.slack.com/archives/C0936UZS21M/p1794256276922479). The November 19 result references [PR 15283](https://github.com/reductoai/api/pull/15283) and its internal viewer.

Drew reproduced the seller's scorer, but asked why the seven-page package achieved 0.61 F1 at IoU 0.9 while the full API run achieved about 0.50 on those pages. He also asked what changed since November 11, whether any tuning was per document, which model and flags would run in production, whether the ~30 pages/second B200 estimate still held, whether construction/watermarks cost extra, and why typed marks existed on construction documents but not the other documents. These are product acceptance and deployment questions, even after a strong comparison win.

On November 16 Arth said non-construction typed figure boxes had been delivered in a ZIP. On November 18 Kuai wrote that they were excited to move forward with PDF parsing in their VPC and requested the contract/security packet. On November 19 Adit said the platform form was with Kuai, without prepaid credits, because consumption would go through the broader renewal. These are separate technical delivery, intent, and commercial milestones. [Typed output delivery](https://reductoai.slack.com/archives/C0936UZS21M/p1794886594368629) · [Written buying intent](https://reductoai.slack.com/archives/C0936UZS21M/p1795032436353099)

## Production architecture

The November 13 seller response described one API configuration that routes documents between **r-1** and a **construction-specific agent**. The alpha flags were `construction_mode` and `construction_watermarks`. Engineering worked on a construction decision model, agent harness, OCR tool, and high-resolution figure OCR after parse citations. The week-of-November-16 engineering notes corroborate the Pi agent for construction boxes and a separate r-1 path for watermarks. [Customer architecture explanation](https://reductoai.slack.com/archives/C0936UZS21M/p1794616457385579) · [Engineering weekly](https://app.notion.com/p/41a4a78a1c878183ab18e81b8f80ebe7)

The customer-facing latency guidance was **1–5 minutes/page for construction diagrams** and roughly **30 pages/second for non-construction**, conditional on saturation and other factors. Neither is a blanket deployment guarantee. Large multipage drawings had timeouts in internal tests. A complete throughput commitment needs the document distribution, image resolution, OCR backend, model, GPU type/count, concurrency, and retry policy.

OCR was using Google Cloud Vision during the evaluation. Mercor was described as primarily AWS-oriented; Dhruv reportedly thought GCP would not be a blocker, but that is not a finalized security or egress decision. Alternatives included finetuned Paddle/OCRv4. One early claim of English parity was corrected: it referred to Hebbia's documents, not broad Mercor parity. Alex noted Mercor redaction is especially OCR-sensitive. Historical L40S/H200/H100 throughput measurements were architecture-specific and not an end-to-end customer benchmark. [OCR dependency discussion](https://reductoai.slack.com/archives/C0C6FRF1G4B/p1794937951338699)

The construction classifier was being migrated to Perplexity Decider v1.3 with an internal report of 95% to 100% on the 120-document Mercor set. That is classification on that test set, not full parsing accuracy. Internal work also explored skewed boxes: production axis-aligned rectangles could cover adjacent lines, while an experimental path preserved GCV's tilted corners. No final Mercor production acceptance of the skewed variant was found. [Classifier reference](https://github.com/reductoai/api/pull/15238) · [Skewed-box discussion](https://reductoai.slack.com/archives/C0C6FRF1G4B/p1794932170607609)

## Model and cost experiments

The November 13 cost investigation compared different runs and models. Final reported numbers in that thread supersede earlier rough $21/$41 Luna estimates.

| Route and run | Reported cost per 1K completed pages | Important limits |
| --- | ---: | --- |
| Terra construction | About $181 | About $287/1K completed pages if failed-job costs included; 451 completed pages |
| Luna construction rerun | About $51 | About $79/1K completed pages including failed construction-28; 340 completed pages; 130-page job timed out |
| Ordinary r-1 route | About $4.55 | Includes estimated GPU share; $2.20 GPU, $2.08 OCR, $0.27 decisions in earlier breakdown |

This is Reducto's internal cost analysis, not quoted customer pricing. Fleet GPU share was not a marginal-cost measurement; Modal overflow and some compute were not fully costed. Model runs had different completed-page sets. The final Luna grading was partial at 263 of 470 pages because the judge lost API access, and the failed 130-page file could not be graded. At that point mean ParseJudge scores were Terra 7.44, LlamaParse 5.86, and Luna 5.23. Luna was below Terra on 232 graded pages, tied on 24, and higher on 7. [Full cost investigation](https://reductoai.slack.com/archives/C0C6FRF1G4B/p1794609030939179)

Luna's boxes were relatively close to Terra's, but its text had more reading-order errors, repetitions, dropped content, stamp/seal corruption, checkbox-state loss, and some hallucination. Against Terra's boxes on 340 common construction pages, Luna's mean F1 at IoU 0.7 was 0.96 and coverage 97.7%. **That measures agreement with Terra, not accuracy against expert labels.** The same thread described Terra rollback PR 14891 as green and ready to merge, explicitly unmerged/undeployed at that historical point; later deployment status was not verified here.

By November 19 Apurv described a more efficient DeepSeek harness with about 90%/60% F1 at IoU 0.5/0.9 and 92.4% coverage, plus better parse quality than previous Terra runs under PAIR. He also asked how much parse quality Mercor actually required because reducing it could save latency and cost. Do not infer the November 13 cost or model is the final deployment cost/configuration. [Optimization discussion](https://reductoai.slack.com/archives/C0C6FRF1G4B/p1795106861836189)

## Benchmark methodology and counterevidence

**Rendering consistency.** DOCX/PPTX renderers can alter line wrapping, page breaks, coordinates, and font placement. The seven labeled pages included four construction pages and three non-construction pages. A roughly nine-pixel displacement was discussed in one comparison. Three documents with page-number disagreement were excluded from one PAIR evaluation: `field-network-13`, `uniera-14`, and `uniera-15`. For strict IoU comparisons, use the same rendered image or document coordinate system for labels and predictions. [Rendering investigation](https://reductoai.slack.com/archives/C0C6FRF1G4B/p1794552644990559)

**Synthetic benchmark correction.** The November 13 benchmark generated 30 Word documents, 33 pages, 5,337 words, each in clean/scan/phone-photo forms. An initial extraction incorrectly omitted LlamaParse table-cell words by reading `grounding.lines` without `grounding.rows`. That was corrected, increasing reported LlamaParse text recall from 0.57 to 0.89. Do not repeat the superseded claim that LlamaParse supplied no table word boxes.

**Box convention.** Changing ground truth from ink-tight word boxes to word-width and line-height boxes improved Reducto's strict IoU score and disadvantaged a competitor using tighter boxes. Internal participants explicitly noted potential bias. The final corrected posted comparison under that convention was:

| Input | Reducto F1 at 0.5 / 0.7 / 0.9 | LlamaParse F1 at 0.5 / 0.7 / 0.9 |
| --- | --- | --- |
| Clean | 1.00 / 0.87 / 0.55 | 0.94 / 0.77 / 0.26 |
| Scan | 1.00 / 0.85 / 0.30 | 0.91 / 0.50 / 0.05 |
| Phone photo | 1.00 / 0.86 / 0.24 | 0.91 / 0.39 / 0.01 |

These scores demonstrate behavior on generated inputs under the chosen convention. They are not an independent, customer-approved redaction benchmark or a substitute for Mercor's expert annotations. The original ink-tight and adjusted-convention results are both preserved in the source thread. [Synthetic benchmark history](https://reductoai.slack.com/archives/C0C6FRF1G4B/p1794614761194099)

**Scope of anonymization.** An internal demo exists, but internal expansion ideas—PII detection, in-place editing, validation, full anonymization—must not be represented as the purchased production scope. Mercor already has PII detection, entity resolution, and pseudonym generation. A seller concern was that basic OCR alone could be replaced by direct GCV use, motivating deeper workflow exploration. That is a product strategy hypothesis, not a customer purchase decision.

## Operational history relevant to rollout

The full customer-channel archive preserves these issues and responses:

- June–September 2025: org invites and wrong-org membership, API-key management, Markdown conversion, CSV Markdown token overhead, caching, PPTX/XLSX page selection, environment differences between local and production.
- October 2025: file-type router configuration; PDF/CSV best practices; image/text-heavy PDFs and 10Qs; content extending beyond slide boundaries; file screenshots; key labels and per-key spend; failed jobs.
- November–December 2025: billing access/payment troubleshooting, comparison with Gemini OCR, large PDFs returning empty output unless split, major usage increase and visibility requests.
- January 2026: SDK v3/experimental config, embedded PPTX images, XLSX chart images, hyperlinks, DOCX conversion failures, and v3 parsing issues where v2 worked.
- February 2026: customer complaint that alert emails displayed cents in a way that appeared to be dollars and caused alarm.
- April 2026: accidental spend and a $188K credit; alert reliability became part of the trust issue.
- September 27, 2026 US layout outage: internal postmortem lists Mercor with 14,426 jobs, 9,448 delayed, 26 timeouts, p50 801 seconds. This is that incident's report, not current steady-state latency.
- October 1 OCR incident: internal postmortem lists 10,184 Mercor jobs in the silent-output impact group. Customer success later proposed $758.47 credit and job rerun guidance.
- October operational reports: DOCX conversion timeouts and other queue/reliability issues; exact counts retain each report's window.
- November 20: one small three-sheet Excel job suffered a native subprocess crash and succeeded on cpu-large retry; the November 21 report said this was not caused by memory pressure.

Sources include the [customer channel](https://reductoai.slack.com/archives/C0936UZS21M), [layout outage report](https://app.notion.com/p/3e94a78a1c8781298825ee518a2a0aae), [OCR postmortem](https://app.notion.com/p/3ec4a78a1c878136a82fec48a66abb6e), [weekly platform health](https://app.notion.com/p/3fe4a78a1c878020921ddbc8611d4b4c), and [latest crash report](https://reductoai.slack.com/archives/C0CA26351C2/p1795285585941619).

Seven archived Mercor queue incident channels were read: backlogs of 534 and 645 on November 7, 2025; 1,023 and 668 on December 9; 511 on January 14, 2026; 799 on February 3; and 722 on May 7. Alert creation, acknowledgement, decline, archive, or resolution status alone does not establish root cause or a permanent performance fix. Full histories are in `sources/readable/slack_incident_*.txt`.

The r-1 mini throttle analysis simulated a Mercor Growth limit of 2,000 pages in flight against burst demand near 4,000. Its example projected full p99 latency falling from 3.3 minutes to 1.6 minutes to 53 seconds as concurrency rose to 3,000/4,000, with shared-fleet cost estimates. This is capacity modeling on a specific workload, not an agreed customer upgrade or SLA. [Throttle analysis](https://app.notion.com/p/4014a78a1c878141a60cc46886aebb91)

## Remaining technical acceptance checklist

The November 13 internal seller newsletter described construction mode as an alpha built for Mercor and said on-prem agents were not yet shipped. It also announced a December 7 default-model change unless pinned to legacy. Those are dated internal release statements, not proof of the November 22 state. Because the proposed deployment includes a construction agent, confirm how that harness is packaged and supported in VPC and how any December model change affects the evaluated configuration. [Seller newsletter email](https://mail.google.com/mail/u/?authuser=vinnie%40reducto.ai#all/1a1d77e10a5f78b2)

1. Freeze endpoint/version, flags, router, construction harness, ordinary OCR provider, image/DPI settings, model dependencies, and rollback policy.
2. Agree representative document mix and score separately for drawings, scans, handwriting, native PDFs, office conversions, and image regions.
3. Reconcile the seven-page curated package, full production run, synthetic evaluation, and strict-IoU render conventions with Mercor.
4. Confirm all typed marks and face-box support in the production build.
5. Measure p50/p95/p99 latency, sustained throughput, queueing, maximum file size/pages, retries, failure rates, and total cost on Mercor's deployment.
6. Document GPU and CPU requirements, cloud/provider permissions, model-call egress, license telemetry, optional offline reporting, SSO/SCIM scope, and support access.
7. Assign customer deployment owner and Reducto implementation owner; obtain explicit acceptance and production-launch evidence.

## Technical artifact directory

- [Customer output viewer](https://mercor-parse-external.reducto.ai/#/)
- [Synthetic citation benchmark](https://mercor-citation-bench-external.reducto.ai/)
- [Internal anonymization demo](https://doc-anonymize-internal.reducto.ai/)
- [Construction optimization examples](https://apps.reducto.ai/internal/mercor-pi-autoresearch-v2/#run=dpi144&page=construction-42-p1)
- [Typed figure PR 15023](https://github.com/reductoai/api/pull/15023)
- [OCR tool PR 14744](https://github.com/reductoai/api/pull/14744)
- [Classifier PR 15238](https://github.com/reductoai/api/pull/15238)
- [DeepSeek harness PR 15283](https://github.com/reductoai/api/pull/15283)

These links were discovered in source records; live application contents and current PR deployment states were not independently inspected. Large result/code ZIPs were cataloged through message metadata rather than downloaded wholesale.
