# NextEra opportunity hypothesis: source-linked bid comparison

**New five-supplier example:** [Providence Water supplier-only comparison](five-supplier-demo.md), using five real responses in a separate procurement group.


Prepared November 10, 2026. This is a demonstration of an equipment-procurement lot within utility construction, using City of Washington, North Carolina public records. It is not a NextEra procurement, current market pricing, or evidence of NextEra processing problems, purchasing errors, quantified savings, or customer commitments.

**Demo question:** Can we produce a reliable, source-linked comparison faster while making material scope differences visible?

## Live execution update — after reported bug fix

Atlas now has completed extraction, arithmetic and comparison outputs. The single procurement-package record is **reviewing**, with reviewer **Unassigned**. Both line extensions match their printed values; incomplete delivered-price bases, control/package/voltage alignment, and commercial gaps are flagged. The workflow generated a requirements comparison, seven exception entries, and four internal supplier clarification questions. No supplier selected or review approved.

[Actual unreviewed Atlas result JSON](atlas-results-UNREVIEWED.json) · [Actual unreviewed aggregate CSV](atlas-comparison-UNREVIEWED.csv). Nested arrays remain JSON in CSV cells. These are runtime outputs, unlike the earlier manually prepared source guide.

Quality issue: source page 119 was misread as 149 and carried into generated links. The specific 13-week lead-time term is on page121, though generated references also point to123. Reviewer must verify and correct material source references before approval. Processing completion is not an accuracy certification. The historical queued-run notes below describe the initial build state and are superseded by this live observation for Atlas. Studio completion remains unverified.

## Open the build

