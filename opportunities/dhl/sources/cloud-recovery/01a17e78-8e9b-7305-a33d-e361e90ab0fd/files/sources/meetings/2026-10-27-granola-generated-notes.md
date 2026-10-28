# Granola generated meeting notes — not a full transcript

Title: Reducto <> DHL Supply Chain — POD POC Working Session
Provider: Granola get_meetings
Source ID: 3bed5fc3-ff28-4868-8e47-0b2d36453cb1
Source: https://notes.granola.ai/d/3bed5fc3-ff28-4868-8e47-0b2d36453cb1
Event: 2026-10-27T15:00:00.000Z (October 27, 2026, 11:00 AM America/New_York)
Retrieved: 2026-10-28T15:15:14.426Z
Coverage: complete summary section returned for this meeting; private notes were empty. Known participants: Vinnie Vaswani, Alexandre Toshio, Filipe Macias Franco, Ryan Clymer. Attachments were not requested or recovered. Summary is preserved as provider-generated text and may simplify the transcript (for example, it calls the pending agreement a master agreement, while the transcript only says agreement).

# Meeting Context and Agreement Status

- NDA signed; master agreement still pending legal review
  - Filipe sent Reducto’s comments to DHL legal; expects signature soon
- Filipe collecting POD samples from multiple business units and regions
  - Progress slow due to large-org stakeholder alignment
  - APAC use cases flagged: Japan, Taiwan, Singapore/Malaysia (Japanese docs confirmed)

# Use Case 1: POD Splitting (Transportation)

- Core problem: bulk scanned POD packets need splitting by individual delivery
  - Drivers collect signatures across multiple stops, return a pile of paper, scan everything at once
  - Separator pages (DHL-branded, 4 barcodes) used in some cases but not universal
  - Without separator: model must infer delivery boundaries from content (e.g., “Proof of Delivery” header, barcode/delivery number)
- Sample reviewed: 2352_001_Antonella.pdf (52 pages) and POD Scan Example.pdf (15 pages)
  - Mix of document types per packet: delivery notes, pallet control sheets, invoices, uplift notes, gate passes, claim forms
  - Suppliers include Kellogg’s, Reckitt Benckiser, MARS; documents from South Africa, Spain, Germany
  - Scan quality varies; some pages rotated or low resolution
  - Language variation expected, especially cross-border Europe and APAC
- Key extraction field: delivery number (likely matches barcode value; needs validation with business)
  - Naming convention varies by region; Filipe to confirm exact must-have fields with business units
- Competitive context: UiPath IDP and ABBYY can extract correctly but charge per page (range: 4–8 cents/page all-in)
  - Business objects to paying for 15 pages when only the delivery number on page 1 is needed
  - DHL also tested regex + free OCR as a low-cost fallback; unreliable on poor-quality scans
  - Agents explored as cost alternative (pay for reasoning, not per page); worked on clean docs, not stress-tested
- Reducto approach: use **Split** (not Classify) for this use case

# Use Case 2: Warehouse Inbound Delivery Extraction

- Core problem: extract line-item data from inbound delivery notes to match against WMS (2-way match)
  - Goods received vs. paper vs. WMS system must align; damages and partial deliveries also captured
  - High SKU count, many suppliers, highly variable document formats and column structures
- Sample files reviewed (Case 2 folder): Fervik, Millàs, DACSA, PAPSTAR Ibérica, and others (Spanish-language albaranes)
  - Documents include packing lists, delivery notes with lot numbers, handwritten annotations, and highlighted quantities
  - Example: PAPSTAR 6-page albarán with 100+ line items (finger food, cutlery, catering supplies)
  - Supplier names in docs may not match WMS naming exactly (e.g., “50 Fingerfood Pinza bambú” vs. system entry)
- Prior extraction attempts with UiPath: missed rows when multiple lines shared the same product (e.g., 3 lines of tomato sauce treated as one)
- Schema needs to be structured, not freeform: WMS matching requires consistent field alignment
  - Must-have fields discussed previously with business (Filipe to re-share that email thread)
  - Units vary: CT = boxes in some docs, KG in others; unit of delivery preferred over unit of measure
- Agent-based matching to WMS likely needed for fuzzy name reconciliation

# Competitive and Commercial Dynamics

- Current vendor range: UiPath IXP, ABBYY, Microsoft AI Builder; all priced per page (4–8 cents all-in)
- Business case for Reducto: cost-effective processing where irrelevant pages are not charged at extraction rates
  - Classification cheaper than extraction; key question is whether Reducto can avoid charging for non-POD pages
- Cost ultimately passed to DHL’s customers; digitalization increasingly expected as a default service, not a premium
  - Margin benefit is shared (win-win), not purely DHL upside; risk of commoditization over time
- Filipe wants a concrete price comparison for both use cases before presenting to business units
  - Website pricing insufficient for these specific scenarios; needs a tailored discussion

# Next Steps

- **Share Case 1 and Case 2 sample files with Reducto** (Filipe)

  Include prior email thread with must-have vs. good-to-have fields for Use Case 2.
- **Validate delivery number as the key extraction field with business units** (Filipe)

  Confirm whether barcode value matches delivery number and clarify naming convention patterns.
- **Build initial Split pipeline for Use Case 1 and share results** (Vinnie, Ryan)

  Target turnaround of 1–2 days once sample files are received; reconvene later this week.
- **Discuss pricing for both use cases on follow-up call**

  Filipe needs a concrete number to present to business units; website pricing not sufficient.
