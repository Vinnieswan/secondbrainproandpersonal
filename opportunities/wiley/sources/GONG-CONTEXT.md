# Wiley — historical Gong source context

Imported 2026-10-28T19:58:20.039779+00:00. These are Gong-generated summaries, not newly verified deal status. Later customer evidence takes precedence. Seller product/pricing claims are historical statements, not validated commitments. Follow the full transcripts for speaker attribution and timestamps. An action mentioned on a call is not evidence it was completed.

## 2026-10-16T12:02:09-07:00 — Wiley <> Reducto: Scientific document parsing review

[Full available transcript](../transcripts/meetings/gong/7089395308571403946.md) · [Original Gong call](https://us02-20917.app.gong.io/call?id=7089395308571403946)

Gong-generated summary: Vinnie from Reducto, along with Sathindu from Wiley, discussed Reducto's parsing capabilities for complex scientific documents, particularly focusing on equations and document structure, which Wiley's current solutions struggle with. Sathindu expressed interest in Reducto's ability to handle large volumes of documents and requested a cost estimation for processing millions of documents, emphasizing the need for a cost-benefit analysis against their internal solutions. The next steps involve Reducto providing a pricing estimate and Sathindu conducting an asynchronous evaluation of Reducto's parsing accuracy and performance against Wiley's internal benchmarks.

- Core Challenge: Wiley's main challenge is accurately parsing complex equations and scientific documents, specifically needing LaTeX representation for inline and blocky equations, which their current in-house solution struggles with.
- Reducto's Solution Demo: Reducto demonstrated their R1 unified full-page model, highlighting its speed and ability to parse complex scientific/mathematical outputs, including providing LaTeX format for equations.
- Wiley's Requirements: Sathindu inquired about Reducto's API, latency for large batches (2 million documents/month), scalability, and pricing, noting their focus is on scientific documents like research papers, books, and journals.
- Figure/Chart Extraction: Wiley currently focuses on extracting the image itself with basic descriptions and bounding boxes for figures, not deep-level image extraction, but complex tables and charts are important.
- Hallucination Concern: Sathindu raised concerns about hallucination in VLM models and asked about Reducto's benchmarking and evaluations regarding accuracy and hallucination.
- Evaluation Process: Wiley has internal automated evaluation methods with AI agents and ground truth datasets created by human annotators, which they use to benchmark solutions.
- Business Impact: The inability to parse certain content limits Wiley's content availability for customers, impacting their content coverage, though not directly affecting subscription revenue.
- Pipeline Configuration: Vinnie explained Reducto's pipeline capabilities, including the parse endpoint, and configuration flags for features like agentic capabilities for figures, table extraction, and advanced chart agents.
- Cost-Benefit Analysis: Sathindu emphasized that cost is a critical factor for Wiley, as they have their own infrastructure and GPU costs, and they need to perform a cost-benefit analysis against Reducto's solution.
- Next Steps: Sathindu requested a price estimation for 2 million documents/month from Reducto and proposed an asynchronous evaluation of Reducto's solution against their internal benchmarks before scheduling further meetings.

Gong-indexed next steps (historical; completion unverified):

- Vinnie and Ryan will provide a cost estimation for processing 2,000,000 documents and rough latency estimates by Monday morning. — source seconds [382.32000732421875, 461.05999755859375, 1827.27001953125, 2404.449951171875, 2481.219970703125]
- Vinnie and Ryan will send developer documentation and security documentation to Sathindu. — source seconds [1251.1500244140625, 2128.06005859375, 2481.219970703125]
- Vinnie and Ryan will provide open benchmarking, white papers, or information regarding the R1 model's behavior. — source seconds [1827.27001953125, 1947.3299560546875]
- Sathindu will perform internal evaluations on the documents using his own benchmarking and datasets. — source seconds [1827.27001953125, 2464.02001953125]

## 2026-10-08T11:00:07-07:00 — Wiley <> Reducto

[Full available transcript](../transcripts/meetings/gong/1341812171404981232.md) · [Original Gong call](https://us02-20917.app.gong.io/call?id=1341812171404981232)

Gong-generated summary: Vinnie from Reducto, along with Sganhalaar from Wiley Online Library, discussed Reducto's document processing capabilities, focusing on accuracy, latency, and pricing, particularly for complex documents like research papers with equations and multi-page tables that Wiley's current in-house solution struggles with. Sganhalaar expressed interest in Reducto's ability to handle these "edge cases" to improve downstream applications and customer trust, and they agreed to a follow-up meeting to evaluate Reducto's solution with Wiley's specific documents and discuss pricing for large-scale processing. The primary goal is to address a "really big problem" where Wiley is currently unable to process certain document types, impacting potential customer use cases and licensing revenue.

- Meeting Objective: Vinnie outlined the call's purpose: to understand Sganhalaar's interest, discuss use cases, and demonstrate Reducto's document processing capabilities.
- Wiley's Motivation: Sganhalaar was interested in Reducto's document processing due to Wiley's extensive internal needs, including converting, extracting, and handling research papers and proprietary document types.
- Key Concerns: Sganhalaar's primary interests were pricing (per page/document, variable costs), accuracy levels (benchmarking), and solution delivery (API, latency) for millions of documents.
- Priority: Accuracy is Wiley's highest priority, especially for specific elements like tables, equations, and chemical compounds, followed by cost and then latency.
- Current Solution Gaps: Wiley's in-house solution struggles with edge cases, particularly complex tables spanning multiple pages, equations, diagrams, and visuals, which are not parsed accurately.
- Business Impact: Inaccurate parsing results in "garbage in, garbage out" for downstream agents (internal and external), potentially leading to incorrect outputs, reduced user confidence in Wiley's platforms, and a negative impact on AI licensing revenue.
- Reducto's Solution: Reducto's platform processes documents like humans, trained on diverse and challenging documents, providing structured data with high fidelity without the need for templating or retraining.
- Document Hold-Outs: Wiley is currently holding back certain categories of documents (e.g., equation-heavy, chemical compounds) from processing because their current solution cannot handle them accurately, impacting product completeness.
- Next Steps: Vinnie proposed a trial involving 20-30 representative documents (including known failures) to compare Reducto's results against Wiley's current approach, with an NDA if necessary.
- Pricing Inquiry: Sganhalaar requested a rough estimate for parsing 1 million documents per month, each with 10 pages, for batch processing, which Vinnie estimated at 10 million pages monthly.

Gong-indexed next steps (historical; completion unverified):

- Sganhalaar will check the access levels of his documents to determine which can be shared with Vinnie for testing purposes. — source seconds [1728.0340576171875, 1778.343994140625, 1794.5240478515625, 2014.06396484375]
- Vinnie will create document processing pipelines based on the documents provided by Sganhalaar to compare results against their current solution. — source seconds [1813.1839599609375, 2014.06396484375]
- Vinnie will provide a pricing estimate for processing 1,000,000 documents per month, with an average of 10 pages per document. — source seconds [2140.98388671875, 2176.22412109375, 2335.404052734375, 2528.06396484375]
- Vinnie will send a meeting recap and a calendar invite for the next follow-up meeting. — source seconds [2127.02392578125, 2536.48388671875, 2562.424072265625]

