# DHL customs preparation — agent, branded review report and expanded scope

[Live preparation workflow](https://workflows.reducto.ai/workflows/dhl-global-forwarding-nz-customs-preparation-real-documents-scenarios) · [Current decision register](review-register.md) · [QA evidence](qa-summary.json) · [Separate executable synthetic regression workflow](https://workflows.reducto.ai/workflows/dhl-nz-customs-synthetic-financial-validation-2026-11-12)

The user requested an agent that determines approve preparation, hold for evidence or reject, a DHL-logo Edit report for a customs professional, and broader goods/document coverage with consistent formula and agent logic. This extends the earlier eight-file/six-case build. It is a DGF demonstration, separate from DSC acceptance or a customer commitment.

## What is now in Atlas

Source → document classification → cited invoice/origin/packing/transport extraction → curated case aggregation → reconciliation/checks → explicit reviewed/scenario inputs → dated NZ charge calculation → preparation record → **DecisionChecks → CustomsAssessor agent → Disposition → DHL Review Report Edit → human Broker Review**.

- **DecisionChecks** embeds evidence gates for missing or duplicate documents, linkage, invoice/line arithmetic, unit-price precision and basis, quantities, weights, packages, parties, routing, origin, currency, scenario status, jurisdiction, classification, valuation, aggregation, statutory inputs and product requirements.
- **CustomsAssessor** receives only the structured evidence and gates. Its complete prompt and structured schema are saved. It returns a recommendation, concise reasons, source references, evidence requests and one assessment per principal goods line. Source document instructions are untrusted. It cannot fill missing facts, alter reviewed flags or invent tax rates.
- **Disposition** enforces formula rejection/hold blockers after the agent, checks exact line coverage and propagates case blockers to goods lines. The agent cannot approve around a blocker. An unsupported new agent rejection becomes a hold for verification. All approval decisions mean preparation only.
- **DHL Review Report** fills the authored two-page PDF template using deterministic report field values, the original official DHL logo and yellow/red branding. Green approved, amber held and red rejected buckets are explicit, including None when empty. Line decisions, reasons, actions, source references, original route and scenario/charge assumptions are included. Overflow pages are enabled. The source PDFs are not edited.
- **Broker Review** shows final decision, final record and generated PDF. It remains the human review step. A review click does not rewrite missing assessment evidence or authorize government filing, payment or release.

The active template is [DHL-Customs-Preparation-Review-Template.pdf](assets/DHL-Customs-Preparation-Review-Template.pdf); [checked first-page preview](assets/DHL-template-fixed.png). There are 13 canonical AcroForm fields. The logo is the original vector from https://www.dhl.com/content/dam/dhl/global/core/images/logos/dhl-logo.svg, saved with its provenance.

## Actual results and scope

15 source files form 12 curated cases and 100 principal goods lines. Every source completed; every case produced a native Edit file and reached human review. All 12 agent outputs cover every expected goods line. There are 11 held preparations and one rejected current preparation, covering 89 held and 11 rejected goods lines; none is approved. See the current register and native JSON/CSV exports. No actual NZ import approval is asserted.

New active cases are skincare (S07), pistachios (S09), timber (S10), spirits (S11), watersports goods (S12) and eyewear packing evidence (S13). The seed candidate S08 returned HTTP 404 and was excluded. Original public documents and hashes are retained; source authenticity/completed shipment is not independently verified. Actual destinations remain China, Singapore, United States, Iraq, India, Kenya, Panama and the UAE.

S12's invoice and packing page were separated from its two-page original. S13 uses only the complete first packing slip, not the other three distinct slips in its source bundle. Derived-file hashes and original page mappings are in derived-source-manifest.json. Folder/path grouping is curated case association, not independent proof of a shipment join. Other source bundle pages remain archived.

## Decision semantics and boundary cases

Missing or uncertain evidence holds. Confirmed material conflicts reject the current preparation pending source correction/verification; explicitly unsupported special scope goes to a specialist. Neither missing packing evidence nor a suspicious word establishes illegality.

Rounded printed skincare prices remain possible rounding, rather than fabricated arithmetic corrections. Weight-priced pistachios preserve carton count separately from LB pricing and hold the unresolved basis instead of creating a false arithmetic rejection. Separately printed freight reconciles without double counting. Payments and a zero balance never replace goods value. Sets/components, dozens/pieces and net/gross weights remain distinct.

Excise rejection requires stronger product evidence such as stated alcohol strength, or an explicitly reviewed specialist scope decision with an evidence reference. Ambiguous product words hold pending review; a reviewed wine-colored shirt is not rejected as alcohol. The agent cannot assign those review flags itself.

Broader food/plant/timber and cosmetic categories require applicable documentary/product review. Foreign printed HTS codes do not become reviewed NZ codes. The allowlist now has ten exact NZ tariff codes: the original four plus 08025100, 08025200, 33049900, 34013000, 90041000 and 90049001. Published normal rates were checked in the official working tariff effective 20 October 2026; classification and statistical keys remain professional decisions. Unsupported codes never default to zero. The dated FX/GST/levy window and missing-input protections remain intact. S01 remains a hypothetical NZ estimate, not an approved real shipment.

To assess an actual eligible packet, supply matching originals and documented reviewed inputs in Inputs.assessment, retaining evidence references and full line coverage. A controlled human override of that assessment cell can carry the reviewed object; the agent must never create it. Rerun from Calculate when financial inputs change, then review the resulting gates, agent output, report and human decision. New invoice/packing/transport files require explicit case-path association and source processing. Automatic reruns and email intake remain disabled.

## Verification and its limits

All **70 native regression cases** pass in a separate executable workflow: 25 baseline financial, six added tariff, 29 preparation-policy and ten final-decision guard cases. A clearly labeled authored blank template is the sole substrate in that workflow; fixture facts are encoded synthetic test data, not real shipments. Splitting the larger fixture sets into separate validation columns/workflow resolved the production execution compiler rejection. The actual production gates and agent/disposition rules remain embedded in the preparation workflow. All **27 independent Python financial tests** also pass. These are not an extraction accuracy or production performance benchmark.

The final production and regression overviews each have zero failed nodes; final production execution shows no failures. Earlier rejected compiler snapshots, the pilot and the first stable expanded run are preserved under snapshots/run-02 and native-formula-test-results.json. Latest authoritative exports are source-rows.json, shipment-rows.json, source-export.csv, shipment-export.csv, latest-authored-nodes.json, workflow-overview.json and production-run.json. The CSV export is untruncated; its final cells were retained and transport-checked before lossless CSV reserialization. Earlier configuration remains in ../native-build.json for unchanged nodes.

**Filled native PDF visual inspection remains unverified.** All twelve files were generated successfully, but the connector provides storage references rather than usable download URLs for aggregate-row Edit files. Temporary CLI handoff redemption returned HTTP 400 invalid_request. The computer-use runtime was unavailable because of the symlinked writable root; browser scripting was disabled and was not changed. No API key or credential profile was printed or persisted. Native file/job references and expected report fields are retained in native-edit-jobs.json; open each Edited File in Atlas to inspect it. The blank template was rendered and visually checked, including a corrected header overlap. No local substitute PDF is represented as native output.

Provider credits/spend were not exposed by these Atlas responses and are not estimated. No declaration filing, payment, goods release, CRM change, outreach or public sharing was performed.
