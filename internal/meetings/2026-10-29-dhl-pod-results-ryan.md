# DHL barcode extraction and split strategy with Ryan — Oct 29, 2026
- **Source:** [Granola](https://notes.granola.ai/d/not_mu1gq5wxwyrxx4) · ID `not_mu1gq5wxwyrxx4` · retrieved 2026-12-07 · coverage: notes (full transcript already saved at `opportunities/dhl/transcripts/meetings/granola/2026-10-29-ryan-pod-split-barcode.md`)
- **Attendees:** Vinnie Vaswani (AE), Ryan Clymer (SE)

## Summary
- DHL POC use case 1: split a multi-document PDF at separator pages, then extract the barcode ID (unique POD ID) from each packet's first page. Split plus extract, not either alone. Studio pipeline built.
- Ryan reported 37 of 39 barcodes extracted; 2 unreadable. Fallback: return the barcode's bounding-box image so DHL runs a free decoder, which is more reliable than OCR on the printed digits. Not customer-validated.
- Incumbents (e.g. UiPath) fail on cost and consistency more than accuracy; UiPath is template-driven while these barcodes vary in size, position and format.
- Pricing discussed (not approved): Split V3 split+extract ~2.7¢/page; Split V2 split only ~2.5¢/page; Parse-only with customer regex is cheapest but loses the Split story.
- Win themes: price and extraction consistency. Frame cost per POD (median packet size × per-page rate), not per page; fixed per-page pricing is itself a value prop against token-priced competitors.
- Presentation plan: show split working, 37/39, the 2 exceptions with the image fallback, and cost per POD vs UiPath. Keep the Split narrative.

## Asks and commitments
- Vinnie → Filipe: schedule the results review for next week · due week of Nov 2
- Ryan → Vinnie: build a visual of the split and extraction results · due before the review
