# Servus Credit Union — historical Gong source context

Imported 2026-10-28T19:58:20.039779+00:00. These are Gong-generated summaries, not newly verified deal status. Later customer evidence takes precedence. Seller product/pricing claims are historical statements, not validated commitments. Follow the full transcripts for speaker attribution and timestamps. An action mentioned on a call is not evidence it was completed.

## 2026-10-28T09:00:51-07:00 — Boyan / Ryan - Reducto Extraction Schema Sync

[Full available transcript](../transcripts/meetings/gong/3741759506428605608.md) · [Original Gong call](https://us02-20917.app.gong.io/call?id=3741759506428605608)

Gong-generated summary: Vinnie and Ryan from Reducto, along with Boyan from Servus, discussed a potential proof of concept for document extraction. The parties agreed to conduct a comparative evaluation against Azure Document Intelligence once security requirements are met. Boyan committed to providing ground truth data for 20 files to facilitate this assessment, while Vinnie agreed to share Reducto’s Trust Center documentation.

- Recording Access: The customer requested recordings of the session to share with internal technical and security teams for evaluation purposes.
- Document Extraction Demo: The Reducto team provided a viewer link containing preliminary extraction results for 19 financial statements and 11 credit applications to demonstrate the platform's capabilities.
- API Workflow: The extraction process involves a two-step API pipeline: parsing the document followed by extraction, with options for synchronous or asynchronous processing.
- Data Mapping: The customer discussed using a mapping table for financial statements; Reducto can perform basic lookups, but complex approval workflows may require the "Atlas" product or custom in-house development.
- Security and Data: The Reducto team confirmed a zero-data-retention policy and offered to provide documentation from their Trust Center, including SOC2 compliance details, for the customer's security review.
- Benchmarking Plan: The customer plans to conduct a "bake-off" evaluation comparing Reducto against Azure Document Intelligence, using a set of 20 documents with established ground truth.
- Ground Truth Requirements: To optimize schema accuracy, the customer agreed to create an Excel-based "ground truth" answer key for a subset of documents to validate performance.
- Integration Support: The Reducto team committed to providing architectural diagrams to assist the customer's technical team in integrating the extracted data into their Databricks platform.
- Platform Access: The customer's technical team members will gain access to the Reducto studio environment by signing up via the provided link to facilitate their own testing.
- Project Timeline: The customer intends to finalize the evaluation process and next steps internally this week, with the goal of moving to a proof-of-concept (POC) phase as soon as possible.

Gong-indexed next steps (historical; completion unverified):

- Vinnie will share the meeting recording and a link to the Reducto trust center regarding SOC2 and data retention policies. — source seconds [19.33799934387207, 27.077999114990234, 3100.097900390625, 3123.718017578125]
- Boyan will forward the studio access link to Yichuan and Clieu. — source seconds [3012.60791015625, 3074.157958984375]
- Boyan will create ground truth Excel files for 20 documents, using 10 for training and 10 for evaluation. — source seconds [1885.22802734375, 1918.8280029296875, 2698.76806640625, 2979.278076171875]
- Boyan will provide an ETA for the POC kickoff to Vinnie and Ryan. — source seconds [3012.60791015625]
- Ryan will create and share 2-3 diagrams illustrating the architectural flow for the POC. — source seconds [2626.447998046875]
- Ryan will send a follow-up email containing the list of questions from the meeting agenda. — source seconds [1833.1180419921875]
- Boyan and the team will review the extraction results and coordinate with the security team for the upcoming evaluation. — source seconds [2664.738037109375, 2756.60791015625, 2850.447998046875, 2870.927978515625]

## 2026-10-20T12:00:22-07:00 — Servus Credit Union<>Reducto Pipeline Review and Testing Plan

[Full available transcript](../transcripts/meetings/gong/9047781438166323676.md) · [Original Gong call](https://us02-20917.app.gong.io/call?id=9047781438166323676)

Gong-generated summary: Vinnie and Ryan from Reducto, along with Muhammad, Boyan, Thomas and Rajat from Servus Credit Union, discussed a 14-day proof of concept to automate document extraction for Databricks integration. The parties agreed to target 95% accuracy and reconvene on Friday to deploy schemas and begin testing, with Rajat and Boyan serving as the primary stakeholders for the evaluation process.

- Meeting Goal: The primary goal for Servus Credit Union is to see Reducto's product in action with their documents, especially for new attendees like Rajesh.
- Product Capabilities: Vinnie demonstrates Reducto's ability to accurately parse various document types, including complex layouts, tables, handwritten text, and checkboxes from Servus Credit Union's provided files.
- Data Extraction & Schema: Reducto can parse documents, but a schema is needed to extract specific values. Reducto will collaborate with Servus Credit Union to build and refine schemas (V1 and V2) to ensure accurate and relevant data extraction for Databricks.
- Covenant Breach Monitoring: Rajesh and Rajat discuss using the extracted data to perform calculations (e.g., current ratio, debt service coverage) and trigger alerts for covenant breaches or offside conditions, prompting manual review.
- Live Schema Test: Boyan requests a live demonstration of creating a simple schema to extract "annual sales" from a financial statement to observe the process and output.
- Accuracy Metrics: Rajesh asks about data conversion accuracy, particularly for handwritten text. Vinnie explains that Reducto provides a confidence score (0-1) for every output and shares an independent benchmark showing 99.6% accuracy and 99% recall.
- Target Accuracy: Rajat indicates a desired accuracy level of 95-99% for their regulated industry, acknowledging that 100% is not feasible.
- Processing Speed: Rajat inquires about the real-time turnaround for parsing and extraction. Vinnie demonstrates a live upload and states that processing is generally less than a second per page, varying with document complexity.
- Evaluation Ownership: Rajat confirms that he and Boyan, in conjunction with their credit risk management group, will be the primary stakeholders for the 14-day evaluation and schema definition.
- Next Steps: Vinnie proposes a follow-up meeting for Friday to deploy schemas and run tests, with Boyan and Rajat working on the schema definition internally and sharing it with the group.

Gong-indexed next steps (historical; completion unverified):

- Rajat and Boyan will finalize and send the data fields and schema documentation to Vinnie and Ryan, ensuring the rest of the group is CC'd on the correspondence. — source seconds [575.8699951171875, 1044.3900146484375, 2055.580078125, 2126.60009765625]
- Vinnie will send the independent benchmark and accuracy data to the Servus team. — source seconds [1222.43994140625]
- Vinnie will send follow-up questions to the Servus team regarding reconciliation and folder processing requirements. — source seconds [1081.699951171875, 1343.6400146484375]
- Vinnie will send a meeting invite for Friday at 9:00 AM Mountain Time, and Rajat and Boyan will attend to deploy the schemas and run tests. — source seconds [2038.280029296875, 2066.97998046875]

## 2026-09-24T12:00:14-07:00 — Servus Credit Union / Reducto Introdution

[Full available transcript](../transcripts/meetings/gong/639533194666058916.md) · [Original Gong call](https://us02-20917.app.gong.io/call?id=639533194666058916)

Gong-generated summary: Josh and Vinnie from Reducto, along with Boyan, Rajat, Robert and Muhammad from Servus Credit Union, discussed Servus Credit Union's urgent need to extract and structure data from 50,000-75,000 unstructured documents, including financial statements, commitment letters, and credit applications, to meet new regulatory guidelines by November 1st. Reducto demonstrated its AI-powered platform's ability to deterministically extract and standardize data from diverse document types, including handling inconsistencies and providing confidence scores, with a proposed proof-of-concept to validate its capabilities. The conversation concluded with an agreement to move forward with an NDA and a proof-of-concept using Servus Credit Union's documents, aiming for data processing completion by July of next year.

- Core Problem: Servus Credit Union faces a challenge with a new modernized regulatory capital model requiring extraction of data from 50,000-75,000 unstructured files, primarily credit risk-related, which are currently handled manually.
- Solution Goal: The extracted data needs to be put into a structured format, housed in a database or data warehouse, for internal purposes and regulatory compliance.
- Broader Application: Beyond the immediate regulatory need, Servus seeks to operationalize the solution for ongoing document processing across various departments and integrate it into multiple manual documentation processes.
- Document Heterogeneity: The documents include commitment letters, credit applications, and financial analysis files (Excel), all of which vary in format, structure, and freeform text input, making consistent data extraction difficult.
- Key Priority: Converting client financials from varied Excel formats into a standardized database format is identified as the most immediate and impactful need for downstream credit risk models.
- Regulatory Deadline: The urgency stems from a new regulatory guideline released this summer, with an implementation date of November 1st, creating a time-sensitive project.
- Reducto's Approach: Reducto's platform uses an "agentic" approach to take unstructured data from any document type and put it into a structured format, emphasizing deterministic outputs over probabilistic LLM outputs for enterprise data.
- Schema Definition: Schemas for data extraction can be uploaded, created using natural language, or inferred by the platform, with Reducto assisting in defining production-ready schemas.
- Handling Incongruencies: The system can handle incongruent data by applying business logic (e.g., selecting the most recent information) and provides confidence scores for extracted data, allowing for post-run compliance and exception reporting.
- Next Steps & Timeline: The proposed next step is for Servus to provide sample documents for Reducto to run through its Studio, review outputs, and then potentially move to a formal validation phase, with an internal target for data processing completion by July next year.

Gong-indexed next steps (historical; completion unverified):

- Vinnie will send the NDA to Servus, and Muhammad and Thomas will facilitate the legal review and signing process. — source seconds [2256.256103515625, 2276.416015625]
- Servus will provide a set of sample documents to Reducto to enable the creation of pipelines and the review of extraction outputs. — source seconds [2195.716064453125, 2440.31591796875]
- Thomas and the Servus team will conduct a full security review regarding how data is moved, stored, and processed by Reducto. — source seconds [2114.115966796875]

<!-- gong-archive-revision:dde68ae3c767ed4931833215c31926f0de9accabfa4c042fd649f85adc99f441 -->
# Servus Credit Union — historical Gong source context

Imported 2026-11-03T19:40:54.752Z. These are Gong-generated summaries, not newly verified deal status. Later customer evidence takes precedence. Seller product/pricing claims are historical statements, not validated commitments. Follow the full transcripts for speaker attribution and timestamps. An action mentioned on a call is not evidence it was completed.

## 2026-11-03T10:32:19-08:00 — Vinnie/Muhammad discuss Reducto Exec Briefing and Roadmap

[Full available transcript](../transcripts/meetings/gong/6469135871897944105.md) · [Original Gong call](https://us02-20917.app.gong.io/call?id=6469135871897944105)

Gong-generated summary: Vinnie from Reducto, along with Muhammad from Servus, discussed leveraging Reducto’s document automation platform to address manual operational inefficiencies. Muhammad confirmed that expanding their partnership is contingent upon the successful completion of the current proof of concept with Rajat and Boyan. Vinnie agreed to refine his presentation deck for Muhammad’s review, focusing on high-sensitivity use cases to demonstrate potential value across Servus.

- Vendor Disruption: Servus experienced a significant operational disruption in their auto-lending business over the weekend due to a faulty software update from a third-party vendor, which caused downtime and prevented loan processing.
- POC Status: The ongoing proof of concept with the treasury team is yielding promising results, with the customer noting that the platform successfully identified current liabilities despite mislabeling in source documents.
- Key Stakeholders: The customer identified essential internal stakeholders for future expansion, including a distribution strategy lead for triaging use cases, a data infrastructure lead, and a middle office manager overseeing manual backend processes.
- Operational Strategy: The customer explained that Servus operates with a decentralized leadership structure and is currently focused on three-speed operational goals: running, changing, and transforming the business.
- Platform Framework: The Reducto representative presented a framework for the platform, distinguishing between "Atlas" for repeatable workflows like loan underwriting and "Document Agents" for non-deterministic tasks such as drafting credit memos.
- Expansion Opportunities: The customer identified potential future opportunities for Reducto within the equipment business and credit card backend operations, where manual document processing remains a significant bottleneck.
- Documentation Updates: The Reducto representative committed to refining the initial presentation deck based on the customer's feedback and delivering the updated version by the end of the week or early the following week.
- External Introduction: The customer offered to introduce the Reducto representative to the CEO of a payments company, who is a former colleague and is currently seeking solutions to reduce manual labor in their operations.
- Next Steps Timeline: Both parties agreed to wait until the current POC concludes before initiating broader discussions with the identified internal stakeholders, with a target to reconvene before the holidays.
- Partnership Motivation: The customer clarified that their advocacy for the partnership is driven by a desire to improve operational efficiency and reduce reliance on manual processes, rather than any personal incentive.

Gong-indexed next steps (historical; completion unverified):

- Vinnie will condense the presentation deck and send it to Muhammad by the end of the week or Monday afternoon at the latest. — source seconds [1185.9639892578125, 1508.884033203125]
- Vinnie will wrap up the POC with Boyan within one to two weeks and reconvene with him on success criteria to ensure alignment for Databricks integration. — source seconds [1406.583984375, 1438.9639892578125]
- Muhammad will introduce Vinnie to a new leader to define problem statements for the back office and cards business lines after the current POC is completed, and will also introduce Vinnie to David, the CEO of People's Trust. — source seconds [1080.843994140625, 1331.7239990234375]

<!-- gong-archive-revision:7c66e7da4d022b1bcb2b640b283dc8d34391d97d337f0b6c20a44e947fc1fb77 -->
# Servus Credit Union — historical Gong source context

Imported 2026-11-09T18:02:21.458812+00:00. These are Gong-generated summaries, not newly verified deal status. Later customer evidence takes precedence. Seller product/pricing claims are historical statements, not validated commitments. Follow the full transcripts for speaker attribution and timestamps. An action mentioned on a call is not evidence it was completed.

## 2026-11-09T08:00:20-08:00 — Servus <> Reducto: mapping and validation working session

[Full available transcript](../transcripts/meetings/gong/1184223782039180158.md) · [Original Gong call](https://us02-20917.app.gong.io/call?id=1184223782039180158)

Gong-generated summary: Vinnie from Reducto, along with Boyan from Servus, discussed security protocols and the evaluation process for document extraction pipelines. Vinnie confirmed Reducto’s zero data retention policy, and the parties agreed to conduct an apples-to-apples comparison of Reducto and Azure-based models using a set of 5 to 10 financial statements by the following week to determine the optimal solution for Servus.

- Security and Data Retention: The customer's risk representative inquired about data retention policies, and the Reducto representative confirmed that enterprise customer data is not used for model training and that zero-retention agreements are in place with all sub-processors.
- Evaluation Focus: The customer team decided to focus their evaluation on the accuracy of standard item ID mapping and inference processes, noting that raw data extraction performance is already high and comparable between the two solutions.
- Technical Pipeline Comparison: The customer's technical lead described their existing Azure-based pipeline using Anthropic's Sonnet 3.5, which costs approximately five cents per file, and the team agreed to align configurations to ensure a fair "apples-to-apples" comparison.
- Schema Configuration: The Reducto representative updated the schema to better handle "proposed new" and "inferred" items, allowing the customer to decide whether to require human review for inferred data or bypass it as confidence in the system grows.
- Validation Strategy: The customer's lead noted that while they will require significant human engagement for validation initially, they expect to reduce this oversight as the system's output becomes more aligned with their expectations.
- OCI Mapping Issue: The customer identified a specific issue where OCI (Other Comprehensive Income) items were not mapping to existing categories, and the Reducto representative committed to adjusting the schema instructions to handle these cases more effectively.
- Evaluation Expansion: The customer plans to expand their "golden set" of test files from two to approximately ten to conduct a more robust head-to-head evaluation of the two systems next week.
- Support and Documentation: The Reducto representative offered to provide documentation and access to the Reducto Studio interface to help the customer's technical lead evaluate the ease of implementation and debugging compared to their current setup.
- Key Decision Factors: The team agreed that since raw data extraction accuracy is similar across solutions, the final decision will be driven by inference quality, cost, and the ease of maintaining and debugging the pipeline.
- Next Steps: The customer will source additional financial statements for testing, and the Reducto representative will provide updated schema instructions and documentation by the end of the day to facilitate the upcoming evaluation.

Gong-indexed next steps (historical; completion unverified):

- Gary will continue reviewing the SOC 2 documents and email any questions to Vinnie and Boyan. — source seconds [416.6099853515625]
- Vinnie will update the schema and instructions to address the OCI/IFRS classification and send the documentation, Reducto Studio links, and code examples to Quamran. — source seconds [2271.7900390625, 2705.679931640625, 2737.989990234375, 2829.8701171875]
- Vinnie will send the meeting recording to the team. — source seconds [3018.64990234375]
- Boyan will work with the Frontline team to source 5-10 additional financial statement files for the evaluation. — source seconds [2918.3701171875, 2929.330078125]
- Boyan and Quamran will conduct the evaluation (bake-off) between Reducto and the Azure/Sonnet pipeline using the expanded set of files by the end of next week. — source seconds [2918.3701171875, 2937.7099609375]
- Quamran will review the Reducto documentation and links provided by Vinnie. — source seconds [2705.679931640625]

<!-- gong-archive-revision:ee1bf79ac1fd43f135ef447f98a984f90db409f770a5da31d9ace1bccbbf52f5 -->
# Servus Credit Union — historical Gong source context

Imported 2026-11-23T22:35:55.877939+00:00. These are Gong-generated summaries, not newly verified deal status. Later customer evidence takes precedence. Seller product/pricing claims are historical statements, not validated commitments. Follow the full transcripts for speaker attribution and timestamps. An action mentioned on a call is not evidence it was completed.

## 2026-11-23T13:30:02-08:00 — Servus<>Reducto Sync on Testing Results

[Full available transcript](../transcripts/meetings/gong/4619916970314337916.md) · [Original Gong call](https://us02-20917.app.gong.io/call?id=4619916970314337916)

Gong-generated summary: Vinnie from Reducto, along with H, Muhammad and Boyan from Servus, discussed the performance and cost-effectiveness of Reducto versus Sonnet 5.5 for document extraction. The parties agreed to review a presentation deck tomorrow at 4:00 PM ET to address Databricks integration and pricing structures before Boyan and Kuang present the findings to an IT committee this Friday.

- Meeting Objective: Vinnie Vaswani and the Servus team met to compare the results of Reducto's document extraction against their internal Sonnet 5.5 model.
- Performance Comparison: Boyan Marinov reported that both models performed strongly with similar accuracy, noting that the determining factor for selection will be architectural integration rather than output accuracy.
- Integration Requirements: Servus requires seamless integration with Databricks, including communication between raw data, extraction, and human validation steps, which Boyan Marinov identified as a "must-have" requirement.
- Pricing and Model Updates: Vinnie Vaswani proposed a new, unannounced model called V4 C at a rate of two cents per page, noting that while currently slightly slower, it offers better accuracy and is expected to improve in speed.
- Cost Analysis: H M QUAMRAN HASAN noted that the cost of their current internal solution is not strictly linear based on page count, as some documents with higher page counts incurred lower costs than shorter ones.
- Platform Fee Structure: Vinnie Vaswani outlined three deployment options—SaaS, hybrid VPC, and on-premises—explaining that platform fees vary based on the level of implementation required, with a $50,000 option available for hybrid VPC.
- Document Processing Strategy: Vinnie Vaswani and Boyan Marinov discussed the potential cost-effectiveness of using a split function for larger documents to isolate relevant pages, though they noted this is currently not cost-effective at the two-cent-per-page rate.
- Upcoming Presentation: Boyan Marinov is scheduled to present the findings to a committee of technical and business executives on Friday to determine the path forward for the organization.
- Preparation for Committee: Vinnie Vaswani agreed to create a working deck for Boyan Marinov to use during the presentation, which will include information on Databricks integration and the product roadmap.
- Follow-up Meeting: The team scheduled a follow-up call for tomorrow at 4 PM ET to review the presentation deck and allow Kuang to ask questions regarding the integration mechanisms.

Gong-indexed next steps (historical; completion unverified):

- Vinnie will update the presentation deck with a slide regarding Databricks integration and share it with Boyan. — source seconds [892.3259887695312, 1509.3360595703125, 1677.5760498046875]
- Vinnie will model the cost impact of using a split function for documents exceeding 20 pages. — source seconds [753.176025390625]
- Vinnie, Boyan, and Kuang will meet tomorrow at 4 PM ET to review the updated deck and discuss integration mechanisms. — source seconds [1677.5760498046875, 1760.446044921875]
- Boyan will ensure Kwong, Gary, and Yixuan are invited to the meeting tomorrow to discuss integration mechanisms. — source seconds [1699.4560546875]

<!-- gong-archive-revision:afc8909c88b7b447f216a5e535e0d06ae08941254c49b56d37296ce789be605f -->
# Servus Credit Union — historical Gong source context

Imported 2026-11-25T13:36:28.166283+00:00. These are Gong-generated summaries, not newly verified deal status. Later customer evidence takes precedence. Seller product/pricing claims are historical statements, not validated commitments. Follow the full transcripts for speaker attribution and timestamps. An action mentioned on a call is not evidence it was completed.

## 2026-11-24T13:00:26-08:00 — Servus Credit Union<>Reducto Presentation Review

[Full available transcript](../transcripts/meetings/gong/9037099527904132160.md) · [Original Gong call](https://us02-20917.app.gong.io/call?id=9037099527904132160)

Gong-generated summary: Vinnie from Reducto, along with Boyan, Gary and Cuong from Servus, discussed deployment strategies, security integration, and cost structures for document processing. Vinnie confirmed a reduced annual platform fee of $25,000 and committed to providing documentation on hybrid VPC security and Databricks integration. The team plans to finalize their vendor recommendation following an upcoming internal council meeting.

- Security Questions: Gary Leung will email a list of security questions from the architect, Richard, to Vinnie Vaswani for async communication.
- Deployment Options: Vinnie Vaswani clarified that Reducto supports both SaaS and hybrid VPC deployments, with processing occurring in the U.S. and storage options available in Canada.
- Databricks Integration: The team discussed integrating Reducto with Databricks, noting that while there is no pre-built connector, the process involves calling the API and writing JSON output to a Delta notebook.
- Azure Private Link: Yichuan Cao inquired about Azure private link support for Databricks and Azure Data Lake, which Vinnie Vaswani committed to investigating and confirming via email.
- Pricing Proposal: Vinnie Vaswani proposed a reduced $25,000 annual platform fee for both SaaS and hybrid VPC deployments, with a processing cost of $0.02 per page.
- Evaluation Process: Servus must present a formal evaluation to the SGAC council, comparing Reducto, Azure Document AI, and potentially Databricks' built-in features to justify the vendor selection.
- Project Timeline: Boyan Marinov emphasized the need for a quick decision due to a one-year project timeline, while Vinnie Vaswani estimated a 30-day timeframe to get the platform up and running.
- Data Architecture: The team discussed the medallion architecture for Databricks, where Reducto would feed data into the bronze and silver layers, with gold layers reserved for derived financial metrics.
- Access Issues: Gary Leung reported an issue accessing the Reducto deployment page, which Vinnie Vaswani agreed to investigate and resolve after the call.
- Follow-up Actions: Vinnie Vaswani will provide the meeting recording and slides to the team, while the Servus team will continue their internal evaluation and prepare for the SGAC presentation.

Gong-indexed next steps (historical; completion unverified):

- Gary will email the list of security questions from the architect, Richard, to the Reducto team. — source seconds [150.79600524902344]
- Vinnie will send the presentation slides, Databricks integration documentation, and recordings of this and yesterday's meeting to the team. — source seconds [285.4460144042969, 586.7960205078125, 1271.7559814453125, 2670.785888671875]
- Vinnie will provide a confirmed answer regarding Azure private links and write responses to the security questions from Richard via email. — source seconds [196.00599670410156, 411.58599853515625]
- Vinnie will consult the FDA team to provide a range for the hybrid platform spin-up time. — source seconds [1788.0260009765625]
- Vinnie will investigate Gary's access issue for the internal app and follow up via email. — source seconds [2640.0859375]
