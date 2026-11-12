# Workflow walkthrough — November 12, 2026

The workflow takes shipment PDFs and produces a broker-review package for each case. The current final output is six structured records in Atlas, with source evidence, exception checks and any configured charge estimates.

```mermaid
flowchart LR
 A[Shipment PDFs] --> B[Read document facts]
 B --> C[Group and check documents]
 C --> D[Calculate configured charges]
 D --> E[Broker reviews preparation draft]
```

1. **Source → DocumentType: identify each document.** The demo contains eight PDFs. Atlas identifies invoices, packing lists and transport documents, then sends each to the relevant extraction step. There is also an origin-evidence path for certificates supplied later.

2. **Invoice / Packing / Transport: read the facts.** Invoices supply goods, quantities, prices, currency and totals. Packing lists supply packing quantities and weights. Bills of lading supply transport references, parties, ports, containers and seals. Extracted fields retain source citations. Missing information stays empty.

3. **Shipment → Reconcile → Checks: assemble and compare.** The documents become six case records. Grouping currently follows the case folders we supplied; the broker still needs to confirm documentary linkage. Checks cover invoice arithmetic, missing documents, quantities and units, packages, parties, ports, weights and draft status.

   For S06, invoice and packing quantities agree at 9,612 dozen. All three documents show 1,095 cartons. Packing and transport gross weights agree at 7,907.50 kg; packing net weight of 7,116.75 kg is kept separate. These are candidate consistency checks, not approval of the packet association.

4. **Inputs → Calculate: apply the separate assessment inputs.** AI reads the documents; fixed formulas calculate the charges. Assessment inputs include entry date, classification, preference treatment, customs value, freight and insurance. Only S01 currently has an explicit NZ what-if assessment. Its configured result is NZD 261.17 duty + 580.92 import GST + 136.21 levies including GST = 978.30. Its NZ destination, freight and insurance are stated assumptions; the actual source route remains Shanghai. Other cases retain foreign destinations and receive no actual NZ charge assessment.

5. **Prepare → Broker Review: present the draft and unresolved issues.** The final Atlas row brings together extracted facts and line items, source references, check results, missing or ambiguous information, assessment assumptions and calculated charges. The broker can approve preparation, hold for evidence or reject it.

The final output is a review queue in the Shipment table, plus JSON/CSV exports. The Main table retains the eight source documents. All six cases currently await broker review. Five cases are invoice-only; the sixth contains a candidate invoice/packing/bill-of-lading packet. Actual NZ packets and original mug/laptop documents remain unavailable.

The workflow ends at preparation review. Connecting approved data to DHL's customs software and submitting a declaration would be a separate integration.
