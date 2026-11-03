# DHL — historical Gong source context

Imported 2026-10-28T19:58:20.039779+00:00. These are Gong-generated summaries, not newly verified deal status. Later customer evidence takes precedence. Seller product/pricing claims are historical statements, not validated commitments. Follow the full transcripts for speaker attribution and timestamps. An action mentioned on a call is not evidence it was completed.

## 2026-10-12T06:59:46.1-07:00 — Reducto <> DHL POC Discussion

[Full available transcript](../transcripts/meetings/gong/886163057532245826.md) · [Original Gong call](https://us02-20917.app.gong.io/call?id=886163057532245826)

Gong-generated summary: Vinnie and Nikhil from Reducto discussed potential use cases for their platform with Kristin and Filipe from DHL. They agreed to prioritize intelligent document extraction as a starting point, with RFQ evaluation to follow. The meeting was abruptly ended and moved to a new link due to concerns about external note-takers and the absence of an NDA.

- Introductions: Vinnie introduces Nikhil Kumar, a solutions engineer from Reducto, to the team.
- Meeting Objectives: Vinnie outlines the meeting's goals: understanding use cases, identifying necessary document sets, and discussing the timeline and success criteria for a testing and evaluation period.
- Team Expectations: Kristin and Filipe express their desire to discuss the process for the Proof of Concept (POC), define the scope, understand the timeline, and clarify internal responsibilities.
- Initial Use Case Suggestion: Vinnie proposes RFQs (Request for Quotations) as a suitable starting use case for the evaluation.
- Two Potential Use Cases: Kristin and Filipe identify two primary use cases: RFQs and "intelligent document management" related to their extended transport process.
- Prioritizing Intelligent Extraction: Filipe and Kristin advocate for starting with the "intelligent extraction" use case, citing its immediate business relevance, higher volume, and easier internal stakeholder alignment compared to RFQs.
- Need for Focused Evaluation: Vinnie stresses the importance of a constrained focus and clear success criteria for the intelligent extraction evaluation to ensure productivity.
- NDA Requirement: Filipe offers to share production documents but realizes an NDA is not yet in place, preventing the sharing of sensitive information.
- Note-Taker Issue: The group attempts to remove external note-takers from the call due to the lack of an NDA, but encounters technical difficulties.
- Meeting Relocation: To address the NDA and note-taker issue, the participants decide to switch to a new Zoom room or a Teams meeting without the external note-takers.

Gong-indexed next steps (historical; completion unverified):

- Kristin and Filipe will send the NDA and other necessary documentation to the Reducto team. — source seconds [263.64599609375]
- Filipe will send a new Teams meeting link to Vinnie and Nikhil to continue the discussion without the AI note-taker. — source seconds [785.426025390625, 814.5460205078125, 861.406005859375]
- Filipe will align internally with the appropriate stakeholders regarding the RFQ project and the division of responsibilities. — source seconds [296.2760009765625, 424.57598876953125]
- Vinnie and Nikhil will collaborate with Filipe and Kristin to define the scope, timeline, and success criteria for the intelligent extraction POC. — source seconds [205.5959930419922, 492.8559875488281, 582.635986328125]

## 2026-10-07T07:30:49.646-07:00 — Reducto <> DHL

[Full available transcript](../transcripts/meetings/gong/1531977778111858892.md) · [Original Gong call](https://us02-20917.app.gong.io/call?id=1531977778111858892)

Gong-generated summary: Adit and Vinnie from Reducto discussed their document processing capabilities with Kristin and Filipe from DHL, focusing on challenges with multi-page document extraction and the need for cost-effective, high-confidence solutions. They proposed a trial access period for Reducto's platform, offering free credits and engineering support to test its ability to process DHL's specific document types, with a follow-up meeting scheduled to discuss data use agreements and next steps.

- Reducto's Purpose: Adit introduces Reducto as a platform helping with language models interacting with documents, aiming to understand DHL's business for a tangible use case.
- DHL Team Roles: Filipe, working with Kristin, is responsible for supporting solutions, innovation, and governance for automation platforms, including RPA and new AI tech.
- Initial Use Cases: Kristin mentions previous discussions about improving PowerPoint processing quality and RFQ pipelines as potential areas of interest.
- Filipe's Core Challenge: Filipe highlights the difficulty of processing operational documents like proof of deliveries, delivery notes, and invoices from warehouse truck drivers, which arrive in large, varied, multi-page batches.
- Document Splitting Problem: The main issue is efficiently splitting large scanned documents (e.g., 300 pages) into individual records, as documents can range from one to multiple pages and include mixed types, making extraction of specific IDs challenging.
- Current Approach & Limitations: DHL currently uses a hybrid approach with free OCR, LLMs, and agents for splitting, but struggles with confidence levels and the high cost of traditional IDP vendors who charge per page.
- Reducto's Value Proposition: Vinnie explains Reducto as an agentic document platform that takes unstructured data from any document type (including tables, charts, handwritten notes, poorly scanned copies) and puts it into a structured format for downstream applications, emphasizing accuracy and cost-effectiveness.
- Reducto's Capabilities: Vinnie demonstrates Reducto's ability to parse documents, maintain semantic context, extract data from complex figures and tables (like those in PowerPoints), and process RFQs without retooling for varied formats.
- Trial Proposal: Adit proposes a trial license with free credits and solutions engineer support, focusing on a specific use case and data distribution to test Reducto's capabilities on DHL's documents.
- Next Steps: Kristin and Filipe agree to discuss internally and schedule a follow-up call to finalize the trial scope, data use agreements, and tactical next steps for a POC.

Gong-indexed next steps (historical; completion unverified):

- Kristin and Filipe will discuss internally how to proceed with the trial/POC and check with Caterini regarding the data use agreement. — source seconds [1696.5260009765625, 1779.7060546875, 2001.4659423828125]
- Vinnie will send a calendar invite for a 15-minute follow-up meeting on Monday or Tuesday to discuss data use agreements and tactical next steps. — source seconds [1842.365966796875, 2026.885986328125]

## 2026-08-31T10:01:02-07:00 — Reducto <> DHL

[Full available transcript](../transcripts/meetings/gong/7358347227238969902.md) · [Original Gong call](https://us02-20917.app.gong.io/call?id=7358347227238969902)

Gong-generated summary: Vinnie and Josh from Reducto, along with Emtiazahamed from DHL, discussed DHL's significant challenges in automating the extraction of data from highly varied and complex commercial documents for their global logistics operations, particularly for integration with CargoWise One. Emtiazahamed, co-leading DHL's ICAP team, highlighted the need for a "unicorn solution" capable of achieving 98-99% accuracy across diverse document types and languages, without extensive manual configuration, to address the current limitations of their LLM-based systems which struggle with latency and accuracy on long, heterogeneous documents. Reducto proposed their agentic document platform, which reads documents like humans do, offering zero-shot accuracy and classification capabilities, leading to a planned follow-up meeting with Emtiazahamed's director to demonstrate tailored pipelines using DHL's sample documents under NDA.

- Iman's Role & DHL Automation: Iman works for DHL's GPAM team, specifically ICAP (Intelligent Capture), which handles automation and software for internal processes like customs and shipment declarations, aiming to automate manual data entry into Cargowise One.
- Manual Workload Challenge: Previously, details were manually typed from PDFs into tracking software, leading to massive manual workload for hundreds of millions of shipments annually, which RPA and document extraction tools like DataCap and OCR tried to address.
- Current Tool Limitations: DHL's existing automation tools, including LLMs, are not sufficient, particularly in core extraction accuracy and handling diverse document layouts, leading to inadequate results for their objectives.
- Heterogeneous Document Problem: The main challenge is the vast number of heterogeneous document types, formats, and languages from hundreds of suppliers globally, causing existing models to break down due to layout changes and varied terminology.
- Workflow & Data Flow: The ICAP team's workflow involves document ingestion, classification, assigning to users/processes, extraction based on global/user-specific prompts, and sending structured data via API to Cargowise One (90% of use cases) or other systems.
- Accuracy & Latency Issues: Major problems include latency with long documents (e.g., 100-page PDFs with 500+ line items), where LLMs "lose it" and miss critical information, and the need for 98-99% accuracy, with only OCR issues being acceptable.
- Schema Management: DHL has developer guidelines and schemas for desired extraction fields, but managing country-specific prompts for 150 countries and thousands of customers is not scalable or sustainable, as users struggle with prompting.
- Desired Solution: The ideal solution would allow users to remove unwanted fields from a comprehensive global extraction rather than building prompts from scratch, but cost-efficiency for extracting many fields for few needs is a concern.
- DHL's Scale & Structure: DHL is a global entity comprising 150 companies, making tool adoption and decision-making complex, with the ICAP team's solution being a global tool handling 80-100 million pages annually.
- Next Steps: Iman will discuss with his boss about providing sample documents for Reducto to build pipelines, potentially requiring an NDA, and then reconvene next week with his boss to review the results.

Gong-indexed next steps (historical; completion unverified):

- Vinnie will send the meeting recording, a recap email, and an invite for the next meeting to Iman. — source seconds [660.573974609375, 3671.48388671875, 3730.14404296875]
- Iman will consult with his boss regarding the NDA process and provide sample documents to Vinnie. — source seconds [3520.323974609375, 3580.083984375]
- Vinnie and Iman will reconvene next Tuesday at 11 AM Pacific Time to discuss the pipelines and showcase the solution to Iman's boss. — source seconds [3565.0439453125, 3599.18408203125, 3610.904052734375]
- Vinnie will send logistics and shipping-related use cases or PDFs to Iman. — source seconds [3641.98388671875]
- Josh will touch base with Vinnie later today after speaking with Mel. — source seconds [569.4639892578125]

<!-- gong-archive-revision:7738dc805c9647898096081322d5e75138fa7b06a9dea9e59894df83228fd530 -->
# DHL — historical Gong source context

Imported 2026-11-03T16:41:03.740Z. These are Gong-generated summaries, not newly verified deal status. Later customer evidence takes precedence. Seller product/pricing claims are historical statements, not validated commitments. Follow the full transcripts for speaker attribution and timestamps. An action mentioned on a call is not evidence it was completed.

## 2026-11-03T07:30:06-08:00 — Reducto<>DHL Sync on Testing and Next Steps

[Full available transcript](../transcripts/meetings/gong/6511499625375207817.md) · [Original Gong call](https://us02-20917.app.gong.io/call?id=6511499625375207817)

Gong-generated summary: Melanie, Vinnie and Ryan from Reducto, along with Filipe from Dhl, discussed technical requirements for a warehouse management system integration and data extraction strategies. Filipe committed to providing specific data points for testing, and the participants agreed to hold a follow-up meeting on Friday to structure the testing phase and define the scope for a potential full-scale business deployment.

- Project Objectives: The customer is seeking a vendor strategy to standardize document extraction for their Warehouse Management System (WMS) across various regions, aiming to solve specific operational problems that other vendors have not yet addressed.
- Infrastructure Context: The customer explained that DHL currently lacks a centralized Document Management System (DMS), with different regions using fragmented tools, and they are working to build a standardized end-to-end product that integrates with their "My Supply Chain" interface.
- Proof of Delivery POC: The Reducto team presented a proof-of-concept for extracting data from proof-of-delivery documents, demonstrating the ability to separate sections based on barcodes and separator pages.
- Data Handling Clarification: A discussion occurred regarding how to handle documents with duplicate barcodes or missing separator pages, with the customer representative agreeing to consult their business team to determine if these should be treated as single or split sets.
- Technical Extraction Capabilities: The Reducto team highlighted their ability to decode barcodes even in poor-quality scans and suggested using these decoded values as a reliable cross-reference point for data extraction.
- Inbound Delivery Note Schema: The Reducto team demonstrated a preliminary extraction structure for inbound delivery notes, organizing data by box number and item, and requested confirmation on whether this schema aligns with the customer's requirements.
- Integration and Matching: The customer clarified that the goal is to match extracted data with their WMS using SKU IDs, and they prefer that Reducto provides the output, after which the customer will handle the comparison logic.
- Data Field Prioritization: The customer identified mandatory fields for extraction, including order number, item code, description, and quantity, while noting that other fields like units and batch expiration dates are secondary.
- Accuracy Concerns: The customer expressed concern regarding potential accuracy degradation when using LLMs for broad extraction, prompting the Reducto team to explain how their platform can serve as a reliable first step to improve downstream LLM performance.
- Next Steps: The customer agreed to send the specific data requirements to the Reducto team, with plans to reconvene on Friday to discuss the structure of a potential test or proof-of-concept.

Gong-indexed next steps (historical; completion unverified):

- Filipe will send the identified data points (order number, item code, description, and quantity) to the Reducto team and follow up with the business regarding the duplicate barcode issue, separator page splitting, and the "complicated scenario" (QR codes) to potentially involve them in the next meeting. — source seconds [647.9940185546875, 721.2639770507812, 1224.6839599609375, 1837.4239501953125]
- Ryan will send the specific questions and document examples raised during the meeting to Filipe via email. — source seconds [647.9940185546875, 1896.573974609375]
- Vinnie, Ryan, and Filipe will reconvene on Friday to structure the test and determine the scope of documents for the proof of concept. — source seconds [1896.573974609375]
