# DHL customs preparation — current decision register

[Open the live Atlas workflow](https://workflows.reducto.ai/workflows/dhl-global-forwarding-nz-customs-preparation-real-documents-scenarios) and select the Shipment table. Each row contains the final record and an Edited File PDF.

12 cases / 100 goods lines: **0 approved, 11 held, 1 rejected preparation**. All cases await a human customs professional. These public documents retain their actual original destinations; they are not verified NZ import packets.

| Case | Preparation decision | Goods lines | Original destination | Printed currency / invoice total | Main blockers |
| --- | --- | ---: | --- | --- | --- |
| S01 | HOLD FOR EVIDENCE | 4 | China | USD / 1436.4 | missing packing list; missing transport; unverified packet linkage; scenario only |
| S02 | HOLD FOR EVIDENCE | 25 | PRC | USD / 68368 | missing packing list; missing transport; unverified packet linkage; invoice date missing |
| S03 | HOLD FOR EVIDENCE | 4 | PRC | USD / 9250 | missing packing list; missing transport; unverified packet linkage; jurisdiction unconfirmed |
| S04 | HOLD FOR EVIDENCE | 4 | PRC | USD / 11348.13 | missing packing list; missing transport; unverified packet linkage; missing goods description |
| S05 | HOLD FOR EVIDENCE | 20 | Singapore | USD / 35703.33 | missing packing list; missing transport; unverified packet linkage; invoice not final |
| S06 | HOLD FOR EVIDENCE | 2 | United States | $ / 54137.4 | unverified packet linkage; currency unresolved; origin evidence missing; route text difference |
| S07 | HOLD FOR EVIDENCE | 19 | Iraq | $ / 215644.38 | missing packing list; missing transport; unverified packet linkage; currency unresolved |
| S09 | HOLD FOR EVIDENCE | 1 | India | $ / 164802.86 | missing packing list; missing transport; unverified packet linkage; currency unresolved |
| S10 | HOLD FOR EVIDENCE | 4 | CHINA | USD / 114038.56 | missing packing list; missing transport; unverified packet linkage; invoice date missing |
| S11 | REJECT PREPARATION | 11 | Kenya | $ / 4303 | unsupported excise scope |
| S12 | HOLD FOR EVIDENCE | 5 | Panama | Unresolved / 36996.5 | missing transport; unverified packet linkage; currency unresolved; quantity unit unresolved |
| S13 | HOLD FOR EVIDENCE | 1 | United Arab Emirates | Unresolved / Missing | missing invoice; missing transport; unverified packet linkage; invoice identifier missing |

S01 remains an explicit hypothetical NZ scenario with NZD 978.30 statutory subtotal and unresolved preparation evidence. S11 rejects the current ordinary-goods preparation because alcohol requires excise-capable specialist handling; this is not a finding that the goods are banned.

The 100 goods lines comprise 99 invoice goods lines plus one packing-only eyewear line. The pistachio invoice also contains a separate freight charge, excluded from goods-line approval counts.

Native PDFs were generated successfully. The branded blank template was rendered and checked; actual filled-PDF visual inspection is unverified because native output retrieval was blocked by a connector handoff HTTP 400. Use the Edited File cells in Atlas to view the native PDFs.
