# Original Granola notes — DHL internal review with Ryan

Source: [Granola](https://notes.granola.ai/d/bae4162c-e701-423f-bef0-a132da6365c0); source ID: `bae4162c-e701-423f-bef0-a132da6365c0`.

Meeting: October 29, 2026, 2:54:10 PM EDT. Source updated: 4:32:55 PM EDT. Archived: 2026-10-29T20:35:11Z.

Coverage: complete returned AI summary below; private notes empty. Original metadata and eight unverified screenshot descriptions are in [the source record](2026-10-29-ryan-pod-split-barcode-notes.json). Generated notes are not the transcript. See the [full available transcript](../../transcripts/meetings/granola/2026-10-29-ryan-pod-split-barcode.md) and [CURRENT.md](../../CURRENT.md) for reconciled findings.

## Original generated summary

# DHL POC: Use Case and Requirements

- DHL wants to split a multi-document PDF by separator pages, then extract the barcode ID from the first page of each resulting document
- Barcode is always on the first page after each separator, value = unique POD (proof of delivery) ID
- Requirement is split + extract, not just one or the other
- Pipeline in Reducto Studio: “DHL POC | UC1 POD split by separator + barcode ID”
  - 15 pages reviewed; barcodes identified as linear barcodes with high confidence (model r-1)
  - Sample extracted IDs: 72111789, 00096543, 00098764, 84086809

# Accuracy, Pricing, and Competitive Position

- Reducto extracted 37 of 39 barcodes successfully; 2 flagged as unreadable
  - Unreadable ones: Reducto can return the bounding box image of the barcode so the client runs their own decoder (trivial, free tools available)
  - Barcode decoder is more reliable than OCR on the human-readable number above the barcode
- Existing solutions (e.g. UiPath) fail on cost and consistency, not necessarily accuracy
  - UiPath is template-driven; these documents vary in barcode size, position, and format
- Pricing options reviewed:
  - Split V3 (split + extract): 2.7 cents/page
  - Split V2 (split only): 2.5 cents/page
  - Parse only (client runs regex): cheapest, but loses the “Split” product story
- Win themes: price and consistency of extraction
  - Philippe has repeatedly flagged cost as the primary concern
  - Recommend framing as cost per packet (POD), not cost per page, since Philippe was hung up on per-page pricing
  - Fixed per-page pricing is itself a value prop vs. token-based competitors

# Presentation Prep for Felice Meeting

- Show: split worked, extracted 37/39, 2 unreadable cases explained with barcode image fallback
- Lead with cost per POD (median packet size x per-page rate) vs. UiPath
- Ryan can build a visual representation of results if needed
- Retain the Split product narrative; don’t pitch parse-only/regex as the solution even if cheaper

# Next Steps

- **Schedule meeting with Felice (and Philippe) for next week** (Vinnie)

  Present POC results with cost-per-POD framing and the 37/39 accuracy story.
- **Build visual representation of split and extraction results** (Ryan)

  Supports a cleaner demo for the Felice meeting.
