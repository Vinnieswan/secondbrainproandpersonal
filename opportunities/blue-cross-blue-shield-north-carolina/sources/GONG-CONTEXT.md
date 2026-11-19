<!-- gong-archive-revision:3c45cb02000ed719e9f4eacfc04ee863411bc16c011865f0e647e2914ab6e141 -->
# Blue Cross Blue Shield North Carolina — historical Gong source context

Imported 2026-11-19T21:37:25.444565+00:00. These are Gong-generated summaries, not newly verified deal status. Later customer evidence takes precedence. Seller product/pricing claims are historical statements, not validated commitments. Follow the full transcripts for speaker attribution and timestamps. An action mentioned on a call is not evidence it was completed.

## 2026-11-19T12:02:01-08:00 — Blue Cross NC + Reducto: Use Case Scoping & Test Success Criteria

[Full available transcript](../transcripts/meetings/gong/3673016840248745460.md) · [Original Gong call](https://us02-20917.app.gong.io/call?id=3673016840248745460)

Gong-generated summary: Vinnie from Reducto, along with Steve from bcbsnc.com, discussed optimizing high-volume document processing by splitting files and extracting specific data fields to reduce costs. Steve agreed to provide a schema for public domain medical records, and Vinnie committed to modeling a cost-benefit analysis based on a 100,000-page monthly benchmark. Both parties agreed to reconvene on December 3rd at 3:00 P.M. ET.

- Problem Statement: The customer is seeking a more cost-effective way to extract specific data fields from large, unstructured document packets, as current methods often require processing entire files, which is inefficient.
- Current Workflow: The customer currently utilizes a combination of UiPath, Textract, and Python to handle document intake, but struggles with the high cost of processing entire documents when only specific pages or fields are needed.
- Technical Requirement: The customer requires a solution that can perform granular classification at the page or section level to pinpoint relevant information within large, non-sequential document packets.
- Reducto's Proposed Approach: The Reducto representative proposed using a "split" endpoint to isolate relevant page ranges within a document, followed by targeted extraction, to avoid unnecessary processing costs.
- Cost Sensitivity: The customer emphasized that cost is the primary driver for evaluating new tools, noting that current per-page pricing models for high-volume, simple tasks are often not economically viable compared to manual review.
- Success Criteria: The customer and the Reducto team discussed the need to define clear success criteria, including accuracy rates and cost-benefit analyses, to justify replacing or augmenting existing internal solutions.
- Data Privacy Constraints: The customer noted that they cannot share real medical records due to HIPAA and PHI concerns, but suggested using public domain insurance samples for testing purposes.
- Volume Benchmark: The customer estimated a volume of approximately 100,000 pages per month for this specific use case, which the Reducto team will use to build a preliminary cost model.
- Action Item: The Reducto team committed to developing a cost model and benchmark analysis based on the customer's estimated volume to help the customer build an internal business case.
- Next Meeting: The parties agreed to reconvene on December 3rd at 3:00 PM ET to review the proposed cost model and discuss potential next steps.

Gong-indexed next steps (historical; completion unverified):

- Vinnie and Ryan will create a sample pipeline (splitting and extraction) using public domain documents and develop a cost model based on a benchmark of 100,000 pages per month to present to Steve. — source seconds [1416.7979736328125, 1734.7879638671875, 1780.447998046875, 1847.657958984375]
- Steve will provide the schema and specific fields he needs to extract from the documents to assist in the pipeline development. — source seconds [1491.7679443359375, 1734.7879638671875]
- Vinnie and Steve will regroup for a follow-up meeting on December 3rd at 3:00 PM ET. — source seconds [1881.8580322265625]
