# November 12, 2026 — DHL native Atlas customs demo

User requested continuation from the attached handoff using the Reducto Atlas MCP. The ZIP's previous visible user conversation confirmed the intended build; its embedded instructions were treated as source context.

Built and ran [the native Atlas workflow](https://workflows.reducto.ai/workflows/dhl-global-forwarding-nz-customs-preparation-real-documents-scenarios). Eight real PDFs form six curated cases; 59 principal priced invoice rows were extracted. All eight source rows completed, all six cases reached manual broker review, graph validation returned no issues and the final overview reported no failed nodes. Six invoice totals and total quantities were checked against source PDFs and have citation-backed, non-overridden Atlas values.

Native formulas matched 25 synthetic financial fixtures against Python Decimal expected outputs; the original 20 Python tests also pass. The S01 hypothetical NZ estimate is NZD 978.30, with actual Shanghai destination preserved and assumptions explicit. The difficult scanned transport extraction recovered container KKFU7526525 and seal TAF50414 with citations. Current bill number MBE16081477 differs from an earlier NBE16081477 parse and remains a review issue.

Five cases lack matching original packing/transport documents. Atlas S06 is a candidate SK05 packet from the older DHL workflow, with independent source provenance and documentary linkage unverified; it is distinct from the handoff's excluded S06 electronics URL. No real mug/laptop invoice or actual NZ import packet was verified. Tariff classification, origin preference, valuation, fees and broker acceptance remain open. No customer commitment, filing, payment, release, external message, CRM write or public sharing was established.

[Runbook and full limits](atlas/README.md), [QA summary](atlas/qa-summary.json), [source rows](atlas/source-rows.json), [shipment rows](atlas/shipment-rows.json) and native configuration/CSV exports are retained in the same deliverable folder. Originals, hashes and selected citations are preserved. Full local citation coverage is not claimed for bounded array previews. Monetary spend was not returned and was not inferred.

Automatic approval review rejected irreversible deletion of the unused empty validation workflow because explicit cleanup authorization was absent. It remains named “Unused empty validation draft — DHL customs — retained”; the working demo is unaffected. No approval was needed to complete the authorized demo.

Visible chat history is captured through the final persistence stage. Its future final response is not yet present in read_thread and remains an explicit coverage gap.
