# ZeOmega — historical Gong source context

Imported 2026-10-28T19:58:20.039779+00:00. These are Gong-generated summaries, not newly verified deal status. Later customer evidence takes precedence. Seller product/pricing claims are historical statements, not validated commitments. Follow the full transcripts for speaker attribution and timestamps. An action mentioned on a call is not evidence it was completed.

## 2026-09-08T13:01:10-07:00 — ZeOmega<>Reducto Sync

[Full available transcript](../transcripts/meetings/gong/7404775354762942614.md) · [Original Gong call](https://us02-20917.app.gong.io/call?id=7404775354762942614)

Gong-generated summary: Vinnie and Joseph from Reducto, along with Nitin from ZeO, discussed the ongoing internal Proof of Concept (POC) for Reducto's parsing and extraction capabilities, which has expanded to include citation functionality and the creation of a FHIR repository. The primary goal of this POC is to gain internal buy-in from ZeOmega stakeholders and gather feedback on the business applicability of these features, particularly the ability to accurately search documents by keyword and extract data for FHIR reports. Joseph committed to providing a configuration to improve the precision of word-level citations, which is a key requirement for ZeOmega's internal teams and potential downstream customers.

- POC Purpose: Vinnie wants to understand the next steps for a formal POC regarding Reducto's parsing and extraction capabilities to integrate with ZeOmega's platform for trend analysis.
- Current POC Status: Nitin confirms they are working on an internal POC, initially for API validation, which has been postponed with a tentative completion by the end of next week.
- Expanded Scope - Citations: The POC now includes a citation feature, allowing users to search keywords within documents and see them highlighted in a UI document viewer.
- Expanded Scope - FHIR Bundling: The POC also involves bundling extracted JSON data into FHIR details to create a common repository for internal and external API use, as ZeOmega lacks a native FHIR API.
- Current Manual Process: Nitin confirms that without Reducto, the process of finding information and citations in documents is currently manual.
- POC Goal: The current POC aims to gain internal buy-in from stakeholders and gather feedback from other teams, rather than immediate deployment.
- Impact of Features: Nitin states that both parsing/extraction with citations and building a FHIR repository are considered important for the business.
- Citation Issue: Nitin demonstrates that the current citation feature sometimes fails to highlight exact words, especially for handwritten text or specific terms like "constitutional" or "fever.".
- Joseph's Solution: Joseph offers to create a schema configuration to ensure that every word, including those in "review of systems," has a bounding box for accurate citation.
- Next Steps: Joseph will provide the configuration for improved citations, and the teams will reconnect on Friday for a 10-15 minute follow-up after Nitin's internal demo.

Gong-indexed next steps (historical; completion unverified):

- Joseph will create and send a schema/configuration for per-word bounding box citations to Nitin. — source seconds [1559.364013671875]
- Nitin will confirm the date of the POC demo by Tuesday. — source seconds [1614.1639404296875]
- Nitin will test the new configuration/payload provided by Joseph to verify if word search works correctly. — source seconds [1763.1240234375]
- Vinnie, Joseph, and Nitin will meet on Friday at 2 PM CST to discuss feedback from the POC demo. — source seconds [1630.9439697265625, 1675.2340087890625]
- Nitin will notify Vinnie via email or request a follow-up meeting if any validation fails or additional information is needed. — source seconds [1785.614013671875]

## 2026-08-27T06:30:07-07:00 — ZeOmega<>Reducto Quick Sync

[Full available transcript](../transcripts/meetings/gong/8891897629894838475.md) · [Original Gong call](https://us02-20917.app.gong.io/call?id=8891897629894838475)

Gong-generated summary: Vinnie and Joseph from Reducto, along with Nitin from ZeO, discussed ZeO's Proof of Concept (POC) using Reducto's APIs for document extraction, citation, and FHIR bundle creation. Nitin's team is currently focused on extraction, with citation and FHIR bundling to follow, aiming for a demo of extraction and citation around September 4th. They plan to collaborate on testing with synthetic documents and establish a timeline for production readiness after the POC is approved.

- Previous Query: Joseph clarified his last question was about redacting/classifying 75,000 pages.
- POC Overview: Nitin's team at ZeO is building a Proof of Concept (POC) using Reducto's Parse, Extract, and Citation APIs, plus their own FHIR bundle API.
- POC Progress: Extraction is complete and under review, Citation is the next phase, followed by the FHIR bundle API development.
- Citation API: ZeO is utilizing Reducto's Citation API, specifically its bounding box dimensions for keyword search within documents.
- FHIR Bundle API: ZeO's internal FHIR bundle API will map extracted data to FHIR repository fields, creating a universal JSON bundle for patient data to be stored in their FHIR DB and accessed by other APIs.
- BAA & Data: The POC is a necessary step before a Business Associate Agreement (BAA) can be established and actual patient data can be used, as ZeO currently uses synthetic documents.
- Team & Timeline: Nitin's development team (including Baban and Deepak) is working on the POC, with a tentative demo for extraction and citation planned around September 4th or the following week.
- Collaboration Offer: Reducto (Vinnie and Joseph) offered to collaborate closely on the citation piece, given its complexity, to ensure the POC meets ZeO's success criteria.
- Next Meeting: A follow-up meeting is scheduled for next Thursday (September 3rd) at 1:30 PM CST to review ZeO's progress and outputs for the demo.
- Document Sharing: Nitin will send Reducto the 9-10 synthetic documents currently being used for the POC to allow Reducto to prepare outputs.

Gong-indexed next steps (historical; completion unverified):

- Nitin will zip and send 9-10 documents to Vinnie and Joseph for the POC. — source seconds [1025.884033203125]
- Nitin will check with his team to commit to a timeline for the POC demo and follow up with his business team to determine a tentative date for production readiness. — source seconds [695.6939697265625, 740.60400390625, 1158.8740234375]
- Vinnie and Joseph will review the documents provided by Nitin to identify specific extraction and citation requirements. — source seconds [1025.884033203125]
- Vinnie will send a calendar invite for a meeting with Nitin and Joseph on Thursday, September 3rd at 1:30 PM CST to review POC progress and align on next steps. — source seconds [1077.904052734375]

## 2026-08-03T10:00:02-07:00 — ZeOmega <> Reducto Check In

[Full available transcript](../transcripts/meetings/gong/73250228623892217.md) · [Original Gong call](https://us02-20917.app.gong.io/call?id=73250228623892217)

Gong-generated summary: Joseph and Vinnie from Reducto, along with Nitin from ZeO, discussed the need for actual client documents, particularly those with messy handwriting and poor scan quality, to validate Reducto's document processing capabilities for production. While a Business Associate Agreement (BAA) is pending for real documents, they explored an interim solution of testing with "easy" documents to accelerate member onboarding and data extraction, with Nitin agreeing to check internally for approvals and next steps. The conversation highlighted Reducto's value in automating data extraction for the FHIR repository, with a follow-up meeting planned to align the team on progress and blockers.

- Previous Call Recap: Vinnie recaps that the previous call involved testing pipelines live and ZeO wanting to run documents themselves.
- Actual Document Need: Nitin explains they were testing with AI-generated documents and Joseph suggested testing with actual BAA agreements for real client documents.
- BAA Agreement Status: Nitin is following up internally for a BAA agreement to get client consent for using actual documents, but there's no ETA.
- Messy Document Requirement: Nitin emphasizes the need to test with "messy handwritten documents," specifically those from doctors or poorly scanned copies, as AI-generated ones are too clear.
- Parallel Track Strategy: Joseph suggests running two parallel tracks: technical testing with representative documents and legal (BAA) for commercial agreement.
- Confidence in Test Data: Nitin states that even if test documents pass, they lack confidence for production without real client documents, especially for citation and parsing accuracy.
- Email Extraction Glitch: Nitin demonstrates an issue where an email address (`jqsample@email.com`) was incorrectly extracted with an additional "@" symbol (`JQ@sample@email.com`).
- Proposal for Easy Documents: Vinnie proposes starting with "easy documents" (PDFs, clearly written notes) to accelerate the process, given current manual operations, and then expanding to harder cases once a BAA is in place.
- Internal Discussion Needed: Nitin confirms that easy documents work well but needs to discuss internally with Pavan and other stakeholders for approval to move forward with even the easy documents for production.
- Project Urgency: Nitin indicates there is no fixed ETA for completing this project, suggesting it's not an urgent problem to solve for at the moment.

Gong-indexed next steps (historical; completion unverified):

- Nitin will send the last two test documents to Joseph via the meeting invite. — source seconds [820.7839965820312]
- Nitin will follow up internally with his team regarding the BAA status, the proposal to start testing with "easy" documents, and the project's next steps, then update Vinnie and Joseph via email. — source seconds [99.5739974975586, 1210.2840576171875, 1289.6639404296875, 1358.7540283203125, 1507.2840576171875]
- Vinnie will send time slots to Nitin to schedule a follow-up meeting with the team. — source seconds [1688.864013671875]

## 2026-07-08T10:00:04-07:00 — Chat with Reducto (snitin@zeomega.com)

[Full available transcript](../transcripts/meetings/gong/8013889931986531161.md) · [Original Gong call](https://us02-20917.app.gong.io/call?id=8013889931986531161)

Gong-generated summary: Vinnie from Reducto, along with Nit from ZeO, discussed ZeO's need for a document parsing tool to extract data from various document formats for FHIR responses and to digitize internal templates, aiming to reduce manual effort. Reducto demonstrated its capabilities in parsing and extracting structured data from heterogeneous documents, including handwritten notes, using advanced computer vision and language models. The next steps involve ZeO providing sample documents for Reducto to build a demonstration pipeline and a follow-up meeting to discuss Reducto's Workflows product and deployment options.

- Core Use Cases: ZeO is focused on two main use cases: 1) parsing documents from members to extract relevant fields and create FHIR responses, and 2) digitizing internal documents to create reusable templates for internal users, aiming for an HTML output.
- Current State & Challenges: The internal document template creation process is currently manual, requiring significant human intervention, which ZeO aims to reduce. The FHIR parsing for member documents is a new project.
- Document Volume & Diversity: ZeO anticipates an initial volume of 10-20K documents monthly, with potential growth into millions. Documents are highly heterogeneous, including PDFs, Word files, JPEGs, TIFFs, handwritten notes, and scans.
- Reducto's Solution Overview: Reducto is an agentic document platform that converts unstructured data from documents into structured output. It uses computer vision, OCR, and vision language models to accurately parse and extract data, addressing the limitations of LLMs with real-world document data.
- Schema Flexibility: Reducto allows for schema creation via JSON upload, natural language, or default lists, enabling extraction of specific fields regardless of their location or format within a document.
- Handling Document Complexity: Reducto's layout model and dedicated vision language models ensure accurate parsing of diverse document elements like tables, key-value pairs, and even checkboxes, maintaining semantic context and data integrity across varied formats and multi-page documents.
- FHIR Response Integration: Nit inquired about Reducto's capability to generate FHIR-compliant JSON responses, given the standardized nature of FHIR APIs.
- Third Use Case (Deepak): Deepak introduced a third use case related to a "correspondence engine," where Reducto could help configure letters within their platform by easily processing existing PDF/Word documents to generate templated outputs for customers.
- Next Steps: Vinnie offered to create a pipeline demonstration using ZeO's actual documents if provided, and suggested a follow-up meeting with a technical resource to discuss deployment, FHIR responses, and the correspondence engine use case in more detail.
- Follow-up Meeting Scheduled: A follow-up meeting was scheduled for Monday at 3:30 PM Dallas time, with Vinnie sending the invite and Nit to provide sample documents.

Gong-indexed next steps (historical; completion unverified):

- Nit will send example documents to Vinnie to facilitate the creation of a pipeline for evaluation. — source seconds [1672.5, 1967.0799560546875, 2091.0400390625]
- Vinnie will create a pipeline for the provided documents within 24 to 48 hours of receiving them. — source seconds [1672.5]
- Vinnie will send a calendar invite for the follow-up meeting scheduled for Monday at 3:30 PM Dallas time. — source seconds [2030.780029296875, 2081.89990234375, 2091.0400390625]
- Nit will forward the calendar invite for the follow-up meeting to the rest of the team. — source seconds [2091.0400390625]
- Vinnie will bring a technical resource to the next meeting to discuss deployment and workflows. — source seconds [1967.0799560546875, 2023.5799560546875]

