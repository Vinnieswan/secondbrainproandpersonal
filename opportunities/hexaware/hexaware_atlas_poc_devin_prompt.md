# Build a Reducto Atlas POC for Hexaware Mortgage Loan File QC

## Inputs

Use the following customer-provided files:

1. `Business Rules.xlsx`
2. `Sample_doc.pdf`
3. The supplied Reducto spreadsheet parse JSON, if useful for ingesting the rule catalog

## Objective

Build an end-to-end Reducto Atlas proof of concept for mortgage loan-file quality control and underwriting support. The workflow must:

- Classify and split a mixed loan package.
- Extract structured facts with field-level citations and confidence.
- Normalize and reconcile facts across documents.
- Evaluate applicable customer-provided business rules.
- Route failures, uncertainty, missing documents, and missing evidence to human review.

This is a loan-file audit and underwriting-support workflow. It must not independently approve or deny credit.

## Source rule catalog

The workbook contains 101 business-rule rows:

- 92 active-category rows.
- 9 rows categorized as `Deactivated`.
- One duplicated active appraisal rule: “The zoning compliance section of the appraisal is complete.”
- 91 unique active rules after excluding deactivated rows and deduplicating the repeated rule.

Requirements:

- Exclude `Deactivated` rules by default.
- Deduplicate exact duplicates while preserving their original spreadsheet row references.
- Do not implement the catalog as 101 hard-coded workflow branches.
- Convert the spreadsheet into a configurable, reusable rule catalog.
- Preserve the original rule wording for auditability.

Represent each rule with:

- `rule_id`
- `source_row`
- `category`
- `original_rule_text`
- `active`
- `required_document_types`
- `required_fields`
- `applicability_conditions`
- `evaluation_method`
- `dependencies`
- `severity`
- `human_review_behavior`

## Sample-document expectations

`Sample_doc.pdf` contains eight pages representing seven logical documents:

1. A degraded employment-verification document.
2. A residential rental agreement.
3. A cleaner employment-verification variant.
4. A W-2.
5. A two-page 4506-T.
6. A letter of explanation concerning a deposit.
7. A pay stub.

The workflow must:

1. Classify every page.
2. Determine document boundaries.
3. Produce seven logical documents from the eight pages.
4. Keep both pages of the 4506-T together.
5. Recognize the two employment-verification documents as the same class despite different layouts and scan quality.
6. Extract facts with page- and field-level citations and confidence.
7. Avoid merging people merely because their names are similar.
8. Surface cross-document identity, address, employer, income, and date inconsistencies.
9. Route low-confidence or ambiguous results to review.

Supported POC document classes:

- Employment Verification
- Rental Agreement
- W-2
- 4506-T
- Letter of Explanation
- Pay Stub
- Other/Unknown

## Normalized fact model

Create a canonical fact registry while retaining every original extracted value and citation.

### Borrower

- Full name
- Name components
- SSN or last four digits
- Date of birth
- Current address
- Previous address

### Employment

- Employer
- Employer address
- Job title
- Employment status
- Hire date
- Salary
- Year-to-date income
- Pay frequency
- Verification date
- Verifier
- Signature presence

### Loan/file

- Loan or customer-file identifier
- Subject-property address
- Relevant document dates
- Document signers
- Signature dates

### Deposit explanation

- Deposit amount
- Deposit date
- Account reference
- Source of funds
- Whether repayment is expected
- Referenced supporting documents

## Rule-result model

Every rule evaluation must return:

- `rule_id`
- `category`
- `applicability`: `APPLICABLE`, `NOT_APPLICABLE`, or `UNKNOWN`
- `status`: `PASS`, `FAIL`, `NEEDS_REVIEW`, or `NOT_EVALUATED`
- Extracted facts used
- Source documents
- Page/field citations
- Confidence
- Plain-English explanation
- Missing dependencies
- Recommended review action

