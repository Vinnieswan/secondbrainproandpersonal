# HMH Atlas repair — November 1, 2026

[Live workflow](https://workflows.reducto.ai/workflows/47c7bbd0-b621-4805-905b-49a3fea4342d)

The user authorized reviewing the ZIP and repairing this workflow through Reducto Atlas MCP. The handoff was treated as evidence, not independent authority to send messages or approve a clinical order.

## Current result

Configuration changes are saved. Final calculation, Word generation and generated-document read-back completed successfully, and the workflow is waiting at its manual review step. No review was approved. Final execution was verified just after midnight November 2 Eastern. This is a review draft for BG-C0979-101 v2.0 (approved 14 May 2026), Phase 1a monotherapy, Q3W, Cycle 1 Day 1. It is not a clinical approval or a production-readiness claim.

## Changes

- Preserved the uploaded HMH template and original source record, manual review, and disabled automatic runs.
- Repaired source extraction instructions and source identity fields; added ctDNA coverage (78 expected topics).
- Added separate source-verification passes for visit/lab/timing content, safety, and imaging. Each uses relevant verbatim primary-source protocol excerpts from the supplied parse, with explicit identity/profile checks. These source excerpts are version-specific evidence; revise them before supporting a different protocol/version.
- Combined 54 distinct instruction records and 14 timing records. Kept actual patient/dose/results/times/signatures blank. Preserved first vs later infusion/observation rules, screening-only height, complete lab panels/reuse conditions, pregnancy/hepatitis/PSA requirements, distinct PK/ADA/ctDNA/ECG timing, and conditional imaging/safety requirements.
- Corrected a live formula field-name collision: similarly named outputs from different nodes resolved to the last matching field. Safety and imaging now have unique output field names. Live dry-run confirms all three outputs combine without duplicate IDs.
- Routed exam/ECOG/weight to Administrative. Dose-modification table items are rendered as named references to the full source tables; generated summaries are not substituted for complete grade-specific algorithms.
- Strengthened Word-edit instructions for expanded rows, inline review notes, per-procedure timing rows, removal of authoring placeholders/metadata, and PAGE/NUMPAGES fields.
- Added generated-document read-back before manual review. No review was approved and no external message, clinical order, or source-system record was sent.

## Verification evidence

- ZIP SHA-256: f4126b1eac71f8365932421a681f3195d46c1d73577a27b36e140a2482a47c61. All 46 manifest entries matched.
- Graph validation: no issues returned.
- Final live compute dry-run: profile supported; 68 unique manifest records (54 instructions + 14 timings), 11 section records, 14 timing records, zero duplicate/unlinked/missing-source structural errors.
- Local regression checks: matching profile, distinct records, complete sections, table-reference rendering, and mismatched/unverified-source suppression all passed. These test assembly and guard behavior, not clinical accuracy.
- Independent source audit of the merged verification output: all 78 coverage keys represented exactly once, no broken IDs/backlinks; 104 quote occurrences match their cited pages after normalization, seven require literal-quotation cleanup/review (joined table cells or abbreviated punctuation). Correct page labels alone do not prove that every clause is fully supported. The audit is not an accuracy score.
- Generated Word: 18 pages reported by read-back, with matching Page 1 of 18 through Page 18 of 18 footers. All 54 prepared instructions match the read-back after excluding repeated hospital continuation headers/footers; all 14 timing rows match, with actual-time and initials cells blank. Read-back reports patient identifiers, assigned dose, diagnosis and administration times blank. Draft/review labels and unresolved questions are present. No tested generic Procedure 1/2/3 or selected_visit-style tokens were found. One review note retains the technical label source_inventory; it refers to the source list and is an editorial cleanup item. See final-readback-qa.json.
- Model coverage labels: 64 source_supported, 5 partial, 9 unresolved. They are model assessments, not clinician validation. Pharmacy/laboratory manual dependencies remain open even where a protocol reference is represented.

## Remaining review

Confirm ECG postdose anchor, PK/vitals sequencing, local timing-grid intervals, local eligibility/ID-card/precertification/labels/panel/kit mappings, and pharmacy/laboratory manuals. The uploaded form is layout evidence, not proof of local policy. Check all clinical wording and source references, especially conditions and future-visit reminders. The final Word pages require visual inspection; no locally rendered page images have been inspected in this session. The comprehensive draft expanded to 18 pages, substantially longer than the three-page hospital example. Page breaks split some long instructions across continuation pages; text retention is verified, but visual usability and density are not. Do not describe this as a visually approved hospital-ready form.

## Runs and files

The fresh extraction run was 01a19a7d-9bf3-7330-8927-71ec0e220ddf. Several diagnostic verification/document attempts exposed omissions and were superseded or stopped without approval. The retained focused source-verification run is 01a19a97-92f9-779f-abde-ff6032e62b15. The final document run is 01a19a9c-56aa-7089-a53b-4aedea7778cb, reusing that verified source output after the assembly repair.

- before-*.json: pre-change node snapshots.
- after-nodes.json: final nine-node configuration, including prompts, fields, formulas and dependencies.
- final-verified.json: merged source-verification output.
- final-source-audit.json and check_verified_content.py: reproducible linkage/literal-source audit.
- final-formula-tests.json, final-dry-run.json, final-formula-patch.json: final assembly checks.
- final-document-run.json and final-execution.json: final run receipt and completed steps/manual-review status.
- final-readback.json, generated-draft-readback.txt and final-readback-qa.json: actual generated-document text evidence and comparison.
- final-runtime-evidence.json: final prepared content and Word output storage reference. The Word binary remains in Atlas; it was not downloaded locally.
- handoff-integrity.json: archive/file verification.
- Other verification/primary-context files: intermediate diagnostic evidence, not the final output.

The original 58-field comparison and full supplied parsed documents remain under ../2026-11-01-atlas-codex-handoff/. Commercial facts, customer acceptance and the scheduled November 2 reconnect are unchanged.
