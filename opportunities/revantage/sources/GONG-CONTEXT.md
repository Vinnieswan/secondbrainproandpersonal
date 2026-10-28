# Revantage — historical Gong source context

Imported 2026-10-28T19:58:20.039779+00:00. These are Gong-generated summaries, not newly verified deal status. Later customer evidence takes precedence. Seller product/pricing claims are historical statements, not validated commitments. Follow the full transcripts for speaker attribution and timestamps. An action mentioned on a call is not evidence it was completed.

## 2026-10-23T10:59:59-07:00 — Reducto<>Revantage Evaluation Kickoff and Next Steps

[Full available transcript](../transcripts/meetings/gong/4170325094302780535.md) · [Original Gong call](https://us02-20917.app.gong.io/call?id=4170325094302780535)

Gong-generated summary: Melanie and Vinnie from Reducto, along with Karan and E. from Revantage, discussed initiating a Proof of Concept to improve document extraction accuracy for utility bills. The parties decided that Reducto will provide API access and setup instructions to allow the Revantage team to test raw performance independently, with a follow-up call scheduled for the following week to review results and implementation feasibility.

- Introductions: Edward Wiener (Principal Engineer, AI Engineering), Karin Singh (Data Team, Doc Extraction Coordinator), and Jack Power (Product Manager) from Revantage meet with Vinnie Vaswani, Ryan Clymer (Solutions Engineer), and Melanie Geltz (Sales Lead) from Reducto.
- Revantage's Priorities: Edward emphasizes key concerns around cost, accuracy (aiming for 99.9% for reporting), the current double-pass human review process for utility bills, evaluation methods, and architecture/security (on-premise, data storage).
- Reducto's Overview: Melanie describes Reducto as a 3-year-old document intelligence layer offering a suite of primitive APIs, serving both new companies as an ingestion layer and enterprises for document pipelines, with a focus on high accuracy (99.99%) for complex documents.
- Competitive Differentiation: Melanie states Reducto differentiates from hyperscalers (like AWS Textract) by specializing in harder documents with a mix of computer vision and a dedicated technical team, offering higher accuracy at competitive costs, and emphasizing customer partnership.
- POC Structure: Vinnie outlines a typical two-week POC process focusing on complex documents, providing full product access, scoping use cases (schemas, data flow), and offering support for validation and performance monitoring.
- Utility Bill Use Case: Revantage needs to extract data from tens of thousands of utility bills monthly for their real estate properties, which then goes into Databricks, aiming to eliminate the current double-pass human review due to accuracy issues.
- Ground Truth & Schema: Karin inquires about how Reducto establishes "ground truth" for document extraction, suggesting providing PDFs with corresponding database outputs, and questions the effort required for new utility providers or document types.
- POC Execution Debate: Vinnie suggests Revantage provide representative, difficult utility bills for Reducto to configure schemas and pipelines, while Edward and Karin prefer to directly test Reducto's API with their own documents first, comparing it to existing tools like Databricks' functions.
- Agreed Next Steps: Melanie agrees to provide Revantage with direct API access and instructions for self-testing, requesting an opportunity to review results and assist with schema optimization if initial accuracy is low.
- Follow-up: Reducto will send a memo with setup instructions and recommendations, and schedule a follow-up call for the next week to discuss testing results.

Gong-indexed next steps (historical; completion unverified):

- Ryan and the Reducto team will provide the Revantage team with API access, studio login credentials, and a memo containing setup instructions and recommendations. — source seconds [2561.469970703125, 2692.1201171875, 2737.949951171875]
- Melanie and the Reducto team will coordinate a follow-up Zoom call with the Revantage team for next week to discuss the setup and initial testing. — source seconds [2692.1201171875, 2737.949951171875]
- Edward and the Revantage team will begin testing the Reducto API and platform using their own utility bill documents. — source seconds [2397.6298828125, 2498.639892578125, 2615]

## 2026-09-09T09:00:31-07:00 — Revantage <> Reducto

[Full available transcript](../transcripts/meetings/gong/5814860624738927061.md) · [Original Gong call](https://us02-20917.app.gong.io/call?id=5814860624738927061)

Gong-generated summary: Vinnie from Reducto, along with Edward and Kimani, discussed Reducto's AI-powered document processing solution, which promises superior accuracy and cost-efficiency compared to Revantage's current LLM-based methods for extracting data from documents like utility bills. Revantage, facing accuracy and cost challenges with their existing systems, expressed interest in Reducto's deterministic output, zero data retention policy, and multilingual support, leading to a proposed Proof of Concept (POC) to evaluate Reducto's capabilities with their complex documents. The conversation concluded with an agreement to address compliance concerns and reconvene next week to move forward with the POC.

- Core Problem: Revantage, a shared services provider for Blackstone's real estate portfolio companies, faces a significant challenge extracting data from thousands of utility bills (some up to 80 pages) at scale for data warehousing.
- Current Approach: They currently use Azure OpenAI for invoice extraction, converting PDFs to images, and then performing a "second pass" using an LLM as a judge due to accuracy issues. They are also exploring Databricks' AI functions.
- Key Challenges: Edward highlights accuracy issues (at least 10% of results are substandard) and the cost of tokens, especially with the "second pass" which increases token usage.
- Reducto's Solution: Vinnie introduces Reducto as an agentic document platform designed for high-accuracy, lower-cost, and higher-latency document processing, built to provide deterministic outputs from unstructured data.
- Reducto's Technology: Reducto uses an intelligent layout model, combining vision language models (VLMs) and computer vision, with a new "R1" model for faster, more accurate full-page parsing, offering zero-shot accuracy without training.
- Deployment & Data Residency: Reducto offers SAS, hybrid VPC (data in customer infra, inferencing via Reducto API), and on-premise deployment options, with a zero-data retention policy (immediate deletion available via endpoint).
- Accuracy & Cost Advantage: Reducto claims 99.6% accuracy (third-party benchmark) and significantly lower costs compared to direct LLM usage, by reducing token count and eliminating the need for a second pass.
- Multilingual Support: Reducto's R1 model supports multilingual documents, including European languages like Danish and Dutch, and even handwriting and pictures.
- Pricing Model: Reducto's list price is one cent per page for parsing and two cents per page for extraction, with potential discounts for higher volume and batch processing.
- Next Steps: Edward and Kimani are open to a POC, where Reducto would create pipelines for their complex documents, pending internal discussions regarding NDAs and data sensitivity.

Gong-indexed next steps (historical; completion unverified):

- Vinnie will send a recap email to the Revantage team and attach an NDA for their review. — source seconds [2148.657958984375]
- Edward and Kimani will consult with their internal legal and sustainability teams regarding data sensitivity and the NDA process. — source seconds [2064.318115234375, 2119.637939453125, 2135.43798828125]
- Edward will provide Vinnie with complex documents and schemas for a POC, and Vinnie will create the corresponding pipelines. — source seconds [2026.0179443359375]
- The participants will reconvene next week to discuss the POC results and next steps. — source seconds [2135.43798828125]

