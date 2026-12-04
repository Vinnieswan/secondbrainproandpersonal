# Plante Moran <> Reducto | r-1 mini - Documents at 1/10th the cost — Dec 03, 2026
- **Source:** [Granola](https://notes.granola.ai/d/not_jkxpuja6q6qa6z) · ID `not_jkxpuja6q6qa6z` · retrieved 2026-12-03 · coverage: notes + transcript excerpts
- **Attendees:** Fred Deletter (Plante Moran); Vinnie Vaswani (AE), Arth Bohra (engineering), Omar Alhait (Reducto)

## Summary
- Plante Moran is building a firm-wide "holistic context layer" (lakehouse, M365, semantic layer, ontology/graph) with AI services on top.
- Document processing today runs on frontier models (Anthropic, OpenAI) via Azure; a custom VLM + OCR ensemble built ~6 months ago is now outperformed by frontier models. They re-benchmark roughly every 6 months against SME-labeled ground truth.
- Current approach pushes ~4,000 documents against a template in one shot; single-document extraction performs well. Full lineage is persisted across 9+ reusable skills.
- Fred expects to hit a wall around 88% accuracy when 99% is needed; current answers are domain SaaS (e.g., tax-specific tools) or a custom versioned skill harness.
- Target workflows: tasks that took 10–20 days and several people, e.g., financial due diligence (15 defined outputs) — effectively AI-driven ETL.
- Reducto demoed a touchless tax-prep agent: classifies a client packet, extracts and reconciles values across documents and prior year, cites to the word level, and routes conflicts (e.g., TIN mismatch) to preparer review.
- Pricing pitch: flat per-page cost vs. token billing on frontier models; materially cheaper at scale.
- Agreed path: Reducto sends a short list of value/friction points seen at peer tax firms; Fred validates with his tax team, sends hard documents, and the teams reconvene Dec 9 or 10.

## Asks and commitments
- Vinnie → Fred: send 4–5 point summary of lift and friction points observed at peer tax/accounting firms · due none stated (before follow-up)
- Fred → Vinnie: send sample documents his team has struggled with · due none stated
- Vinnie/Reducto → Fred: build custom pipelines on Fred's documents and bring results to the follow-up · due 2026-12-09/10
- Fred → Vinnie: confirm follow-up on Wed Dec 9 or Thu Dec 10 once internal feelers are out · due none stated
