# Internal sync on Hackensack Meridian Health — Nov 17, 2026
- **Source:** [Granola](https://notes.granola.ai/d/not_5s5dxuz0cnyre9) · ID `not_5s5dxuz0cnyre9` · retrieved 2026-12-07 · coverage: notes. The account log already cites this note (`opportunities/hackensack-meridian-health/CURRENT.md`, Nov 17 entries; outcome in `deliverables/2026-11-17-internal-sync-outcome.md`).
- **Attendees:** Vinnie Vaswani (AE, organizer), Ryan Clymer (SE), Rishi Srihari (FDE), Ammar Ahmed (Reducto)

## Summary
- Use case: pharma protocols are split by nurses into individual treatment orders. Amendments arrive about every 2 weeks and nurses revise the affected orders by hand. Today these are versioned Word files in Google Drive.
- Goal: automate first-pass order generation from protocols, then apply amendments automatically. HMH expects no IT build: no custom UI and no Epic integration.
- Hard parts: retrieve a previously generated order, apply the amendment delta and write it back; reconcile manual nurse edits first. Atlas doesn't store files today.
- Storage is moving off Google Drive next year (likely SharePoint), so no Drive-specific integration.
- Fit: maps closely to lease abstraction (packet + amendments → reconciled DOCX). Document agents are the path, and Atlas is converging there anyway. The nurse review/markup loop is the net-new piece (Office SDK / editor).
- UI isn't the hard part; inputs, transformations and outputs must be workshopped first. The end-to-end scope makes it a good forcing function for the agent UI.
- Call plan with Lane: discovery first, demo second. Ask her to walk through her steps and share a protocol, the resulting orders and a sample amendment. Then build a directed demo on her documents. Slides should explain document agents conceptually; existing financial/insurance demos would confuse her.

## Asks and commitments
- Vinnie → Lane Glenn: schedule the discovery call (later that week or early next) and request a sample protocol, orders and amendment beforehand · due ~2026-11-20
- Vinnie → (team): agenda and short slide deck for the Lane call, conceptual and discovery-led · due before the Lane call
- Ryan → Rishi and Ammar: share Gong call snippets before the Lane call · due before the Lane call
