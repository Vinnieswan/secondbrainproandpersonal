# Intriq AI — historical Gong source context

Imported 2026-10-28T19:58:20.039779+00:00. These are Gong-generated summaries, not newly verified deal status. Later customer evidence takes precedence. Seller product/pricing claims are historical statements, not validated commitments. Follow the full transcripts for speaker attribution and timestamps. An action mentioned on a call is not evidence it was completed.

## 2026-10-08T12:00:54-07:00 — Intriq<>Reducto Next Steps

[Full available transcript](../transcripts/meetings/gong/5964497304178485234.md) · [Original Gong call](https://us02-20917.app.gong.io/call?id=5964497304178485234)

Gong-generated summary: Vinnie and Josh from Reducto discussed the progress of their document processing solution, Reducto, with Jeremias, focusing on achieving a production-ready state by addressing remaining issues with transaction labels and information not printed on documents. They emphasized the need for semantic clarity in value extraction to handle diverse document layouts and agreed on next steps, including Jeremias providing specific rules and more files, with a projected next meeting in two weeks. Jeremias confirmed Reducto is "one of the best solutions" they've encountered for processing approximately 36,000 pages per month.

- Current Progress: Vinnie reports significant progress with Reducto's results showing 18 yellow and 1 red, with remaining questions on transaction labels and references.
- Reducto's Aim: Josh aims to align with Jeremias's grading to reduce yellow and red flags, particularly by addressing header portions.
- Client's Core Need: Jeremias stresses the primary goal is universality to process any bank statement PDF, given the vast number of layouts.
- Iterative Development: Jeremias observes Reducto's process mirrors their own past iterative development, moving from hardcoding to broadening scope, and acknowledges current solutions aren't 100% universal.
- Avoiding Overfitting: Josh seeks particularly tough layouts to prevent overfitting, a past issue Jeremias confirms they experienced due to the sheer volume and variety of layouts.
- Generalization Approach: Josh suggests using a diverse subset of Jeremias's data for training and testing to ensure generality, focusing on the hardest layout examples first.
- Semantic Rules Importance: Josh highlights that clear semantic definitions for values and rules between similar fields are crucial for models to generalize across unseen layouts.
- Schema-less Extraction: Vinnie inquires about schema-less extraction or annotated parsing, but Josh believes refining existing schemas and semantic understanding is sufficient.
- Client's Positive Feedback: Jeremias states Reducto's solution is "one of the best" they've encountered, expressing comfort and a desire for generalization.
- Document Volume: Vinnie confirms Jeremias processes approximately 300 documents daily, each with 5-6 pages, totaling around 36,000 pages per month.

Gong-indexed next steps (historical; completion unverified):

- Jeremias will provide a diverse set of hard layout examples and consult with the accountant to identify semantic rules for fields to help improve model generalization. — source seconds [652.4299926757812, 843.3099975585938, 986.6199951171875]
- Josh will process the provided documents and refine the model's semantic rules to minimize errors and improve performance on unseen layouts. — source seconds [652.4299926757812, 843.3099975585938, 1147.25]
- Jeremias will coordinate with Dana regarding the project timeline, with an estimated follow-up in approximately 14 days. — source seconds [1170.260009765625]

## 2026-09-23T11:31:39-07:00 — Intriq<>Reducto Testing Plan and Next Steps

[Full available transcript](../transcripts/meetings/gong/2985868106619235494.md) · [Original Gong call](https://us02-20917.app.gong.io/call?id=2985868106619235494)

Gong-generated summary: Josh and Vinnie from Reducto, along with Dana and Jeremias from Intriq AI, discussed Reducto's optimized extraction methods for bank statements, checks, and reconciliation documents, aiming for 99% accuracy across various document types, including complex edge cases. Reducto committed to providing updated scripts and schemas for Intriq AI to test, with a target completion by next Tuesday, while also addressing credit usage concerns for high-volume processing. The primary goal is to achieve highly accurate and universal document processing to onboard waiting clients.

- Meeting Agenda: Vinnie outlines the meeting to showcase Reducto's work, discuss testing, desired accuracy, and successful outcomes.
- Reducto's Optimizations: Josh explains they optimized schemas and Reducto calls, using a holdout group for testing to avoid overfitting.
- Deliverables: Josh will provide a zip file containing an updated Python script, schemas, prompts, and Reducto settings for split and deep extract.
- Semantic Split & Deep Extract: Josh details a new semantic split schema for contextual extraction across page ranges and recommends deep extract for information density and long documents.
- Accuracy & Universality Goal: Dana and Jeremias state their primary goal is 100% accuracy on all extractions, especially bank statements, and universality across diverse document layouts, including edge cases.
- Reducto's Commitment: Josh commits to partnering with Intriq AI to achieve 100% accuracy on their 500 failing documents and production volume, offering support via a Teams channel.
- Page Limits & Volume: Jeremias and Dana confirm they process PDFs ranging from 8 to 500 pages, with daily volumes of around 5 engagements, each containing ~300 PDFs, and Josh confirms no page limit issues.
- Credit Usage Concern: Dana raises concerns about credit consumption due to high testing and production volumes, which Reducto bills by page.
- Testing Timeline & Scope: Intriq AI plans to start testing immediately with the provided settings, aiming to conclude by Tuesday next week, using their 500 failing files and potentially more.
- Reconciliation Schemas: Josh requests Intriq AI's reconciliation schemas to optimize them, as he currently only has schemas for sweeps and bank statements.

Gong-indexed next steps (historical; completion unverified):

- Josh will bundle the updated Python script, schemas, prompts, and settings into a zip file, provide the results for the holdout document group, and send the schemas for sweeps and bank statements to the Intriq AI team. — source seconds [175.22999572753906, 594.510009765625, 1383.449951171875]
- Dana and Jeremias will send the reconciliation schemas to Josh via the Teams channel. — source seconds [1374.7099609375]
- Josh will optimize the reconciliation schemas once they are received from the Intriq AI team. — source seconds [1334.530029296875, 1383.449951171875]
- Dana and Jeremias will test the new settings and code on their 500 failing files and other documents to determine if the solution is viable by next Tuesday. — source seconds [1093.9000244140625, 1142.8199462890625, 1161.6300048828125]
- Vinnie will summarize the meeting and testing plan in an email for Jess. — source seconds [1406.6400146484375]

## 2026-09-22T13:30:00-07:00 — Intriq AI <> Reducto

[Full available transcript](../transcripts/meetings/gong/4055203844550914436.md) · [Original Gong call](https://us02-20917.app.gong.io/call?id=4055203844550914436)

Gong-generated summary: Vinnie from Reducto, along with Dana, Jess and Jeremias from Intriq AI, discussed Intriq AI's critical need for 100% data extraction accuracy from various financial documents, which Reducto's current solution is failing to provide, operating at only 70% accuracy and experiencing significant timeouts. Josh, a Reducto solutions engineer, proposed immediate technical adjustments like asynchronous processing and schema optimization, requesting specific files and code snippets from Intriq AI to deliver a working solution and credit top-up by tomorrow. The goal is to achieve the required 100% accuracy for Intriq AI's diverse document processing needs.

- Core Issues: Intriq AI is experiencing 70% accuracy in document extraction and frequent timeouts with Reducto's solution.
- Accuracy Requirement: Intriq AI requires 100% accuracy for financial document extraction (e.g., bank statements) for their M&A advisor clients, stating 99% is insufficient.
- Timeout Cause & Solution: Intriq AI's serverless architecture times out at 40 minutes using Reducto's synchronous endpoint; Josh recommends switching to Reducto's asynchronous `run job` functionality with polling or webhooks to prevent this.
- Data for Investigation: Reducto needs job IDs and specific failing files to investigate logs, but Intriq AI only has statement IDs and examples from Donna's write-up.
- Schema Optimization: Josh suggests that accuracy issues often arise from schema specificity and offers to optimize Intriq AI's schemas by adding more detail to value descriptions and system prompts.
- Diverse Document Handling: Intriq AI uses separate pipelines and schemas for different document types (bank statements, sweeps, reconciliation files), but accuracy suffers with schema changes or large, complex files.
- Document Splitting: Josh proposes using Reducto's classification and splitting capabilities to route different parts of a single document (e.g., checking account + swift) to the correct pipeline and schema.
- Action Plan - Data Submission: Intriq AI needs to provide Reducto with a zip file containing failing and working example files for each pipeline, their current schemas, and code snippets of how they call Reducto.
- Reducto's Commitment: Josh commits to optimizing settings and providing a solution within the week, aiming for a follow-up call by Thursday or Friday, and offers Reducto's full product and engineering support.
- Credit Top-Up: Intriq AI's account is out of credits, and they request a top-up to test the new approach, which Vinnie will check internally.

Gong-indexed next steps (historical; completion unverified):

- Dana, Jess, and Jeremias will send a zip file containing failing and working document samples, the schemas for each pipeline, and a code snippet of their current Reducto implementation to Josh. — source seconds [1573.612060546875, 1732.4720458984375]
- Josh will send a follow-up email detailing the requested materials and provide optimized settings and solutions for the pipelines by tomorrow. — source seconds [1732.4720458984375, 1803.33203125, 1821.4720458984375]
- Vinnie and Josh will check internally regarding the request to top up Intriq's account credits to facilitate further testing. — source seconds [1805.612060546875]
- Josh and the Intriq team will schedule a follow-up call for Thursday or Friday to review the results of the optimized settings. — source seconds [1732.4720458984375]

## 2026-08-11T12:30:04-07:00 — Jess and Vinnie Sync

[Full available transcript](../transcripts/meetings/gong/925621729771653428.md) · [Original Gong call](https://us02-20917.app.gong.io/call?id=925621729771653428)

Gong-generated summary: Vinnie from Reducto, along with Shynggys from Intriq AI, discussed Reducto's pricing for document parsing and extraction, clarifying that "parse and extract" costs three credits per page (5.25 cents) while "parse" alone costs one credit (1.75 cents). Shynggys, whose company extracts financial data from bank statements for a transactional database with future chatbot integration, was impressed with Reducto's solution and sought to optimize costs by only extracting necessary information. Vinnie explained the parsing process, emphasizing Reducto's accurate and high-fidelity output, and committed to investigating Shynggys's credit display issue and following up.

- Pricing Model: For parse and extract, it costs 3 credits per page, which equates to approximately 5.25 cents per page.
- Customer Use Case: Intriq AI uploads bank statements to extract transaction information for their transactional database, with future plans for chatbot integration.
- Parse vs. Extract: Parsing involves understanding document structure and content (regions, tables, text) into a JSON format, while extraction is pulling specific key values using schemas.
- Cost of LLM Extraction: Using an external LLM to extract from parsed output would be more expensive due to higher token usage compared to Reducto's built-in extraction of specific values.
- Reducto's Technology: Reducto's parsing uses dedicated layout models and vision language models for different document regions, ensuring high accuracy, with engineers from autonomous driving backgrounds.
- Intriq AI's Product: Intriq AI's customers view extracted information on a webpage to confirm transactions and revenue, not currently a RAG application.
- Volume Discounts: Reducto offers volume-based discounts for customers processing over 1 million credits per month or year.
- Competitive Landscape: Shynggys has tested various solutions, including a European OCR company and LLM Whisperer, finding Reducto to be the best so far.
- Future Cost Optimization: Shynggys is considering using only parsing for some use cases and extracting data themselves to reduce future costs.
- Credit Visibility: Vinnie will investigate why credits aren't appearing in Shynggys's account, suspecting they might be applied directly to invoices for non-trial customers.

Gong-indexed next steps (historical; completion unverified):

- Vinnie will investigate the credit and invoicing process to confirm how zero-dollar invoices are handled and follow up with Shynggys by 4:30 PM today. — source seconds [675.5440063476562]
- Shynggys will begin working on the integration once Vinnie provides the requested information regarding the credit and invoicing status. — source seconds [667.2239990234375]

## 2026-08-10T09:31:17-07:00 — Reducto Quick Sync with Intriq AI 

[Full available transcript](../transcripts/meetings/gong/350402601853907983.md) · [Original Gong call](https://us02-20917.app.gong.io/call?id=350402601853907983)

Gong-generated summary: Vinnie from Reducto, along with Jess from Intriq AI, discussed Intriq AI's concerns regarding Reducto's $1,000 monthly platform fee for their OCR solution, which Jess found excessive for an early-stage company in a testing phase. Vinnie proposed waiving the monthly platform fee for one year, billing only for usage, to support Intriq AI as a growing startup, which Jess confirmed would be crucial for them to move forward with Reducto. Vinnie committed to seeking internal approval for this concession and getting back to Jess with an update quickly.

- Platform Fee Inquiry: Jess from Intriq AI inquired about what Reducto's platform fee covers.
- Fee Explanation: Vinnie explained that the $1000/month Growth plan fee primarily covers zero data retention, HIPAA compliance, a Business Associate Agreement (BAA), and enhanced features like premium rate limits and unlimited studio seats, distinguishing it from the standard plan which allows data training.
- Customer Concern: Jess expressed difficulty justifying the $1000 monthly platform fee as an early-stage company in a testing phase, preferring a usage-based model common with other OCR solutions.
- Proposed Concession: Vinnie offered to ask internally about waiving the monthly platform fee for one year, allowing Intriq AI to be billed solely on usage, to support their growth as a startup.
- Positive Reception & Urgency: Jess confirmed this concession would help them move forward with Reducto, praised the product's results, and requested a quick decision to finalize the agreement and integrate the solution.

Gong-indexed next steps (historical; completion unverified):

- Vinnie will request internal approval to waive the $1,000 monthly platform fee for one year and bill only on usage, and notify Jess of the decision by 4:30 PM today. — source seconds [293.4280090332031, 338.5880126953125, 347.1679992675781, 360.64801025390625, 369.77801513671875, 409.99798583984375]
- Jess will sign the agreement if the requested fee concession is approved. — source seconds [377.6579895019531]

