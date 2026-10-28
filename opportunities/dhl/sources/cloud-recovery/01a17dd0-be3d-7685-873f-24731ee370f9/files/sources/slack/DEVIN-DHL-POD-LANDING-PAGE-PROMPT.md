# Devin prompt: DHL Supply Chain Proof of Delivery landing page

Build a polished landing page prepared for DHL Supply Chain that introduces Reducto and showcases a “Proof of Delivery Package.”

First, find representative documents and design relevant extraction schemas. Then use those assets to build the page. The document examples should drive the demo.

## Customer context

Use this context from our DHL Supply Chain conversations:

- **October 7:** Filipe described illustrative scanned batches of roughly 300 pages containing PODs, delivery notes, invoices and confirmations. A single delivery can span multiple pages. DHL needs to identify document boundaries, group related pages and extract selected identifiers.
- **October 12:** DHL prioritized transport-document splitting and extraction. Examples included scans without separator pages, order numbers used as grouping anchors, and detailed inbound delivery notes whose line items could support comparison with a warehouse management system. Languages, layouts and handwritten annotations vary.
- **October 20:** DHL reaffirmed POD first, with splitting and extraction variants. Storage/indexing may require only one or two identifiers. Detailed delivery-note extraction also matters, particularly completeness and handwritten amendments.
- **Filipe’s example:** a document contains 10 line items, but a system returns 8 and treats the extraction as complete. He wants to understand how that failure is detected.
- Kristin wants to understand whether Alexandre can configure the platform himself for different customers and document variations.
- They care about total cost per completed POD transaction, including review effort, rather than page price alone.
- Human review is acceptable when needed; incorrectly accepting incomplete results is a major concern.

These are discovery inputs, not agreed acceptance criteria. Do not claim DHL has approved the POC, selected Reducto or achieved measured results.

This is DHL Supply Chain. Do not introduce DHL Global Forwarding’s CargoWise workflow, accuracy targets or volume estimates. Keep RFQ/RFP outside this page’s scope.

## 1. Find relevant documents

Find 6–10 publicly accessible examples of:

- Proofs of delivery.
- Signed delivery notes / goods-received notes.
- Multi-page delivery notes with continuation tables.
- Transport packets containing several related document types.

Search in English, Spanish and Polish where useful. Prioritize scans, variable layouts, handwritten corrections, stamps and signatures.

Look for genuinely long originals, ideally 10–40 pages where available, plus a longer mixed packet suitable for demonstrating splitting. These are demonstration targets, not DHL production specifications.

Distinguish:

- **A.** One delivery document spanning many pages.
- **B.** A scanned batch containing multiple deliveries.

If suitable long originals are scarce, assemble a clearly labeled demonstration packet from shorter examples. Preserve the source and original order of every page. Do not pad documents by duplicating pages.

Avoid:

- Manuals or brochures that merely contain one sample form.
- Generic invoices presented as PODs.
- Blank templates as the main extraction demonstration.
- Confidential or accidentally exposed customer records.

For each candidate, record:

- Title, publisher and original URL.
- Actual page count and language.
- Document types and relevant challenges.
- Why it fits this DHL use case.
- Reuse/display permissions or unresolved restrictions.

Public accessibility alone does not establish permission to republish. Use suitable samples or a clearly labeled synthetic substitute for the landing page. If using synthetic material, provide an answer key and never describe it as an actual DHL document.

Select the strongest examples and explain the selection.

## 2. Create two distinct extraction schemas

Generate valid JSON Schema files, example outputs and manually checked expected outputs for a subset of the documents.

### Schema A: POD splitting and minimal indexing

Purpose: separate a mixed scan and make each delivery retrievable without extracting unnecessary fields.

Suggested structure:

```text
packet_id
documents[]
  document_id
  document_type
  source_pages[]
  primary_delivery_or_order_reference
  secondary_reference, only where useful
  related_delivery_group_id
  evidence[]
unassigned_pages[]
```

Use only the one or two business identifiers needed for indexing in each configured example. Allow null or unresolved values rather than guessing.

Demonstrate:

