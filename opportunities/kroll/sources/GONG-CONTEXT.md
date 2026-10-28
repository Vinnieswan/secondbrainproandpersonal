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

