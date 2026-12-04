# Blue Cross NC + Reducto: Use Case Scoping & Test Success Criteria — Nov 19, 2026
- **Source:** [Granola](https://notes.granola.ai/d/not_4c141ycup6f4wi) · ID `not_4c141ycup6f4wi` · retrieved 2026-12-03 · coverage: notes + transcript excerpts
- **Attendees:** Steve Fernandes (Manager, IT Solution Delivery, Blue Cross NC); Vinnie Vaswani (AE), Ryan Clymer (SE)

## Summary
- Use case: high-volume claims document routing and downstream extraction from large unstructured packets (up to hundreds of pages); fields are scattered non-sequentially (needle-in-a-haystack).
- Current stack: UiPath, Textract, Python scripts — not unified; regex handles simple matches, inference is the hard part. Not blocked today; optimizing for scale and cost.
- Cost is the primary concern, not capability: simple high-volume routing should not carry AI per-page cost; AI spend reserved for inference-heavy outputs (e.g., medical record summaries).
- No formal accuracy benchmark yet; cost of misrouting not quantified. Modeling volume agreed: ~100,000 pages/month (~10,000 packets × ~10 pages).
- Fit: Split to reassemble logical documents, Extract only on split output; Parse kept cheap (r-1 mini / r-1 positioned vs. Azure DI).
- Steve cannot share real PHI; Reducto to build a sample pipeline on public-domain insurance/medical documents and return accuracy plus a sliding-scale cost model.
- Steve flagged a long internal approval path (architecture review, business sign-off) and wants a strong business case before escalating.
- Regroup set for Dec 3, 3 PM ET (Steve out the following week or two). Later (Dec 2 email) Steve asked to move it tentatively to Dec 22, 3 PM ET.

## Asks and commitments
- Vinnie/Ryan → Steve: build sample Split + Extract pipeline on public-domain medical record packets · due 2026-12-03, now tentatively 2026-12-22 (Vinnie's Dec 2 email says a demo pipeline is built)
- Vinnie → Steve: sliding-scale cost model at 100K pages/month · due 2026-12-03, now tentatively 2026-12-22
- Vinnie → Steve: send Dec 3, 3 PM ET regroup invite · due 2026-11-19 (invite exists; see `sources/email/2026-12-02-pipeline-review-reschedule.md`)