- A delivery continuing across several pages.
- A new delivery starting without a separator sheet.
- Similar-looking reference numbers belonging to different deliveries.
- Supporting documents associated with the same delivery.

Keep document splitting separate from grouping related documents into one delivery package.

### Schema B: Detailed delivery-note extraction

Purpose: extract all required line items and preserve meaningful annotations.

Suggested fields:

```text
delivery_reference
delivery_date
line_items[]
  source_row_reference
  product_code
  description
  ordered_quantity, if present
  printed_delivered_quantity
  handwritten_delivered_quantity, if present
  unit
  shortage_or_damage_annotation
  source_pages[]
  evidence[]
document_annotations[]
signature_present: true / false / unknown
printed_total_or_row_count, if present
```

Adapt the schema to what the selected documents actually contain. These fields are proposed demo fields, not DHL-approved requirements.

Preserve printed values and handwritten amendments separately. Do not infer signature authenticity from signature presence.

## 3. Show validation and review honestly

Keep extracted facts separate from application-level validation results.

Build a separate validation/review object containing:

- Checks performed and their evidence.
- Passed, failed or unavailable status.
- `review_required`.
- Specific review reasons.

Examples:

- Missing or conflicting delivery identifier.
- Ambiguous document boundary.
- Printed quantity conflicting with a handwritten correction.
- Extracted line totals conflicting with a compatible printed total.

Only reconcile totals when the document supplies meaningful, comparable values and units. A matching total does not prove every row was captured.

Include a clearly labeled controlled failure showing 10 expected rows versus 8 returned rows. Explain that accurate values for the eight returned rows do not establish complete extraction.

Do not fabricate confidence percentages. Use confidence only where supported by the actual API response and documentation. Confidence is not a guarantee of correctness or completeness.

Report field correctness, row completeness, splitting correctness, review rate and unflagged errors separately. Do not publish an overall accuracy percentage without labeled ground truth and a defined denominator.

## 4. Build the landing page

Audience: Filipe, Kristin and Alexandre.

Suggested structure:

### Hero

“Proof of Delivery Package”

Supporting copy explaining the journey from mixed scanned documents to organized delivery records and structured data.

Label it “Prepared for DHL Supply Chain.”

### What is Reducto?

Explain in plain language how Reducto helps classify, split, parse and extract structured information from documents.

Verify product descriptions and implementation details against the [Reducto documentation](https://docs.reducto.ai/overview).

### Interactive showcase

- Original packet/document viewer.
- Split-document navigation.
- “Split & index” and “Detailed extraction” tabs.
- Schema and extracted JSON views.
- Clickable source-page evidence; use bounding boxes only when available.
- Visible validation issues and review reasons.
- Downloadable sample schemas and permitted demo assets.

### Configurability

Show a second customer/layout variant with different required identifiers or fields. Make it clear what changes in the schema.

### Evaluation

Explain the proposed measurements: correct splits, complete extraction, useful review routing, configuration effort and total cost per POD transaction. Do not invent DHL savings, pricing or acceptance thresholds.

### Documentation

Add a clear link to https://docs.reducto.ai/overview.

Use restrained Reducto branding with subtle DHL colors. Make the document demonstration the centerpiece. Keep it responsive and accessible.

## 5. Implementation and delivery

Inspect the existing repository and follow its conventions.

If Reducto credentials are available and authorized for these samples, run the examples and preserve actual outputs. Keep credentials server-side.

Otherwise, provide a clearly labeled illustrative demo and the integration steps needed to make it live. Never present hand-authored JSON as measured Reducto output.

Deliver:

- A working preview of the landing page.
- A document source register and selection rationale.
- Original sample files where permitted.
- A page-to-source manifest for assembled packets.
- Both JSON Schemas and example outputs.
- Ground truth for the demonstrated boundaries, identifiers and rows.
- Clear labels distinguishing actual runs, controlled failures and synthetic examples.
- A short list of remaining gaps before using approved DHL samples.

Do not let unsuccessful document sourcing stop the page build: disclose gaps and use clearly labeled synthetic examples where necessary.

