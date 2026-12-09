# Hexaware: commercial deck for the Dec 9 call

Created 2026-12-08 at Vinnie's request, for the Wed Dec 9, 9:00–9:30 AM ET call with Jith (Santhosh Viswanathan invited). **Draft. Not shared with Hexaware.**

- **Deck (Claude Slides, Reducto Design System):** https://claude.ai/artifact/9NerEVfGC5EfXbHYkqn6Uh. Private to Vinnie until he shares it. Owner and date blanks can be typed into live. Downloads as PPTX or PDF.
- **At a glance:** [all seven slides in one image](2026-12-09-hexaware-commercial-deck-all-slides.png) and [PDF](2026-12-09-hexaware-commercial-deck.pdf), printed locally from the deck files on 2026-12-08 (re-rendered with slide 4b the same night) with `render_local.py` (logo and table styling differ slightly from Claude Slides).
- **Source:** [slides, CSS and index](2026-12-09-hexaware-commercial-deck-source/), same structure as the DHL Dec 9 deck. Each slide uses its own design-system colour scheme (grey and plum, slate, pine, dark slate, honey tint, rust, plum tint).

## Slides
1. **Title.** Reducto × Hexaware, commercial proposal for the Atlas mortgage workflow. Side panel: year 1 at 20,000 pages a month.
2. **What we heard from your team.** 20,000 pages a month (Santhosh, Dec 8 WhatsApp); ~90% extraction accuracy and ~300 rules mapped to document types (Hexaware's own Nov 30 results); "meets current internal requirements" (Santhosh, Nov 30). Use case and goals from the Nov 30 transcript and Adit's Dec 3 readout of Jith's ask. Blanks: peak monthly volume, next teams to onboard.
3. **How Reducto runs each mortgage packet.** Deep Split → Extract → agent step that checks rules (pass, fail, needs review) and routes each packet; in from and out to DocAI through the Atlas API.
4. **One number for the first year.** Total first: about $42,750 a year, about $3,560 a month. Lines: platform fee $25,000; document processing (Deep Split + Extract, at list) about $12,950; agent processing at $20 per 1,000 pages about $4,800. Per page, scales with volume. Aggregate and Lookup carry no charge.
4b. **What each page costs in year 1** (added 2026-12-08 at Vinnie's request; slide 4's totals unchanged). At 20,000 pages a month (240,000 a year):

    | Line | Per 1,000 pages | Per page | Year 1 |
    |---|---:|---:|---:|
    | Document processing (Deep Split + Extract) | $53.95 | $0.054 | $12,947.52 |
    | · Deep Split, at list | $40.00 | $0.040 | Included above |
    | · Extract, at list | $20.00 | $0.020 | Included above |
    | Agent processing | $20.00 | $0.020 | $4,800 |
    | Usage subtotal | $73.95 | $0.074 | $17,747.52 |
    | Platform fee | — | — | $25,000 |
    | All-in effective rate | $178.11 | $0.178 | $42,747.52 |

    The one-pager gives separate list rates for Deep Split and Extract but no separate year-1 amounts that sum to $12,947.52 (its flat estimate, $9,600 + $3,264, was replaced by the back-out). So the rates are split and the year-1 amount stays on the combined line. Footnote: usage prices are per page, so the bill scales with volume; the platform fee is a flat annual fee; Extract runs on most pages, not every page, so the combined rate is below $40 + $20. The document processing label drops "at list" because the two sub-rows say it, to keep the row on one line.
5. **From internal land to client work.** Internal DocAI land now; client engagements priced separately at partner scale. Blanks: other internal teams, first client project.
6. **Next steps to a start date.** Confirm volumes, order form, security review, target start, with owner and date blanks; ask who owns procurement and legal.

## Rules applied
- No model cost, margin or markup anywhere in the slides or speaker notes (checked by search). Those stay in the internal section of the [one-pager](../outputs/2026-12-09-pricing-one-pager.md).
- Figures match the one-pager's customer-facing table. Not a quote; the $20 per 1,000 pages line still needs Deal Desk confirmation as a plain page rate (C-0091).
- Speaker notes are customer-safe: anyone who opens the deck can read them.
