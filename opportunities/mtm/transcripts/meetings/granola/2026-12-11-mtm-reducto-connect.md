# MTM <> Reducto Connect — Dec 11, 2026
- **Source:** [Granola](https://notes.granola.ai/d/not_uax7e5fbnpuicv) · ID `not_uax7e5fbnpuicv` · retrieved 2026-12-11 · coverage: notes only (11-minute recording, 9:30 AM PT). The full call is in the [Gong transcript](../gong/3552135990722174108.md).
- **Attendees:** Vinnie Vaswani (Reducto), Amanda McAtee and Aaron Ammon (MTM transit)

## Summary
- MTM processes forms from multiple transit agencies, each with agency-specific fields; 11 agencies in total, not all onboarded at first. Three samples supplied: RIPTA, MTS, Access Services.
- Vinnie showed one schema covering the three agencies, including a RIPTA 4x2 checkbox table built as an array. The model handles field-name variation (DOB vs. date of birth) and out-of-order pages.
- Recommendation: one schema won't scale cleanly past three agencies; add a classify or split step that routes each document to its agency-specific schema. Common fields (name, DOB, address) are consistent; agency-specific pages carry the variation. MTM does not need all eight remaining agencies up front and can test on its side first.

## Asks and commitments
- Vinnie → MTM (Amanda McAtee, Aaron Ammon): send the finalized schema after one more internal review, by the afternoon of 2026-12-11 · → C-0137
- Teams channel with Amanda Roth for async support and production support · already tracked as C-0032 (CSM)
- Amanda McAtee to log back into Reducto (existing credentials) · no date
