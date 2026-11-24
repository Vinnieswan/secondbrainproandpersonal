# Annual extraction cost visual — $25,000 platform scenario

Created November 24, 2026 for Vinnie's Servus presentation. This is a user-requested illustrative fee scenario, not evidence that the reduced fee has been approved or offered.

- [Presentation PNG, 3200 × 1800](servus-annual-cost-25000.png)
- [Vector SVG](servus-annual-cost-25000.svg)
- [Vector PDF](servus-annual-cost-25000.pdf)
- [Chart data](cost-data.csv) · [Assumptions](assumptions.json) · [Generator](create_chart.py)

The x axis shows total pages extracted in one year; the y axis shows annual total cost in USD. The line begins at the $25,000 annual platform fee and increases at the previously discussed $0.02 per page. A dashed horizontal line identifies the fixed fee. The labeled examples are 390,000 pages / $32,800, 1 million / $45,000, and 2 million / $65,000.

Formula: annual total = 25,000 + 0.02 × annual pages. One platform fee applies to the displayed annual period. The 390k-page example combines the rough 300k backfill and 90k ongoing annual Treasury assumptions; neither the volume nor timing is committed. Separate processing endpoints/services, implementation/review labor and taxes are outside the displayed scenario. Verify applicable scope and all-in pricing before treating it as a quote.

## Break-even comparison pending

Vinnie selected annual total cost as the comparison basis. The annual dollar amount for the internal solution has been requested and is not yet supplied. The current graphic is therefore a cost curve without a fabricated break-even point.

If the alternative is represented by a constant annual cost A, its horizontal comparison line intersects at (A − 25,000) / 0.02 pages when A ≥ 25,000. That marks a cost-parity threshold against a fixed annual spend; Reducto is below that horizontal cost to the left of the intersection and above it to the right. A real internal workload may also scale with volume, so a flat line must be identified as an assumption. A per-page internal cost model can produce a different intersection and savings direction.

## Reproduction and design

Run `python3 create_chart.py` in a Python environment with matplotlib, fontTools, and brotli. The script uses the repository's Geist and Reducto Serif fonts and current neutral-first design guidance. The PNG and vector exports were visually inspected; source math and labeled amounts were checked. SVG lettering is outlined for portable presentation rendering.