Rules lacking the required source documents or policy dependencies must return `NOT_EVALUATED`; they must not produce a false failure.

## Representative POC rules

Implement a subset that the eight-page sample can meaningfully exercise:

1. Classify and preserve both employment-verification variants.
2. Verify that written employment verification is complete, signed, and dated.
3. Compare employment information against the W-2 and pay stub.
4. Determine whether income documentation is recent and internally consistent.
5. Detect conflicting borrower names, addresses, employers, income values, or dates.
6. Check signature and date presence on applicable forms.
7. Extract checkbox selections from the 4506-T.
8. Keep the two-page 4506-T as one document.
9. Identify and extract the large-deposit explanation.
10. Detect that a referenced gift letter or supporting document is missing.
11. Route degraded or low-confidence fields to human review.
12. Route documents that appear to belong to different borrowers to review instead of silently combining them.

Do not activate the 4506-C rule from the `Deactivated` category. The sample contains a 4506-T, while the workbook’s related 4506-C rule is deactivated.

## Implementation tiers

### Tier 1 — implement in the POC

- Document presence
- Field completeness
- Signature/date presence
- Cross-document equality and conflict detection
- Date-window calculations where the threshold is explicitly supplied
- Missing referenced evidence

### Tier 2 — implement when the necessary inputs and thresholds are present

- Debt-to-income ratio
- Loan-to-value and combined loan-to-value
- Loan-term validation
- Credit-score thresholds
- Coverage and reserve calculations

### Tier 3 — return `NEEDS_REVIEW` or `NOT_EVALUATED` until policy data is supplied

- “Meets agency guidelines”
- “Acceptable source”
- “Correct form”
- “Sufficient coverage”
- “All red flags addressed”
- Subjective appraisal or underwriting conclusions

Do not invent policy thresholds, underwriting guidelines, or external-system results.

## External integrations to model but not fabricate

- NMLS verification
- OFAC or external fraud checks
- Agency and product eligibility tables
- Automated Underwriting System data

Where an external integration is unavailable, return `NOT_EVALUATED` with the missing dependency identified.

## Final output

Produce:

- Bundle-level summary
- Document inventory with document types and page ranges
- Normalized fact registry
- Conflicts table
- Rule results grouped by category
- Counts by `PASS`, `FAIL`, `NEEDS_REVIEW`, and `NOT_EVALUATED`
- Human-review queue with reasons and citations
- Structured JSON output
- Atlas workflow configuration/export
- README explaining setup and how to add document classes and business rules

## Acceptance criteria

- All eight sample pages are classified.
- Exactly seven logical documents are produced.
- Both 4506-T pages remain together.
- Both employment-verification layouts map to the same document class.
- `Deactivated` rules do not execute.
- Exact duplicate rules do not execute twice.
- Every material extracted fact and rule decision includes a citation.
- Missing prerequisites produce `NOT_EVALUATED`, not a false failure.
- Ambiguous identity matching produces `NEEDS_REVIEW`.
- Low-confidence fields are routed to human review.
- The workflow never characterizes its result as final loan approval.

## Known scope limitation

Most of the 92 active rules require documents not present in the eight-page sample, including 1003 applications, appraisals, AUS or loan approvals, Closing Disclosures, Notes, Security Instruments, credit reports, title documents, insurance documents, flood documents, and purchase contracts.

Build the complete reusable architecture and rule-catalog model, but only claim successful evaluation for rules supported by the sample’s available documents and supplied policy inputs.

## Customer questions to preserve

Do not assume answers to these questions:

1. Are the 101 supplied rows the complete POC rule set, a subset for one loan/product, or examples from the previously mentioned 200–400-rule library?
2. Should all nine `Deactivated` rows remain excluded?
3. Which 5–15 rules does Hexaware expect the eight-page sample to pass or fail?
4. Can Hexaware provide expected outputs or ground truth for those selected rules?
5. What policy tables, agency thresholds, and external-system data will be available during the POC?
