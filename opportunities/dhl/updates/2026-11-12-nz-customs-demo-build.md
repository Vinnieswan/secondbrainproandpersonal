# NZ customs demo build — November 12, 2026


## November 12, 2026 — NZ customs demo implementation

[Build and exact limits](deliverables/2026-11-12-nz-customs-workflow/README.md). User requested 5–6 real shipment cases in Reducto Atlas plus customs duty, GST and fee logic. Five original public apparel invoices were imported into a new Studio Parse/Extract pipeline; their actual destinations are China or Singapore, and matching packing/transport documents remain unavailable. A sixth electronics candidate was excluded after import errors/404; no synthetic documents were substituted as real shipment evidence.

Implemented a deterministic, source-linked NZ customs calculator and packet checks with 20 passing financial/exception tests, plus a separately labeled NZ what-if example. Actual source routes are preserved; origin preference, valuation, freight, classification and additional fees require evidence. All five Studio extraction jobs completed successfully with stored results; actual extracted values have not been exported/read back, so accuracy is not validated. The connected MCP exposes Studio, not Atlas workflow tools; native Atlas creation and compute/review binding remain blocked pending the requested connection. No customs filing, payment, release, public share or customer communication occurred.
