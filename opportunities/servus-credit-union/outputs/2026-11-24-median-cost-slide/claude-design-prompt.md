# Claude Design prompt — median cost comparison

Paste into the Claude Design chat with the existing presentation. The PNG/SVG in this folder is a visual reference; recreate the slide in the existing deck's style.

```text
Add ONE new slide to this presentation. Match the existing deck's colors, fonts, layouts, title hierarchy, spacing and footer. Reuse the closest comparison-slide layout. Leave all existing slides, theme settings and shared components untouched.

Title: Processing cost per page
Subtitle: Azure sample median compared with Reducto’s quoted rate

Create a clean horizontal bar chart with a shared zero baseline:
- Azure internal solution — sample median: 5.13¢ per page ($0.05134)
- Reducto — quoted processing rate: 2.00¢ per page ($0.02000)
- Axis: USD cents per page, from 0¢ to 6¢.
- Use the deck's existing accent for Reducto and an existing neutral for Azure. Do not add new colors.
- Label both values clearly and make the bars proportional to the values.

Add a prominent callout:
“61% below the Azure sample median”

Use this precise claim. Do not call it 61% lower total cost, annual savings, or a comparison to Azure's overall average.

Include a readable footnote in the existing footer style:
“Azure median: median of document-level cost/page across 8 financial statements. Overall Azure sample cost: 1.97¢/page. Reducto’s annual platform fee and additional charges excluded.”

Source: Servus FS Extraction Evaluation screenshots, columns M (total cost per document in USD) and O (page count). The median is calculated by dividing each document's cost by its pages, then taking the median of the eight rates. Calculations use rounded displayed costs.

Keep the slide concise and editable. Do not add break-even, ROI or volume projections. Check for clipping and overlapping labels. Add the new slide after the pricing comparison, if present; otherwise append it. Preserve the content and formatting of every existing slide.
```
