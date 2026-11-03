# Physician-order extraction schema

This package defines the structured content needed to populate the supplied three-page HMH order form from a clinical-study protocol. It is configured for BG-C0979, Phase 1a monotherapy, Q3W, Cycle 1 Day 1, and can be reused for another selected visit.

## Files

- `physician-order.schema.json`: JSON Schema Draft 2020-12 with 16 top-level fields. This is the extraction output schema.
- `extraction-instructions.md`: Instructions to use alongside the schema, including source rules, page mapping, timing normalization and semantic review checks.
- `example-request-context.json`: Caller inputs selecting this study visit and identifying the source documents. This is not extracted output.
- `build_schema.py`: Rebuilds the schema and example context, if field descriptions need updating.

## What it extracts

| Output field | Form content |
|---|---|
| study | Sponsor, study title/number, protocol version/date, drugs |
| order_context | Selected phase, arm, regimen, cycle and day |
| administrative_requirements | Medication review, eligibility, IRT and supported tasks |
| clinical_assessments | Physical exam, ECOG, vitals and weight |
| safety_and_adverse_event_rules | Event reporting, specific events of interest, ECG triggers and responses |
| supportive_treatment_recommendations | Source-supported supportive medication recommendations |
| procedures_and_imaging | ECG, echo, eyes, tumor/bone/brain imaging with conditions and schedules |
| laboratory_tests | Panels, individual analytes, specimens, pregnancy/PSA/hepatitis conditions, reuse rules |
| research_sample_requirements | PK/ADA sampling, toxicity-triggered samples, collection requirements |
| drug_administration | Drug, route, cycle/dose days, dose basis/options, infusion and observation rules |
| dose_modification_and_safety_references | Table/section pointers printed on the form |
| timed_procedure_events | One ECG/PK/ADA/vitals procedure at one defined timepoint |
| procedure_sequence_rules | Source-supported ordering and proximity of procedures |
| template_or_local_requirements | Supplied local workflow content with its own provenance |
| unresolved_fields | Missing documents, unsupported local details, ambiguity, conflicts and missing inputs |
| draft_status | Always requires_human_review |

## How to use it

1. Provide parsed protocol content with page information and, when available, the pharmacy manual. Provide the sample order as a labeled template/comparison source.
2. Set the target phase, arm, regimen, cycle and day in the request context.
3. Supply the schema and extraction instructions to the extraction step.
4. Review source citations, conditions and unresolved fields; merge accepted values into the existing hospital template.
5. Add actual patient and visit information through a separate workflow.

This is a portable JSON Schema, not a deployed Reducto workflow. No live extractor has been run against it. The schema uses `$defs` and `$ref`; an extraction service with a restricted JSON Schema subset may require these to be expanded or other adaptation. No claim of Studio import compatibility is made without testing it there.

The current source pair allows mapping many fields but does not supply every local workflow rule or the pharmacy manual. The schema preserves those gaps rather than guessing. It also preserves differences between the protocol and the sample order for review.
