# NextEra <> Reducto AI - Testing and Use Cases — Nov 19, 2026
- **Source:** [Granola](https://notes.granola.ai/d/not_w69bei33n1se0i) · ID `not_w69bei33n1se0i` · retrieved 2026-12-03 · coverage: notes + transcript excerpts
- **Attendees:** Sofie Netteberg (product R&D), Brian Sykes (investments), Alexander Kirsch, William Kemmerer (NextEra); Vinnie Vaswani (AE), Ryan Clymer (SE)

## Summary
- Sofie (PM in product R&D, post-reorg tech org) is the connector, not the technical evaluator; Brian Sykes made the intro via Adit.
- Primary use case: wind-technician chatbot over hundreds/thousands of GE parts manuals and troubleshooting guides heavy on schematics; image-heavy docs embed poorly, hurting RAG. Stakes: turbine downtime = lost revenue + PPA uptime penalties.
- Secondary: contracts AI over 30–40 years of PPAs (third-party ingestion today, struggles with embedded schematics); Excel parsing for M&A site-portfolio review (no specific case yet).
- Q1 planning underway; decision on pursuing Reducto needed in ~2 weeks (≈ Dec 3).
- Testing to be led by the wind-tech project's PM and engineering manager; evaluation = feed parsed manuals into the chatbot and compare answers to ground truth. Pilot volume TBD.
- Ryan shared ParseJudge (open-source) for side-by-side comparison vs. Google Document AI, Textract, Azure DI.

## Asks and commitments
- Sofie → Ryan: share a few more representative parts manuals and troubleshooting guides · due none stated
- Sofie → Vinnie: introduce the wind-tech project's tech lead and PM for a 15–20 minute working session · due none stated
- Vinnie → NextEra: set up a trial account and scope credits once the tech lead confirms pilot volume · due none stated
- Vinnie → Sofie: recap email with next steps · sent 2026-11-20 (`sources/email/2026-11-20-sofie-followup.txt`)
