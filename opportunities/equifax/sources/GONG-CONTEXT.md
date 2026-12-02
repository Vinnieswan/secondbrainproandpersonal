# Equifax (2026-07-01) — historical Gong source context

Imported 2026-10-28T19:58:20.039779+00:00. These are Gong-generated summaries, not newly verified deal status. Later customer evidence takes precedence. Seller product/pricing claims are historical statements, not validated commitments. Follow the full transcripts for speaker attribution and timestamps. An action mentioned on a call is not evidence it was completed.

## 2026-10-20T09:30:39-07:00 — Equifax <> Reducto

[Full available transcript](../transcripts/meetings/gong/7405371036281738919.md) · [Original Gong call](https://us02-20917.app.gong.io/call?id=7405371036281738919)

Gong-generated summary: Nikhil, Sahila and Ryan from Reducto, along with Jerald from Equifax, discussed operational challenges including manual credit dispute processing, income data gaps, and form entry. Jerald prioritized these areas and agreed to facilitate an introduction between Ryan and Sundeep Mehrotra to explore potential technology-driven solutions for Equifax, while also expressing interest in future collaboration with Reducto for his own upcoming professional ventures.

- Introductions: Sahila introduced Ryan and Nikhil from Reducto to Jerald from Equifax, setting the stage for the meeting.
- Meeting Objective: Ryan outlined the goal to present research on Equifax's challenges and assess if Reducto's solutions resonate, aiming for a follow-up demo if appropriate.
- Challenge 1: Credit Report Disputes: Ryan identified manual review of credit report disputes as a pain point, which Jerald confirmed, noting they previously outsourced this and now use Google Doc AI.
- Doc AI Limitations: Jerald detailed struggles with Google Doc AI, particularly with government forms, handwriting, and inconsistent confidence levels, leading to continued reliance on third parties.
- Reducto's Differentiation: Ryan emphasized Reducto's specialized focus on document processing, excelling where Doc AI falters with complex documents, handwriting, and poor scan quality.
- Challenge 2: Income Data Gaps: Ryan highlighted issues with "The Work Number" database missing data, requiring manual review of pay stubs and W2s, which Jerald confirmed as a significant operational challenge.
- Challenge 3: Manual Form Entry: Ryan noted the extensive manual entry for HR paperwork (I-9s, W-4s, unemployment claims), which Jerald corroborated, especially for unemployment and WOTC forms.
- Equifax's Future Plans: Jerald mentioned a product initiative to modernize their UC (unemployment cost management) platform, which could influence future system investments.
- Reducto's Template-Free Approach: Ryan explained Reducto doesn't require templates or manual field marking, unlike Doc AI, offering seamless data parsing via API with minimal client effort.
- Jerald's Transition: Jerald revealed he left Equifax a month ago but offered to introduce Ryan to Sundeep Mehrotra, who manages third-party partners and has visibility into relevant business areas at Equifax.

Gong-indexed next steps (historical; completion unverified):

- Jerald will introduce Ryan to Sundeep Mehrotra at Equifax via email to facilitate a potential partnership. — source seconds [1820.7679443359375, 1835.947998046875]
- Ryan will connect with Jerald on LinkedIn and send his contact information to Jerald's personal email address. — source seconds [1802.218017578125, 1820.7679443359375, 1850.0479736328125]
- Ryan and Nikhil will coordinate a demo of the Reducto platform for Sundeep and the Equifax team. — source seconds [1749.407958984375, 1789.3580322265625]
- Ryan will follow up with Jerald regarding his new professional venture to explore potential opportunities for Reducto. — source seconds [1850.0479736328125, 1873.5780029296875]

## 2026-08-07T09:00:00-07:00 — Reducto <> Equifax 

[Full available transcript](../transcripts/meetings/gong/1410367334421171741.md) · [Original Gong call](https://us02-20917.app.gong.io/call?id=1410367334421171741)

Gong-generated summary: Reducto team members discussed their agentic document platform with Sergio from Equifax, focusing on its ability to extract structured data from diverse, unstructured documents across various Latin American countries for fraud detection and data validation. Sergio expressed interest in the solution's zero-shot accuracy and ability to handle document variations without training, aligning with Equifax's automation goals and addressing their current fragmented data processing challenges. They agreed to a follow-up technical demonstration with Sergio's team to explore specific use cases and document types.

- Meeting Purpose: The call aims to introduce Reducto's product to Sergio from Equifax Latin America, understand their document processing challenges, and explore how Reducto can support their initiatives.
- Equifax's Current Challenges: Equifax LatAm deals with complex document ingestion, particularly national ID documents from 11 different countries, for fraud detection and cross-referencing data. They use Google's Document AI but face fragmentation in their pipeline and struggle with complex, unstructured data.
- Hardest Documents: Sergio identifies national ID documents as currently challenging due to variations across countries and the need to extract specific data like addresses and expiration dates for validation. Other documents like contracts and proof of payment are also mentioned.
- Fragmentation Issue: Sergio clarifies that fragmentation refers to moving files through multiple platforms in a pipeline, not the extraction process itself, which is currently managed by Document AI. Introducing new technologies into Equifax's ecosystem is challenging.
- Reducto's Approach: Reducto is an agentic document platform that parses documents like humans do, using dedicated layout models and vision language models to decompose documents and extract structured data regardless of format or complexity.
- Zero-Shot Accuracy: Reducto's models are intelligent and require no training. They can apply a single schema to a document type (e.g., passports) and intelligently extract relevant information from various versions or regions with high fidelity.
- Deployment Options: Reducto offers three deployment options: SaaS API (zero data retention), hybrid VPC (data in customer S3, inferencing on Reducto infra), and full VPC deployment (requires customer GPUs). Hybrid VPC is recommended for data residency needs.
- Equifax's Internal Process: Sergio notes that introducing new technology at Equifax is challenging due to existing processes and the need for global software approval. They are in early stages of exploring advanced use cases and automating manual procedures.
- Timeline for Automation: Equifax's priority for Q3 is cloud migration, with automation initiatives, including document processing, expected to accelerate in Q4.
- Next Steps: Sergio will discuss internally with his team. Reducto will set up a follow-up session for Friday the 14th, potentially with an engineer, to demonstrate the product with specific document examples from Chile and Argentina.

Gong-indexed next steps (historical; completion unverified):

- Sergio will consult with his internal team regarding the project status, timelines, and potential adoption of the Reducto solution. — source seconds [1960.14404296875, 2034.2840576171875]
- The Reducto team will prepare a technical demonstration using documents from various regions (e.g., Chile, Argentina) and involve an engineer in the next meeting. — source seconds [2215.323974609375]
- Sergio and the Reducto team will hold a follow-up meeting on Friday the 14th to review the technical demonstration. — source seconds [2249.52392578125]

## 2026-08-04T08:33:31-07:00 — Reducto Intro Chat  (Attila Imecs)

[Full available transcript](../transcripts/meetings/gong/8558199411246816191.md) · [Original Gong call](https://us02-20917.app.gong.io/call?id=8558199411246816191)

Gong-generated summary: Vinnie from Reducto discussed their agentic document platform with Attila from Equifax, highlighting its ability to process complex, unstructured documents using computer vision and vision language models. Attila, however, explained that Equifax's strategic goal is to build internal solutions and empower their team, making Reducto's offering, while impressive, not a fit for their highly regulated environment and long-term internal capability development. Despite this, Attila expressed admiration for Reducto's technology and offered to recommend it to other companies.

- Meeting Purpose: Vinnie from Reducto explains the call's purpose is to discuss document processing, following Annabeth's outreach, and offers a demo.
- Attila's Motivation: Attila admits he engaged with Reducto primarily because Annabeth reached out, not due to a specific need or problem he was looking to solve.
- Equifax's Document Challenges: Vinnie highlights that companies like Equifax often struggle with "long tail" documents (messy, inconsistent types) despite internal investments in document ingestion.
- Internal Solution Decision: Attila confirms Equifax has internal teams working on document structuring and decided to build their own solution after evaluating multiple vendors.
- Rationale for Internal Build: Equifax chose to build in-house due to its size, legacy systems (mainframes), high internal skill set, and a strategic desire to invest in its own talent and cloud transformation.
- Output Destinations: Attila describes the output of their internal solution going to dashboards, external reporting, monitoring teams, regulatory security, and becoming logic/rules for ETL, with some use by LLMs in call centers.
- Confidentiality: Attila states that details about Equifax's internal document processing technology are confidential and cannot be disclosed.
- Reducto's Technology: Vinnie explains Reducto's platform uses computer vision and vision language models to parse documents like humans, excelling with complex, inconsistent, or noisy documents.
- Hard Document Challenge: Attila challenges Reducto with a specific use case: documents with strategically placed dots or lines (pattern noise) to prevent easy OCR, which Equifax uses for confidentiality.
- Strategic Misalignment: Attila concludes that while Reducto's solution is "very cool," it doesn't align with Equifax's long-term strategy of building internal capabilities and maintaining control for regulatory scrutiny and audits.

Gong-indexed next steps (historical; completion unverified):

- Annabeth will send follow-up materials to Attila. — source seconds [1537.8260498046875, 1563.696044921875]
- Vinnie will inform Annabeth of Attila's feedback regarding her absence from the meeting. — source seconds [1563.696044921875]

<!-- gong-archive-revision:9f7f23a8f812276881d63fc28dfa65c55256a0d28090fddd31b2f9308ed3de2b -->
# Equifax (2026-07-01) — historical Gong source context

Imported 2026-11-10T17:45:23.320252+00:00. These are Gong-generated summaries, not newly verified deal status. Later customer evidence takes precedence. Seller product/pricing claims are historical statements, not validated commitments. Follow the full transcripts for speaker attribution and timestamps. An action mentioned on a call is not evidence it was completed.

## 2026-11-10T08:30:44-08:00 — Reducto <> Equifax

[Full available transcript](../transcripts/meetings/gong/4967531950248514505.md) · [Original Gong call](https://us02-20917.app.gong.io/call?id=4967531950248514505)

Gong-generated summary: Ryan and Nikhil from Reducto, along with Sundeep from Equifax, discussed potential use cases for Reducto’s document AI platform within Equifax’s BPO portfolio. Sundeep requested a detailed demonstration and metrics regarding cost savings and manual effort reduction. The parties agreed to hold a follow-up meeting on the following Tuesday at noon Eastern Time to address these requirements and further evaluate the technology.

- Meeting Purpose: Ryan introduced Reducto as a document AI platform and outlined the goal of discussing how they can add value to Equifax's document-heavy workflows.
- Customer Scope: The Equifax Sourcing Manager clarified their focus is on non-IT BPO spend, including contact center, back-office, and document processing operations.
- Current Technology: The Sourcing Manager noted that Equifax is a "Google shop," currently utilizing Google Doc AI, Vortex AI, and UiPath Action Center for document processing.
- Identified Challenges: The Reducto team identified key challenges at Equifax, including high BPO costs, manual data entry for handwritten documents, and the need for better audit trails.
- Automation Status: The Sourcing Manager explained that while electronic document processing is automated, they still rely on human-in-the-loop processes for handwritten documents and verification tasks.
- Proposed Value: Reducto proposed that their platform could help consolidate vendors, reduce BPO reliance, and provide predictable usage-based pricing for document extraction.
- Decision-Making Process: The Sourcing Manager clarified that while they manage sourcing, the individual business units hold the budget and determine the priority of projects based on ROI and other initiatives.
- Potential Use Cases: The team discussed specific areas for potential application, including employer services (unemployment claims), verification services (payroll documents), and credit disputes.
- Information Request: The Sourcing Manager requested a follow-up to review Reducto's specific features, technical stack, client list, and evidence of cost savings compared to current solutions.
- Next Steps: The parties agreed to schedule a follow-up meeting for the following Tuesday at 12:00 PM to dive deeper into the requested technical and financial details.

Gong-indexed next steps (historical; completion unverified):

- Ryan will follow up with Amber regarding the remaining MSA documentation. — source seconds [39.24800109863281]
- Nikhil will finalize and send the draft document currently in his queue. — source seconds [51.987998962402344]
- Sundeep will reach out to the Equifax business unit and operations team to determine the current level of automation for verification services and pay stubs. — source seconds [1617.0279541015625]
- Ryan and Nikhil will prepare and present a follow-up deck for the next meeting covering Reducto's features, tech stack, client list, estimated cost savings, and a competitive comparison. — source seconds [1716.488037109375, 1786.93798828125, 1886.41796875]
- Ryan will send a calendar invite to Sundeep for the follow-up meeting scheduled for next Tuesday at 9:00 AM PT. — source seconds [1886.41796875]

<!-- gong-archive-revision:71f9488295b4dda9bc7ca273a00c38db3198b33d3190474b8ff4b1d3baa2514b -->
# Equifax (2026-07-01) — historical Gong source context

Imported 2026-11-17T18:16:42.564Z. These are Gong-generated summaries, not newly verified deal status. Later customer evidence takes precedence. Seller product/pricing claims are historical statements, not validated commitments. Follow the full transcripts for speaker attribution and timestamps. An action mentioned on a call is not evidence it was completed.

## 2026-11-17T09:00:13-08:00 — Reducto Demo, Equifax

[Full available transcript](../transcripts/meetings/gong/5450768919856884061.md) · [Original Gong call](https://us02-20917.app.gong.io/call?id=5450768919856884061)

Gong-generated summary: Omar, Ryan and Nikhil from Reducto, along with Sundeep from Equifax, discussed Reducto’s document processing capabilities and the Atlas workflow platform. Sundeep agreed to gauge interest among Equifax’s business units regarding a potential pilot, and the parties agreed to hold a follow-up meeting on Tuesday, December 1st, at 11:30 AM Eastern Time to discuss internal feedback.

- Competitive Positioning: The Equifax representative requested a comparison between Reducto and their current technology stack, which includes Google Doc AI, Vertex AI, and UiPath, emphasizing the need for a compelling reason to switch tools.
- Zero-Shot Capabilities: Reducto highlighted their "zero-shot" extraction technology, which allows the platform to process documents out-of-the-box without the manual template setup or retraining often required by competitors.
- Parsing Demonstration: Nikhil showcased the "Parse" feature, demonstrating the ability to extract structured data from diverse document types, including handwritten text, scanned pages, and tables, into JSON format.
- Granular Extraction: The team demonstrated the "Extract" functionality, which enables users to define specific fields for extraction, providing high-confidence results with precise bounding box coordinates and traceability.
- Workflow Automation: Nikhil introduced "Atlas," a platform layer built on the APIs that facilitates document classification, cross-referencing, and human-in-the-loop review processes for complex document packets.
- Deployment Flexibility: Reducto outlined various deployment options, including hosted APIs with zero data retention, as well as hybrid and full VPC deployments that keep data within the customer's own infrastructure.
- Scale and Experience: Reducto reported processing approximately 1.5 billion pages per month, with projections to reach 10 billion by year-end, and noted experience serving over 700 customers, including large financial institutions.
- Internal Outreach: The Equifax representative committed to contacting the Workforce Solutions (EWS) and USIS business units to determine their interest in evaluating Reducto's technology.
- Evaluation Timeline: The Equifax representative noted that due to the upcoming holiday season, any potential pilot or evaluation would likely be scheduled for December or January.
- Follow-up Meeting: The parties scheduled a follow-up call for Tuesday, December 1st, at 11:30 AM Eastern Time to discuss feedback from the internal business units.

Gong-indexed next steps (historical; completion unverified):

- Nikhil will send Ryan the link to his match highlights on YouTube. — source seconds [60.68199920654297]
- Sundeep will forward the slides provided by Ryan to the EWS and USIS business units to gauge their interest in a demo. — source seconds [1722.3719482421875, 1806.8919677734375]
- Ryan will send a 15-minute calendar invite for a follow-up meeting with Sundeep on Tuesday, December 1st at 11:30 AM ET. — source seconds [1887.0419921875, 1906.4019775390625]
- Sundeep and Ryan will meet on Tuesday, December 1st at 11:30 AM ET to touch base on the feedback collected from the business units. — source seconds [1837.491943359375, 1872.322021484375]

<!-- gong-archive-revision:517d57e7e6d9995e5771db778f839cc8f7a41c2222372cbcee450e408ea66b60 -->
# Equifax (2026-07-01) — historical Gong source context

Imported 2026-12-02T03:39:36.182Z. These are Gong-generated summaries, not newly verified deal status. Later customer evidence takes precedence. Seller product/pricing claims are historical statements, not validated commitments. Follow the full transcripts for speaker attribution and timestamps. An action mentioned on a call is not evidence it was completed.

## 2026-12-01T08:32:56-08:00 — Quick sync on next steps

[Full available transcript](../transcripts/meetings/gong/6390954644631770707.md) · [Original Gong call](https://us02-20917.app.gong.io/call?id=6390954644631770707)

Gong-generated summary: Ryan from Reducto, along with Sundeep from Equifax, discussed a partnership opportunity and identified Lon Yoder as the key decision-maker. Sundeep agreed to send an introductory email to facilitate a connection, while Ryan committed to demonstrating how his solution differentiates from the company's existing Google-based technology stack. Ryan requested that Sundeep join their initial meeting to discuss potential collaboration.

- Contact Strategy: Ryan proposed several contacts at Equifax, but Sundeep clarified that most are no longer employed there or are in operations roles without technology ownership.
- Key Stakeholder: Sundeep identified Lon Yoder as the primary contact for technology discussions, as his role in Operations and Business Enablement bridges the gap between tech and operations for both Employer Services and Verification Services.
- Introduction Plan: Sundeep committed to introducing Ryan to Lon Yoder via email, and Ryan requested that Sundeep join the initial meeting to help facilitate the conversation about Reducto.
- Technology Landscape: Equifax operates as a Google shop utilizing Dark AI, Vertex AI, and UiPath, meaning Reducto must clearly demonstrate its unique value proposition compared to the existing Google suite to secure a pilot.
- Competitive Differentiation: While Sundeep does not have access to specific performance metrics for current tools, he advised that Ryan must be prepared to explain how Reducto differentiates itself from Google and other top market solutions.

Gong-indexed next steps (historical; completion unverified):

- Sundeep will reach out to Lon Yoder and send an introduction email to Ryan to facilitate a connection. — source seconds [333.0920104980469, 516.072021484375]
- Ryan will reach out to Lon Yoder to schedule an initial meeting and CC Sundeep on the correspondence. — source seconds [319.1520080566406, 348.8819885253906, 553.4920043945312]
- Sundeep will join the initial meeting between Ryan and Lon to discuss Reducto. — source seconds [348.8819885253906, 360.72198486328125, 553.4920043945312]
- Ryan will prepare a pitch that highlights how Reducto differentiates from Google Suite and other top market tools. — source seconds [395.61199951171875, 455.9119873046875, 497.11199951171875]
