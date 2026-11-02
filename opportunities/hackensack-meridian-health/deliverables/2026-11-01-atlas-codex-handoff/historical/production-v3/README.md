# Physician-order workflow v3

Workflow: https://workflows.reducto.ai/workflows/clinical-protocol-physician-order

Orders and Review view: https://workflows.reducto.ai/workflows/clinical-protocol-physician-order?tab=spreadsheet&view=49fad749-1f1c-47df-87fe-66aa6ea9db42

## Scope

This is a strengthened **review-draft workflow**, not a validated clinical ordering system. Its first supported profile remains BG-C0979-101 protocol v2.0, Phase 1a monotherapy, Q3W, Cycle 1 Day 1. The 77-topic checklist is retained. Other studies/visits are held for configuration; they must not inherit this profile's facts.

The row supplies the protocol. The blank Word template supplies layout, not hospital policies or evidence of clinical instructions. Hospital instructions, lab mappings, manuals, and study-team clarifications remain missing until actually supplied and reviewed.

## Processing

1. Source → Classify → Route Clinical Protocols.
2. Deep Extract with citations: 20 top-level fields and all 77 coverage topics. New explicit cycle-length/day values, dosing-weight rules, and follow-up schedules; stronger descriptions for durations, conditions, imaging branches, evidence and ID links.
3. Check Extraction and Prepare Order: deterministic flattening of extracted instructions and nested rules into a manifest; preserves clinical sections, drug administration, supportive treatment, toxicity references and timing events. Also produces profile status and review notes.
4. Validate and Build Draft Sections: checks profile, coverage count/links, IDs, required drug fields, numeric infusion/observation structure, event links and review-draft status. Builds the section text supplied to Edit.
5. Draft Generation Gate: structurally invalid extraction goes to Resolve Extraction Issues. The remediation branch does not join the document-generation or approval paths. Supported partial drafts may be generated with unresolved source/customer gaps visibly retained.
6. Edit: replaces template placeholders using complete prepared section text; preserves blank patient fields; requires a draft label and unresolved-items appendix.
7. Read Back Generated Order: extracts the actual edited document's visible text, draft label, appendix, protocol number and remaining placeholders.
8. Audit Generated Order Content: independent model comparison against each expected instruction, with actual document quotations and explicit missing/changed/unverifiable findings. Also checks unsupported additions and invented patient entries.
9. Order Quality Status: deterministic checks of audit coverage/uniqueness, quotations against read-back text, protocol identity, placeholders and review requirements. Failure routes to Correct Generated Order.
10. A faithful document with unresolved inputs routes to Resolve Customer Inputs. A document with no unresolved inputs goes to Approve Physician Order Draft. Only the review's approved branch writes Human-approved draft and the associated file reference.

There is no automatic clinical approval, patient-dose selection, signing, external delivery, or export.

## Where to find results

Use **Orders and Review** in the spreadsheet. It shows Edited File, unresolved topic count, review notes, blocking issues, order status, content discrepancies and approval status. An empty Edited File after a blocked run means generation was deliberately stopped. It does not mean there are no clinical requirements.

Workflow execution completion and document quality are separate. Use the content/review fields rather than the engine's completed state as evidence of document readiness.

## Resolving issues

- For extraction failures: inspect blocking issues, correct the extraction/source configuration or review the actual extracted fields, stop the pending run if Atlas requires it, then rerun from Extract or the earliest changed node. Do not treat approval of a remediation queue as final order approval.
- For document differences: inspect content discrepancies and the edited file, correct the rendering setup, then rerun from Edit and repeat read-back/audit.
- For missing hospital inputs: obtain customer-approved reusable instructions and clarify conflicts. The current pipeline does not automatically ingest or approve a separate hospital-policy source.
- Customer must designate the clinical reviewers. Review nodes use manual assignment; no reviewer identity was invented or notified.
- New protocol profiles need reviewed field/coverage applicability, target arm/regimen/visit selection and acceptance examples. Changing a label alone does not support a new study.

## Validation boundaries

- Atlas validates graph structure and formula compilation; this is not clinical validation.
- The live deterministic formulas enforce selected completeness and linkage checks. They do not execute every rule of the standalone strict JSON Schema or the older Python validator.
- The read-back and content audit use models and can make errors. Final customer review and a representative acceptance dataset are still required.
- The standalone `physician-order.schema.v3.json` passes JSON Schema meta-validation. `validate_saved_extraction.py` normalizes Atlas scalar wrappers and checks a saved extraction locally; it does not certify source correctness or run automatically in Atlas.
- `test_workflow_checks.mjs` exercises the baseline failure and synthetic missing/changed/duplicate/unsupported/placeholder cases. Synthetic passing text validates formula logic, not actual model behavior.
- `before-extract.json`, `before-edit.json`, and `before-values.json` preserve the prior configuration/results. Additional before/after artifacts are local audit snapshots, not an installed permanent archival integration for future runs.

## Customer decisions still required

Hospital instructions to reuse, authority when source documents conflict, local lab-panel mappings, ambiguous ECG timing/PK-vitals sequence/local grid intervals, designated reviewers, supported future study/visit profiles, and acceptance criteria for customer-approved expected orders.

## Files

- `extract-fields-v3.json`: Atlas field configuration, preserving original column IDs.
- `physician-order.schema.v3.json`: independent strict schema.
- `extraction-instructions-v3.md`, `edit-instructions-v3.md`: prompts.
- `prepare-formulas.json`, `build-formulas.json`, `quality-formulas.json`: deterministic runtime checks and section preparation.
- `formula-test-results.json`, `baseline-live-gate-result.json`: regression evidence.
- `build_v3.py`, `build_formulas.py`: reproducible local generators.
