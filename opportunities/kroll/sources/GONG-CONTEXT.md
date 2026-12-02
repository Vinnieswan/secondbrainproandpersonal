# Kroll (2026-07-07) — historical Gong source context

Imported 2026-10-28T19:58:20.039779+00:00. These are Gong-generated summaries, not newly verified deal status. Later customer evidence takes precedence. Seller product/pricing claims are historical statements, not validated commitments. Follow the full transcripts for speaker attribution and timestamps. An action mentioned on a call is not evidence it was completed.

## 2026-08-21T11:01:05-07:00 — Kroll <> Reducto Connect 

[Full available transcript](../transcripts/meetings/gong/6873849631352340561.md) · [Original Gong call](https://us02-20917.app.gong.io/call?id=6873849631352340561)

Gong-generated summary: Reducto team members discussed their "agentic document platform" with Crow, demonstrating its ability to process and extract unstructured data at scale from various financial documents, including credit agreements, by converting it into a structured format for downstream applications. Crow expressed interest in Reducto's capabilities for automating manual workflows and improving data extraction for their private capital markets platform, particularly for private credit and financials, while also raising questions about handling complex document structures and data retention. The Reducto team proposed creating pipelines with Crow's problematic documents to further demonstrate the platform's effectiveness and discuss next steps.

- Reducto Introduction: Phone Caller #1 (Vinny) and Phone Caller #4 (Nico) introduce themselves from Reducto, an agentic document platform specializing in extracting unstructured data at scale.
- Kroll's Context: Phone Caller #3 (Veeral) leads AI value creation at Kroll, evolving advisory workflows and building a private capital markets platform, where data extraction and normalization are core needs.
- Current Data Extraction: Kroll is currently in the POC stage, experimenting with an Azure OpenAI endpoint for data extraction, which involves a human-in-the-loop process for validation and correction.
- LLM Limitations: Phone Caller #1 highlights that while LLMs are intelligent, their probabilistic nature makes them unsuitable for deterministic output required for enterprise document processing, leading to issues with unstructured data.
- Reducto's Parsing Approach: Reducto's technology reads documents like a human, decomposing them into regions and using specific vision language models for deterministic output, even handling handwritten notes and complex layouts.
- Schema-Based Extraction: Reducto uses schemas (uploaded, created via natural language, or inferred) to extract key values from documents like credit agreements, providing structured data in JSON format.
- Handling Complex Structures: Phone Caller #2 (Lee) raises concerns about extracting data from documents with complex structures (e.g., multiple tranches in a credit agreement); Phone Caller #4 suggests using detailed field descriptions and a system prompt within the schema, along with "deep extract" for iterative reasoning.
- Job ID and Data Retention: Phone Caller #6 (Alex) inquires about changing schemas after parsing; Phone Caller #4 explains that a job ID links parsing to extraction, and results can be persisted beyond the default 12-hour purge with a "persist results" flag.
- Spreadsheet Functionality: Phone Caller #6 asks about extracting from spreadsheets and semantically linking formulas; Phone Caller #4 confirms Reducto's ability to handle this, including table clustering and understanding relationships within spreadsheets.
- Next Steps: Phone Caller #1 suggests Kroll provide problematic documents or edge cases for Reducto to process, allowing them to visualize results and determine if further testing is needed.

Gong-indexed next steps (historical; completion unverified):

- Vinnie will share the meeting recording with the Kroll team. — source seconds [126.96800231933594]
- Veeral will send his follow-up questions to the Reducto team asynchronously. — source seconds [1911.1280517578125]
- Vinnie will create pipelines for problematic documents or edge cases provided by the Kroll team and review the results with them. — source seconds [1887.16796875]

<!-- gong-archive-revision:53d6c7098492fbc82cad0cb5ece640082f443a6e83c278e5e95abb9cfe3180e1 -->
# Kroll (2026-07-07) — historical Gong source context

Imported 2026-12-02T03:39:36.182Z. These are Gong-generated summaries, not newly verified deal status. Later customer evidence takes precedence. Seller product/pricing claims are historical statements, not validated commitments. Follow the full transcripts for speaker attribution and timestamps. An action mentioned on a call is not evidence it was completed.

## 2026-12-01T12:59:49-08:00 — Kroll<>Reducto Eval Discussion

[Full available transcript](../transcripts/meetings/gong/6993639069471713893.md) · [Original Gong call](https://us02-20917.app.gong.io/call?id=6993639069471713893)

Gong-generated summary: Vinnie from Reducto, along with Veeral from Kroll, discussed a potential partnership to automate Kroll’s manual data capture processes for private asset valuations. Vinnie proposed a two-to-three-week evaluation to test Reducto’s extraction capabilities against Kroll’s specific document corpus. Both parties agreed to coordinate on an MNDA, deployment documentation, and the identification of technical stakeholders to initiate the project.

- Evaluation Interest: Veeral Shah, who leads AI transformation at Kroll, is interested in evaluating Reducto to improve data capture processes within their financial advisory business, which currently relies heavily on manual tasks.
- Current Challenges: Kroll's financial advisory business, representing nearly half of their $2 billion revenue, currently relies on manual data entry processes for capturing information from documents like credit agreements and collateral reports.
- Primary Objective: Kroll aims to automate data capture to support their valuation platforms and service lines, with the goal of evolving their business into an AI-native state.
- Evaluation Plan: Vinnie Vaswani proposed a two-to-three-week evaluation period using a specific test corpus and ground truths to assess Reducto's performance regarding accuracy and latency.
- Security and Privacy: Veeral Shah inquired about security and data privacy, and Vinnie Vaswani confirmed that Reducto can support zero data retention to address these concerns.
- Technical Resources: Veeral Shah has data engineers available in Hyderabad and New York to support the evaluation and requested guidance on managing schemas and selecting representative documents.
- Future AI Initiatives: Beyond initial data capture, Kroll is exploring additional AI use cases, including an AI software development lifecycle (SDLC) and a knowledge graph to embed expert intelligence into their platforms.
- Deployment and Support: Veeral Shah inquired about deployment options and potential forward-deployed support, and Vinnie Vaswani agreed to provide documentation on best practices and deployment environments.
- Legal and Next Steps: The parties discussed the need for an MNDA, and Vinnie Vaswani committed to verifying if an existing agreement is in place or if they should proceed with Kroll's standard document.
- Funding and Timeline: Kroll has secured approved funding for their AI transformation initiative and is eager to initiate the evaluation process as soon as possible.

Gong-indexed next steps (historical; completion unverified):

- Vinnie will send an email to Veeral containing best practices for evaluations and a summary of deployment options. — source seconds [1617.5899658203125, 1820.6099853515625]
- Vinnie will verify if an MNDA is already in place between Reducto and Kroll. — source seconds [1803.5999755859375]
- Veeral will organize his internal team, identify the technical lead, and introduce them to Vinnie to initiate the evaluation process. — source seconds [1543.1800537109375, 1782.8800048828125]
- Veeral will provide their standard MNDA if one is not already in place. — source seconds [1801.4200439453125]
