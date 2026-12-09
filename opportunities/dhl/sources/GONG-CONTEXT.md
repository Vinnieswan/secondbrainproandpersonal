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

<!-- gong-archive-revision:fb4674d020df1889acf22595384908b94af5565e94d5d4df0ac186e4c5f48f0f -->
# DHL — historical Gong source context

Imported 2026-11-08T02:18:25.111568+00:00. These are Gong-generated summaries, not newly verified deal status. Later customer evidence takes precedence. Seller product/pricing claims are historical statements, not validated commitments. Follow the full transcripts for speaker attribution and timestamps. An action mentioned on a call is not evidence it was completed.

## 2026-11-06T07:31:07-08:00 — Reducto <> DHL | Results Review & Questions

[Full available transcript](../transcripts/meetings/gong/1113456684597104921.md) · [Original Gong call](https://us02-20917.app.gong.io/call?id=1113456684597104921)

Gong-generated summary: Ryan from Reducto discussed API functionality, document splitting, and barcode extraction strategies with Alexandre. They agreed that validating barcode data through both parsing and bounding box decoding is a viable strategy. Ryan introduced the Atlas platform for workflow management, and Alexandre expressed interest in exploring this tool to consolidate data extraction and exception handling into a single system.

- Project Status: The customer is currently reviewing documentation and beginning to run tests and upload documents to the API and studio environment.
- Exception Notifications: The customer inquired about the system's capability to notify users regarding business exceptions or mistakes, specifically when documents contain unexpected data.
- System Updates: The vendor is currently updating the locally hosted site based on feedback provided by the customer's colleague regarding document splitting and batch processing.
- Testing Resources: The vendor provided a download section containing the schema and configuration setup for the proof of delivery and inbound delivery note use cases to assist with testing.
- API Configuration: The vendor clarified that users can switch between different endpoints, such as the European Union server, by changing the subdomain in the API call.
- Pipeline Functionality: The vendor explained the "pipelines" concept, which allows embedding multiple actions like parsing and splitting into a single API call, and introduced the "R1 Mini" model for cost-effective, high-volume document parsing.
- Competitive Landscape: The customer noted that they currently utilize AI Builder, UiPath, and Abbyy, but finds the latter too restrictive because it requires specifying exact locations for data extraction.
- Platform Introduction: The vendor introduced "Atlas," a new workflow-oriented solution designed to handle data aggregation, human review, and exception management, which could potentially replace the need for external RPA or app-building tools.
- Data Requirements: The customer was unable to confirm specific requirements for inbound delivery notes, such as whether a CSV output is needed and the preferred structure for that data, and will consult with colleagues.
- Follow-up Plan: The vendor committed to emailing the updated links and resources by the end of the day and plans to mock up a workflow using the customer's documents for a future discussion on the Atlas platform.

Gong-indexed next steps (historical; completion unverified):

- Alexandre will continue testing the API and documentation, consult with the business for more samples and additional extraction requirements, and discuss the CSV output and WMS requirements with Felipe. — source seconds [147.4759979248047, 817.0159912109375, 1461.5860595703125]
- Ryan will update the locally hosted site based on Philippe's feedback and send an email to Alexandre and Philippe by the end of the day containing the updated version, links to downloads, and EU endpoint information. — source seconds [254.38600158691406, 1555.2159423828125]
- Ryan will mock up a demonstration of the "Atlas" platform using the client's specific documents and scenario for the next meeting. — source seconds [1207.9959716796875]
- Ryan will recap with Vinny regarding the "Atlas" platform to prepare for future discussions. — source seconds [1555.2159423828125]

<!-- gong-archive-revision:d4a2621bcaa92c1be179baadafe3fe34d53f4949b21d415d9766f8600e505c87 -->
# DHL — historical Gong source context

Imported 2026-11-13T14:58:24.309570+00:00. These are Gong-generated summaries, not newly verified deal status. Later customer evidence takes precedence. Seller product/pricing claims are historical statements, not validated commitments. Follow the full transcripts for speaker attribution and timestamps. An action mentioned on a call is not evidence it was completed.

## 2026-11-13T05:00:40-08:00 — DHL<>Reducto Technical Discussion

[Full available transcript](../transcripts/meetings/gong/8094787638443108287.md) · [Original Gong call](https://us02-20917.app.gong.io/call?id=8094787638443108287)

Gong-generated summary: Vinnie and Ryan from Reducto, along with Filipe and Alexandre from Dhl, discussed technical requirements for a document extraction Proof of Concept. Ryan demonstrated Reducto’s pipeline capabilities, including configuration and evaluation tools, while Filipe confirmed he would consolidate success criteria and reconnect with the team next week to align on expectations before his upcoming travel.

- Unified Model Approach: Reducto explained their unified model, which combines OCR and VLM layers into a single step to improve speed, accuracy, and cost-effectiveness.
- Independent Pipeline Management: The customer expressed a need to understand the development process and manage pipelines independently, aiming to avoid "black box" operations and ensure they can handle configurations themselves.
- No Training Required: Reducto clarified that their system does not require traditional training on customer data, as the models are pre-trained to handle various document types and structures out of the box.
- API Integration Options: The platform supports synchronous, asynchronous, and batch processing via API, with batch processing offering a cost discount for non-urgent tasks.
- Process Traceability: The customer emphasized the importance of process visibility, specifically requesting the ability to identify and recover from exceptions at specific stages without reprocessing entire batches.
- Evaluation and Testing: Reducto highlighted their evaluation tools, which allow customers to use a "golden data set" to test accuracy, prevent overfitting, and hill-climb against specific document sets.
- Confidence and Human Review: The customer inquired about monitoring model confidence over time, and Reducto discussed their emerging "Atlas" product, which supports human-in-the-loop review for exceptions.
- Processing Performance: Regarding the WMS use case, Reducto estimated processing times at approximately one second per page, noting that performance varies based on schema complexity.
- Resource Sharing: Reducto committed to sharing pipeline examples and links with the customer team to facilitate their internal testing and exploration of the platform.
- Future Action Items: The customer plans to consolidate requirements, define success criteria, and further test the platform, with a follow-up expected after their upcoming business trip.

Gong-indexed next steps (historical; completion unverified):

- Ryan will share the pipeline links and copies with Alexandre. — source seconds [2554.743896484375, 2583.52392578125]
- Filipe will define success criteria, gather additional business scenarios, and provide an update to the Reducto team next week. — source seconds [2688.833984375]
- Alexandre will test and explore the Reducto platform while Filipe is away in India. — source seconds [2688.833984375]

<!-- gong-archive-revision:3bc507b599d1d63e7eb8fe11b4ac61c7639fc9f03901df87e3becf7c0f047c18 -->
# DHL — historical Gong source context

Imported 2026-11-18T14:24:03.043987+00:00. These are Gong-generated summaries, not newly verified deal status. Later customer evidence takes precedence. Seller product/pricing claims are historical statements, not validated commitments. Follow the full transcripts for speaker attribution and timestamps. An action mentioned on a call is not evidence it was completed.

## 2026-11-17T12:35:07-08:00 — DHL NZ & Fiji <> Reducto | Cutting Manual Review

[Full available transcript](../transcripts/meetings/gong/4724601423656866180.md) · [Original Gong call](https://us02-20917.app.gong.io/call?id=4724601423656866180)

Gong-generated summary: Vinnie from Reducto, along with Todd from Dhl, discussed automating customs document processing to reduce manual labor costs and improve accuracy. Todd agreed to consult with his team regarding the project's status and facilitate an introduction to Vinnie, who proposed a proof of concept to compare Reducto’s capabilities against other solutions currently under evaluation for the New Zealand and Australia markets.

- Meeting Objective: Vinnie from Reducto introduced the company's document processing capabilities to Todd from DHL, noting existing engagement with the supply chain division and exploring support for global freight forwarding initiatives.
- Customer Pain Points: Todd is evaluating AI solutions to automate document data entry into their operating system, specifically aiming to reduce costs associated with a shared service center in Manila.
- Current Operational Workflow: The current process relies on manual data entry by an offshore team, followed by mandatory broker review for every file to ensure compliance and avoid potential fines.
- Primary Objectives: The customer's main driver is cost reduction, with an expected secondary benefit of increased accuracy and consistency in customs entries to streamline the broker validation process.
- Reducto Platform Overview: Reducto provides a platform that extracts unstructured data from various document types, such as faxes or handwritten notes, into structured formats for downstream applications without needing retooling or retraining.
- Demonstration of Capabilities: Vinnie showcased a pipeline that parses, classifies, and extracts key values like barcodes from document packets, demonstrating the ability to handle poor scan quality and non-standard document orientations.
- Automation Vision: The proposed solution aims to automate customs preparation, potentially eliminating manual offshore processing and allowing brokers to focus on exception handling, which could reduce review time from five minutes to 30 seconds per clearance.
- Financial Impact: Todd estimated the current manual process costs approximately 200,000 to 300,000 euros annually, based on 75,000 clearances per year and significant broker time investment.
- Competitive Landscape: The customer is currently investigating group-wide solutions like ICAP and a local bespoke system in New Zealand and Australia, and requested information on Reducto's specific track record in customs document preparation.
- Next Steps: Todd plans to consult with internal team members evaluating the project and will introduce them to Vinnie via email to compare Reducto against other options and potentially initiate a proof of concept.

Gong-indexed next steps (historical; completion unverified):

- Vinnie will send information to Todd and provide references for other freight companies they are currently working with. — source seconds [1374.1600341796875, 1490.5400390625]
- Todd will touch base with his team to discuss the project status and introduce them to Vinnie via email to facilitate further discussions. — source seconds [1467.449951171875]
- Vinnie will conduct a proof of concept with Todd's team to compare Reducto's performance against other solutions they are evaluating. — source seconds [1490.5400390625]

<!-- gong-archive-revision:7da00eaa1d7f8bba6f21c5151007fccf9b1ceb2eca5b6a7184644c9045652754 -->
# DHL — historical Gong source context

Imported 2026-11-18T21:27:30.482029+00:00. These are Gong-generated summaries, not newly verified deal status. Later customer evidence takes precedence. Seller product/pricing claims are historical statements, not validated commitments. Follow the full transcripts for speaker attribution and timestamps. An action mentioned on a call is not evidence it was completed.

## 2026-11-18T12:03:04-08:00 — DHL GSC | Reducto - Cutting Manual Review

[Full available transcript](../transcripts/meetings/gong/9154717036725235003.md) · [Original Gong call](https://us02-20917.app.gong.io/call?id=9154717036725235003)

Gong-generated summary: Vinnie from Reducto discussed his company’s agentic document platform with Belondon, focusing on automating document processing and reducing human hours within DHL Supply Chain. Belondon confirmed his interest in the technology and requested that Vinnie share the presentation for further internal evaluation, noting he would consult with colleagues to identify the appropriate technical stakeholder for potential future collaboration.

- Meeting Purpose: Vinnie introduced Reducto's document processing and automation capabilities to the customer representative, who is focused on cost reduction and process automation within the supply chain unit.
- Customer Priorities: The customer representative identified automation as a top priority, specifically aiming to reduce human labor hours spent on reviewing documents, interacting with web pages, and managing logistics data.
- Current Technology: The customer representative noted that the organization currently uses an existing solution for document splitting and data extraction, though they were unsure of the specific technology name.
- Reducto's Value Proposition: Vinnie explained that Reducto provides an agentic document platform that uses intelligent models to parse, classify, and extract data from unstructured, multi-lingual, or poorly scanned documents without requiring retraining.
- Cost and Efficiency: Vinnie highlighted that Reducto aims to lower costs by processing only relevant pages within a document packet, contrasting this with current solutions that may charge per page regardless of utility.
- Demonstration of Capabilities: Vinnie showcased examples of how the platform handles complex documents, such as proof of delivery and inbound delivery forms, by extracting specific values like barcodes and descriptions.
- Downstream Automation: The discussion covered how Reducto’s platform can perform downstream tasks, such as reconciling shipment documents and providing status reports, rather than just simple data extraction.
- Customer Feedback: The customer representative expressed interest in the technology but clarified that they are not the technical owner of the process and would need to consult with their operations team.
- Referral to Operations: The customer representative agreed to connect Vinnie with their OPEX head, who possesses the technical knowledge and performance metrics to evaluate the potential fit of the solution.
- Next Steps: Vinnie committed to sending a presentation and additional information about Reducto’s work with the supply chain team, while the customer representative will identify the appropriate internal contact for further engagement.

Gong-indexed next steps (historical; completion unverified):

- Vinnie will send the presentation and examples of Reducto's work with the supply chain team to Belondon. — source seconds [1218.865966796875, 1365.2559814453125]
- Belondon will consult with his team to identify the appropriate OPEX contact and introduce them to Vinnie to further discuss automation initiatives. — source seconds [1058.2559814453125, 1283.3260498046875, 1320.7860107421875]

<!-- gong-archive-revision:5782394c20953353a71169dc32e80a7fc219ba3995be62e7cc9325ec68150fcf -->
# DHL — historical Gong source context

Imported 2026-11-20T20:29:23.369492+00:00. These are Gong-generated summaries, not newly verified deal status. Later customer evidence takes precedence. Seller product/pricing claims are historical statements, not validated commitments. Follow the full transcripts for speaker attribution and timestamps. An action mentioned on a call is not evidence it was completed.

## 2026-11-20T11:00:10-08:00 — DHL <> Reducto | Cutting Manual Review Time

[Full available transcript](../transcripts/meetings/gong/371763455396960734.md) · [Original Gong call](https://us02-20917.app.gong.io/call?id=371763455396960734)

Gong-generated summary: Arth, Vinnie and Adit from Reducto, along with Ivan from DHL Global Forwarding, discussed Reducto’s agentic document platform and its potential application for automating customs and freight workflows. Ivan confirmed that while he is not currently seeking new vendors due to existing integrations, he agreed to maintain contact and may reach out if specific process gaps arise that align with Reducto’s capabilities.

- Meeting Objective: Reducto representatives met with the CIO of DHL Global Forwarding to discuss potential collaboration on document ingestion, processing, and agentic workflows to improve productivity and reduce costs.
- Current Automation Status: The customer explained that their organization is already heavily invested in AI-driven automation for customs brokerage, shipment creation, and email ingestion, with some processes reaching 70% automation.
- Reducto Value Proposition: Reducto presented their platform as an agentic solution capable of extracting unstructured data from various document types without retraining, while providing traceable citations for all extracted values.
- Customs Clearance Demo: An engineer from Reducto demonstrated a customs clearance use case, highlighting the platform's ability to reconcile data across multiple documents, such as commercial invoices and packing lists, to identify discrepancies.
- Self-Improvement Capabilities: Reducto highlighted a self-improvement layer in their agents that allows them to learn from human feedback, enabling the system to adapt to new edge cases and improve accuracy over time.
- Deployment and Pricing: The team clarified that their platform can be deployed via hosted SaaS or on-premise within a VPC, with pricing based on consumption volume, specifically the number of pages processed.
- Consulting Model: Reducto confirmed that they do not charge separate consulting fees, as their implementation support is included as part of the partnership to ensure customer success.
- Customer Feedback: The CIO of DHL Global Forwarding stated that while the technology is impressive, the company is currently satisfied with their existing vendors and internal solutions, making it difficult to justify onboarding a new provider at this time.
- Future Engagement: The customer expressed interest in keeping the line of communication open, noting that if specific existing agents underperform or new requirements emerge, they would consider re-engaging with Reducto.
- Next Steps: The meeting concluded with an agreement to stay in touch, and Reducto committed to providing a summary of the discussion as a leave-behind for the customer's future reference.

Gong-indexed next steps (historical; completion unverified):

- Adit will send a "leave behind" summary of the meeting to Ivan. — source seconds [2331.006103515625]
- Adit and the Reducto team will maintain contact with Ivan to discuss potential future use cases as they arise. — source seconds [2264.115966796875, 2320.946044921875]

<!-- gong-archive-revision:3f9ff56bfe21183907fc28df4b1b440bb2b0dbd65a7860fa8c39e56682963737 -->
# DHL — historical Gong source context

Imported 2026-12-09T16:27:49.282Z. These are Gong-generated summaries, not newly verified deal status. Later customer evidence takes precedence. Seller product/pricing claims are historical statements, not validated commitments. Follow the full transcripts for speaker attribution and timestamps. An action mentioned on a call is not evidence it was completed.

## 2026-12-09T07:01:08-08:00 — DHL<>Reducto Testing Plan and Criteria

[Full available transcript](../transcripts/meetings/gong/5971975637738515567.md) · [Original Gong call](https://us02-20917.app.gong.io/call?id=5971975637738515567)

Gong-generated summary: Ryan, Vinnie and Arth from Reducto, along with Alexandre and Filipe from Dhl, discussed the success criteria and testing timeline for a proof of concept focused on proof of delivery documents. Filipe confirmed a preference for a SaaS deployment model and agreed to establish a Microsoft Teams channel to coordinate testing efforts with Alexandre, aiming for a decision by early January.

- POC Criteria: Vinnie and Ryan reviewed the nine mandatory gates defined by Filipe for the Proof of Concept, which are intended to serve as differentiators against current solutions.
- Use Case Prioritization: Filipe confirmed that the evaluation will prioritize Proof of Delivery (POD) documents due to their dynamic nature, though other document types like invoices and packing lists may be considered later.
- Competitive Comparison: Filipe stated that the POC will be compared against IXP, noting that he does not want to involve ABBYY Vantage in this specific evaluation.
- Testing Scope: The testing will cover various European languages, including English, Spanish, French, and Italian, with Alexandre managing the document processing.
- Project Timeline: Filipe plans to coordinate with Alexandre to begin testing next week, with a goal to reach a "win decision" by early January.
- Onboarding Process: Filipe explained that full vendor onboarding at DHL is a complex, multi-month process involving IT services, procurement, and infosec, which will likely extend beyond January.
- Pricing Structure: Vinnie outlined a pricing model consisting of a $25,000 annual platform fee for SaaS, plus usage fees of approximately two cents per page for splitting and an additional two cents per page for extraction.
- Deployment Preference: Filipe indicated a preference for a SaaS deployment model over on-premise or hybrid options to simplify the onboarding and support process.
- Communication Channels: Ryan proposed establishing a Teams channel to facilitate asynchronous communication and support for Filipe and Alexandre during the testing phase.
- Next Steps: Filipe will coordinate with Alexandre to move forward with the testing, while Vinnie will provide the presentation and assist with any necessary supporting materials.

Gong-indexed next steps (historical; completion unverified):

- Filipe and Alexandre will coordinate to begin testing next week and continue through the holiday season to reach a technical win decision by early January. — source seconds [1042.0899658203125, 1098.3299560546875, 1891.5999755859375]
- Vinnie and Ryan will set up a Teams channel to facilitate asynchronous communication and support for Filipe and Alexandre during the testing phase. — source seconds [982.8599853515625, 1854.1099853515625]
- Vinnie will send the slide presentation and documentation regarding SLAs and support details to Filipe. — source seconds [1806.449951171875, 1882.2900390625]
- Filipe will consult with infrastructure/service management and internal stakeholders, including Christine and Christoph, to determine the vendor onboarding process and workload requirements. — source seconds [1268.6600341796875, 1509.1700439453125]
- Filipe will provide the larger sample of data to Alexandre to facilitate the testing process. — source seconds [567.3900146484375]
