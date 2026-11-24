# Claude Design prompt — add the extraction cost chart

Paste the following into the Claude Design chat containing the existing presentation. The [PNG](servus-annual-cost-25000.png) or [SVG](servus-annual-cost-25000.svg) can be supplied as a visual reference; all data needed to recreate it is below.

```text
Add ONE new slide to this existing presentation containing the annual extraction cost chart below.

PRESERVE THE EXISTING DECK
- Inspect the current deck and reuse its closest chart-slide layout.
- Match its existing colors, fonts, title hierarchy, spacing, backgrounds, chart styling and footer conventions exactly.
- Do not change, restyle, reorder or remove any existing slide. Do not modify the theme, master layouts or shared components in a way that changes existing slides.
- Add the slide immediately after the pricing slide, if one exists; otherwise append it.
- Use the existing chart accent for the main line and an existing neutral for the dashed fee line. Introduce no new colors or fonts.

SLIDE CONTENT
Title: Predictable cost as extraction scales
Subtitle: Annual total = $25,000 platform fee + $0.02 per page extracted

Create an editable line chart, using the supplied chart as a reference if available.
- X axis: Total pages extracted in one year
- X ticks: 0, 500k, 1M, 1.5M, 2M
- Y axis: Annual total cost (USD)
- Y ticks: $0, $25k, $50k, $75k
- The main line is straight: y = 25,000 + 0.02x. It starts on the y axis at $25,000 and reaches $65,000 at 2 million pages.
- Draw a subtle dashed horizontal line at $25,000, labeled "$25,000 annual platform fee".
- Label these three points without overlaps:
  390k pages: $32,800
  1M pages: $45,000
  2M pages: $65,000
- Use clear axis labels, restrained gridlines and ample whitespace. Keep labels readable at normal presentation size.

SOURCE DATA
Annual pages | Annual total cost, USD
0 | 25,000
90,000 | 26,800
300,000 | 31,000
390,000 | 32,800
500,000 | 35,000
1,000,000 | 45,000
1,500,000 | 55,000
2,000,000 | 65,000

ACCURACY
- This is one annual period with one $25,000 platform fee. The fee is an illustrative proposed scenario; do not call it an approved offer or agreed customer price.
- Label the chart as a cost curve. Do not add a break-even marker, Azure comparison line, ROI or savings claim: the internal alternative's annual total cost has not been established.
- Preserve the two-cent rate and exact arithmetic. Do not substitute the Azure sample's median per-page cost.
- Use the existing footer style for: "Illustrative annual pricing scenario. Additional services and taxes excluded."

Recreate the chart with editable native chart or vector elements where possible. Preserve all data if adapting the layout. Check for clipping, overlapping labels and overflow before finishing. Leave every existing slide's content and formatting untouched.
```
