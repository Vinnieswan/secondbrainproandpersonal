# Median processing-cost comparison slide

Created November 24, 2026 at the user's request to compare Azure's 5.13¢ median cost/page against Reducto's quoted 2¢/page.

- [Presentation PNG, 3200 × 1800](median-cost-comparison.png)
- [Vector SVG](median-cost-comparison.svg) · [PDF](median-cost-comparison.pdf)
- [Claude Design prompt](claude-design-prompt.md)
- [Calculations and transcribed data](calculations.json) · [Generator](create_slide.py)

This is a standalone slide visual and prompt; the current Claude Design presentation was not directly opened or edited. The prompt preserves the existing deck's styling and adds one slide only.

## Calculation and coverage

The user-supplied FS Extraction Evaluation screenshots show total document processing cost in column M and page count in column O. The eight (pages, displayed USD cost) observations are (5, .50), (8, .41), (36, .48), (7, .36), (31, .46), (9, .64), (89, .46), (7, .47). The source model label is not independently verified.

Median of each document's cost/page = $0.0513392857/page, displayed as 5.13¢ or $0.05134. The Reducto quoted rate is $0.02/page. The difference relative to the median is 61.0435%, rounded to 61%.

This is a comparison against the median document-level rate. It is not a claim of 61% lower total sample cost or annual cost. The overall sample cost is $3.78/192 pages = 1.96875¢/page. Reducto usage for those pages is $3.84 before platform fees. The slide preserves this distinction in a readable footnote and excludes the platform fee and additional charges. A quoted processing rate is not a measured total-cost result.

Exports were visually inspected for proportional bars, zero baseline, readable captions and exact labels. Reproduce using Python with matplotlib, fontTools and brotli; the script uses existing repository brand fonts. No customer data was sent externally to create the chart.
