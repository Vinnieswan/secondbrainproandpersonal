# DHL Global Forwarding: NZ customs preparation demo

Latest extension: [Agent decisions, DHL-branded review reports and 15-file/12-case scope](expansion/README.md). The dated six-case results below describe the earlier build and remain preserved as history.

[Plain-language workflow walkthrough](WALKTHROUGH.md)

Built with the Reducto Atlas MCP on November 12, 2026.

[Open the live Atlas workflow](https://workflows.reducto.ai/workflows/dhl-global-forwarding-nz-customs-preparation-real-documents-scenarios)

The native workflow contains eight real source PDFs in six case folders, cited extraction, packet checks, deterministic NZ charge calculations and a manual broker-review stop. Five cases contain only an invoice. S06 is a candidate three-document apparel packet copied from an earlier DHL workflow; its independent source provenance and packet association still require review. Original destinations are China, Singapore and the United States. These are not six verified NZ import packets.

## Demo sequence

1. Open **Shipment** to see one record per curated case folder. **Main** retains the eight individual source records.
2. Use **S06** to show the scanned invoice, packing list and bill of lading. The source quantities are 9,612 dozen, 1,095 cartons, packing net weight 7,116.75 kg and gross weight 7,907.50 kg. Gross weight is compared with gross weight. KG/KGS are label aliases, and no pieces/dozens conversion is silently applied.
3. Use **S03** to show 1,000 two-piece sets and the separately extracted 1,000 blouse / 1,000 skort component rows. Principal priced rows total 9,250; supporting component tables are not added again.
4. Use **S02/S04** to show blank goods descriptions and unresolved quantity-unit labels. S02 also has a blank invoice date.
5. Use **S05** to show Pending Approval / OPEN and the source warning that the invoice may change. Mexican manufacturer location remains separate from explicit country of origin, which is absent.
6. Use **S01** for the clearly labeled NZ what-if assessment. The original Shanghai route remains visible. Click extracted fields for source citations, then inspect the charge calculation and its assumptions.
7. Open **Broker Review — Preparation Only**. Every record requires manual review. Approval approves preparation data; there is no filing, payment or authority-release integration.

## Native graph

```mermaid
flowchart TD
    S[Source: original PDFs] --> C[DocumentType]
    C --> I[Invoice extraction]
    C --> P[Packing extraction]
    C --> T[Transport extraction]
    C --> O[Origin evidence extraction]
    I --> A[Shipment: curated case folder]
    P --> A
    T --> A
    O --> A
    A --> R[Reconcile source records]
    R --> K[Checks: arithmetic, units, packages, parties and ports]
    K --> N[Separate assessment inputs and dated rules]
    N --> M[Deterministic duty, GST, levies and evidenced fees]
    M --> D[Preparation draft with exceptions]
    D --> B[Manual broker review]
```

Parsing is performed automatically by Atlas. Deep Extract is used for dense invoice/packing tables and the difficult scanned transport document. Classes have separate extraction nodes and whole-schema conditions, so nonmatching extracts skip processing. Folder paths preserve the curated case grouping; they do not prove documentary linkage.

Atlas case S06 is the SK05 apparel packet, distinct from the handoff source register's excluded S06 electronics candidate; that URL remains excluded. See case-mapping.json.

## Checked source coverage

| Case | Source invoice identity | Extracted total | Printed quantity total | Source route and remaining gaps |
|---|---|---:|---:|---|
| S01 | AS022412210005 | USD 1,436.40 | 630 | Indonesia origin; Shanghai destination. Exact quantity unit, freight/insurance and supporting packet documents unresolved. |
| S02 | AS022411210012 | USD 68,368.00 | 11,350 | Cambodia origin; Shanghai destination. Blank goods description/date; Units/Sets header; supporting documents absent. |
| S03 | CM20242025002043 | USD 9,250.00 | 1,000 sets | Printed origin 印度; Shanghai destination. Two component categories and repeated summary tables; supporting documents absent. |
| S04 | AS022504290022 | USD 11,348.13 | 1,389 | Bangladesh origin; Shanghai destination. Blank goods description; Units/Sets header; supporting documents absent. |
| S05 | Shipment 5011959415; no separate invoice number printed | USD 35,703.33 | 6,529 | Singapore destination. Draft status; source origin absent; PC printed per line, but total-unit label not populated; supporting documents absent. |
| S06 | SK05 | $54,137.40; currency code unresolved | 9,612 DZ | Ningbo to New York candidate packet. Three documents available; independent provenance, shared bill linkage and scanned identifier still require review. |

All six invoice totals and total quantities were visually checked against the source PDFs and read back from Atlas, with citations and no manual overrides. Atlas extracted 59 principal priced lines. Each invoice's priced-line sum reconciles to its printed total. This is a focused source check, not a full per-field extraction accuracy benchmark.

The first run classified the scanned bill as a packing list. Deep Classify with explicit bill-of-lading priority corrected that on the second source pass. Source QA also found container/seal identifiers in cargo marks outside blank dedicated boxes; the transport prompt was refined to inspect the whole page. The bill identifier differs between older and current parses; retain that ambiguity for visual broker confirmation.

## S01 NZ what-if result

These amounts use actual Atlas-extracted invoice line values with separately stated assumptions: NZ destination and entry on November 12, 2026; provisional small-size cotton T-shirt code 61091002; normal tariff with no preference claimed; customs value equal to invoice goods value; one sea consignment; freight NZD 1,000; insurance NZD 0. Neither freight nor insurance is printed on the source invoice.

| Component | NZD |
|---|---:|
| Customs value, converted at USD 0.55 per NZD | 2,611.64 |
| Duty, rounded per assessed line | 261.17 |
| Import GST | 580.92 |
| Customs and MPI levies including levy GST | 136.21 |
| **Estimated statutory subtotal** | **978.30** |

The underlying invoice remains a Shanghai shipment. This is not actual tax due on that shipment. Classification, valuation, preferential origin, levy incidence and receiving-system rounding need broker review. Brokerage, disbursement, inspections/treatment, port, storage and delivery costs remain unknown; the subtotal is not complete landed cost.

## Deterministic financial validation

The existing Python calculator's 20 tests pass. Twenty-five financial/exception fixtures were also evaluated inside native Atlas formulas against independent Python Decimal expected outputs; all 25 matched. These are explicitly synthetic financial tests, separate from source documents and extraction-quality checks.

The fixtures cover cotton T-shirts at the scoped normal 10% tariff, non-porcelain ceramic tableware/mugs at 5%, qualifying portable computers at 0%, mixed-line duty with one consignment levy, entry-date USD conversion, air/sea levies, the NZD 1,000 boundary, missing freight, incomplete classification/value coverage, CIF double counting, documented preferences, fees and invalid monetary inputs.

Illustrative synthetic examples with NZD 10,000 goods value, NZD 1,000 freight, zero insurance and one high-value sea consignment:

| Category | Duty | Import GST | Statutory subtotal |
|---|---:|---:|---:|
| Cotton T-shirts | 1,000.00 | 1,800.00 | 2,936.21 |
| Non-porcelain ceramic tableware/mugs | 500.00 | 1,725.00 | 2,361.21 |
| Qualifying portable computers | 0.00 | 1,650.00 | 1,786.21 |

No original mug/laptop invoice or NZ shipment packet was verified in this task. Templates, teaching examples, Scribd summaries and the prior 404 electronics candidate were not substituted as real shipment evidence.

## Official rules and settings

The source-linked snapshot is verified through November 12, 2026. It deliberately suppresses calculations outside the verified dates or supported ordinary-goods scope.

- [NZ Customs exchange rates](https://www.customs.govt.nz/business/import/customs-rates-of-exchange): entries November 9–22, 2026 use USD 0.55 per NZD; convert by division and select by entry date.
- [Goods levies](https://www.customs.govt.nz/business/goods-levies): high-value sea Customs 73.87 and MPI 44.57 excluding GST; separate air and low-value schedules.
- [Duty and GST](https://www.customs.govt.nz/sending-and-receiving/duty-and-gst/duty-and-allowances) and [valuation](https://www.customs.govt.nz/business/import/valuation-for-import).
- [Cotton T-shirt tariff](https://www.customs.govt.nz/media/rxuexxcm/section-xi-effective-20-october-2026.pdf#page=98), [ceramic tableware tariff](https://www.customs.govt.nz/media/xeqlrljh/section-xiii-effective-20-october-2026.pdf#page=15), [portable computer tariff](https://www.customs.govt.nz/media/tttlhbds/section-xvi-effective-20-october-2026.pdf#page=63). Exact classification and statistical keys require confirmation.

Citations remain enabled. Atlas returns numeric and categorical confidence; the exposed Atlas Extract configuration does not offer the Studio specification's numerical_confidence:false setting. The original Studio specification is preserved, and no exact settings-parity claim is made. No CLI credentials were requested.

## Files and next steps

- `qa-summary.json`: observed final status, checked values, calculations, scope and remaining review items.
- `workflow-overview.json`, `native-build.json`: native graph, identifiers, fields, formulas and settings.
- `source-rows.json` / `shipment-rows.json`: complete returned row snapshots, with their schemas in the overview.
- `source-export.csv` / `shipment-export.csv`: untruncated product exports, with nested values encoded as JSON.
- `citation-evidence.json`: selected field-level provenance and citations. Some array citation previews are bounded; the full citation UI remains in Atlas. No claim of a complete local citation archive is made.
- `originals/`, `transfer-manifest.json`: original PDFs, source URLs or prior-workflow record provenance, hashes and upload receipts.
- `synthetic-native-fixtures.json`: financial fixtures and expected outputs.
- `build-receipts.json`: processing passes and authoring evidence; actual monetary spend was not returned and was not inferred.
- `../customs_rules.py`, `../rules.json`, `../test_customs_rules.py`: retained original calculator, official rule snapshot and tests.

For a real NZ assessment, supply a matching original NZ packet plus reviewed entry date, valuation, classification, preference and fee inputs. Keep all source routes unchanged. Existing case folders are candidate groupings rather than approved joins. The demo does not establish Todd's current remit, a customer pilot approval, purchasing authority, expected savings or adoption by DHL Supply Chain.

Automatic reruns and email intake are disabled. No public sharing, external messages, CRM changes, customs filing, payment or release action was performed.

An unused empty validation draft remains in Atlas under **Unused empty validation draft — DHL customs — retained**. Automatic approval review rejected irreversible deletion without explicit cleanup authorization. It has no rows or processing nodes and is not part of the demo.
