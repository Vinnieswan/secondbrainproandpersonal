# Five real suppliers — a separate renewable-energy procurement

**Current layout:** the final table now has five independent supplier rows with top-level Supplier, Outcome, Outcome reason, offer, pricing, delivery and evidence columns. Group by Supplier or Outcome. Outcome is AI triage, while Review status remains the separate human approval state.


Added November 10, 2026 after the user requested five more supplier examples and selected real documents from other purchases, kept in separate groups.

[Open the supplier-only Atlas example](https://workflows.reducto.ai/workflows/nextera-demo-five-real-renewable-energy-suppliers-providence-water-rfp-18-155).

Five complete, actual supplier response packages from Providence Water Supply Board's 2018 Renewable Energy Projects RFP 18-155/PVD18-155:

| Supplier | Original PDF pages | Main comparison value |
|---|---:|---|
| Ameresco | 193 | PPA rate/escalation, multiple solar sites, production guarantee and conditional schedule |
| Kearsarge Energy team | 91 | Remote credits plus future onsite development; phases and alternative pricing structures |
| Green Development | 46 | Solar/wind and core/alternate sites; multiple rate scenarios |
| Core Development Group | 33 | EPC purchase versus PPA; conflicting printed pricing and escalation that require clarification |
| Tesla | 72 | Solar PPA, energy guarantee, term, operation date and interconnection assumptions |

[Full source register: titles, issuers, dates, direct original URLs and page maps](expansion-research.md). [Local complete originals, provenance and hashes](../../sources/public-procurement/2026-11-10-providence-water/manifest.json).

All five files are authentic supplier submissions, not invented examples, blank templates or tabulations. A response can contain completed bid forms alongside blank/sample forms, product literature and sample PPA agreements; those embedded samples are not additional bids or executed contracts. Original confidentiality legends remain intact. No public Reducto share link was created.

## What changed in the demo

This is a separate comparison from the City of Washington regulator purchase. Documents from different procurements are never treated as competing regulator bids. The selected five responses belong to the same Providence Water solicitation, as identified by the official Rhode Island PUC docket index. Their site, technology, ownership model, phases, AC/DC capacity and commercial alternatives remain separate.

The main supplier table contains five supplier records, with descriptive document names. Buyer provenance and evidence limits are attached as supporting context outside the main table, so there is no buyer-only empty supplier group. After extraction, group by Supplier to see the five actual proposing suppliers. The final table now groups original documents by Supplier and contains five supplier rows with scalar summaries and triage outcomes. Options and questions remain nested only within their own supplier row.

The new workflow is solar/renewable-procurement specific; the original three-regulator schema was not reused. Classification → cited supplier extraction → package grouping → deterministic pricing/completeness checks → plain-English supplier cards and comparison → manual procurement review → export. The graph and all three formulas passed validation. Auto-runs after edits are disabled. The one accepted run was started explicitly, not duplicated.

Original complete issued RFP/all addenda were not located. Supplier forms and references provide useful comparison dimensions but do not establish a complete independent requirements baseline. Do not certify RFP compliance. PPA $/kWh, percent net-metering-credit discounts, EPC capital cost and lease revenue are different bases and directions; do not rank them as one common price. Production forecasts and supplier savings projections remain attributed historical claims, not measured results or NextEra savings. No winning supplier is selected.

Source price anomalies are preserved. For example, CORE's form prints $55.OO/kWh and a corresponding written amount, while other commercial material has different bases and escalation details. The system should flag the conflict rather than silently repair it. Formulas calculate quantity × unit price only when both are explicit, and compare against printed extensions only when present. They do not compute investment returns or normalize unlike contract structures.

## Review and export

The comparison stops for procurement review. This is approval of the reviewed comparison, not approval of a supplier award. No reviewer was invented or approval issued. Google Sheets still needs a destination connected in the UI; no external export destination was created. Native CSV export can preserve a draft, but must remain labeled unreviewed until a person actually approves it.

See providence-run.json and the latest saved runtime observation for actual execution status. A valid graph does not establish field/citation accuracy; inspect source pages and proposed scope alignment before presenting as reviewed.

Latest observation: all five documents classified as Supplier proposal; each is actively running extraction, with returned processing job IDs and no reported errors. Supplier fields/comparison outputs are not populated yet. Do not label the new comparison ready or reviewed until runtime completes and a person checks it. Originals and intake are complete.

## Completed execution and table layout

Fresh read confirms all five supplier documents completed extraction, all five supplier names are populated, and all five appear in Supplier offer cards and Supplier and version index. The package comparison is waiting for manual review, with no reported node errors. Earlier running-status notes above are historical.

The Main table contains the individual proposal documents. The final Renewable procurement package table intentionally has one row for the purchase; all five proposals are nested within that row. Expand Supplier offer cards or Comparison by option to see the suppliers. This grouping is a display/grain choice, not missing proposals. [Actual unreviewed combined result](providence-results-UNREVIEWED.json). No review approval or external export occurred.

## Supplier-row redesign requested by the user

Regrouped the existing documents by exact Supplier (five nonmissing distinct values); Atlas does not support exploding an array into independent workflow records. Preserved the former combined package output in prior-package-comparison-UNREVIEWED.md and attached it to the Agent as explicitly unreviewed cross-offer context. Changed Agent output to scalar supplier-specific summaries and an Outcome enum. This workflow remains bounded to the one Providence Water procurement; do not later mix other purchases under a bare supplier key.

Latest results, all awaiting procurement review:

| Supplier | Outcome |
|---|---|
| Ameresco | Conflicting terms |
| Kearsarge Energy | Needs clarification |
| Green Development | Conflicting terms |
| Core Development Group | Conflicting terms |
| Tesla | Needs clarification |

Outcome is AI triage: conflicting source values take priority, then material missing/unclear terms, otherwise Ready for review. It does not approve, reject or select a supplier. Human Review status remains separate.

All five source extractions, overrides, source/citation/job metadata and confidence fields were compared before/after and are unchanged. Ran only Aggregate and downstream work. Final graph validation reports zero issues; all five supplier assessment rows reached human review without node errors. Native table title remains Renewable procurement package, but it now contains five independent supplier rows.

[Actual five-row unreviewed JSON](providence-supplier-rows-UNREVIEWED.json) · [Five-row CSV](providence-supplier-rows-UNREVIEWED.csv) · [Source preservation audit](supplier-row-preservation-audit.json). Earlier one-package-row statements describe the historical layout and are superseded by this section.
