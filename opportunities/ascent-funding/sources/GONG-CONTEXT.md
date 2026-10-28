# Ascent Funding — historical Gong source context

Imported 2026-10-28T19:58:20.039779+00:00. These are Gong-generated summaries, not newly verified deal status. Later customer evidence takes precedence. Seller product/pricing claims are historical statements, not validated commitments. Follow the full transcripts for speaker attribution and timestamps. An action mentioned on a call is not evidence it was completed.

## 2026-10-14T13:01:20-07:00 — Reducto + Ascent | Transcript testing and next steps

[Full available transcript](../transcripts/meetings/gong/5160569518111985614.md) · [Original Gong call](https://us02-20917.app.gong.io/call?id=5160569518111985614)

Gong-generated summary: Josh and Vinnie from Reducto discussed Garrett's proposal to move forward with a contract for 50,000 backloaded documents, primarily transcripts, for a one-year term, aiming for 90% accuracy despite Garrett's initial 30% expectation. Vinnie committed to providing a quote and necessary security documentation, including SOC 2, to facilitate the internal approval process. The goal is to prove the technology's effectiveness during this initial phase, with potential for a multi-year extension if successful.

- Contract & Testing Plan: Garrettgalley wants to move forward with a contract for 50,000 backloaded documents for testing, despite compliance pushback on sending additional data, and is willing to take a gamble on the product's functionality.
- Accuracy Expectations: Garrettgalley initially hopes for 30% coverage/accuracy but would love to see closer to 70%, while Vinnie is confident in achieving over 70% and aiming for 90%+.
- Contract Terms: The company prefers a one-year contract, with the possibility of extending to multiple years if the initial 50,000 document testing proves successful (above 30-50% accuracy) after next year's peak season.
- Purchasing Process: The process involves a security committee review, finance approval, and CFO signatory, with potential pushback if pricing is wildly outside previously discussed ranges.
- Next Steps: Vinnie will prepare a quote for the 50,000 documents, provide access to their SOC 2 report and Trust Center, and can quickly turn around any security review information.

Gong-indexed next steps (historical; completion unverified):

- Vinnie will create and send a quote for the 50,000-document backload to Garrett by the end of the day or tomorrow morning. — source seconds [391.1679992675781, 488.24798583984375]
- Vinnie will provide access to the Trust Center and complete any security questionnaires or reviews within 24 hours. — source seconds [509.89801025390625, 574.22802734375]
- Garrett will gather the necessary security information and present the vendor selection to the InfoSec Committee by the beginning of next week to secure a decision. — source seconds [513.4580078125]

## 2026-09-23T12:32:42-07:00 — Reducto<>Ascent Funding 

[Full available transcript](../transcripts/meetings/gong/6093558126733178923.md) · [Original Gong call](https://us02-20917.app.gong.io/call?id=6093558126733178923)

Gong-generated summary: Josh and Vinnie from Reducto, along with Ggalley and Chris from Ascent, discussed Reducto's ability to automate Ascent's loan underwriting process by extracting data from various documents, particularly focusing on the complex challenge of accurately processing transcripts to overcome internal skepticism. They agreed to proceed with testing Reducto's capabilities on a large batch of transcripts to build a business case, with a target of 95% accuracy and a robust exception handling process, while also addressing internal InfoSec and budget considerations.

- Ascent's Background: Ggalley (CTO) and Chris Boynton (VP Operations) from Ascent are looking to implement Reducto's solution, with Ggalley having previously met Nikhil from Reducto and being impressed by the software's functionality.
- Reducto's Role: Josh, a Solutions Engineer at Reducto, explains his role is to ensure the product performs as needed and is successfully deployed in Ascent's environment.
- Initial Document Testing: Vinnie has prepared pipelines based on transcripts, W2s, and bank statements provided by Ascent, aiming to demonstrate the extraction of credit hours, GPA, and other key values.
- Fraud Detection & Authenticity: Chris highlights the need to determine document authenticity (e.g., fabricated documents, screenshots vs. original, bad actor SSNs, font issues on social security cards), which Reducto confirms it can address with methods like flagging hidden text or predetermined rules.
- Ascent's Use Case: Chris explains they review 24-30k basic income documents annually for underwriting and loan processing, aiming to automate data extraction to relieve operational strain from their seasonal business.
- Document Types for Testing: Ascent requires testing for pay stubs, bank statements, W2s, complex income documents (e.g., 1099s), identity documents (passports, licenses), and transcripts.
- Transcripts as Key Hurdle: Both Ggalley and Chris emphasize that transcripts are the most complex and varied documents, representing the biggest internal pushback against technology adoption due to historical difficulties in parsing them.
- Success Criteria: Chris defines success as 95%+ accuracy, with exceptions routed to a human for review, and the system knowing when something "feels off" (e.g., junior with 200 credit hours) to trigger an exception process.
- Atlas for Workflow Automation: Vinnie introduces "Atlas," Reducto's capability to automate the entire underwriting workflow, from document ingestion and classification to data extraction, structured information assembly, and calculation based on underwriting logic.
- Next Steps: Chris will proceed with the InfoSec review and discuss further testing with Garrett, while Vinnie will document proposed success criteria for the project.

Gong-indexed next steps (historical; completion unverified):

- Chris will attend the InfoSec meeting tomorrow and provide an update on the process. — source seconds [1558.0799560546875, 1745.27001953125]
- Chris and Garrett will meet on Monday to discuss the testing process and business case. — source seconds [1745.27001953125]
- Vinnie will document the success criteria for the project. — source seconds [1583.6199951171875]
- Chris and Garrett will reach back out to Reducto after their internal discussions and InfoSec review. — source seconds [1558.0799560546875, 1745.27001953125]

## 2026-08-12T10:00:13-07:00 — Chat with Reducto (ggalley@ascentfunding.com)

[Full available transcript](../transcripts/meetings/gong/2388602532505101023.md) · [Original Gong call](https://us02-20917.app.gong.io/call?id=2388602532505101023)

Gong-generated summary: Vinnie from Reducto, along with Landon and Ggalley from Ascent, discussed Ascent's manual document review process for loan origination, particularly for student loans, and explored Reducto's intelligent document processing solution. Reducto demonstrated its API-driven capabilities for parsing and extracting data from various document types, including fraud detection features, and proposed a usage-based pricing model with an annual platform fee, estimating a total cost of just under $30,000 for Ascent's annual volume. The meeting concluded with a plan for a follow-up demonstration using Ascent's specific documents and a request for a presentation deck.

- Meeting Goal: Vinnie aims to understand what compelled Ascent to book the meeting and is prepared to level set on Reducto's offerings.
- Ascent's Challenge: Ascent manually reviews and extracts data from various loan documents (licenses, passports, bank statements) for verification and validation, a process they want to automate.
- Key Document Types: Ascent primarily deals with basic income documents (bank statements, W2s), client identity documents (driver's licenses, passports), and academic transcripts.
- Document Format: The majority of documents received are photos or pictures converted to PDFs, including driver's licenses.
- Solution Approach: Vinnie offers Reducto's API endpoints for intelligent document processing or the "Atlas" product for end-to-end workflow automation.
- Ascent's Preference: Ascent prefers starting with Reducto's API due to their complex, bank-partner-specific loan origination workflows.
- Fraud Concerns: Ascent's underwriters manually check for fraud indicators like incorrect fonts or "picture of a picture" issues, especially for identity documents, indicating a need for document integrity checks.
- Reducto's Core Offering: Reducto is an agentic document platform that uses agents to read documents like humans, decomposing them into regions and using dedicated vision language models for accurate data extraction from unstructured data.
- Fraud Detection Feature Request: Landon and Ggalley inquire about Reducto's ability to provide metadata about the document's background (e.g., table, hand, screenshot vs. photo) to help detect synthetically generated or fraudulent documents.
- Pricing & Volume: Chris estimates Ascent processes 40,000-50,000 documents annually, with 30,000 requiring both parsing and extraction. Reducto's pricing is usage-based (credits per parse/extraction) plus a $25,000 annual platform fee for zero data retention.

Gong-indexed next steps (historical; completion unverified):

- Vinnie will send the presentation deck to the team and follow up later today regarding the feasibility of flagging document background metadata for fraud detection. — source seconds [1260.3060302734375, 1272.5260009765625, 1952.916015625]
- Vinnie will create pipelines for Ascent's difficult documents and provide the team with access to test these pipelines internally. — source seconds [1907.5860595703125]
- Ggalley will circle back to Vinnie regarding the proposed testing of the document pipelines. — source seconds [1930.696044921875]

