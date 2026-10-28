# EQ Colloborative — historical Gong source context

Imported 2026-10-28T19:58:20.039779+00:00. These are Gong-generated summaries, not newly verified deal status. Later customer evidence takes precedence. Seller product/pricing claims are historical statements, not validated commitments. Follow the full transcripts for speaker attribution and timestamps. An action mentioned on a call is not evidence it was completed.

## 2026-07-01T11:00:41-07:00 — Reducto <> EQ Collab Workflows Discussion 

[Full available transcript](../transcripts/meetings/gong/4890682029391940312.md) · [Original Gong call](https://us02-20917.app.gong.io/call?id=4890682029391940312)

Gong-generated summary: Adit and Vinnie from Reducto, along with Julia and Mai from Equilibrium Collaborative, discussed Reducto's intelligent document processing platform, focusing on its application to CalFresh and Medi-Cal compliance workflows. Reducto demonstrated its platform's ability to classify, extract, and process documents with high accuracy, emphasizing its "secret sauce" in computer vision and data fidelity, and proposed a Proof of Concept (POC) for Equilibrium Collaborative to evaluate its effectiveness with their own data. The conversation also covered Reducto's market positioning, customer base (including through government contractors), and commitment to security and compliance.

- Document Apology: Julia apologizes for not sending anonymized documents as promised, leading Vinnie to use dummy documents and his own passport for the demo.
- Client Use Case: Vinnie recaps the client's need to process document clusters for CalFresh/Medi-Cal compliance, auditing, and benefit maintenance, aiming to demonstrate a mock workflow.
- Desired Workflows: Mai Ling describes three key workflows: individual caseworker processing, benefits applicant interaction, and batch processing for counties, with a "fantasy" of auto-populating CalSAWS.
- Competitive Solutions: Julia mentions Promise (IDP + verification) and Emi (open-source, database-reliant) as current market alternatives, noting the need for solutions that are easy to adopt in rigid county environments.
- Reducto's Differentiation: Adit emphasizes Reducto's superior data fidelity and resilience in document processing, citing their use by the US government for the Freedom of Information Act and large enterprises.
- IDP as a Feature vs. Product: Mai Ling suggests IDP is becoming a feature, not a product, while Adit argues for the complexity of doing IDP *well*, especially with varied document types and accuracy requirements.
- Accuracy Validation: Adit proposes testing Reducto on the client's own data or hard cases for independent validation of accuracy, offering POCs for free.
- Market Positioning: Adit explains that many Reducto customers previously used Microsoft/Google Doc AI and that UiPath focuses on RPA, while Reducto excels in data accuracy.
- Infrastructure Play: Reducto primarily operates as an infrastructure provider, licensing models via API or deployment, with a recent shift to building out a platform for workflows.
- Workflow Demonstration: Adit demonstrates a dummy pipeline for document classification, data extraction (e.g., from pay stubs), document grouping, post-processing, and conditional human review steps.

Gong-indexed next steps (historical; completion unverified):

- Adit will send the FOIA portal link, example customer stories (specifically regarding batch processing and user submission correction), security documentation, certifications, and confirm BAA issuance and the ability to name government clients. — source seconds [881.676025390625, 1798.135986328125, 1913.135986328125, 2545.615966796875, 2608.22607421875]
- Mai, Julia, and Joy will debrief internally to finalize their recommendations regarding the product. — source seconds [2008.676025390625]
- Adit will follow up with the team early next week to schedule a potential follow-up meeting. — source seconds [2634.85595703125, 2650.676025390625]

## 2026-06-29T13:30:31-07:00 — Chat with Reducto (julia@eqcollab.org)

[Full available transcript](../transcripts/meetings/gong/3189501747449849283.md) · [Original Gong call](https://us02-20917.app.gong.io/call?id=3189501747449849283)

Gong-generated summary: Joseph and Vinnie from Reducto, along with Mai, Julia and Joy from Equilibrium Collaborative, discussed Equilibrium Collaborative's need for a solution to help California counties process paperwork related to SNAP, CalFresh, and Medi-Cal/Medicaid benefits, specifically focusing on extracting and calculating data from various documents to alleviate administrative burden and keep people on benefits. Reducto presented its AI-powered document processing platform, emphasizing its ability to extract structured data from unstructured documents, including complex tables and handwritten notes, and proposed a follow-up meeting to demonstrate a tailored workflow for processing batches of documents and integrating with existing systems like CalSAWS. The Equilibrium Collaborative team expressed urgency in finding a solution and requested a demo of a workflow that includes document processing, review, verification, and data mapping, along with ballpark pricing for a potential pilot program.

- Meeting Purpose: Equilibrium Collaborative is evaluating solutions for a philanthropic organization to help California counties process paperwork for SNAP/CalFresh and Medi-Cal/Medicaid benefits due to recent changes.
- Current Challenges: Counties face significant administrative burden with a manual process of scanning documents and then manually copying/pasting data into a cumbersome state system called CalSAWS, which is difficult to use.
- Desired Solution: They seek a solution to provide "super clean data" for CalSAWS, ideally through a browser plugin for auto-population, to reduce manual effort and errors, and to perform calculations on derived values (e.g., total hours worked from multiple documents).
- Reducto's Core Product: Reducto is an agentic document platform that uses AI (OCR, computer vision, vision language models) to extract structured data from unstructured documents, aiming for a "zero-shot approach" without templates.
- Document Processing: Reducto applies a layout model to identify regions (key-value, tables, text) and then extracts specific data points based on a user-defined schema, which can be built using JSON or natural language.
- Configuration vs. Day-to-Day: Reducto's models are intelligent and require a one-time configuration of the schema for all downstream documents, rather than caseworkers manually configuring each document.
- Upcoming Product (Workflows): Reducto has a new product in stealth mode called "Workflows" that will address the pain point of aggregating and separating batches of documents belonging to different cases, which is crucial for the customer's use case.
- Integration Limitations: While Reducto can provide extracted data in JSON, direct integration with CalSAWS is unlikely due to the state system's entrenched vendor and lack of open API, meaning a browser plugin would need to be developed by the customer's engineers.
- Next Steps: Reducto will set up a workflow demonstration for Wednesday, focusing on the customer's specific data extraction needs (dates, timesheets, hours worked, medical info, IDs, passports, etc.).
- Pricing & Documents: The customer needs ballpark pricing for their client and will try to provide sample anonymized documents or a list of document types for a more tailored demonstration and accurate quote.

Gong-indexed next steps (historical; completion unverified):

- Vinnie will investigate and resolve the issue regarding the broken links in his automated emails. — source seconds [179.93600463867188]
- Vinnie will prepare a workflow demo and bring the CEO to the follow-up meeting on Wednesday at 11 a.m. — source seconds [1882.345947265625, 2002.926025390625, 2055.1259765625]
- Mai, Julia, and Joy will provide sample or training documents and an estimated document volume for the project. — source seconds [1927.916015625, 2002.926025390625, 2055.1259765625, 2089.486083984375, 2182.74609375]
- Vinnie, Joseph, Mai, Julia, and Joy will meet on Wednesday at 11 a.m. to discuss the workflow, pricing, and project requirements. — source seconds [2002.926025390625, 2051.986083984375, 2214.115966796875]

