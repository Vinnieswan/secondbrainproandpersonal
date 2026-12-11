<!-- gong-archive-revision:7993162c46ea150fe6caa6275103c3820713b1303529de7d72bbd2c9e2485173 -->
# MTM — historical Gong source context

Imported 2026-12-04T20:05:13.066Z. These are Gong-generated summaries, not newly verified deal status. Later customer evidence takes precedence. Seller product/pricing claims are historical statements, not validated commitments. Follow the full transcripts for speaker attribution and timestamps. An action mentioned on a call is not evidence it was completed.

## 2026-12-02T10:29:34-08:00 — MTM / Reducto Subscription Review

[Full available transcript](../transcripts/meetings/gong/4762306512862267989.md) · [Original Gong call](https://us02-20917.app.gong.io/call?id=4762306512862267989)

Gong-generated summary: Vinnie and Grace from Reducto, along with Max from MTM, discussed transitioning MTM to an enterprise-level plan to address security, compliance, and access management needs. The parties agreed to establish a Microsoft Teams channel for communication and scheduled a follow-up meeting for the 9th at 1:30 PM ET to further evaluate contract options and usage requirements with Jeffrey.

- Project Expansion: MTM is looking to expand their use of Reducto across multiple teams and is seeking an enterprise-level plan to accommodate growth and improve administrative controls.
- Enterprise Requirements: Max identified a need for enterprise-level features, including Active Directory or Microsoft Entra ID integration, security controls, audit tools, and better cost and budget management.
- Team Introductions: Vinnie Vaswani from the GoToMarket team and Grace Riley, the Customer Success Manager, introduced themselves as the primary points of contact for MTM at Reducto.
- MTM Roles: Max serves as a senior architect at MTM focused on cloud infrastructure, while Amanda acts as the director of product for the claims and billing department.
- Current Usage: Amanda noted that MTM's primary use of Reducto is for ambulance claims, with a significant increase in volume observed during October and November.
- Future Use Cases: MTM is exploring additional use cases for Reducto, including a new transit system project led by Amanda McAtee and a credentialing project involving Sean McNeely.
- Communication Improvements: To address missed product updates, Vinnie and Grace agreed to help MTM establish a shared Microsoft Teams channel for better communication and support.
- Usage Analysis: Grace presented a dashboard showing that MTM's traffic is bursty and confirmed that Reducto tracks usage based on the number of pages processed.
- Next Steps: Vinnie committed to providing pricing for an enterprise plan and usage projections for the next 12 months to be reviewed with Jeff Chambers.
- Follow-up Meeting: The team scheduled a follow-up meeting for next Wednesday at 12:30 PM Central Time to include Jeff Chambers in the discussion.

Gong-indexed next steps (historical; completion unverified):

- Vinnie will work with Microsoft admins to set up a shared Teams channel, and Max will coordinate with his IT team and Jeff Chambers to facilitate this on their end. — source seconds [1227.10400390625, 1249.364013671875]
- Grace will investigate how Reducto sends product updates to Teams and ensure the communication gap is filled. — source seconds [1288.6839599609375]
- Vinnie will prepare and provide pricing for the enterprise plan, incorporating current and projected usage for the next 12 months. — source seconds [1364.404052734375]
- Vinnie will send a calendar invitation for a follow-up meeting with Max, Amanda, and Jeff for next Wednesday, the 9th, at 12:30 PM CT. — source seconds [1591.64404296875]

## 2026-10-15T11:59:46-07:00 — MTM<>Reducto Pipeline Review and Next Steps

[Full available transcript](../transcripts/meetings/gong/4815980637251243454.md) · [Original Gong call](https://us02-20917.app.gong.io/call?id=4815980637251243454)

Gong-generated summary: Vinnie and Joseph from Reducto, along with Amanda and Aaron from MTM, discussed Reducto's solution for extracting data from historical and incoming paper applications into MTM's Mobility Direct system, addressing challenges like varied document versions and field names. Reducto demonstrated its ability to semantically understand and map diverse field names to consistent data points, which MTM confirmed directly solves their problem of manual data entry and lack of reportable historical data. The next steps involve MTM providing Reducto with a list of desired data points for schema refinement, followed by processing documents, with Reducto offering expedited access given MTM's existing client status.

- Problem Statement: MTM needs to extract information from historical and incoming paper applications (with varying formats, handwriting, and page order) into their Mobility Direct system to reduce manual entry and enable reporting.
- Current System Issues: MTM's existing system struggles with out-of-order pages, different application versions, and non-exact question matches (e.g., "date of birth" vs. "DOB"), resulting in low accuracy.
- Reducto's Solution: Vinnie created a pipeline to parse MTM's documents and a suggested schema, highlighting that no training was required for the parsing process.
- Semantic Mapping: Joseph demonstrated Reducto's capability to semantically map different field names (e.g., "total charges" to "amount," "payment deadline" to "due") without explicit configuration, addressing MTM's key challenge of varying terminology.
- Data Integration: The extracted information will be fed into MTM's Mobility Direct database, specifically an answer table, to map paper form values to custom organizational forms created via their Content Builder.
- Business Impact: This solution will enable MTM to digitize paper records, allowing for reporting and tracking of data that is currently inaccessible when stored only as physical documents or uploaded PDFs.
- User Base: MTM's clients are transit companies, and the end-users filling out these applications are individuals receiving transportation services, often manually due to lack of internet access.
- Evaluation Approach: Aaron and Amanda believe the solution addresses their core problem and question the necessity of a lengthy evaluation given MTM is already a Reducto customer and the test documents provided seem promising.
- Next Steps: Vinnie suggests skipping a formal evaluation and directly providing MTM access to the pipeline, as they are an existing customer, to process documents.
- Action Item: Amanda will provide Vinnie with a detailed list of desired fields to be extracted, allowing Reducto to refine the schema and run tests for semantic mapping.

Gong-indexed next steps (historical; completion unverified):

- Amanda will email Vinnie a list of the specific fields that need to be extracted from the documents. — source seconds [1492.946044921875]
- Vinnie will rework the extraction schema based on Amanda's requirements and perform tests to ensure accurate data extraction across varying document formats. — source seconds [1492.946044921875]
- Vinnie and Joseph will provide the pipeline to Amanda and Aaron to begin processing documents and provide pricing information for the project. — source seconds [1173.9959716796875, 1259.696044921875, 1492.946044921875]

## 2026-08-18T13:30:28-07:00 — MTM <> Reducto Connect

[Full available transcript](../transcripts/meetings/gong/3270747920471070846.md) · [Original Gong call](https://us02-20917.app.gong.io/call?id=3270747920471070846)

Gong-generated summary: Vinnie and Joseph from Reducto, along with Aaron and Amanda Mcatee from MTM, discussed MTM's need to extract data from inconsistent, often handwritten, historical and new documents for reporting and complete record-keeping, a challenge their current system struggles with. Reducto demonstrated its Studio platform, highlighting its ability to semantically understand and extract data from varied document layouts with high accuracy, even from handwritten text. As next steps, Amanda will provide sample documents for Reducto to build and optimize schemas, and MTM will test Reducto Studio with the goal of implementing the solution by year-end.

- Introductions: Joseph (Reducto Solutions Engineer) and Vinnie (Reducto Account Executive) introduced themselves to Amanda Mcatee (MTM Senior Business Analyst) and Aaron Ammon (MTM Software Architect).
- MTM's Core Need: Amanda explained her team needs to implement Reducto for their Mobility Direct website, which handles user-uploaded documents for transportation certification, aiming to extract data from these documents.
- Document Variability Problem: MTM receives hundreds of applicant documents that are often out of order, incomplete, and lack a standard template, with multiple historical versions (e.g., 2012 vs. 2025 forms).
- Current Extraction Limitations: Their existing system fails to extract data when field names don't match exactly (e.g., "name" on document vs. "first name, last name" in system), leading to only 10% data extraction and significant manual input.
- Digitization Goals: MTM aims to digitize years of paper and handwritten applications to enable comprehensive reporting and maintain complete client records, as many applicants currently lack digital profiles.
- Reducto's Solution - Parse & Extract: Joseph demonstrated Reducto's Parse API (to get all page content into markdown regardless of layout) and Extract API (to semantically pull specific data like names, even from varied labels like "patient's name").
- Handling Inaccuracies: Joseph explained Reducto uses descriptive schemas for 99% accuracy, returns confidence scores for human review thresholds, and can handle complex handwriting and formatting.
- Reducto Studio for MTM: Aaron inquired about using Reducto Studio (the GUI) for schema creation, which Amanda confirmed would be helpful for her to define and test data extraction.
- Trial Offer: Reducto offered MTM a trial agreement with full access to Reducto Studio and free credits to test documents, with Joseph and Vinnie offering to help optimize the pipeline.
- Next Steps & Timeline: MTM plans to provide diverse sample documents for Reducto to build initial pipelines, with a goal to implement the solution by the end of the year, following a large project completion in mid-September.

Gong-indexed next steps (historical; completion unverified):

- Vinnie will determine the process for adding Amanda and Aaron to the existing Reducto Studio platform and manage credit allocation. — source seconds [1511.699951171875, 1605.550048828125, 1637.969970703125]
- Amanda will send redacted example documents to the Reducto team by tomorrow afternoon. — source seconds [1491.3499755859375, 1679.510009765625]
- Joseph and Vinnie will create initial pipelines and schemas based on the provided documents and reconvene with the MTM team later this week to showcase the results. — source seconds [1469.1099853515625, 1637.969970703125]

## 2026-06-11T12:01:39-07:00 — MTM / Reducto Platform Follow Up

[Full available transcript](../transcripts/meetings/gong/6333819774021462906.md) · [Original Gong call](https://us02-20917.app.gong.io/call?id=6333819774021462906)

Gong-generated summary: Henry from Reducto, along with Amanda and J from MTM, discussed Reducto's document processing capabilities, including a new "Workflows" product, for MTM's use cases in claims data extraction, payroll processing, and handwritten eligibility forms. Reducto offered MTM free access to their beta product in exchange for feedback, with a focus on demonstrating its ability to handle complex and handwritten documents and integrate with MTM's existing systems. MTM expressed interest in the tool for pre-validation and automation, requesting visual aids to present to their operational team.

- Amanda's Current Use Case: Amanda discusses an ongoing issue with Reducto's modifier piece in coding, seeking to ensure its correct functioning after a previous call with Joseph.
- Reducto Overview: Henry provides a brief overview of Reducto's core APIs (Parse, Edit, Extract, Split) and its historical role as a developer tool, emphasizing its ability to handle difficult documents.
- CMS Claims Workflow: Henry recaps MTM's existing use case for CMS F Fifteenhundred forms, involving data extraction, comparison with internal systems, and claim processing.
- Workflows Product Demo: Henry demonstrates Reducto's new "Workflows" product, showcasing its visual workspace, schema management, and ability to ingest documents, extract values, and set up validation checks.
- Validation and Review: The discussion covers how validation checks in Workflows can be defined (e.g., JavaScript, English prompts) and used to flag documents for manual review based on confidence values or other criteria.
- MTM Internal Validation: J Younger and Phone Caller #1 discuss MTM's internal validation processes and how Reducto's validation features could serve as a pre-filter for unreadable or incomplete documentation.
- Payroll Automation Use Case: Phone Caller #1 describes a payroll process where handwritten driver cover sheets are manually keyed into Workday, suggesting Reducto could automate this OCR management and upload.
- Mobility Direct Use Case: Phone Caller #1 also outlines a need for OCR for handwritten eligibility forms in their Mobility Direct platform, where personal information is currently manually entered.
- Beta Program Offer: Henry offers MTM gratis access to the beta Workflows product in exchange for feedback and calls with the Reducto product team, noting its suitability for the described use cases.
- Visual Output Request: Phone Caller #1 requests screenshots or examples of Reducto's output, particularly for handwritten scenarios, to demonstrate the "pretty" end result to operational teams.

Gong-indexed next steps (historical; completion unverified):

- Henry will send the meeting recording and screenshots/sample materials of handwritten-to-spreadsheet output to the MTM team. — source seconds [624.6599731445312, 1733.449951171875, 1801.3399658203125]
- Henry will consult with Adit regarding providing the "workflows" product to MTM for free in exchange for feedback and follow up with the team in one to two weeks. — source seconds [1593.97998046875, 1693.3399658203125]
- Henry will coordinate with Joseph to schedule additional time with Amanda to address coding and modifier issues. — source seconds [295.760009765625]
- Amanda, Julian, and Katie will discuss internally whether to move forward with the Reducto workflows product. — source seconds [1659.699951171875, 1682.9200439453125]
- Henry will schedule a follow-up demo session with Vivens if requested. — source seconds [540.1099853515625]

<!-- gong-archive-revision:b5d0e89938b2da448022b526df05a5f3d601ec5e00b30e2d2bc47e2298da12dd -->
# MTM — historical Gong source context

Imported 2026-12-09T23:16:47.320Z. These are Gong-generated summaries, not newly verified deal status. Later customer evidence takes precedence. Seller product/pricing claims are historical statements, not validated commitments. Follow the full transcripts for speaker attribution and timestamps. An action mentioned on a call is not evidence it was completed.

## 2026-12-09T10:30:35-08:00 — MTM<>Reducto Enterprise Contract and Updated Pricing

[Full available transcript](../transcripts/meetings/gong/747538550128968472.md) · [Original Gong call](https://us02-20917.app.gong.io/call?id=747538550128968472)

Gong-generated summary: Grace and Vinnie from Reducto, along with Jeffrey, Katie and Max from MTM, discussed transitioning MTM to an enterprise plan featuring SSO and RBAC. Vinnie proposed an updated order form increasing the annual platform fee to $50,000, and the parties agreed to follow up early next week after the MTM team conducts an internal review of the proposal and rate card details.

- Meeting Agenda: Vinnie introduced the Enterprise plan for Reducto, highlighting the importance of SSO and RBAC for MTM's expanding use cases.
- Enterprise Features: The Enterprise plan includes SSO, role-based access control, unlimited studio seats, a dedicated support team via Teams, and potential support for hybrid VPC.
- Pricing Structure: Vinnie outlined a shift from the current growth plan to an enterprise plan, which involves an $18,500 annual increase in the platform fee while maintaining the current usage commitment.
- Usage Model: Vinnie clarified that the usage model is based on a rate card per endpoint, where one credit is equivalent to one page, and costs apply across all environments including QA, UAT, and production.
- Pay-as-you-go: Max confirmed that even with the enterprise commitment, MTM can still exceed the usage limit on a pay-as-you-go basis, similar to the current growth plan.
- Current Spend: Max noted that MTM's current spend on the growth plan consists of a $31,500 annual platform fee plus $2,500 in actual usage.
- Internal Review: Katie requested an internal conversation to discuss the proposed enterprise features before providing a decision to the Reducto team.
- Implementation Timeline: Max indicated there is no specific timeline for the enterprise transition, though he noted that security improvements are a priority and the team is interested in the VPC option.
- Contractual Status: Jeffrey confirmed that since the MSA, SLA, DPA, and BAA are already in place, moving to the enterprise plan would only require an update to the order form.
- Next Steps: Vinnie agreed to send the quote and additional details to the MTM team, with a follow-up expected early next week.

Gong-indexed next steps (historical; completion unverified):

- Vinnie will send the enterprise plan quote, rate card details, and relevant supporting information to the MTM team. — source seconds [584.3359985351562, 827.0059814453125, 924.7559814453125]
- Katie, Max, and Jeffrey will hold an internal discussion regarding the enterprise plan and provide feedback to Vinnie early next week. — source seconds [811.1859741210938, 911.676025390625]

<!-- gong-archive-revision:4683622a2848fc010b9d06d66eae54b28771d0de4febc1190713de13a2c013ae -->
# MTM — historical Gong source context

Imported 2026-12-11T18:08:21.264Z. These are Gong-generated summaries, not newly verified deal status. Later customer evidence takes precedence. Seller product/pricing claims are historical statements, not validated commitments. Follow the full transcripts for speaker attribution and timestamps. An action mentioned on a call is not evidence it was completed.

## 2026-12-11T09:29:50-08:00 — MTM <> Reducto Connect

[Full available transcript](../transcripts/meetings/gong/3552135990722174108.md) · [Original Gong call](https://us02-20917.app.gong.io/call?id=3552135990722174108)

Gong-generated summary: Vinnie from Reducto, along with Amanda and Aaron from MTM, discussed scaling their document extraction process to accommodate 11 agencies. Vinnie recommended implementing a classification endpoint to improve efficiency, and he committed to delivering the current build for testing by the afternoon. The parties agreed to utilize a Microsoft Teams channel to facilitate ongoing support and future schema development.

- Project Delay: Vinnie apologized for the delay in responding to Amanda regarding the enterprise plan upgrade and the form extraction requirements.
- Use Case Scope: Amanda confirmed the use case involves extracting specific fields from forms submitted by various agencies, with more than three agencies expected to be involved.
- Scalability Advice: Vinnie advised implementing a classify or split endpoint to route documents to agency-specific schemas, noting that a single large schema would not be scalable as the number of agencies grows.
- Demonstration Results: Vinnie demonstrated a schema that successfully extracts required fields from forms for Access Services, RIPTA, and MTS.
- Complex Data Handling: Vinnie highlighted the model's ability to handle complex data, such as identifying specific checkbox selections within a table structure.
- Model Intelligence: Vinnie explained that the model can infer intended data points even when wording varies, such as recognizing "DOB," "date of birth," or "birth date" as the same field.
- Document Flexibility: Amanda noted that the solution addresses their previous blocker regarding documents arriving in different page orders, as the model focuses on matching questions to answers.
- Communication Plan: Vinnie and the team will utilize a Teams channel to communicate asynchronously and assist with adding additional organizations to the system.
- Testing Strategy: Aaron suggested that they can test the machine learning wrapper on their end to see if it maps fields correctly, even if they do not immediately add all 11 agencies.
- Next Steps: Vinnie committed to having someone review the schema and sending it to Amanda by the afternoon.

Gong-indexed next steps (historical; completion unverified):

- Vinnie will review the schema for the three agencies and send it to Amanda and Aaron by the afternoon today. — source seconds [602.6640014648438]
- Vinnie will set up a Teams channel with Amanda Rose to facilitate async communication and project updates. — source seconds [497.3240051269531, 602.6640014648438]
- Amanda will gather the specific requirements for the remaining eight agencies. — source seconds [257.6340026855469]
