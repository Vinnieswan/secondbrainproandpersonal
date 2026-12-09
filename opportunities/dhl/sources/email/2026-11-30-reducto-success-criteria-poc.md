# DHL Supply Chain: "Reducto Success Criteria - POC.docx" (full text)

- **Provider:** Gmail attachment, saved locally by Vinnie and copied into the repo
- **Source:** attachment "Reducto Success Criteria - POC.docx" on [Filipe Franco's November 30, 2026 email](https://mail.google.com/mail/u/0/#all/1a22cd1674295399) (thread record: [2026-11-30-filipe-evaluation-thread.json](2026-11-30-filipe-evaluation-thread.json))
- **Author:** DHL Supply Chain (Filipe Franco). Buyer-authored draft criteria, not agreed by Reducto and not a signed acceptance plan.
- **Event time:** 2026-11-30 (email). **Retrieved:** 2026-12-08, from `~/Downloads/Reducto Success Criteria - POC.docx` (two identical copies there).
- **Original file:** [2026-11-30-reducto-success-criteria-poc.docx](2026-11-30-reducto-success-criteria-poc.docx), 19,245 bytes, SHA-256 starting 16ee00e7d2b96ff7
- **Coverage:** full text, transcribed from the docx below. Formatting notes: no color highlighting; the "POC gates" section and most Critical measures are in bold in the original.

---

## Reducto Proof-of-Concept Success criteria

| # | Capability | Success criterion | Proposed measure / target | Priority |
|---|---|---|---|---|
| 1 | Intelligent Parsing | Preserve document structure including text, tables, key-values, reading order, handwriting/barcodes and layout relationships | ≥95% structural accuracy; critical tables ≥98% row/column fidelity | Critical |
| 2 | Dynamic Classification | Classify document type during the processing pipeline without a separately trained classification model | ≥95% known classes; ≥90% unseen layouts; 0 critical misclassifications | Critical |
| 3 | Unknown Classification | Recognize documents outside the configured taxonomy instead of forcing them into an existing class | ≥95% correct Unknown/Other handling | High |
| 4 | Document Splitting | Detect boundaries and correctly split mixed multi-document packs using semantic instructions rather than template-specific rules | ≥98% correct split boundaries on holdout set | Critical |
| 5 | Zero/Few-Shot Extraction | Extract defined header/table fields without traditional document-model training | ≥98% critical fields; ≥95% other fields; 0 fabricated critical values | Critical |
| 6 | Unseen-Document Generalization | Maintain classification, splitting and extraction quality on layouts/customers/countries not used during configuration | ≥90% accuracy against a blind holdout dataset | Critical |
| 7 | Pipeline Modularity | Parse, Split and Extract can be called together or independently, with previous outputs reusable downstream | Demonstrate Parse → Split → Extract and independent primitive execution | High |
| 8 | Traceability & Recovery | Maintain correlation from source document through every stage and recover from the failed stage only | Failed Extract can be retried without repeating Parse/Split | Critical |
| 9 | Confidence & Grounding | Provide usable confidence plus source/page/location evidence for extracted values | Confidence correlates with observed accuracy; critical fields traceable to source | High |
| 10 | Evaluation & Regression | Support Golden Set, development set and blind holdout evaluations and regression testing after pipeline/model changes | Repeatable evaluation with measurable pass/fail results | Critical |
| 11 | API & Integration | Support production integration with clear job correlation and error handling | Validate sync, async, polling/webhook, retry and structured JSON output | High |
| 12 | Processing Performance | Meet operational processing requirements for warehouse/WMS use cases | P95 ≤30 sec end-to-end for agreed operational document set | Critical |
| 13 | Human Validation / HITL | Route low-confidence/exception documents to human validation and return corrected results downstream | End-to-end exception workflow demonstrated; EU residency required for production | Medium / Gap |
| 14 | Governance & Self-Service | Allow Global to govern enterprise pipelines while enabling controlled regional/local pipeline development | RBAC, ownership, versioning, promotion, rollback and usage/cost attribution demonstrated | High |
| 15 | Cost Efficiency | Demonstrate economic advantage at realistic DHL volumes | Cost per successfully processed document, including Parse + Split + Extract + retries | High |
| 16 | Cost Management | Simplified cost management and cost routing based on pipeline parameters or teams | Cost allocation easy to maintain for the wide organization | High |

## POC gates

Regardless of the overall score, these are mandatory pass/fail conditions:

- 0 fabricated critical business values
- ≥98% accuracy for critical business fields
- ≥98% document split-boundary accuracy
- ≥95% classification accuracy
- ≥90% performance on blind/unseen layouts
- Stage-level traceability and recovery demonstrated
- P95 ≤30 seconds for the WMS/warehouse scenario
- Production capabilities clearly separated from roadmap features
- EU data residency for any production processing involving DHL EU data
