# MTM <> Reducto Pipeline Review and Next Steps — Oct 15, 2026
- **Source:** [Granola](https://notes.granola.ai/d/not_f7bslm8d2yjxu4) · ID `not_f7bslm8d2yjxu4` · retrieved 2026-12-08 · coverage: **notes only (Granola AI summary)**. Full transcript: Gong call `4815980637251243454` (see [../gong/](../gong/)).
- **Attendees:** Amanda McAtee, Aaron Ammon (MTM); Vinnie Vaswani, Joseph Hartono (Reducto)

## Granola summary (as returned)
**Use case:** paper paratransit eligibility applications (historical and incoming) for transit clients → MobilityDirect, eliminating manual entry. Challenges: out-of-order pages, multiple form versions, field-name mismatches; the current system needs exact field-title matches. Data lands in MobilityDirect's answers table, mapped to org-specific Content Builder forms. Volume: potentially a few hundred documents per week per organization, across multiple orgs. Historical backlog may be limited, so focus shifts to ongoing intake.

**Demo and fit:** pipeline built on MTM's samples, no training. Handles checkboxes, initials, signatures, tables, mixed handwriting, out-of-order pages. Schema Builder demo mapped "total charges" to a field named "amount" semantically. **MTM confirmed this solves their core blocker.** MTM is already a customer (another BU), so no new contract or formal evaluation; PHI concerns made a large eval impractical. **Decision: skip evaluation, go straight to pipeline setup.**

**Next steps:** Amanda McAtee emails the full field spec; Vinnie reworks the schema and runs semantic-mapping tests (DOB/date of birth, full/first name) before handing the pipeline back.
