# H&R Block — historical Gong source context

Imported 2026-10-28T19:58:20.039779+00:00. These are Gong-generated summaries, not newly verified deal status. Later customer evidence takes precedence. Seller product/pricing claims are historical statements, not validated commitments. Follow the full transcripts for speaker attribution and timestamps. An action mentioned on a call is not evidence it was completed.

## 2026-07-30T12:00:34-07:00 — H&R Block<>Reducto Reconnect on Workflows

[Full available transcript](../transcripts/meetings/gong/1812761287263813682.md) · [Original Gong call](https://us02-20917.app.gong.io/call?id=1812761287263813682)

Gong-generated summary: Abhi, Adit and Vinnie from Reducto, along with Bob from H&R Block, discussed Reducto's proposed workflow for automating tax return preparation, aiming for an 85-90% complete draft from messy documents. Bob expressed interest in customizing workflows via APIs and integrating the data into H&R Block's existing systems, emphasizing the need for security reviews and a joint call with his director, Mike Brown, to discuss efficiency and cost. The next steps involve Reducto providing security information and scheduling a follow-up call with Mike Brown to define a successful outcome and business case.

- Dream State Recap: Vinnie recaps Bob's vision of a system where document packets lead to an 85-90% complete first-pass tax return.
- Workflow Demonstration: Vinnie presents a mock tax return workflow, illustrating document classification, key field extraction, aggregation, tax logic application, and draft return creation with conditional routing.
- Customizable Workflows: Bob confirms the ability to design and customize these workflows, suggesting starting with common forms and expanding coverage.
- Confidence Scoring: Vinnie explains the confidence scores for extracted data, indicating parsing accuracy, and Adit details the complexity behind these scores, including visual fidelity and other signals.
- API & Webhook Integration: Bob prefers API integration for data delivery, and Adit confirms programmatic access to workflow logic, with Bob expressing interest in webhooks for workflow completion notifications.
- H&R Block's Current Process: Bob describes their current method where data is brought into the return for tax pros to review and validate, with rules flagging issues based on tax law.
- Desired Data Output: Bob clarifies that H&R Block would prefer structured data rather than a generated document, to load into their own systems for further processing.
- Testing & Security Concerns: Bob outlines the need for a security review for integration work, suggesting a QA setup without client data to mitigate concerns about data leaving their system.
- Next Steps & Director Involvement: Bob agrees to a joint call with his director, Mike Brown, to discuss the product, with efficiency (performance and cost) being key considerations for Mike.
- Successful Outcome: Bob defines a successful outcome as receiving a consolidated payload with all forms, understanding how to drive the workflow themselves, and achieving this by late October/November.

Gong-indexed next steps (historical; completion unverified):

- Bob will send the required security information to Vinnie, who will then complete the security review process. — source seconds [1269.4100341796875]
- Bob will coordinate a meeting with his director, Mike Brown, and the Reducto team (Vinnie and Adit) for next Thursday at 2:00 PM Central to discuss the business case and project goals. — source seconds [1205.3399658203125, 1269.4100341796875, 1319.6300048828125]
- Bob will prepare his thoughts on what a successful outcome for the project looks like to share during the next meeting. — source seconds [1339.4100341796875]

## 2026-06-25T12:00:00-07:00 — reducto <> H&R Block connect

[Full available transcript](../transcripts/meetings/gong/3312688240686789926.md) · [Original Gong call](https://us02-20917.app.gong.io/call?id=3312688240686789926)

Gong-generated summary: Adit and Vinnie from Reducto, along with Bob from H&R Block, discussed Reducto's advanced document extraction capabilities, particularly for complex documents and multi-document reconciliation, as a potential enhancement to H&R Block's existing Azure-based system. Bob expressed interest in improving accuracy and moving beyond their current "stateless" extraction to a "smarter" system that could pre-fill tax returns and offer client insights. They agreed to schedule a follow-up in mid-July to explore a potential partnership and product testing.

- Bob's Background: Bob Crawford from H&R Block has limited prior knowledge of Reducto, having only briefly looked at it last year, and is in the engineering group managing document extraction.
- Current System: H&R Block currently uses Azure Doc Intelligence (and some Azure Content Understanding) for "stateless" document extraction, primarily to reduce data entry.
- Desired Improvements: They are looking for better accuracy, cross-validation between multiple documents, and deriving additional value for clients through insights and customized suggestions.
- Document Challenges: While W-2s and 1099-Rs are well-handled, K-1s, statements, pay stubs, and brokerage statements (due to lack of homogeneity) present more difficulty.
- Latency & Cost Constraints: H&R Block has different latency requirements for DIY (fast, ~9 seconds, low cost) versus Assisted (more asynchronous, can tolerate minutes, higher cost flexibility) use cases.
- Reducto's Approach: Reducto positions itself as an advanced document platform offering parsing, extraction, review, corrections, validation, and multi-document reconciliation, outperforming on accuracy.
- Product Demonstration: Vinnie demonstrated Reducto's computer vision layout model, OCR, table handling (even with missing grid lines), and schema-based extraction for specific values like amounts.
- Workflow Capabilities: Adit highlighted Reducto's custom workflow components for classification, conditional extraction logic, and aggregating information across documents, including LLM augmentation for complex validation.
- H&R Block's "Dream State": Bob envisions a system where all documents are uploaded, a first-pass draft return is created, and tax professionals review and consult rather than just entering data.
- Next Steps: Bob expressed interest in a follow-up meeting to discuss testing the product, with a proposed date in mid-July after his company holiday.

Gong-indexed next steps (historical; completion unverified):

- Adit will send a calendar invite for a follow-up meeting on July 16th to discuss testing the Reducto product and potential partnership. — source seconds [1802.199951171875, 1820.6600341796875]
- Adit will provide Bob with access to the Reducto platform. — source seconds [1731.3800048828125]

