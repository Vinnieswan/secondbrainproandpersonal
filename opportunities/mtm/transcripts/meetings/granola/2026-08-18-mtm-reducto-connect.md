# MTM <> Reducto Connect — Aug 18, 2026
- **Source:** [Granola](https://notes.granola.ai/d/not_r9xa2axzz6g4i0) · ID `not_r9xa2axzz6g4i0` · retrieved 2026-12-08 · coverage: **notes only (Granola AI summary)**. Full transcript: Gong call `3270747920471070846` (see [../gong/](../gong/)).
- **Attendees:** Amanda McAtee, Aaron Ammon (software architect), Vivens Ndatinya, Rajkumar Farkiya (MTM); Joseph Hartono, Vinnie Vaswani (Reducto)

## Granola summary (as returned)
**Use case:** digitize paper paratransit eligibility applications into MTM's system (MobilityDirect). Hundreds of applicants email documents, often out of order or missing pages; no standard template (2012 vs 2025 forms); handwriting common, uploaded as images with no extractable data. Currently pulling ~10% of desired fields; the rest is manual. Core blocker: form field names don't match system fields ("Name" vs "First/Last Name"). Goal: full applicant records incl. historical paper submissions for reporting and audit; clients who applied only on paper have no profile. Competitive risk if MTM can't surface historical data.

**Gaps:** no org live with extraction yet because of the field-name mismatch; pages out of order or missing; emails bundled with applications; handwriting hardest.

**Demo:** Parse (any layout → markdown, zero-shot); Extract (semantic field matching, e.g. "first/last name" matched "patient's name"). Accuracy levers: descriptive schemas (~99% target), per-field confidence with review thresholds, optional regex validation. New model in ~2 weeks. Atlas shown as a no-code option for Amanda.

**Trial:** MTM already a customer (another team, ambulance). Extend trial credits to the Connect team instead of a new trial agreement; confirm credit allocation doesn't conflict. Amanda and Aaron to sign up in Studio under the MTM org. Joseph and Vinnie to build schemas from samples within 24–48 h. Production target: end of year; focus after Sept 15.

**Next steps:** Amanda McAtee sends non-PII sample documents; Reducto builds schemas; Vinnie confirms credit allocation; reconvene to review results.
