# A01 approval packet — November 12, 2026

The user authorized an authored realistic packet after the earlier genuine-public-documents-only search and expressly prohibited synthetic labels or watermarks on the document pages. The shipment pages and DHL review template are unmarked. Fictional provenance is retained in the manifest, Atlas assessment metadata and final case record. These are not genuine shipment documents, a real broker attestation or government clearance.

## Verified result

[Open the existing Atlas workflow](https://workflows.reducto.ai/workflows/dhl-global-forwarding-nz-customs-preparation-real-documents-scenarios), aggregate case **A01**. The agent and final deterministic guard both returned **approve_preparation** for all three goods lines. Holds and hard rejects are empty, line coverage is complete, and the native DHL Edit report completed. Human professional review is pending. Automatic execution and email remain disabled.

The workflow now has 18 source PDFs, 13 cases and 103 goods lines: one preparation approval (3 lines), 11 holds (89 lines), and one rejection (11 lines). All 13 native review reports completed without node errors. The 15 existing public source files and 12 original cases remain distinct from the 3 newly authored source forms.

## Deliverables and calculation

The output/pdf/Shipment-Documentation-Packet.pdf combines the commercial invoice, packing list, house air waybill and preparation worksheet. Only the first three source forms were uploaded to A01; the worksheet was not used as extracted source evidence.

The output/pdf/DHL-A01-Preparation-Review.pdf is an editable local form fill from the final native Atlas review_form fields. Explicit line wrapping changes formatting only. All 13 canonical values, widgets and appearance streams were checked. Both report pages and all four packet pages passed visual inspection. The template PDF is an intermediate workflow asset.

Native Edit output is separately retained in Atlas; its completed metadata, job ID and size (26,381 bytes for A01) were verified. The MCP does not expose a usable download for that generated binary, so the locally delivered review is a faithful form fill, not a claim to have downloaded or visually inspected the native Edit PDF.

A01 contains 300 cotton T-shirts in 15 cartons, net 75 kg and gross 90 kg, Los Angeles to Auckland by air. Goods value NZD 6,000; separately billed freight 900 and insurance 60. NZ tariff 61091012, statistical key 00F, normal 10%, no preferential claim. Duty 600.00; import GST 1,134.00; levies including GST 59.59; statutory total **NZD 1,793.59**. Brokerage and other service costs remain unknown; full landed cost is not established.

Primary sources checked November 12, 2026: [working tariff section XI page 98](https://www.customs.govt.nz/media/rxuexxcm/section-xi-effective-20-october-2026.pdf#page=98), [goods levies](https://www.customs.govt.nz/business/goods-levies), and [duty/GST](https://www.customs.govt.nz/sending-and-receiving/duty-and-gst/duty-and-allowances). The archived rule snapshot is dated; this is a historical test profile.

## Embedded controls and validation

The configuration-authorized A01 test profile is bound to exact source row IDs, filenames, classes, document identifiers, shared shipment reference, parties, route, dates, amounts, quantities, package counts, weights and goods-line coverage. Classification and valuation review inputs are fictional test inputs, not claims of real professional reviews. Mismatches withhold reviewed flags and classification lines, allowing ordinary hold/reject gates to operate. Other cases retain their prior assessment branches. The final decision is not hardcoded to approve A01.

The initial native extraction added separately billed freight/insurance prose as extra item rows. Gates rejected that output and the fixture stayed unverified. The general invoice extraction prompt was refined to distinguish actual priced table rows from explicitly excluded charges disclosed only in terms. Source values were never manually overwritten. The rerun extracted three merchandise rows, preserved the separate charges and passed every fact check.

Seven binding tests passed: a matching packet plus changed quantity, source ID, shipment link, currency, missing packing line and duplicate invoice. Eleven financial/control comparisons matched the independent Python Decimal calculator. Workflow validation returned no issues. These are tests of the authored profile and calculation, not a broad extraction-accuracy benchmark.

The agent may approve only when gates permit it and all goods lines are covered; it may add an evidence-based hold. The final formula enforces coverage and the gates. Provenance stays in the case record outside the pages. The prior report-template demonstration caption was removed, source-page notes apply only to their relevant cases, and an empty evidence-request list is explicit.

Latest-authored-nodes.json is the authoritative final configuration; earlier snapshots preserve the build and the initial rejected extraction. The final JSON rows, case matrix, native receipt, financial comparisons, guard checks and QA record preserve the exact evidence. Managed agent reasoning values were excluded. The visible user conversation is archived separately; the final answer falls after the pre-completion capture. No filing, payment, government release, outreach, CRM write or public sharing occurred.
