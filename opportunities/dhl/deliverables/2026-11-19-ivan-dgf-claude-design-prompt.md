# Claude Design prompt for Ivan at DHL Global Forwarding

Prepared November 19, 2026. Prompt only; no presentation edited.

Attach the supplied eight-page deck and both November investor screenshots in Claude Design, then paste the text from [the prompt file](2026-11-19-ivan-dgf-claude-design-prompt.txt).

The source PDF is the design reference. This prompt requests a separate eight-slide DGF version for Ivan, retaining the company overview and scoped DSC feedback while replacing GSC audience framing and generic financial examples. It keeps DGF reported metrics separate from proposed Reducto value and illustrative examples.

## Source references

- [Corrected DGF adaptation](2026-11-19-ivan-dgf-deck-adaptation.md)
- [Unchanged PDF and screenshots](../sources/decks/2026-11-19-gsc-review/MANIFEST.json)
- [Verified DSC quotations](2026-11-18-dhl-feedback-slide/QUOTES.json)
- [KPI and relationship evidence](../sources/2026-11-19-ivan-kpi-evidence.json)
- [Benchmark and pricing review](../sources/2026-11-19-gsc-deck-review-evidence.json)

## Prompt

```text
Adapt the attached eight-slide “Reducto for DHL” presentation into a deck for Ivan Blanco, CIO, VP BPO USA, DHL Global Forwarding (DGF).

Create the adapted presentation directly, as a separate version. Preserve the original GSC deck.

DESIGN AND FORMAT
Use the attached deck as the visual authority. Keep its 16:9 format, background treatment, large serif headlines, existing body and monospace fonts, plum emphasis, restrained orange accents, rounded white cards, thin rules, spacing and Reducto logo placement. Reuse its layouts and visual components. Do not switch to a yellow DHL theme or introduce stock photography, new illustrations or a different template. Keep text and diagrams editable where possible. Cut copy before reducing font size.

Produce exactly eight slides, in the order below. This is a content adaptation using the same design.

AUDIENCE AND POSITIONING
The source deck was prepared for GSC and Bernardo Londoño. This version is for Ivan at Global Forwarding. GSC, Global Forwarding and Supply Chain must remain distinct.

Ivan has said DHL already has most of the capabilities presented and would consider buying only if something meaningfully missing emerges. Respect the automation DGF already has. Focus on the additional manual work Reducto could remove, the quality required, and the resulting operating economics.

Core message:
“Help DGF’s existing AI workflows process shipment documents with less manual intervention and lower total operating cost.”

HappyRobot is a DGF technology partner, and Reducto provides document processing for a subset of HappyRobot’s documents. This is a relevant relationship, but the precise DHL deployment route is unverified. Present a proposed fit within the existing architecture. Do not claim that Reducto already processes DHL documents through HappyRobot or propose replacing HappyRobot.

Keep this positioning practical and understated. Replace generic claims such as “superintelligent” with specific operational language.

SLIDE 1 — THE DGF OPPORTUNITY
Adapt the current opening slide, retaining its headline, three-card and bottom-takeaway layout.

Eyebrow: THE DHL GLOBAL FORWARDING OPPORTUNITY
Headline: Lower the cost of preparing accurate shipment data
Context: RFQ preparation · shipment booking · document enrichment
Audience: For discussion with Ivan Blanco, CIO, VP BPO USA

Card 1 — Less manual preparation
Extract the required information from requests and attachments to reduce re-keying.

Card 2 — Faster exception review
Make missing information and conflicting values easier to verify against the source.

Card 3 — Lower total operating cost
Evaluate processing cost together with the human review, rework and support that remain.

Bottom takeaway:
Measure the incremental improvement on one DGF workflow.

Small footer:
Proposed opportunity for discussion; workflow scope and targets to be confirmed.

SLIDE 2 — DGF’S RFQ AND BOOKING INITIATIVES
Use two balanced panels in the existing design language. Use the attached investor screenshots as factual references, not as the new deck’s design template.

Title: Supporting DGF’s RFQ and booking initiatives

Left panel — RFQ preparation
DHL-reported context:
• 1.6 million quotes per year
• Quoting time: 30 minutes to seconds
• ≥10% hit-rate lift

Proposed Reducto contribution:
Extract shipment requirements from attachments and tables into consistent quote-ready inputs.

Right panel — Shipment booking and enrichment
DHL-reported context:
• 2.5 million air/ocean booking requests per year
• 70+ fields
• Reported 40% productivity gain

Proposed Reducto contribution:
Extract required shipment fields, preserve source evidence and help reviewers resolve discrepancies before downstream handoff.

Make “DHL-reported context” visually distinct from “Proposed Reducto contribution.” Do not use a chart suggesting Reducto caused these outcomes.

Visible source:
DHL Group Investor Presentation, November 2026, pp. 38–39.

Small note:
Division-level examples; not Ivan’s confirmed US baseline or Reducto results.

SLIDE 3 — REDUCTO OVERVIEW
Retain the existing company overview slide and its visual treatment. Preserve the provided customer logos, descriptions and company figures without adding new claims or changing their meaning.

Keep this as a brief credibility introduction. Do not add more fundraising or company-history content.

SLIDE 4 — SEPARATE DHL SUPPLY CHAIN FEEDBACK
Reuse the existing customer-feedback slide, including the exact quotation wording, names, roles and dates.

Title: Early feedback from DHL Supply Chain
Subtitle: Demonstrations and initial POC review, October–November 2026

Keep the three existing quotations as separately attributed feedback. Retain a clear footer identifying the Supply Chain evaluation scope.

Do not relabel these people as DGF stakeholders, describe the feedback as GSC or DGF acceptance, or imply production deployment or achieved savings.

SLIDE 5 — WHERE REDUCTO FITS
Adapt the product-primitives design into a simple, editable workflow.

Title: A document layer for DGF’s existing workflows

Show:
Customer requests and attachments
→ Reducto document processing
→ Existing DGF agents and systems

Inside the Reducto stage:
• Identify document types and separate mixed packets where needed
• Extract the agreed fields with source citations
• Apply configured checks and provide evidence for human review

Inside the existing-workflow stage:
• Quote preparation and pricing workflow
• Shipment enrichment and existing CW1 integration
• Agent orchestration, including HappyRobot where used

Show human review as a connected handoff for missing or conflicting information.

Caption:
Proposed integration pattern; current ownership and routing to be confirmed.

Keep API names and dense JSON out of the main visual. Do not imply a live Reducto-to-CW1 connector or guaranteed automatic approval. Atlas may support document checks where useful; it is not a required replacement for existing orchestration.

SLIDE 6 — RFQ PREPARATION EXAMPLE
Replace the generic model-benchmark slide with a concrete RFQ illustration.

Title: RFQ documents into quote-ready inputs

Reuse the deck’s restrained cards and source-evidence styling.

Show three stages:
1. Request and attachment
2. Structured shipment requirements
3. Missing information routed for review

Use this clearly labeled illustrative request:
“Air freight from Chicago to Frankfurt, 1,200 kg. Dimensions not supplied.”

Show extracted fields for origin, destination, mode and weight. Highlight “Dimensions missing — review required.” Do not invent dimensions or calculate a rate.

The output feeds the existing quotation workflow. Pricing, scheduled calls, follow-up and win/loss capture remain responsibilities of the broader workflow.

Bottom measures:
Preparation minutes · required-field completeness · cost per quote-ready request

Visible label:
Illustrative example, not a DHL document or measured result.

SLIDE 7 — SHIPMENT BOOKING AND ENRICHMENT EXAMPLE
Replace the 2,412-page loan illustration with one shipment packet, reusing its input → processing → output/review layout.

Title: Shipment documents into reviewable booking data

Inputs:
Commercial invoice, packing list and transport document associated with one shipment.

Processing:
Identify documents → extract required fields → check relevant relationships → review discrepancies → hand off structured output.

Illustrative check:
Invoice: 120 pieces of Item A
Packing list: 100 pieces of Item A
Review flag: “Quantity difference — confirm whether a partial shipment is authorized.”

Use the same item and unit in both documents. Show a source reference beside each value so the reviewer can trace the discrepancy. Do not label the shipment erroneous or approved solely because the quantities differ.

Output:
Required shipment data, source references and review status for the existing receiving workflow.

Reuse the original compact output and review-queue visual style. Do not claim that all 70+ DGF fields are covered by this illustration, that CW1 is already connected, or that every unflagged page can bypass human review.

Visible label:
Illustrative workflow; fields, checks and integration to be agreed.

SLIDE 8 — COST REDUCTION AND NEXT STEP
Adapt the current reconciliation slide into an operational comparison and a clear close.

Title: Prove an improvement against the current process

Use a clean comparison layout headed “Current process” and “Proposed path.” Present these as measures to establish, without invented baseline or result values:
• Human minutes per accepted shipment
• Critical-field correctness and missed discrepancies
• Review and correction effort
• End-to-end turnaround
• Total recurring cost per accepted shipment

Show the cost model in a concise footer or takeaway:
Processing technology + remaining human review + rework + ongoing support

Treat one-time implementation separately. Distinguish released capacity from actual spending reductions or hiring avoidance. Measure incremental benefits after existing automation.

Bottom next-step statement:
Agree one US workflow, its owner, representative documents and a date to review the comparison.

Small note:
Proposed measures for discussion, not agreed targets.

CONTENT TO REMOVE OR REPLACE
Remove the GSC/Bernardo audience framing from this DGF version.
Remove the loan-file, bank-deposit, tax-return and broad financial-industry examples.
Remove the universal “99% is the bar for straight-through processing” claim and the illustrative “other 2,411 pages flow straight through” claim.
Do not present the batch Parse price as the complete workflow cost or as pricing for a seconds-level service.
Do not introduce unverified savings percentages, personal KPIs, budget, purchase intent, customer performance or production references.

FINAL QUALITY CHECK
Keep exactly eight slides and the reference deck’s design. Ensure every slide is readable, with no overflow, tiny text, stretched logos or crowded footnotes. Clearly distinguish DHL-reported program context, proposed Reducto contributions and illustrative examples.

The finished deck should help Ivan identify a specific gap worth comparing within the automation he already has. Return the adapted presentation, not another critique or a written plan.
```
