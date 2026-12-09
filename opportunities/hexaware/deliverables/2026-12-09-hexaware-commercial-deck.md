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
4b. **Unit price for each step** (added 2026-12-08 at Vinnie's request; slide 4's totals unchanged). After two revisions the same night, it shows only unit prices: one row per endpoint, the agent processing fee and the platform fee. No year-1 amounts, subtotal or all-in rate.

    | Line | Unit price |
    |---|---:|
    | Deep Split | $0.040 per page |
    | Extract | $0.020 per page |
    | Agent processing | $0.020 per page |
    | Platform fee | $25,000 a year |

    Deep Split and Extract are at list, per the one-pager. Footnote: usage prices are per page, so the bill scales with volume; the platform fee is a flat annual fee.
5. **From internal land to client work.** Internal DocAI land now; client engagements priced separately at partner scale. Blanks: other internal teams, first client project.
6. **Next steps to a start date.** Confirm volumes, order form, security review, target start, with owner and date blanks; ask who owns procurement and legal.

## Rules applied
- No model cost, margin or markup anywhere in the slides or speaker notes (checked by search). Those stay in the internal section of the [one-pager](../outputs/2026-12-09-pricing-one-pager.md).
- Figures match the one-pager's customer-facing table. Not a quote; the $20 per 1,000 pages line still needs Deal Desk confirmation as a plain page rate (C-0091).
- Speaker notes are customer-safe: anyone who opens the deck can read them.
