# DHL U.S. customs preparation workflow

Built November 18, 2026 (America/New_York) at the user's request using Reducto Atlas MCP.

[Open the U.S. workflow](https://workflows.reducto.ai/workflows/dhl-global-forwarding-nz-customs-preparation-real-documents-scenarios-fsx06x)

The U.S. copy preserves the New Zealand workflow's 17 stages, agent decision categories, DHL logo report and manual broker review. Its title is **DHL Global Forwarding | U.S. Customs Preparation | Public Documents**. The inherited URL slug still contains the original NZ name; the workflow ID, title, configuration and loaded cases are the new U.S. version. The existing NZ workflow and its 18 original source rows were verified intact.

## Four products with easy public documentation

| Case | Product | HTSUS | Current general rate | Public CBP documentation |
|---|---|---|---|---|
| U01 | Women's cotton slub-knit pullover J0224509 | 6110.20.2079 | 16.5% | [N350231, June 27, 2025](https://rulings.cbp.gov/ruling/N350231) |
| U01 | Women's cotton T-shirt L1024521 | 6109.10.0040 | 16.5% | [N350231, June 27, 2025](https://rulings.cbp.gov/ruling/N350231) |
| U02 | Dolomite earthenware ceramic mug assortment 272690 | 6912.00.4400 | 10% | [N295888, April 26, 2018](https://rulings.cbp.gov/ruling/N295888) |
| U03 | Polyester outer-surface child's backpack BPTod-Ballet-BOW | 4202.92.3120 | 17.6% | [N360038, April 14, 2026](https://rulings.cbp.gov/ruling/N360038) |

General rates were checked against [2026 HTS Revision 23](https://www.usitc.gov/harmonized_tariff_information) on November 18. They are reference base rates, not complete entry-specific tax determinations. Current country measures, Chapter 99, applicable preferences, valuation, entry date and fees still require review. A ruling's stated country and historical additional tariffs do not establish a new shipment's origin or current additional rate.

The inputs are three genuine public CBP classification rulings covering four products. They are not invoice/packing/transport packets for actual consignments. Full public source text, originals, hashes and conversion provenance are preserved in [the source catalog](SOURCE-CATALOG.md) and [manifest](sources/source-manifest.json). No document pages were given added labels or watermarks. The official N295888 endpoint returned a Word binary despite its PDF suffix; that original is retained beside a faithful PDF conversion.

## Workflow and final output

Source → DocumentType → Invoice / Origin / Packing / Transport → Shipment → Reconcile → Checks → Inputs → Calculate → Prepare → DecisionChecks → CustomsAssessor → Disposition → DHL Review Report → Broker Review.

The four extraction paths are parallel branches, accounting for 17 nodes in the unchanged topology. Rulings enter Origin as classification reference evidence. The reference-products array carries the four merchandise descriptions and classifications without inventing quantities, transaction prices, parties or shipping facts.

The agent assesses each goods line and recommends **approve_preparation**, **hold_for_evidence** or **reject**. Formula gates control the final disposition: an agent cannot override missing required evidence or a material conflict to grant approval. Missing or duplicate item coverage prevents approval. Rejection must be supported by a defined conflict or confirmed scope problem. Public reference-only cases remain on hold.

The final output is a DHL-branded preparation report and a structured decision record. The report separates approved, rejected and held goods, explains required evidence or corrective actions, and shows U.S. duty/fee fields in USD. A manual broker review remains the final step; approve_preparation means ready for broker preparation/review, not a CBP release or filing.

One report is produced per case folder/consignment. U01 has two goods in one case/report; U02 and U03 have one each. Arrays retain per-item assessments within their case rather than creating separate workflow records per array element.

## U.S. rules and evidence controls

- Selected scope: the four ordinary ad-valorem HTS classifications and reviewed formal consumption entries. Unsupported classification, specific/compound duty, quota, excise, AD/CVD calculation and confirmed unsupported entry types require a specialist assessment rather than an invented amount.
- Formal MPF: 0.3464%, clamped once per entry to $34.58–$670.86, plus a separately supported $4.15 manual surcharge when applicable. [FY2027 official notice](https://www.govinfo.gov/content/pkg/FR-2026-07-31/html/2026-15530.htm), effective October 1, 2026–September 30, 2027.
- HMF: 0.125% only after confirming applicable vessel unloading at a covered port and reviewing exemptions; air/land does not attract HMF. [19 CFR 24.24](https://www.ecfr.gov/current/title-19/chapter-I/part-24/section-24.24).
- Additional duties require separately reviewed dated Chapter 99 ad-valorem components with eight-digit codes and supporting sources, or an explicit documented none-applicable determination. Unknown is not zero; duplicate active components prevent calculation.
- Historical IEEPA text in a ruling is retained as source text, not applied automatically to a current entry. Current measures need a new entry-specific check; the rules snapshot is not a live tariff service.
- Valuation and foreign-currency conversion require reviewed evidence and direction/date. Customs value is not silently equated to an invoice grand total. Duty components round per line/layer; MPF/HMF apply once per entry rather than once per product.
- Required core shipment documents, identifier/party/route linkage, invoice arithmetic, quantity/package/weight consistency, product requirements and reviewed classification/origin/remedy evidence feed the gates. A rounding difference holds for review; material supported conflicts reject the current preparation.
- No NZ GST or blanket U.S. VAT/GST, automatic low-value exemption, brokerage or full landed-cost total is invented.

See [rules.json](rules.json) for dates, exact parameters and primary sources. The snapshot covers November 10–18, 2026; an entry outside that window holds until rules are refreshed.

## Observed results and validation

Three source documents completed classification/extraction with no node errors. Atlas extracted four distinct products with no invented shipment prices or quantities. All three cases generated native Edit output files and stopped at **reviewing**, awaiting the manual broker step.

| Case | Goods | Agent / final decision | Approved | Held | Rejected |
|---|---:|---|---:|---:|---:|
| U01 | 2 | hold_for_evidence | 0 | 2 | 0 |
| U02 | 1 | hold_for_evidence | 0 | 1 | 0 |
| U03 | 1 | hold_for_evidence | 0 | 1 | 0 |

The holds are intentional: public rulings do not supply shipment invoices, packing lists, transport documents, entry facts, valuation or current entry-specific tariff reviews. They demonstrate reference extraction and evidence controls, not complete public shipment approvals.

Validation passed: 22 local financial fixtures, 14 policy-gate cases and nine final-disposition cases. The same 22 financial fixtures passed natively in Atlas on each case. Ten additional Python Decimal comparisons independently checked monetary rounding, fees, FX direction and fee application once per entry. These are rule-control checks, not an extraction accuracy benchmark or proof of real approved shipments. Native agent behavior was observed on the three held public-reference cases; approval/rejection controls were exercised using controlled input vectors.

The workflow graph returned no validation issues and no failed nodes. All six input PDF pages were rendered and visually inspected. The reused DHL report template and its 13 bindings were checked; the three completed native report files were verified by output metadata (31,352 / 33,835 / 35,931 bytes). Generated report binaries were not downloadable through the available output interface, so their final visual layout and retained editable fields were not independently inspected. No claim of that visual verification is made.

## Reproducibility and operating boundary

- [Atlas build definition and receipts](atlas/build-definition-and-receipts.json)
- [Final configuration and verification](atlas/final-verification.json)
- [Final classifier and reference extractor](atlas/final-classifier-and-origin.json)
- [Case matrix](atlas/final-case-matrix.json) and [sanitized business rows](atlas/final-shipment-rows.json)
- [Control fixtures and results](tests/control-fixtures-and-results.json)
- [Independent Decimal results](tests/independent-decimal-results.json)

Atlas duplication unexpectedly copied 18 NZ source rows despite the tool description saying it would not. The first run was stopped. The copied rows were verified to belong to the new U.S. source table and removed there only, then the run was restarted with exactly U01/U02/U03. Pagination was exhausted to verify three U.S. source rows and 18 unchanged original NZ rows. This is documented in the build receipts.

Automatic reruns and email are disabled. No customs filing, payment, shipment release, outbound communication or CRM update was performed. This is a user-directed U.S. demonstration, not a DHL commitment, accepted POC scope, production deployment or customer success claim. Before approving a real entry, add its actual packet and reviewed entry/valuation/classification/remedy/product/fee evidence, refresh rules for its date and complete broker review.
