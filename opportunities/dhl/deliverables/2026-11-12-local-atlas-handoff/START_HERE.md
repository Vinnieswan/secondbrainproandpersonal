# Continue the DHL customs demo in a local Codex chat

Read `chat-history.md` for the actual user/assistant conversation. The JSON version preserves message IDs and source coverage. Tool calls, commands, reasoning and system/developer context are excluded.

## User's current request

Build a Reducto **Atlas** demonstration for DHL Global Forwarding using **5–6 shipments with real documents**, ideally difficult documents for ordinary imported goods such as cotton T-shirts, ceramic mugs and laptops. Extract the facts, reconcile the shipment packet, and apply relevant **New Zealand duty, GST, currency-conversion, levy and fee logic**, with evidence and review of missing/ambiguous data.

The user is working with SDR James and preparing for Todd Chandler, LinkedIn: https://www.linkedin.com/in/todd-chandler-53407814/. Todd's interest in bill-of-lading extraction and automated customs clearance is user-reported; his current title/remit was not verified. Treat this as a separate Global Forwarding demo from the existing DHL Supply Chain evaluation.

The user has already authorized building and testing this workflow. Continue the work; do not stop at another plan or ask for repeat confirmation of routine implementation.

## Work already saved

- Private repository: `vinnie-reducto/reducto-sales-project`.
- Account folder: `opportunities/dhl/`.
- Implementation: `opportunities/dhl/deliverables/2026-11-12-nz-customs-workflow/`.
- Implementation commit verified on main: `6fcbec8f201b7de40f409747260b950a99c6dd99`. Later unrelated commits may exist; synchronize rather than resetting to this commit.
- Recorded local Mac repository path: `/Users/vinniesfolder/Documents/Codex/reducto-sales-project`. Confirm the current checkout; this cloud chat did not inspect that PC's filesystem.
- The ZIP contains the same implementation in `workflow-components/`, plus this guide and the conversation export.

Read the repository's account instructions when working from its checkout. Preserve existing account evidence and unrelated changes.

## What is built

1. A new **Reducto Studio** Parse + Extract pipeline with citation-enabled schema, original-route preservation, missing values as null, separate origin/exporter/factory fields, line items, set components and source-status warnings.
2. Pipeline ID: `k9773030khm7qp1eqhbe6ajdc98j3zkg`. Studio name: **DHL Global Forwarding | NZ customs preparation | 5 original apparel invoices | 2026-11-12**. This is a Studio pipeline, not an Atlas workflow.
3. Five original public apparel invoice PDFs imported successfully. All five extraction jobs completed with `status=success`, `hasResult=true`; see `studio-completed-run-receipt.json` and `studio-upload-receipt.json`.
4. A runnable Python standard-library calculator (`customs_rules.py`) and dated source-linked `rules.json`, with **20 passing financial/exception tests**. The tests do not measure extraction accuracy.
5. Manual source transcriptions and a separate, explicitly labeled S01 NZ what-if example. These are not exported Reducto inference rows.
6. A platform-neutral `atlas-workflow-plan.json`. It is not a native Atlas import payload and has not been validated against Atlas tool schemas.

## What remains incomplete

- **No live Atlas workflow exists yet.** The cloud chat exposed Studio/Office tools but no Atlas workflow tools. The user reports Atlas is installed in their plugins. Cloud execution was confirmed; the cause of the tool mismatch was not established. Do not assert an authentication failure or repeatedly ask them to reinstall/re-enable an already installed plugin.
- First discover and use the Atlas MCP tools actually callable in this local chat. Read the actual graph/node/compute/review schemas, create the native workflow and validate it. Existing authorization covers doing that work.
- Export/read the actual extracted rows and verify them against the original PDFs. The Studio MCP surface available in the cloud returned completion receipts but had no separate extracted-row export tool. Do not infer accuracy from `success`.
- Current corpus: **five original commercial invoices, not five complete NZ shipment packets**. Destinations are China or Singapore. Matching original packing lists, bills of lading/air waybills and origin evidence remain missing. Do not merge unrelated public documents or relabel originals as NZ imports.
- The successful originals are apparel invoices, including T-shirts, sets and ambiguous descriptions. No original mug invoice was retrieved; a sixth electronics invoice candidate became 404 and was excluded. The mug/laptop rule examples use synthetic financial tests, not real shipment evidence. Source more suitable real documents if needed to achieve the desired variety and packet coverage.
- PDF bytes reside in Studio; the ZIP contains original URLs and import/storage references, not the original PDF binaries. Download from the source URLs or authorized Studio access in the local environment, preserving provenance.
- The calculator is local Python; it is not yet bound to Atlas compute. Use an actually supported deterministic Atlas compute or integration mechanism, then validate the resulting native calculations against the saved tests.

## Intended workflow

Original packet intake → cited extraction → document linkage and reconciliation → reviewed tariff/origin/valuation inputs → deterministic duty/GST/fee calculation → broker review with source evidence → preparation output.

Surface missing documents, draft invoices, quantity mismatches, sets vs pieces, gross vs net weight, unresolved origin, unsupported classifications and incomplete values. Preserve a review path. Customs filing, payments, external messages and release integration were not implemented or requested as live actions for this demo.

## Rate snapshot and important distinctions

Read `workflow-components/rules.json` and its official links; refresh if the entry date is outside the snapshot. Current implementation is verified through **November 12, 2026**.

- Normal NZ tariff examples: qualifying cotton T-shirts 10%; non-porcelain ceramic tableware/mugs 5%; qualifying portable computers 0%. Classification is not automatically established by a foreign printed HTS code or a vague description.
- Preferential origin eligibility must be established separately. Do not automatically apply a zero rate because a country name is printed.
- For November 9–22, 2026, the recorded official rate is USD 0.55 per NZD: divide USD by 0.55. Entry date selects the rate, not invoice date.
- Import GST: 15% of customs value + duty + international freight + insurance in the scoped high-value ordinary-goods cases.
- High-value sea levies: Customs 73.87 + MPI 44.57 excluding GST, 136.21 including GST using the implementation's agency-component rounding. Air has separate rates. Confirm receiving-system rounding before production use.
- Levy incidence is per leviable importation/consignment, not per item line. Aggregation can change threshold/levy treatment.
- Additional brokerage, disbursement, inspection/treatment, port, storage and delivery charges need real amounts, evidence and tax treatment; a statutory subtotal is not full landed cost.
- Missing freight or insurance is not zero. Invoice total is not automatically customs value; avoid double-counting freight included in CIF-like terms.

The S01 estimate uses real USD 1,436.40 goods value but separately assumes NZ destination/entry date, provisional normal tariff treatment, NZD 1,000 freight and NZD 0 insurance. It produces **NZD 978.30 estimated statutory charges**. These are hypothetical NZ charges, not actual taxes due on the original Shanghai shipment.

## Commands

From `workflow-components/` or the saved implementation directory:

```bash
python3 -m unittest -v test_customs_rules
python3 customs_rules.py manual-source-checks-input.json --output manual-source-checks-output.json
python3 customs_rules.py s01-nz-what-if-input.json --output s01-nz-what-if-output.json
```

Deliver a working Atlas workflow URL, exact source coverage, verified calculations and any remaining review items. Keep the distinction between the real originals, manually transcribed fixtures, computed scenarios and actual Atlas execution evidence explicit.