- [Atlas workflow](https://workflows.reducto.ai/workflows/nextera-demo-slatestone-regulator-bid-comparison-public-city-of-washington)
- [Studio](https://studio.reducto.ai): find **NextEra demo—public Slatestone regulator procurement**. Pipeline ID `k97d184z43epwrxvmwv2w3kbrx8hyer9`.
- [Document register and search findings](research.md)
- [Unreviewed source-inspection comparison and clarification draft](source-inspection-comparison.md) — manually prepared; not Atlas-generated
- [Preserved sources and excerpt manifest](../../sources/public-procurement/2026-11-10-slatestone/manifest.json)

## Evidence selection and limits

One coherent lot: three voltage regulators for the Slatestone Substation rebuild. The public August 13, 2018 council packet's page 115 explicitly connects the two actual supplier quotations. Four unchanged-page excerpts are uploaded to Atlas: buyer memo p115, buyer requisition #5353 p116, Transformer Maintenance & Service quote #1971 p117, and Eaton proposal BRD7871783 revision 00 pp118–124. The complete original 225-page packet is preserved locally with source provenance. Excerpts were rendered and verified pixel-identical to original pages.

These are actual supplier quotations, not synthetic offers, blank templates, estimates, or a bid tabulation. The original issued regulator RFP/specification was not located. Requisition #5353 is an internal selected-vendor purchase request and therefore a **limited buyer baseline**, not an independent complete specification. No clarification/amendment document was selected; revision 00 alone is not an amendment. The amendment path is configured but untested. Adjacent distribution-line and transformer lots are excluded.

The Eaton attachment retains a confidentiality legend despite its publication in the municipal packet. Original markings remain intact; no public Reducto share link was created.

## Studio pipeline

Parse → Extract. Parse uses r-1 and HTML tables. The schema was designed after visual inspection of all ten relevant pages, including the scanned quotations. Extract has 25 fields with nested scope lines, original and numeric amounts, currency, tax treatment, inclusions/exclusions, delivery, warranties, payment, validity, qualifications, explicit change references, and source locators. Citations are enabled with numeric confidence and full parent blocks. Deep Extract and image inclusion are false in this Studio configuration; performance on these scans remains to be verified. Inspect the full configuration in [studio-pipeline.json](studio-pipeline.json).

Both actual supplier PDFs were uploaded and one run was submitted. The submission returned pending inference IDs, preserved in [studio-run-submission.json](studio-run-submission.json). The MCP has no inference-read tool; UI inspection could not start because the workspace's symlinked writable root prevents the browser runtime from starting. Do not infer run completion from accepted submission or rerun merely to obtain status. Pipeline is not deployed.

## Atlas workflow and boundaries

1. Intake four PDF excerpts; classify Buyer baseline, Supplier proposal, Clarification or amendment, or Other.
2. Three separate, class-gated Extract nodes produce buyer requirements, supplier proposals, and explicit changes. All-field gating avoids irrelevant extraction calls; citations remain enabled. Dense supplier offers use Deep Extract; short buyer/change records do not.
3. Aggregate by the top-level folder `WashingtonNC-Slatestone-Regulators-2018`. This assigned identity is supported by the buyer memo. Metadata inspection confirmed four distinct full paths and one folder root. No fuzzy match or invented shared quote number is used.
4. Formula columns group exact supplier names and retain document versions; compute arithmetic and identify missing commercial fields.
5. Agent proposes a requirements-by-supplier matrix, exceptions, version relationships, and internal supplier clarification questions. Scope interpretation and specific-versus-boilerplate conflicts remain reviewable.
6. The whole package pauses at a manual procurement decision. Approve continues; Hold stops. No reviewer identity was invented and no supplier is automatically selected.
7. Export follows approval. Native export supports Google Sheets; OAuth plus a spreadsheet/tab destination must be chosen in the UI. The node exists but has no destination configured. After human review, export the aggregate table, including the comparison, clarification list and review status. Nested arrays remain JSON values on the package row; they are not independent workflow records. A CSV snapshot may be exported through MCP, but must retain its actual review status.

Auto-runs after edits are disabled to bound processing. The full graph and formulas pass `validate_workflow` with zero issues. Four rows were scheduled in one explicit Atlas run. At the last observation, classification was pending with no returned Reducto job ID, no completed extraction values and no reported failure. Therefore no generated comparison, reliable-field-accuracy result, or reviewed export is claimed. See [atlas-run-observation.json](atlas-run-observation.json). Do not automatically resubmit an accepted run.

## Defined comparison matrix

Use the buyer baseline only where stated: quantity three; regulator rating 667 kVA, 875 A and 7,620 V; Siemens identity; SEL-2431/Schweitzer control wording. Compare each offer separately on its exact model, package contents, quantity/pricing unit, tax and currency basis, freight, delivery trigger, warranty, payment, validity, inclusions and exclusions. The buyer memo's historical recommendation is source context, never an instruction for an automated award.

Useful source-inspection checks to show when runtime results arrive:

- TMS quote #1971 is dated July 17, 2018. It gives per-unit pricing, a subtotal, 6.75% sales tax and a grand total, but no stated delivery, warranty or payment terms on the selected page.
- Eaton's July 30, 2018 revision 00 provides a per-package price and extension, a 13-week ex-factory lead time and Net 30 payment terms. Specific freight language and generic terms need to be read together and left unresolved for the reviewer.
- A statement that both offers concern the same procurement does not certify their technical equivalence. Proposed equipment/control and package-unit alignment needs procurement/engineering confirmation.

These are human source-inspection observations, not verified Atlas outputs. See the source register for exact document/page links and the preserved originals for all qualifications.

## Deterministic arithmetic

The saved formulas operate inside Atlas; no LLM is asked to calculate totals or delivery dates. [atlas-formulas.json](atlas-formulas.json) contains the exact expressions.

- Line extension = quantity × unit price; display the result rounded to two decimals. The status compares the unrounded product against the printed extension with an absolute tolerance of 0.01. If any input is missing, result/status is missing_data.
- Complete total = printed subtotal + printed tax + printed shipping only when every component is numeric. The displayed total is rounded to two decimals; status compares the unrounded sum to the printed total with an absolute tolerance of 0.01. Missing components stay null and status is incomplete_total_basis. Freight-included language does not silently become a numeric shipping zero.
- Supplier/version grouping uses exact supplier text and preserves every version. It does not automatically apply revisions or erase earlier values.
- Missing-field checks identify absent delivery, explicit currency code, tax amount, grand total and commercial terms. The Agent additionally surfaces scope, unit and clause questions.

No cross-currency sum, currency conversion, option-to-base rollup, unsupported scope equivalence or supplier ranking is performed. A dollar sign without an explicit ISO code stays a dollar sign. Empty citations and inferred values require review.

## Procurement review and clarification checklist

Confirm original requirements and all amendments; verify critical extracted fields at source; resolve regulator/control and per-package unit alignment; confirm both tax and currency bases; obtain TMS delivery/payment/warranty/validity details; reconcile Eaton specific freight terms against generic pricing/delivery clauses; distinguish ex-factory shipment from arrival; confirm included services/accessories and exclusion conditions. The generated clarification list is an internal draft and is not sent automatically.

## Demonstration acceptance

Do not use successful graph validation as extraction accuracy evidence. Once execution completes, compare source values against both supplier records, inspect citation highlights, verify deterministic arithmetic, and check that omissions and conflicting clauses reach the reviewer. Confirm that denying/holding prevents export and that approval enables only the chosen destination. Amendment behavior requires an authentic subsequent change document or a separately labeled synthetic test; this package does not prove it.

To answer the central question, measure elapsed time from intake to a human-approved comparison, reviewer corrections, missed material differences, citation correctness and review effort against a timed manual baseline. No speed or savings claim is established by this build. NextEra-specific validation requires representative customer procurement packets and an agreed requirements matrix.

Product references checked: [Classify](https://docs.reducto.ai/classify/overview), [citations](https://docs.reducto.ai/configs/extract/citations), [schema behavior](https://docs.reducto.ai/extract/schema-keywords), published OpenAPI Instructions/Citations/ClassifyConfig, and native Atlas MCP guidance for grouping, formulas, review and export.
