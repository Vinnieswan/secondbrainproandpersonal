# Hexaware — historical Gong source context

Imported 2026-10-28T19:58:20.039779+00:00. These are Gong-generated summaries, not newly verified deal status. Later customer evidence takes precedence. Seller product/pricing claims are historical statements, not validated commitments. Follow the full transcripts for speaker attribution and timestamps. An action mentioned on a call is not evidence it was completed.

## 2026-10-21T06:05:31-07:00 — Hexaware<>Reducto Atlas Workflow Feedback

[Full available transcript](../transcripts/meetings/gong/754443148833359841.md) · [Original Gong call](https://us02-20917.app.gong.io/call?id=754443148833359841)

Gong-generated summary: Ryan, Vinnie and Josh from Reducto, along with Santhosh from Hexaware, discussed resolving workflow inconsistencies and business rule execution challenges for a mortgage use case. Santhosh agreed to provide ground truth data to help the team refine prompts and validate performance. Vinnie proposed running procurement and technical tracks in parallel to prepare the workflow for a JIT review.

- Team Introduction: Josh introduced Ryan Clymer as the new main point of contact for solutions engineering from Reducto, who will be working closely with Vinnie.
- SDK/API Update: Vinnie informed Hexaware that the SDK and APIs for Atlas are progressing well and are expected to be delivered within the next few days.
- UI Testing Issues: Santhosh reported that UI testing results are not reliable enough for validation, specifically citing challenges with business rule execution.
- Inconsistent Rule Evaluation: Harshit observed that the same document packages yielded inconsistent results, sometimes showing "not evaluated" in one run and then being processed in another.
- Proposed Solution for Inconsistency: Josh suggested that improving the prompts within the agent nodes could address the non-determinism and improve the consistency of the workflow's performance.
- Data Extraction Accuracy: Harshit confirmed that the data extraction accuracy from documents is consistently good and meets their expectations, even slightly higher than their previous methods.
- Business Rule Output Accuracy: Harshit noted a significant drop in accuracy for the final business rule execution (pass/fail/needs review), which often did not align with their ground truth.
- Request for Ground Truth: Josh requested Hexaware to provide ground truth data for each step of the workflow to help diagnose and refine the business rule logic, which Santhosh agreed to share.
- Downloaded Report Format: Harshit demonstrated that the downloaded CSV report from the UI is not user-friendly and doesn't easily provide specific rule statuses, with Josh suggesting the SDK will offer better programmatic access.
- Next Steps & Timeline: Hexaware plans to test with 50-60 packages once issues are resolved, and Santhosh indicated they could initiate procurement discussions by December, aiming for a perfect demonstration for their JIT team first.

Gong-indexed next steps (historical; completion unverified):

- Santhosh and Harshit will send the ground truth data in an Excel format for the five test packages to Reducto to assist in diagnosing workflow inconsistencies. — source seconds [1264.657958984375, 1272.5980224609375, 1299.16796875, 1365.7080078125, 1848.3380126953125]
- Vinnie, Josh, and Ryan will provide the SDK and API to Hexaware and refine the agent node prompts and business rules to improve the consistency of the workflow. — source seconds [162.3280029296875, 780.43798828125, 1544.988037109375, 1792.0679931640625]
- Santhosh will initiate discussions with the JIT and procurement teams regarding the contract once the solution is demonstrated to be accurate. — source seconds [1768.887939453125]

## 2026-10-13T06:05:22-07:00 — Hexaware<>Reducto Atlas Workflow Testing and Next Steps

[Full available transcript](../transcripts/meetings/gong/3830337385808490028.md) · [Original Gong call](https://us02-20917.app.gong.io/call?id=3830337385808490028)

Gong-generated summary: Vinnie and Josh from Reducto discussed Hexaware's evaluation of Reducto's Atlas platform, focusing on two key tracks: Hexaware's internal use case for mortgage underwriting, requiring 90% accuracy and latency measurement, and their ability to independently build workflows for future client engagements. They agreed to provide Hexaware with documentation, SDK access, and a workshop with a Field Development Engineer to facilitate workflow creation and address technical questions, with a follow-up meeting scheduled for Monday to review progress and feedback.

- Evaluation Criteria: Santhosh outlines evaluation criteria including application performance, accuracy (UI/SDK), latency, extraction time, and business validation time, aiming for 90% accuracy against ground truth for 91 rules across five document packages.
- Workflow Output Challenges: Santhosh expresses difficulty in understanding stepwise outputs from the workflow UI, finding it hard to navigate and export results in a usable format like Excel.
- SDK & Workflow Documentation: Santhosh requests documentation for SDK and workflows, noting that the public SDK doesn't seem to support workflows and API keys are unclear for Atlas.
- Parallel Jobs & Quota: Santhosh inquires about the number of parallel jobs the system can handle and the ability to set quotas or budgets for API keys, especially for enterprise use.
- Two-Track Evaluation: Vinnie confirms two separate evaluation tracks: one for Hexaware's ability to create workflows and another for the mortgage loan underwriting use case.
- Ease of Use for Non-Technical Users: Santhosh emphasizes evaluating the ease of use for non-technical personnel (business SMEs) who will eventually create workflows for customers, not just technical teams.
- Customer Engagement Strategy: Santhosh explains that the evaluation aims to unlock more customer engagements by demonstrating the tool's ease of use and creating pre-loaded workflow packages.
- Latency Definition: Santhosh clarifies that latency is measured against manual processing and other tools (Doc Intelligence/Doc AI) to provide approximate wait times and cost estimates to customers.
- GDPR Compliance & GA Timeline: Santhosh asks about GDPR compliance and the General Availability (GA) timeline for Atlas, noting it's currently US-only but will be available in Europe later this year or early next.
- Next Steps: Vinnie proposes setting up two sessions: one with an FTE for workflow building and another to review feedback on the mortgage underwriting workflow, with SDK documentation to be provided.

Gong-indexed next steps (historical; completion unverified):

- Josh will send documentation for the SDKs and MCP to Santhosh and Harshit. — source seconds [1697.9539794921875, 3499.52392578125, 3619.89404296875]
- Santhosh and Harshit will test the provided mortgage underwriting workflow and evaluate the SDK/programmatic approach over the next few days. — source seconds [3310.714111328125]
- Josh will consult with the engineering team regarding parallel job limits and Atlas-specific SDK documentation, and Vinnie will arrange for an FDE to join the next meeting. — source seconds [1966.2039794921875, 3499.52392578125, 3571.22412109375]
- Vinnie, Josh, Santhosh, and Harshit will reconvene on Monday at 9:00 AM ET to review feedback and discuss the evaluation results. — source seconds [3627.25390625, 3638.64404296875, 3667.763916015625]

## 2026-10-05T06:09:45-07:00 — Hexaware<>Reducto Atlas Workflow Testing and Next Steps

[Full available transcript](../transcripts/meetings/gong/8124274783266109340.md) · [Original Gong call](https://us02-20917.app.gong.io/call?id=8124274783266109340)

Gong-generated summary: Vinnie and Josh from Reducto discussed a mortgage underwriting workflow with Deepikadey and Harshit from Hexaware, demonstrating a V1 solution and outlining plans for testing and defining V2 requirements. The primary focus for Hexaware's evaluation is the accuracy of extracted information and implemented business logic, with a follow-up meeting scheduled to establish ground truths and discuss business impact with Santosh. Reducto will provide access to the workflow for testing and send a summary of questions to guide Hexaware's feedback.

- Workflow Introduction: Vinnie presented a V1 workflow designed for mortgage underwriting, incorporating 91 business rules provided by Harshit's customer, which includes document ingestion, classification, extraction, aggregation, business logic application, outcome determination, and reporting.
- Initial Workflow Reception: Harshit expressed that the demonstrated workflow appears comprehensive and meets most expectations, though he needs to review it personally.
- Key Success Metrics: Harshit identified the accuracy of extracted information and the implemented business logic as the primary criteria for evaluating the solution.
- Business Impact Query: Vinnie inquired about the broader business impact and value this solution would unlock for Hexaware and its customers, but Deepika deferred this question to Santosh, who is currently traveling.
- Ground Truth Request: Josh requested a set of ground truth data, including expected extracted values and correct decisions for each business logic step, to facilitate accurate testing and validation.
- Santosh's Role: Harshit confirmed he would discuss the ground truth report and other questions with Santosh upon his return next week.
- Immediate Action: Vinnie will grant Harshit and Deepika access to the workflow for them to begin testing with their own documents and loan packets.
- Follow-up Meeting Plan: A follow-up meeting is scheduled for next Tuesday, coinciding with Santosh's return, to discuss ground truths, define success criteria (extraction quality, business logic, latency), and gather feedback for workflow revisions.
- Documentation of Questions: Deepika requested Vinnie to send a written summary of all questions discussed to ensure they can prepare comprehensive answers for the next meeting.
- Human Process Inquiry: Josh asked about the current manual steps and visual aids humans use in their existing process, which Deepika also requested be included in the written questions for Santosh.

Gong-indexed next steps (historical; completion unverified):

- Vinnie will grant Harshit and Deepika access to the workflow and send a recap email containing the questions raised during the meeting. — source seconds [801.7119750976562, 902.4320068359375, 931.8619995117188, 1005.322021484375]
- Harshit and Deepika will test the workflow with document packets and consult with Santosh to prepare a ground truth report (including intermediary steps) and provide answers to the questions raised by Vinnie and Josh. — source seconds [734.2420043945312, 801.7119750976562, 902.4320068359375, 1005.322021484375]
- Vinnie will schedule a follow-up meeting for next Tuesday with Santosh, Harshit, and Deepika. — source seconds [921.4819946289062]

## 2026-10-05T06:08:12-07:00 — Hexaware<>Reducto Atlas Workflow Testing and Next Steps

[Full available transcript](../transcripts/meetings/gong/7400158184426570159.md) · [Original Gong call](https://us02-20917.app.gong.io/call?id=7400158184426570159)

Gong-generated summary: Josh and Vinnie from Reducto discussed their V1 mortgage underwriting workflow with Harshit and Deepika from Xoe, aiming to test its functionality and gather feedback. Key next steps involve Xoe reviewing the workflow, providing ground truth data for accuracy validation, and reconvening with Santosh to define success criteria and discuss the business impact of the solution. Reducto will grant Xoe access to the workflow and send a recap of the discussion.

- Workflow Overview: Vinnie presented a V1 workflow designed for mortgage underwriting, incorporating 91 business rules, and sought feedback for future versions.
- Workflow Functionality: The workflow ingests document packets, classifies and splits them, extracts data, aggregates values, applies business rules, determines loan outcomes, generates reports, and routes to humans if needed.
- Initial Feedback: Harshit found the workflow comprehensive and satisfying most expectations, but noted he needed to personally review it.
- Key Success Metrics: Harshit identified accuracy of extracted information and the correct application of business logic as the primary success criteria for evaluating the solution.
- Business Impact Question: Vinnie inquired about the broader business impact and value this solution would unlock for Xoe and their customers.
- Santosh's Input Needed: Deepika stated that Santosh, who is currently traveling, would be best suited to answer the question regarding the business impact.
- Ground Truth Requirement: Josh requested a set of ground truth data for both extraction and business logic validation, including intermediary steps, to ensure accuracy.
- Harshit to Consult Santosh: Harshit agreed to discuss the ground truth report requirement with Santosh.
- Access to Workflow: Vinnie will grant Harshit and Deepika access to the workflow for initial testing with their documents.
- Next Meeting & Actions: The team agreed to reconvene next Tuesday with Santosh to discuss ground truths, success criteria, and further refine the workflow, with Vinnie sending a recap email and questions.

Gong-indexed next steps (historical; completion unverified):

- Vinnie will grant Harshit and Deepika access to the workflow, and Harshit and Deepika will begin testing it with document packets. — source seconds [894.2379760742188, 1023.8579711914062]
- Vinnie will send a summary email to Harshit and Deepika outlining questions regarding business impact, ground truth requirements, and current manual processes. — source seconds [994.5579833984375, 1023.8579711914062, 1097.8580322265625]
- Harshit will consult with Santosh to prepare a ground truth report and gather answers to the questions provided in Vinnie's email. — source seconds [826.8880004882812, 894.2379760742188, 994.5579833984375, 1097.8580322265625]
- Vinnie will schedule a follow-up meeting for next Tuesday to review the workflow feedback, ground truths, and business impact with Santosh. — source seconds [1013.9979858398438, 1023.8579711914062]

## 2026-08-31T06:00:33-07:00 — Hexaware <> Reducto POC Workflow Review

[Full available transcript](../transcripts/meetings/gong/1907468757127393801.md) · [Original Gong call](https://us02-20917.app.gong.io/call?id=1907468757127393801)

Gong-generated summary: Reducto team members discussed their workflow solution for document processing, highlighting its ability to extract, classify, and apply business rules to documents, addressing Hexaware's challenges with cost, accuracy, and handling complex document types. They explored deployment options, pricing models, and compliance certifications, with Hexaware expressing interest in a POC for internal testing before presenting to customers, aiming to reduce per-page processing costs and enhance customer offerings. The conversation concluded with plans for a follow-up meeting to discuss a detailed proposal and address specific requirements for a potential partnership.

- Workflow Demonstration: Phone Caller #1 (Vinny) demonstrated a workflow built using Hexaware's business rules and documents, covering document upload, extraction, normalization, reconciliation, classification, splitting, and aggregation of data.
- Customizable Fields: The fields displayed in the workflow are customized based on Hexaware's specific business rules and can be configured in any way needed, rather than being pre-built or out-of-the-box.
- Document Splitting & Classification: The system uses natural language descriptions to define and split document sections (e.g., W2, pay stub), allowing for full customization of document types and categories.
- Hexaware's Current Pain Points: Hexaware faces challenges with table data split by newlines, high LLM costs due to repeated full-context calls for business rules, managing multiple instances of the same document type (e.g., W2s), and adapting to new document types.
- Signature and Handwritten Document Support: Reducto can detect handwritten signatures and extract associated text, offering a solution to identify signature presence and provide bounding boxes for human review of consistency.
- Pricing Structure: Reducto charges per page based on endpoint usage (e.g., parsing, extract, deep extract), with discounts for higher volumes; they do not charge based on document complexity.
- Deployment Options: Hexaware requires hosting in their own Azure/AWS VPC or on-premise for data security, compliance, and cost optimization; Reducto will investigate VPC deployment capabilities for their new workflow product.
- No Training Required: Reducto's system requires no prior training on specific document types and can process unknown document types by reading them as a human would, without fine-tuning models on customer data.
- Internal POC & Volume: Hexaware plans an internal POC with approximately 2,000 documents (60-80 pages each) per month, totaling around 1.4-1.5 million pages annually, before engaging customers.
- Next Steps: Reducto will share the workflow for Hexaware's internal testing, create a pricing proposal for the internal POC volume, and schedule a follow-up call to discuss feedback and prepare for a discussion with Hexaware's management (Jeet) regarding pricing, dedicated instances, VPC deployment, and reseller support.

Gong-indexed next steps (historical; completion unverified):

- Vinnie will share the workflow link with Santhosh and Harshit for internal testing and create a pricing proposal based on the internal use case of 2,000 documents per month at 60-80 pages per document. — source seconds [2934.053955078125, 3247.634033203125]
- Josh will consult with the infrastructure team regarding VPC and on-prem deployment options and send the company's Trust Center page detailing security certifications and audits to Santhosh and Harshit. — source seconds [1809.7740478515625, 1963.5340576171875, 2198.97412109375]
- Santhosh and Harshit will complete their internal testing and meet with Vinnie and Josh on Tuesday at 6:30 PM to discuss feedback and next steps. — source seconds [3187.154052734375, 3236.39404296875, 3247.634033203125]
- Vinnie will send a calendar invite for the follow-up meeting scheduled for Tuesday. — source seconds [3247.634033203125]

## 2026-08-25T06:00:51-07:00 — Hexaware<>Reducto Reconnect and Sync On Pipelines and Testing 

[Full available transcript](../transcripts/meetings/gong/2611327295691537677.md) · [Original Gong call](https://us02-20917.app.gong.io/call?id=2611327295691537677)

Gong-generated summary: Elliot and Vinnie from Reducto, along with Santhosh from Hexaware Technologies, discussed Reducto's potential to enhance Hexaware's document processing capabilities for loan applications, particularly in classification, extraction, and business rule validation, addressing current limitations with Azure Document Intelligence. Hexaware is evaluating Reducto as a new tool for their toolkit, aiming to improve cost-effectiveness and handle complex document bundles for their banking and finance clients. The next steps involve Reducto setting up a trial account, Hexaware sharing business logic and sample documents, and a follow-up meeting to discuss KPI success criteria and potential collaborations with Hexaware's sales team.

- Purpose of Meeting: Hexaware, a systems integrator, wants to test Reducto as a POC for document parsing challenges they face with their current Azure Document Intelligence (DI) based application, aiming to add Reducto to their toolkit for customer engagements.
- Hexaware's Current Solution: They have an MVP using Azure DI for document classification and extraction, primarily for banking and finance clients like Fannie Mae and Freddie Mac, processing loan documents and RFPs.
- Key Challenges with Azure DI: Difficulties in classifying standard vs. non-standard documents, identifying document boundaries within large bundles (300-600 pages), handling blurred/scanned images, and custom coding for non-standard documents.
- Specific Feature Requirements: Need for signature matching (consistency, missing signatures), accurate classification of various forms within bundles, and identification of radio buttons/checkboxes.
- Cost & Efficiency Concerns: Current process parses entire large documents, incurring unnecessary costs; they desire a solution that focuses only on relevant sections (e.g., W2 from a 600-page bundle) to reduce overall processing cost.
- Business Rule Validation: Post-extraction, they need to run 200-400 business rules (e.g., address/postcode consistency, name matching) which are currently handled by separate custom applications (Lambda functions from Excel sheets).
- Reducto's Capabilities: Vinnie confirms Reducto's Atlas product can handle classification, splitting, extraction, and apply business logic, including triaging inconsistent data points to humans or auto-approving based on parameters.
- Next Steps & Deliverables: Hexaware will share their business logic (Excel sheet) and sample documents with Reducto. Reducto will prepare a mockup and provide a trial account with credits for Hexaware to test.
- Engagement Model: Hexaware experiments with solutions internally, then proposes them to clients. They are open to white-labeling Reducto if customers prefer no direct third-party tools.
- Timeline: Hexaware typically evaluates solutions within three weeks, aiming to complete this project by September.

Gong-indexed next steps (historical; completion unverified):

- Santhosh and Harshit will share the business logic (Excel sheet) and sample documents (after removing customer data) by Wednesday or Thursday. — source seconds [1265.343994140625, 1277.7840576171875, 1660.0040283203125, 1894.14404296875]
- Vinnie will create a mockup and workflow based on the provided business logic and sample documents. — source seconds [1681.06396484375]
- Elliot will set up a trial account with credits for Hexaware. — source seconds [1800.56396484375]
- Santhosh will provide the cost per 1,000 pages for their current process. — source seconds [1065.884033203125]
- Vinnie will schedule a follow-up meeting for next Monday at the same time. — source seconds [1894.14404296875, 1936.14404296875, 1945.9439697265625, 1953.364013671875]
- Santhosh will coordinate with Jeet to arrange a future call regarding customer requirements. — source seconds [1621.654052734375]

## 2026-07-16T07:00:05-07:00 — Reducto <> Hexaware Technologies 

[Full available transcript](../transcripts/meetings/gong/5997408119468247981.md) · [Original Gong call](https://us02-20917.app.gong.io/call?id=5997408119468247981)

Gong-generated summary: Reducto team members discussed their document parsing capabilities with Hexaware, focusing on challenges with unstructured data, image and text extraction, and the need for a single tool to process diverse document types. Reducto demonstrated its ability to handle complex documents, including tables across multiple pages and image descriptions, and confirmed its system could scale to Hexaware's high-volume processing needs. Hexaware expressed strong interest, and both parties agreed to proceed with an NDA, followed by a Proof of Concept to evaluate Reducto's solution.

- Jeet's Absence: Jeet is unavailable, so Santosh and Prasanna are leading the call.
- Context Needed: Santosh and Prasanna require an introduction to Reducto and the call's purpose, as they lack prior context regarding a POC.
- Evaluation Process: Hexaware's standard product evaluation involves an NDA, onboarding as a partner, and then a POC to assess fit and results.
- Current Challenges: Hexaware uses multiple tools but struggles with complex documents like service manuals (image/text relationships, splitting multi-document files) and poor-quality scanned loan documents.
- Specific Difficulties: Key pain points include maintaining context across page breaks, handling checkboxes and narrow fields, signature matching, and ensuring high accuracy with human-in-the-loop for low-confidence extractions.
- Reducto's Parsing Method: Reducto's approach mimics human reading, using computer vision and intelligent OCR to decompose documents, identify regions (tables, figures, text), and apply specific vision language models.
- Table and Image Handling: Reducto can process tables spanning multiple pages and extract/describe images, linking them to relevant text.
- Workflow Automation: Reducto offers workflow capabilities for automated document processing, classification, extraction, and integration with business logic, including human-in-the-loop review.
- Next Steps: Santosh will connect Phone Caller #1 with their PM to initiate the NDA process, followed by discussions on free credits/subscription and a POC.
- Scalability and Relationship: Hexaware requires a system that can process millions of documents overnight, and Reducto notes that Hexaware's parent company, Carlisle, is an existing customer.

Gong-indexed next steps (historical; completion unverified):

- Santosh will introduce his PM to the Reducto team to initiate the NDA process, and Phone Caller #1 will email Santosh to facilitate this connection. — source seconds [1598.3800048828125, 1709.0799560546875]
- Phone Caller #1 and Santosh will discuss the POC structure, success criteria, and KPIs once the NDA is signed. — source seconds [1598.3800048828125]

<!-- gong-archive-revision:95f6a808e19b3bc3e19f0c30c2948b60ab913082cf2b89ccd4c61b549026be63 -->
# Hexaware — historical Gong source context

Imported 2026-11-02T17:30:16.304Z. These are Gong-generated summaries, not newly verified deal status. Later customer evidence takes precedence. Seller product/pricing claims are historical statements, not validated commitments. Follow the full transcripts for speaker attribution and timestamps. An action mentioned on a call is not evidence it was completed.

## 2026-11-02T07:01:04-08:00 — Hexaware<>Reducto Atlas Session and Testing

[Full available transcript](../transcripts/meetings/gong/1967285884309585802.md) · [Original Gong call](https://us02-20917.app.gong.io/call?id=1967285884309585802)

Gong-generated summary: Ryan, Abhi and Vinnie from Reducto, along with Harshit from Hexaware, discussed resolving technical UI errors and workflow processing delays. Vinnie agreed to replenish account credits to enable further testing, while Abhi committed to refining the UI to better display rule outcomes and extracted data. The parties agreed to reconvene later in the week to review these improvements and progress on the mortgage use case.

- API and UI Errors: The customer reported 400 errors and missing status updates in the UI, which the Reducto team identified as a schema break caused by recent beta updates.
- Processing Time Concerns: The customer noted long processing times for large mortgage PDF packets, and the Reducto team explained that deep splitting and extraction processes are resource-intensive.
- Credit Allocation: The customer paused testing due to a lack of credits, and the Reducto team committed to providing additional credits to facilitate further evaluation.
- UI Navigation Challenges: The customer expressed difficulty navigating the UI due to an overwhelming number of columns (over 1,000), requesting a cleaner view focused on rule outcomes and citations.
- Reducto Commitments: The Reducto team committed to fixing the API errors, optimizing the UI for better readability, and reapplying the customer's 91 business rules to the workflow.
- Customer Action Items: The customer agreed to republish the workflow using their agent once the additional credits are applied and the API errors are resolved.
- Use Case Requirements: The customer clarified that their primary goal is to verify mortgage loan documents against 91 specific business rules, requiring clear pass/fail indicators and supporting citations.
- White Labeling Discussion: The customer noted that their interest in white-labeling the platform is managed by a colleague who will discuss the details with the Reducto team in a future conversation.
- Project Timeline: The Reducto team aims to provide an updated, more efficient workflow and UI improvements by the customer's next business day.
- Follow-up Planning: The parties agreed to schedule a follow-up call later in the week to review progress, confirming the customer's team will be available despite the upcoming holiday.

Gong-indexed next steps (historical; completion unverified):

- Abhi will fix the 400 error, investigate the workflow processing time, reapply the 91 business rules, and improve the UI navigation for workflow results. — source seconds [212.77200317382812, 472.49200439453125, 636.3920288085938, 804.7319946289062, 1606.751953125]
- Vinnie will add more credits to the Reducto account for Harshit. — source seconds [787.3419799804688, 797.3920288085938]
- Harshit will republish the workflow with his agent and conduct testing once the credits are added and the workflow is updated. — source seconds [733.77197265625, 834.1320190429688]
- Abhi will provide an update on the improved workflow and UI by midday or end of day tomorrow. — source seconds [1877.4420166015625]
- Vinnie will schedule a follow-up meeting for later this week. — source seconds [1936.85205078125]

<!-- gong-archive-revision:c7421613e2a6fcf2c17062a46980046b49423db328bdc7661e0e5320c57ce986 -->
# Hexaware — historical Gong source context

Imported 2026-12-02T03:39:36.182Z. These are Gong-generated summaries, not newly verified deal status. Later customer evidence takes precedence. Seller product/pricing claims are historical statements, not validated commitments. Follow the full transcripts for speaker attribution and timestamps. An action mentioned on a call is not evidence it was completed.

## 2026-11-30T07:28:24-08:00 — Reducto<> Hexware Testing Review and Next Steps

[Full available transcript](../transcripts/meetings/gong/8064822529022499785.md) · [Original Gong call](https://us02-20917.app.gong.io/call?id=8064822529022499785)

Gong-generated summary: Ryan, Abhi and Vinnie from Reducto, along with Harshit and Santhosh from Hexaware, discussed the successful evaluation of the Atlas tool and the Doc AI platform. The parties reviewed technical capabilities, including workflow management and cost metrics, and agreed to prepare a roadmap presentation for Jith to facilitate commercial discussions and a potential partnership agreement.

- Testing Results: Harshit reported that Reducto Atlas achieved approximately 90% accuracy in data extraction and 80% accuracy in business rule validation across 300 rules.
- Doc AI Solution: Santhosh and Harshit demonstrated a locally hosted Doc AI application built on Reducto APIs, which allows users to create workflows, validate fields, and perform ground truth comparisons.
- New Use Case: Santhosh introduced a new requirement for processing email attachments, where the system would extract content, summarize issues, and automatically create tickets.
- Technical Clarifications: Abhi clarified that Reducto APIs serve as underlying primitives, while Atlas handles workflow endpoints, and confirmed that workflows can be stopped via API.
- BYOK Inquiry: Santhosh inquired about using Hexaware's own Anthropic keys to reduce costs, and Abhi committed to checking the roadmap and feasibility with the team.
- System Limits and Volume: Abhi stated there are no major hourly limits for page processing and requested volume estimates from Hexaware to ensure scalability.
- Authentication and Observability: Abhi confirmed that SAML SSO integration is possible and noted that while cost metrics are currently accessible via API, the team is building improved observability tools.
- Connectors: Santhosh requested information on connectors for platforms like S3 or Google Drive to automate file pulling, and Abhi confirmed support for Google Drive and the ability to build custom connectors.
- Decision-Making and Timeline: Santhosh identified Jeet as the final decision-maker for commercials, noting that a meeting is delayed until Jeet returns from reInvent, making a December 23rd agreement deadline challenging.
- Action Items: Vinnie will prepare a product roadmap presentation for Jeet, while Santhosh will gather volume estimates to help determine pricing and finalize the partnership.

Gong-indexed next steps (historical; completion unverified):

- Abhi will check with the team regarding the "bring your own key" (BYOK) policy for LLMs and the associated pricing implications. — source seconds [1724.3079833984375, 1817.2779541015625]
- Santhosh will gather expected document volume data (pages per hour) from his team and share it with the Reducto team. — source seconds [1853.7679443359375, 2698.76806640625]
- Santhosh will coordinate with Jeet to schedule a follow-up meeting for next week. — source seconds [2698.76806640625]
- Vinnie will create a presentation covering the product roadmap and capabilities for Jeet and share it with Santhosh for feedback and iterations. — source seconds [2726.26806640625]
- Vinnie and Harshit will connect to discuss optimizing the Doc AI solution. — source seconds [2757.077880859375]
