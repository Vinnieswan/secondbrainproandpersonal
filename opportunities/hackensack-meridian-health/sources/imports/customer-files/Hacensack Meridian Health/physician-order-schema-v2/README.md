# Physician-order extraction contract v2

This package fixes silent completeness gaps in the previous schema for **BG-C0979-101 protocol v2.0, Phase 1a monotherapy, Q3W, Cycle 1 Day 1**. It is a new version; the original schema and extraction have been preserved.

**Use these together:**

1. `physician-order.schema.json` — the new extraction schema.
2. `extraction-instructions.md` — the extraction instructions, including full coverage and evidence rules.
3. `example-request-context.json` — edit to match the documents actually submitted. The protocol and hospital example must both reach the extraction run; listing a filename is not uploading it.
4. `validate_extraction.py` — run on the downloaded result before treating it as complete.

The schema alone cannot guarantee a complete or accurate extraction. This package requires each expected item to be sourced or explicitly unresolved, then independently checks those coverage claims. Fabricated or semantically wrong content can still pass structural checks, so clinical/source review remains required.

**What changed**

| Previous behavior | v2 behavior |
|---|---|
| An empty section could silently pass. | All 77 named coverage topics must report extracted, unresolved or source-conflict status. |
| A generic chemistry/coagulation label could pass. | Typed analytes and required panel components are checked, including direct bilirubin and PT/PTT-or-aPTT/INR. |
| A statement of completeness was hard to audit. | Each coverage entry links actual record IDs; the validator checks category, backlinks and expected source origin. |
| Conditions were often left empty. | Conditional records require predicates and population information. |
| Timing could have a wrong anchor or unit while looking plausible. | The validator checks selected-visit PK/vitals/ECG timing against the reviewed profile, including unit conversion and future-day relevance. |
| Template absence could be claimed despite a caller manifest. | The source inventory is compared with the independent actual-input manifest. |
| Known clinical/source ambiguities could disappear. | Three explicit review questions must remain unresolved or be supported by the required supplied evidence. |

The detailed topic expectations and source navigation anchors are in `coverage-policy.json`. They were derived from the supplied protocol and comparison order, not a generic medical-order checklist. The schema and validator are intentionally locked to this source version and visit. They are **not** suitable for another protocol, arm or cycle without a new reviewed policy.

**Breaking changes**

There are four new root fields: `profile_id`, `source_inventory`, `coverage` and `review_questions`. Content records have `coverage_keys`; gaps, guidance references and sequence rules now have IDs. Lab analytes are structured objects rather than strings. Evidence includes `evidence_type`; safety actions have `action_type`; timing distinguishes interval `duration` from timepoint `offset`. Existing renderers must account for these changes. `build_schema.py` reproduces the schema/policy/context from the preserved `legacy-schema.json` and the reviewed profile; edit a copy of the example context for real runs because rebuilding regenerates the example.

**Run validation**

From this package directory, install the validator dependencies in a virtual environment:

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python validate_extraction.py /path/to/new-extract.json \
  --context /path/to/actual-request-context.json \
  --verify-source-text \
  --report /path/to/completeness-report.json
```

The validator accepts the supplied Reducto-style envelope and citation wrappers, a plain extracted object, or a single-object SDK result list. It does not modify the extraction. It rejects multiple result objects because this contract describes one selected visit.

`--verify-source-text` reads local PDFs identified in the caller context, verifies page counts and checks exact-quote text on cited pages. It does not prove the truth of a paraphrase or a table interpretation. PDF text order can make a valid quote fail; review such failures visually. Local source paths and page counts in the example context are specific to this Mac and must be updated if files move or change.

| Exit code | Meaning |
|---|---|
| `0` | Eligible to generate a **review draft**, with no declared gaps or detected contract violations. Not clinical approval. |
| `1` | Structurally valid output, but unresolved content, review questions or semantic violations block completeness. |
| `2` | Schema-invalid output, malformed input, or validation could not finish. |

Treat anything other than exit `0` as blocked for a complete order. A flagged diagnostic draft can still be useful for review, but no renderer is implemented here. Even exit `0` requires review of clinical content, patient context and source interpretation before use.

With the current inputs, missing pharmacy/laboratory manuals and the two study-team clarification questions are expected to remain unresolved. This is deliberate: the extractor must expose missing evidence instead of fabricating it. Patient-specific fields intentionally reserved for the separate visit workflow are not requirements to invent data.

**Reducto integration status**

Reducto's [Extract documentation](https://docs.reducto.ai/sdk/python/extract) documents schema input, a system prompt, multiple input references, and citation-wrapped results. Use the schema plus these instructions and actual request context in the extraction configuration, with both source documents available. The instructions must be sent to the extraction run; saving them beside the JSON file is insufficient.

The strict schema uses Draft 2020-12 `$defs`/`$ref`, `allOf`, `if`/`then`, `contains` and related validation keywords. The cited documentation does not establish support or enforcement of every such keyword in the service or Studio importer. **This package has been validated locally, not submitted to a live Reducto extraction.** Do not assume provider-side validation replaces the local gate. If the importer rejects advanced constraints, preserve this strict schema for local validation and create a provider-compatible projection of the same output fields; do not remove requirements from the local gate.

The larger, explicit output may increase extraction work. No live run, upload or credit-consuming action was performed.

**Validation evidence**

`test_validation.py` includes synthetic contract tests for honest unresolved output, missing coverage, empty/partial lab panels, broken links, wrong categories, incorrect table metadata, false template inventory, duplicate IDs, swapped timing anchors and hour/minute errors. Test fixtures are not clinical extraction results.

`previous-output-validation.json` records the old extraction against v2. It is blocked; many reported schema errors are caused by intentional format changes. That count is **not** a count of clinical omissions. Targeted tests separately confirm that missing analytes and falsely claimed coverage fail after using the v2 format. All 25 local tests passed, including an actual-source quote check and synthetic success/blocked cases. No synthetic test output is an approved clinical extraction.

```sh
.venv/bin/python -m unittest -v test_validation
```

The original extraction review remains available at `/Users/vinniesfolder/Downloads/physician-order-extraction-review/review.md`.
