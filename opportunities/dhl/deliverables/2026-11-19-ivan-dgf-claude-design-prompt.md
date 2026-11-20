# Claude Design prompt for Ivan preserving the original deck

Current version after the user rejected the RFQ-led rewrite. Use the original Reducto for DHL.pdf, preserve its eight-slide product story and keep the primitives slide completely unchanged. Previous prompt is archived under sources/review-revisions/2026-11-19-original-deck-reset/.

```text
Use the ORIGINAL attached “Reducto for DHL.pdf” as the source deck. Do not use “Reducto for DHL global freight forwarding.pdf” as the starting point; that rewrite is not the direction I want.

Make a light adaptation for Ivan Blanco at DHL Global Forwarding. Keep the original presentation’s product story, eight-slide order, content density and visual design. The goal is to make the existing deck more relevant to freight forwarding, not to turn it into a new use-case presentation or a discovery worksheet.

DESIGN
Preserve the original backgrounds, fonts, serif headlines, plum/orange accents, logo placement, cards, diagrams, spacing and navigation:
01 Primitives → 02 Intelligence → 03 Agents → 04 Across documents.

Reuse the existing slide compositions. Do not redesign or add slides.

NON-NEGOTIABLE
Keep the original document-primitives slide completely unchanged: all five rows, API endpoint names, explanations, examples, code snippet and model strip. This is a core part of the presentation.

Do not build the deck around RFQ intake. RFQ appeared in DGF’s investor presentation, but Ivan has not identified it as his problem. Do not add an RFQ demonstration, investor-metric dashboard or blank “To establish” comparison table.

MINIMAL CHANGES TO THE ORIGINAL EIGHT SLIDES

1. THE DHL GSC OPPORTUNITY
Change the audience to DHL Global Forwarding and Ivan Blanco, CIO, VP BPO USA.
Keep the original headline:
“Lower document-processing costs without compromising accuracy.”
Keep the three original problem cards and the total-cost takeaway.
Remove GSC and Bernardo references. Use bills of lading, invoices, packing lists and customs documents as the relevant document context. Treat the opportunity as a discussion hypothesis, not a diagnosis of Ivan’s operation.

2. DHL CUSTOMER FEEDBACK
Keep the original slide and exact quotations, names, roles and dates.
Retain the existing attribution to DHL Supply Chain demos and POC review.
Do not relabel this as Global Forwarding feedback. Avoid adding large disclaimers or new evaluation banners.

3. THE BUSINESS
Keep the company overview slide unchanged, including its layout, logos and existing company figures. Do not add new claims.

4. THE PROBLEM
Keep the original headline, misread-page concept, diagram and overall composition.
Only replace the generic agent examples with these freight-related illustrations:
• Shipment enrichment agent — Captures the wrong weight
• Document indexing agent — Links a document to the wrong shipment
• Invoice processing agent — Captures the wrong invoice value
• Customs preparation agent — Copies the wrong item description
• Exception review agent — Misses a quantity mismatch
These are illustrative risks, not incidents attributed to DHL.
Keep the original page-reading example; do not fabricate a real DHL source document.

5. DOCUMENT PRIMITIVES
Keep this slide EXACTLY as in the original:
Sort /classify
Read /parse
Split /split
Extract /extract
Edit /edit
Preserve the examples, endpoint labels, citations/code and model strip. Do not replace it with an integration diagram or simplify away the technical substance.

6. INTELLIGENCE AND COST
Restore the original benchmark-and-cost slide, including its visual comparison, recall/completion figures, pricing structure and source footnotes.
Make only these factual clarifications:
• Remove the assertion that 99% is a universal threshold for straight-through processing.
• Describe 99.6% as recall on the named benchmark.
• Keep Parse pricing identified as Parse pricing, with batch pricing distinguished from time-sensitive processing.
Do not replace this slide with RFQ intake, proposed KPIs or empty evaluation cells.

7. ATLAS AGENTS
Keep the original file-view → Atlas workflow → structured output → human-review composition and the existing illustrative loan-file example. Its purpose is to explain the capability, not to claim a live DHL workflow.
Add only a short applicability caption if space permits:
“DGF applications to explore: shipment-document grouping, extraction and exception review.”
Retain the illustrative-example label. Remove the unsupported sentence claiming the other 2,411 pages automatically flow straight through.
Do not introduce a new RFQ or CW1 implementation diagram.

8. ACROSS-DOCUMENT RECONCILIATION
Keep the original three-source-card, comparison-chart and review-queue design.
Make this example freight-related using a clearly labeled illustration:
• Commercial invoice: gross weight 1,200 kg
• Packing list: gross weight 1,200 kg
• Bill of lading: gross weight 1,000 kg
Use the same consignment and gross-weight basis for the comparison.
The result should be a review flag:
“Gross weight differs across source records.”
Preserve source references and the visual explanation of why an item is flagged.
Do not impose an invented universal tolerance or imply this is an actual DHL shipment.
Replace the broad industry list with possible DGF applications: shipment enrichment, document association, invoice checks and customs-preparation support. These are areas to explore, not confirmed projects.

POSITIONING
Ivan believes DHL already has comparable solutions. Let the original product demonstration explain what is distinctive, then use the conversation to identify whether a gap exists.

HappyRobot is a relevant DGF partner connection. Keep that as brief speaker context rather than adding a new architecture slide or claiming a verified DHL-to-Reducto production route.

Keep qualifications concise in existing footnotes or speaker notes. Do not fill the slides with “proposed,” “scope to confirm” or “to establish” labels.

Deliver a separate adapted deck that looks and reads like the ORIGINAL presentation, with limited DGF-specific edits. Keep exactly eight slides in the original order.
```
