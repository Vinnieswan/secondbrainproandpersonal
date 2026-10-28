# AECOM — historical Gong source context

Imported 2026-10-28T19:58:20.039779+00:00. These are Gong-generated summaries, not newly verified deal status. Later customer evidence takes precedence. Seller product/pricing claims are historical statements, not validated commitments. Follow the full transcripts for speaker attribution and timestamps. An action mentioned on a call is not evidence it was completed.

## 2026-09-22T13:00:08-07:00 — Reducto <> AECOM

[Full available transcript](../transcripts/meetings/gong/2336091244393162219.md) · [Original Gong call](https://us02-20917.app.gong.io/call?id=2336091244393162219)

Gong-generated summary: Vinnie from Reducto discussed Reducto's agentic document platform with Payal from AECOM, focusing on its ability to process multilingual and complex document types, including tables, with high accuracy. Payal expressed AECOM's need for improved response quality in their RAG system for non-English content and better handling of structured data like tables, aiming to automate manual workflows and demonstrate business value without significant internal IT investment. They agreed on next steps for Payal to provide test documents and for Vinnie to share Reducto's documentation and demonstrate its capabilities.

- Motivation for Call: Payal is interested in Reducto due to language compatibility and personalization aspects, as AECOM already has an enterprise data platform.
- Multilingual Document Processing Issue: AECOM's RAG pipeline processes English documents (PDF, Excel) effectively, but struggles with Spanish or French content, failing to convert, read, or summarize them for their AI system.
- Current Tech Stack: AECOM uses a hybrid cloud structure, leveraging Symantec, Kernela, and Azure Foundry on Microsoft Azure, and Bedrock Agent and Lancet on AWS for document processing, with data stored in S3 buckets.
- LLM Performance Gap: While Amazon Bedrock processes documents, its confidence level for multilingual responses (e.g., Spanish) is around 60%, significantly lower than English (90-92%), leading to user dissatisfaction with response quality.
- Enterprise RAG Application: AECOM has an AI assistant for enterprise knowledge, built on a RAG pipeline, which aims to provide answers from various source systems, but multilingual quality is a barrier.
- Problem Ownership: Payal, as a product manager, owns the problem of poor multilingual response quality and is actively seeking solutions.
- Reducto's Solution Overview: Reducto is an agentic document platform that reads documents like a human, processing billions of pages with high accuracy by structuring unstructured data, and acts as a choke point for high-fidelity input to downstream applications.
- Addressing Multilingual Nuance: Reducto emphasizes preserving semantic context and nuance in different languages, using a holistic model (R1) that processes various regions and languages (e.g., Spanish, Chinese, German) with zero-shot accuracy.
- Table Processing Capability: Reducto excels at processing complex tables, even those without visible lines, by understanding columns, rows, and merged cells, and providing structured JSON output with high confidence scores.
- Next Steps: Vinnie requests sample "hardest documents" from Payal for a Reducto Studio pipeline demonstration, and Payal asks for documentation or high-level architecture to discuss with her team.

Gong-indexed next steps (historical; completion unverified):

- Payal will send test documents to Vinnie for evaluation in the Reducto platform. — source seconds [1637.39599609375, 1673.9959716796875]
- Vinnie will share documentation and high-level architecture with Payal, which she will then discuss with her internal architecture team. — source seconds [1653.0360107421875]
- Vinnie will create studio pipelines using the test documents provided by Payal and reconvene with her next week to review the results. — source seconds [1673.9959716796875]

