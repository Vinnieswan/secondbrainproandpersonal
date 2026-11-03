# Reducto grounding for Blue Cross NC

Retrieved 2026-11-03T16:52:50Z. Internal sales research. Product capabilities below come from current official documentation; account applications remain hypotheses until validated.

## Capability mapping

| Blue Cross NC need | Supported Reducto capability | Proposed use and limit | Source |
| --- | --- | --- | --- |
| Handwriting, poor scans and difficult tables in medical records | Parse reconstructs layout and table structure, handles handwriting and scans, and returns page-positioned blocks with confidence | Compare critical-field recall and row association on representative samples; product support is not evidence of success on this account | [Parse](https://reducto.ai/parse) |
| Named medical-record fields for downstream systems | Extract returns schema-defined JSON with source citations | Agree the schema, patient/encounter association, missing-value rules and review thresholds before measurement | [Extract](https://reducto.ai/extract) |
| Long arrays or multi-page tables | Deep Extract checks output against source and re-extracts in a verification loop | Evaluate completeness of repeating clinical rows across long packets; no guaranteed Blue Cross NC accuracy or latency | [Extract](https://reducto.ai/extract) |
| Mixed packets | Classify routes document types; Split separates logical sections | Use to distinguish record components before extraction; classification taxonomy needs the actual workflow owner | [API overview](https://docs.reducto.ai/overview) |
| Repeated processing | Pipelines chain steps into a reusable single-call workflow deployed from Studio | Integration destination, operational approval and data handling remain account-specific | [API overview](https://docs.reducto.ai/overview) |

The official Parse, Extract and overview pages describe APIs and Studio. They do not establish an Atlas feature contract. [Current API overview](https://docs.reducto.ai/overview).

## API versus Atlas

**API: verified current functionality.** Developer-facing Classify, Parse, Extract, Split, Edit and Pipelines are documented. For this account, Parse/Extract plus citations is the initial technical evaluation; Classify/Split become relevant if samples contain heterogeneous sub-documents.

**Atlas: conditional workflow hypothesis.** No accessible current public Atlas product documentation was found; `https://www.reducto.ai/atlas` was inaccessible. An August 27, 2026 internal Slack example describes a mortgage workflow combining document extraction, cross-document checks, missing-document flags and a human review queue. This was a seller-described example with follow-up redirected to atlas-feedback, not a verified run or a generally available API promise. Use it only to frame a proposed clinical-evidence review workflow after product and workflow-owner validation. Do not assume Atlas includes every API feature, a production headless SDK or autonomous medical decisions. [Internal Atlas example](https://reductoai.slack.com/archives/C0B4UNJ96KG/p1787869094930649).

## Customer analogues

Source of truth: live [Customer Analysis Sheet](https://docs.google.com/spreadsheets/d/1bjMuf_xCi4sFBL_T1aTYECqlYCsX93arnh8-dHOVbWM/edit), retrieved 2026-11-03T16:52:50Z; workbook modified February 23, 2026. The complete readable fetch contains 49 canonical customer rows plus aggregate views. These rows are private internal sales evidence.

| Rank | Analogue | Why it fits | Sheet-listed end-customer profile | Scope and proof limit |
| --- | --- | --- | --- | --- |
| 1 | Anterior | Closest payer workflow: clinical records for prior authorization and utilization review, including medical shorthand, lab ranges and nonstandard EHR exports | Blue Cross plans, hospital systems, utilization management companies and health-plan administrators | The profile does not establish that Blue Cross NC uses Anterior or Reducto. Public Reducto case study supports the clinical-record relationship. |
| 2 | EvolutionIQ | Closest long-record pattern: claim files with hundreds of pages of medical evidence and inconsistent provider notes | Sedgwick, CNA, Principal Financial Group, New York Life, Guardian, The Standard and other disability/workers' compensation carriers | Different insurance lines; workflow complexity is the analogy, not an equivalent claims process or proven outcome for Blue Cross NC. |
| 3 | Medallion | Adjacent provider credentialing: licenses, certifications and verification documents in varied layouts | Health systems, telehealth platforms, staffing agencies and payer networks | Credentialing expansion only; Blue Cross NC already uses Verifiable for primary-source verification, so establish scope and incumbent boundaries. |

The June 5, 2025 [Anterior case study](https://reducto.ai/blog/anterior-case-study) reports 20,000+ clinical documents processed and 99.24% extraction accuracy in its described testing. Treat those as case-study results under Anterior's conditions. Use a prospect-specific evaluation to determine accuracy, completeness and review effort at Blue Cross NC. No percentage is a forecast for this account.

## Competitive comparison

No specific OCR/document-AI incumbent is confirmed in the account evidence reviewed. Care Affiliate, Blue e and Verifiable name workflow systems, not the extraction vendor to displace. Ask which parser, model or manual process currently handles the hard records, then compare both approaches on the same sample set and schema. Score clinically relevant omissions, patient/encounter association, table row reconstruction, source traceability, reviewer time and total processing cost.

Do not treat standard schema validation as evidence that every field is correct. A number can have the right type while being attached to the wrong patient, row or time period. Keep extraction and evidence preparation separate from the customer's authorized clinical/coverage decision.

## Companion fit assessment

**Classification: INTERNAL. Data quality: SPECIFIC for document difficulty; incomplete for throughput, stack and buying process.**

| ICP signal | Evidence status | Score | Basis |
| --- | --- | --- | --- |
| AI/ML on documents | Inferred | 10/20 | Seller reports a live extraction evaluation; this does not prove deployed document-reading AI. [CRM notes](https://reducto.my.salesforce.com/00Tan00001X8HJlEAN) |
| Complex documents | Observed, seller-reported | 13/13 | Handwriting, difficult tables, scans and PDFs, with records up to 500 pages. This is seller-recorded discovery, not a direct sample benchmark. [CRM notes](https://reducto.my.salesforce.com/00Tan00001X8HJlEAN) |
| Accuracy requirements | Inferred | 7/13 | Medical evidence is consequential, but no named field threshold or error cost is qualified. |
| High document volume | Inferred | 7/13 | Enterprise payer scope and long packets imply potential recurring load; packet length does not establish annual throughput. |
| General AI/ML usage | Observed | 10/10 | Company describes “using machine learning tools” for claims/clinical-data care management. February 4, 2025, outside current news window. [Company article](https://www.bcbsnc.com/blog/expert-takes/transforming-health-care/machine-learning-improve-health-lower-costs) |
| Compliance/audit | Observed | 6/6 | Privacy notice effective October 1, 2025 names HIPAA, PHI protections and business-associate duties. [Notice](https://www.bcbsnc.com/policies-best-practices/notice-privacy-practices) |

**Substantive fit: 53/75, HIGH. Timing under the skill's public AI-event rubric: LOW. Overall: WARM.** No qualifying public AI launch, AI partnership or AI leadership hire was established in the last six months. The October 26, 2026 planned interoperability API bulletin is a relevant workflow trigger, but it is not proof of a new document-AI feature. The existing sales engagement justifies prompt discovery separately from this conservative public timing score. [API bulletin](https://www.bcbsnc.com/providers/provider-news/2026/new-interoperability-and-prior-authorization-apis).

## Source coverage

| Source | Status | Coverage |
| --- | --- | --- |
| Live Customer Analysis Sheet | Used | Google Drive readable fetch; all 49 canonical rows plus aggregate tabs preserved as text projection. Not native XLSX bytes. Selected rows and provenance saved separately. |
| Official API overview | Used | Current overview opened; capabilities and integration modes reviewed. |
| Official Parse and Extract pages | Used | Current public product pages opened; handwriting/table support, structured fields, citations and Deep Extract reviewed. |
| Public Atlas documentation | Unavailable | Atlas URL inaccessible; targeted official-domain search returned no current documentation. |
| Internal Atlas example | Used, limited | Read parent and all three replies from the August 27 thread; seller description, no runtime verification. |
| Public Anterior case study | Used | June 5, 2025 account story; current accessible page opened. No Blue Cross NC customer inference. |
| BCBS NC AI/governance/privacy | Used | February 4 and August 16, 2025 articles, and current notice effective October 1, 2025 opened. |

