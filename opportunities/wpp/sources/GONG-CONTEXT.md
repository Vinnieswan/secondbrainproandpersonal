# WPP — historical Gong source context

Imported 2026-10-28T19:58:20.039779+00:00. These are Gong-generated summaries, not newly verified deal status. Later customer evidence takes precedence. Seller product/pricing claims are historical statements, not validated commitments. Follow the full transcripts for speaker attribution and timestamps. An action mentioned on a call is not evidence it was completed.

## 2026-10-06T09:00:00-07:00 — Vinnie Vaswani - 30 mins

[Full available transcript](../transcripts/meetings/gong/4031456031821092924.md) · [Original Gong call](https://us02-20917.app.gong.io/call?id=4031456031821092924)

Gong-generated summary: Vinnie from Reducto, along with Tom from WPP, discussed Reducto's capabilities for processing invoices, particularly focusing on achieving high accuracy for diverse, market-specific data to reduce manual intervention and retooling. Tom emphasized the need for a "one-shot success percentage" and a feedback loop for continuous improvement, aiming for 90% accuracy to support WPP's expansion into new markets and integrate Reducto into their new architecture. They agreed on a plan for Reducto to evaluate 2,500 representative invoices from WPP to demonstrate accuracy and discuss pricing, with a goal to complete this before Thanksgiving.

- Agenda: Vinnie outlined the meeting agenda: reviewing Reducto's solution, understanding its outputs, and discussing requirements for success, while Tom emphasized one-shot success and feedback loops.
- Problem Statement: WPP faces challenges with 50% of invoices being heterogeneous and multi-language, leading to manual intervention and retooling, needing market-specific data capture for timely payments.
- Schema Customization: Tom explained that critical invoice data points are market-specific (e.g., IBANs, PO numbers) and defined by WPP in JSON schemas for each use case and media channel.
- Reducto's Solution: Joseph demonstrated Reducto's pipelines, which can automatically group documents by market/language without pre-processing or retraining, leveraging models trained on diverse document types.
- Accuracy & Feedback: Joseph stated Reducto uses "speculative decoding" for high accuracy, making errors rare, and can understand lexical variations across languages, reducing the need for manual retraining.
- Evaluation Plan: Tom proposed sending 2,500 invoices with a "golden set" (known correct data) for Reducto to run against and assess first-pass accuracy, with Reducto offering to tune schemas and perform the evaluation.
- Key Metrics: WPP's primary evaluation criteria are first-pass accuracy and total cost of ownership, aiming for high accuracy at a competitive price point compared to their current Azure solution.
- Motivation for Change: WPP is scaling to 10 new markets next year, processing millions of invoices, and aims to achieve 90%+ accuracy from the start to avoid human intervention and reduce costs.
- Current System Issues: Tom described their current OCR system (Azure Doc Intel) as "old and crap," often getting 40% accuracy, leading to human-in-the-loop corrections and missed automation thresholds.
- Next Steps & Timeline: Tom will provide 2,500 diverse invoices from various markets within 72 hours for Reducto to process, aiming to wrap up the evaluation before Thanksgiving.

Gong-indexed next steps (historical; completion unverified):

- Tom will coordinate with his product manager to assemble a diverse set of 2,500 invoices and a CSV manifest from various markets and send them to the Reducto team within 72 hours. — source seconds [1437.3199462890625, 1626.93994140625, 1680.7900390625]
- Tom will confirm the accurate annual invoice volume with his product manager to assist in shaping the deal. — source seconds [1549.8800048828125]
- Joseph and Vinnie will run an evaluation on the provided 2,500 invoices to test accuracy and determine the necessary process for reaching 100% extraction success. — source seconds [1021.9500122070312, 1437.3199462890625, 1589.949951171875]
- Vinnie will send a meeting invitation to reconvene once the documents have been received and processed. — source seconds [1699.93994140625]
- Tom and Vinnie will discuss commercial terms and pricing after the accuracy evaluation is completed and the parties are satisfied with the results. — source seconds [1437.3199462890625]

## 2026-09-15T08:00:03-07:00 — Vinnie Vaswani - 15 mins (call)

[Full available transcript](../transcripts/meetings/gong/824988540856904451.md) · [Original Gong call](https://us02-20917.app.gong.io/call?id=824988540856904451)

Gong-generated summary: Vinnie from Reducto, along with Tom from WPP, discussed the next steps for testing Reducto's document processing product, with Tom agreeing to send anonymized invoices in multiple languages, a schema, and ground truth data for extraction. Vinnie will then configure the system using Reducto's APIs and they will review the results next week, focusing on the system's ability to extract specific data points from inconsistent vendor invoices. They also briefly discussed a potential in-person meeting in New York.

- Document Delay & Request: Tom apologizes for delays due to competing priorities and asks if the anonymized documents for the document processing product have been sent.
- Invoice Provision: Tom will send 15 non-anonymized invoices (French, Spanish, Dutch) he currently has, plus 50 more English invoices of various states, to Vinnie tonight.
- Extraction Objective: The primary goal is to extract specific values and data points from these invoices to integrate into WPP's internal workflow for timely payments.
- Schema & Challenges: Tom will provide a country-specific CSV schema for the required data points, noting the challenge of inconsistent terminology across 100,000 vendors and different languages. He will also include ground truth examples.
- Testing & Review: Vinnie will set up the system based on the provided documents and schema within 48 hours, and they will connect next week to review the results, emphasizing it's a capabilities test of Reducto's APIs.

Gong-indexed next steps (historical; completion unverified):

- Tom will bundle approximately 50 invoices, provide ground truth for one, and send them along with the CSV schema to Vinnie by tonight. — source seconds [178.43800354003906, 257.2380065917969, 265.01800537109375, 368.6579895019531]
- Tom will CC his team on the email containing the documents and schema to ensure they are involved in the process. — source seconds [387.76800537109375]
- Vinnie will create the five lines of data extraction configuration based on the provided schema and ground truth within 48 hours. — source seconds [384.7879943847656, 399.2080078125]
- Vinnie and Tom will connect next week to review the results of the API capabilities test. — source seconds [399.2080078125]

## 2026-08-05T12:01:15-07:00 — Chat with Reducto (tom.kelshaw@wpp.com)

[Full available transcript](../transcripts/meetings/gong/2682186531056615828.md) · [Original Gong call](https://us02-20917.app.gong.io/call?id=2682186531056615828)

Gong-generated summary: Vinnie from Reducto, along with Tom from WPP, discussed WPP's need for a robust, cost-effective document processing solution to re-architect their accounts payable workflows and handle a "long tail" of varied document types, moving away from legacy systems and expensive models. Tom, Head of Enterprise AI at WPP, emphasized the need for a scalable solution that can accurately extract information from high volumes of diverse invoices, including complex multi-page documents, at a low cost per page, ideally in the "low single cents." Vinnie confirmed Reducto's ability to meet these requirements with their agentic document platform, offering zero-shot accuracy and a platform fee plus consumption pricing model, and committed to demonstrating their capabilities with Tom's most challenging documents.

- WPP Overview: Tom Kelshaw, Head of Enterprise AI at WPP, describes their business as a media and advertising holding company with an AI CoE focused on back/mid-office automation and AI delivery.
- Core Problem: WPP is re-architecting a document processing capability, primarily for accounts payable, requiring intelligent document extraction for agentic and API-based workloads.
- Current Solutions & Limitations: They currently use Azure Document Intelligence and Abbey, but are seeking alternatives to reduce cost per page, as existing solutions struggle with the "long tail" of varied, non-standardized PDF invoices.
- Accounts Payable Volume: WPP processes a massive volume of accounts payable invoices, particularly from media buying, representing about one-third of global media transactions, with each ad often generating a PDF invoice.
- Invoice Complexity: Invoices are highly variable, even within the same market and month, and often lack structured data, making them difficult for current models (e.g., Azure Doc Intel) which are better suited for standardized forms.
- Desired Solution: WPP needs a provider that can handle large, complex documents (e.g., 600-page PDFs, multi-invoice documents) and convert them into structured data (JSON, markdown) for agentic systems, without requiring extensive internal model tweaking.
- Reducto's Approach: Vinnie explains Reducto's platform uses a dedicated layout model to decompose documents into regions, orchestrating them to specialized vision language models, parsing documents visually like humans, and creating structured data from unstructured input.
- Zero-Shot Accuracy: Reducto claims zero-shot accuracy, able to successfully parse and extract relevant fields from diverse documents using one pipeline per document type, leveraging pre-configured or natural language-defined schemas.
- Cost & Performance: Reducto's solution is 30% more accurate than frontier models in document processing, uses fewer tokens, and is more economical, with an independent benchmark showing superior extraction capabilities.
- Pricing & Next Steps: Reducto has a $25,000 annual platform fee plus usage-based credits (parse: 1 credit, extract: 2 credits, ~2 cents/credit). Tom will send sample documents and volumes to Reducto for a cost analysis, aiming for low single cents per page.

Gong-indexed next steps (historical; completion unverified):

- Tom will send Vinnie example documents, including Thai invoices and government forms, along with an Excel file containing volume data. — source seconds [1631.7039794921875, 1742.843994140625, 1847.884033203125, 1854.2840576171875, 1864.2039794921875, 1881.4439697265625]
- Vinnie will send Tom documentation regarding the Reducto platform and independent benchmark studies. — source seconds [1373.083984375, 1852.56396484375]
- Vinnie will review the documents and volume data provided by Tom to create pipelines, prepare a cost estimate, and bring a solutions engineer to the next meeting to discuss the technical implementation. — source seconds [1640.823974609375, 1742.843994140625]

<!-- gong-archive-revision:591a87939529ebcd5ee4e9b445781a29eb12bb650693d13ca4407e89c1e6edf8 -->
# WPP — historical Gong source context

Imported 2026-11-20T15:29:14.528014+00:00. These are Gong-generated summaries, not newly verified deal status. Later customer evidence takes precedence. Seller product/pricing claims are historical statements, not validated commitments. Follow the full transcripts for speaker attribution and timestamps. An action mentioned on a call is not evidence it was completed.

## 2026-11-20T06:00:52-08:00 — WPP<>Reducto Eval Kickoff

[Full available transcript](../transcripts/meetings/gong/575662177543343852.md) · [Original Gong call](https://us02-20917.app.gong.io/call?id=575662177543343852)

Gong-generated summary: Ryan and Vinnie from Reducto, along with Hemant and Shubhodeep from WPP, discussed a comparative evaluation of Reducto against Azure Content Understanding for WPP’s Intelligent Document Processing system. The parties agreed to conduct a two-to-four-week technical trial using market-specific schemas and datasets, with a goal to finalize the evaluation by the third week of December to inform potential future integration.

- Project Context: WPP is evaluating Reducto for their Intelligent Document Processing (IDP) project, which currently utilizes Azure Content Understanding to process vendor invoices across multiple global markets.
- Current Workflow: The WPP team manages invoice extraction via a centralized pipeline that triggers downstream processes, with a goal of achieving 99-100% accuracy for financial data.
- Evaluation Criteria: WPP will evaluate Reducto based on cost, speed, accuracy, quality, and the ability to handle diverse language requirements across different regions.
- Testing Methodology: The WPP team plans to conduct a side-by-side comparison of Reducto and their existing Azure solution using a "golden set" of invoices, including the top 10 documents from each market.
- Data Requirements: To ensure an accurate comparison, WPP will provide Reducto with market-specific schemas and ground truth data for the test sets.
- Timeline: The technical evaluation is scheduled to conclude by the third week of December, ahead of the WPP team's code freeze on December 12th.
- Platform Access: Reducto provided instructions for the WPP team to access the Reducto Studio platform via their corporate email domains to begin testing.
- Security and Compliance: WPP raised critical questions regarding data residency, GDPR compliance, and the availability of EU-based endpoints for processing European invoices.
- Support and SLAs: WPP emphasized the need for clear support SLAs and information on how quickly bugs or extraction issues can be resolved within the Reducto development pipeline.
- Communication Plan: The teams agreed to establish a shared Microsoft Teams channel to streamline communication, share artifacts, and coordinate the evaluation process.

Gong-indexed next steps (historical; completion unverified):

- Lokesh and Hemant will select the top 10 invoices per market (France, UK, NMS, and US) to create an evaluation set and share the corresponding market-level schemas and ground truth data with the Reducto team. — source seconds [1585.345947265625, 2213.43603515625, 2255.115966796875]
- Shubhodeep will invite Lokesh and Sureshkumar to the Reducto Studio organization. — source seconds [1901.3759765625]
- Hemant will create an outward-facing Microsoft Teams channel and add Ryan, Vinnie, Tom, Matt, and the project team to facilitate communication. — source seconds [2632.115966796875]
- Sureshkumar will create a checklist of evaluation criteria to compare Azure Content Understanding, Document Intelligence, and Reducto. — source seconds [2720.39599609375]
- Vinnie and Ryan will provide information regarding data residency, security, deployment options, and commercial usage limits. — source seconds [2849.785888671875]
