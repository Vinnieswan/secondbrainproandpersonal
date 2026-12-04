# LevyLaw Firms — historical Gong source context

Imported 2026-10-28T19:58:20.039779+00:00. These are Gong-generated summaries, not newly verified deal status. Later customer evidence takes precedence. Seller product/pricing claims are historical statements, not validated commitments. Follow the full transcripts for speaker attribution and timestamps. An action mentioned on a call is not evidence it was completed.

## 2026-08-31T12:30:26-07:00 — LevyLawFirm<>Reducto Pricing

[Full available transcript](../transcripts/meetings/gong/9034724588872959070.md) · [Original Gong call](https://us02-20917.app.gong.io/call?id=9034724588872959070)

Gong-generated summary: Vinnie and Joseph from Reducto, along with Thomas from Levy Associates, discussed pricing for Reducto's Deep Extract service, with an initial proposal of $59,200 annually for 900,000 pages, which Thomas found too high for redaction alone. After clarifying that the platform fee and credits could be used across all Reducto endpoints (Deep Extract, Parse, Classify, Extract), Thomas expressed interest in a reduced monthly commitment of around $4,000, viewing it as a worthwhile investment for broader document processing needs and future growth. The call concluded with Reducto agreeing to send an agreement for the adjusted pricing, pending Levy Associates' vendor onboarding and infosec review.

- Deep Extract Pricing: Vinnie presents an initial quote for Deep Extract at 900,000 pages annually ($0.038/page), plus a $25,000 platform fee, totaling $59,200 annually or $4,933 monthly.
- Platform Fee: The $25,000 annual platform fee is separate from any consumption credits.
- Other Endpoint Pricing: Other API endpoints like parse, classify, and extract have different prices and are not automatically included in the Deep Extract page count, but volume discounts are available for increased usage.
- Credit System: Joseph clarifies that customers buy a pool of credits ("bag of marbles") that can be used across any Reducto endpoint, with Deep Extract consuming more credits per page than others.
- Credit Value: Thomas understands he's buying credits, which translate to pages at varying rates for different endpoints (e.g., Deep Extract at $0.038/page, Classify at $0.005/page).
- Annual Credits: The proposed annual commitment equates to approximately 3,420,000 credits.
- Budget & Use Cases: Thomas states the current proposal is more than his current spend but sees value in the flexibility of credits for future use cases beyond redaction, including classification and extraction for agents.
- Credit Rollover: 50% of unused credits can roll over to the following year.
- Adjusted Proposal: Thomas suggests slightly scaling back the initial credit purchase to align with a $4,000/month budget, acknowledging potential future growth.
- Next Steps: Vinnie will send an agreement for $4,000/month, and Thomas will initiate vendor onboarding, including infosec requirements.

Gong-indexed next steps (historical; completion unverified):

- Thomas will send the onboarding packet, including infosec and SOC 2 documentation, to Vinnie. — source seconds [1312.612060546875, 1331.241943359375]
- Vinnie will send the link to the trust center and the agreement for $4,000 per month to Thomas. — source seconds [1332.9820556640625]
- Thomas will sign the agreement by the end of the week. — source seconds [1332.9820556640625]
- Vinnie and Joseph will onboard Thomas and get him up and running once the agreement is signed. — source seconds [1357.4420166015625]

## 2026-08-27T06:01:36-07:00 — LevyLaw Firm<>Reducto Reconnect on Testing Results and Next Steps

[Full available transcript](../transcripts/meetings/gong/1269042019261343995.md) · [Original Gong call](https://us02-20917.app.gong.io/call?id=1269042019261343995)

Gong-generated summary: Reducto team members discussed a potential partnership with a client, Thomas, who provided positive feedback on Reducto's redaction quality and expressed interest in replacing their current Nanonets solution with Reducto's classification and extraction services. The conversation focused on pricing models, including a platform fee and per-page costs for redaction, classification, and extraction, with a proposal to be drafted for 75,000 pages per month. Thomas also explored the possibility of using Reducto's Atlas product for more comprehensive workflow management but ultimately preferred to start with individual endpoints for redaction and potentially classification, with a preference for monthly payments due to existing contracts.

- Redaction Quality: Phone Caller #1 (Thomas) reports that Reducto's redaction engine worked fantastically, with spot-on accuracy and no missed items or "redaction vomit" across 50-60 test documents.
- Cost Concerns: Thomas expresses concern about potential costs, referencing a past experience where he spent thousands of dollars unnecessarily with AWS Textract, and seeks clarity on Reducto's pricing and credit system.
- Pricing Model Update: Phone Caller #3 (Jos) explains that Reducto's credit system is arbitrary and the pricing recently changed, requiring a few days to provide accurate per-page costs, noting the price actually went down.
- Redaction Strategy: Thomas prefers sending all pages to the Deep Extract pipeline for 100% redaction accuracy, rather than attempting to pre-process and identify PII pages, despite potential cost implications.
- Current Spending: Thomas estimates his current AWS Textract spending for redaction is around $500-$1000 monthly, though he once spent $5000-$6000 in a single month.
- Platform Fee Justification: Thomas clarifies that the Reducto platform fee is comparable to his current Nanonets spending for document classification and extraction, which he intends to replace with Reducto, making it an "apples to apples comparison.".
- New Pricing Details: Phone Caller #2 (Vinny) provides new pricing: one cent per page for parse and three cents per page for deep extract, and will build a formal proposal based on Thomas's estimated 75,000 pages per month.
- Product Strategy: Thomas wants to start with redaction, push it to production, and then explore adding the classifier endpoint later to replace Nanonets, potentially with a separate POC.
- Atlas Product Discussion: Phone Caller #3 introduces "Atlas," a product for classification, extraction, and workflow automation, which Thomas acknowledges is what he currently builds himself, but he prefers to stick to raw components for now.
- Proposal and Payment Terms: Thomas requests a proposal for 75,000 pages (extract only, and then classify + extract) and asks for the platform fee to be split into monthly or quarterly payments due to existing Nanonets contracts.

Gong-indexed next steps (historical; completion unverified):

- Joseph will work with engineering to determine the actual cost per page for the redaction pipeline. — source seconds [379.47198486328125]
- Vinny will collaborate with Joseph to build formal proposals for redaction and classification/extraction services based on 75,000 pages, ensuring the platform fees are structured for monthly or quarterly payments. — source seconds [831.031982421875, 873.7119750976562, 1311.1820068359375, 1388.6920166015625]
- Vinny will send a calendar invite to Thomas for a follow-up meeting on Monday at 3:30 PM ET. — source seconds [1464.4420166015625, 1489.092041015625]

## 2026-08-12T11:32:50-07:00 — LevyLaw Firm<>Reducto Sync on Pipelines 

[Full available transcript](../transcripts/meetings/gong/5280555043388121478.md) · [Original Gong call](https://us02-20917.app.gong.io/call?id=5280555043388121478)

Gong-generated summary: Vinnie and Joseph from Reducto, along with Thomas from Levy Associates, discussed Reducto's ability to intelligently identify and redact PII based on specific criteria, with Thomas expressing interest in using Reducto's system to improve his current redaction engine and eventually replace Nanonets features. They agreed on a plan for Reducto to configure a sandbox environment for Thomas to test the system, with a potential contract contingent on successful implementation and a quarterly payment structure for the annual agreement. The next steps involve Reducto setting up the configuration and Thomas integrating it into his testing environment, with a focus on specific PII identification and redaction.

- Redaction Specificity: Thomas needs precise control over redaction, specifically to avoid over-redacting already masked information (e.g., last four digits of an account number) and to only redact full, unmasked PII.
- Target PII: The specific PII to redact includes unredacted account/loan numbers, unredacted social security numbers, birthdates, personal email addresses, and personal phone numbers, while names should always be kept.
- Reducto's Mechanism: Reducto's system uses prompting and descriptions within a configuration to define what to extract and redact, returning bounding boxes for identified PII.
- Configuration Management: The configuration is a schema of fields with prompts, allowing for easy modification (e.g., adding VIN numbers) that influences the returned payload without needing to re-extract everything.
- API Integration: Thomas will integrate by passing documents to Reducto's extract endpoint, receiving bounding boxes in a JSON payload, and using those to draw redaction boxes.
- Workflow: The integration involves calling an upload endpoint, then a parse endpoint with the URL, and finally an extract endpoint with the job ID from parse.
- Next Steps: Thomas will create an account on Reducto's Studio, Joseph will set up a pipeline configuration in Thomas's account, and Thomas will use the provided API keys and documentation to test the integration.
- Timeline: Thomas will be out of town until Monday, so testing will likely begin next week, allowing Reducto a few days to prepare the configuration.
- Future Plans: If the redaction works well, Thomas intends to sign a contract, requesting quarterly payments for the annual commitment to help manage costs while transitioning away from Nanonets.
- Nanonets Replacement: Thomas currently pays Nanonets about $25,000 annually for classification and extraction, which Vinnie suggests Reducto's Atlas product could address in a "phase two" project.

Gong-indexed next steps (historical; completion unverified):

- Joseph will configure the pipeline in the sandbox, provide the necessary API documentation, and ensure it is ready for Thomas. — source seconds [1231.2559814453125, 1344.7359619140625, 1476.635986328125, 1488.406005859375]
- Thomas will sign up for a Reducto account using the link provided by Joseph. — source seconds [1262.8160400390625, 1271.3160400390625]
- Thomas will contact Nabyl to coordinate who will write the code for the API integration. — source seconds [1172.3759765625]
- Vinnie will verify the pricing and credit usage for DeepExtract and follow up with Thomas. — source seconds [1159.85595703125]
- Thomas will test the API integration in his test environment after returning from his trip next week. — source seconds [1035.3360595703125, 1496.656005859375]

## 2026-08-06T12:30:38-07:00 — Reducto<>LevyLaw Firm Reconnect and Scoping Call 

[Full available transcript](../transcripts/meetings/gong/5962385967585353383.md) · [Original Gong call](https://us02-20917.app.gong.io/call?id=5962385967585353383)

Gong-generated summary: Vinnie from Reducto, along with Thomas and Nabyl from Levy Associates, discussed integrating Reducto's API for improved PII redaction and document classification, aiming for cleaner, more accurate results than their current system. Thomas highlighted the need for Reducto's structured data extraction and classification capabilities to enhance their document-driven business processes. The next steps involve signing an NDA, sharing sample documents for Reducto to demonstrate their capabilities, and then providing API access for Levy Associates to test the solution.

- Initial Use Case: Levy Associates' first priority for Reducto is improving their redaction process, which is a more critical feature for them currently.
- Current Redaction Issues: Their existing Textract/Tesseract setup often misses relevant PII, leads to "over-redaction" (false positives), and is costly, resulting in an unprofessional appearance.
- Reducto's Solution: Joseph demonstrates Reducto's parse and extract functionalities, highlighting its semantic understanding, "one-shot" capability without templating, and ability to provide bounding boxes for precise redaction.
- Customization & Accuracy: Nabyl inquires about fine-tuning. Joseph confirms that Reducto can be configured to improve accuracy for specific fields, emphasizing its human-like semantic understanding.
- Broader Business Goals: Thomas explains that their entire business is document-driven, requiring classification, extraction, and action based on data. He sees Reducto's features as mapping directly to their needs for more complex agent work.
- POC Success Metrics: Thomas defines a successful POC for redaction as a "binary choice" where Nabyl can replace the current PII identification engine with Reducto's API. Success will be measured by running sample documents and then a week's worth of live redactions, with rejection rates indicating accuracy.
- Data Sharing for POC: Thomas is willing to share sample documents for the POC if an NDA is in place and Reducto provides SOC certifications.
- Reducto's Data Policy: Vinnie confirms Reducto has zero data retention and does not train on customer data if an NDA is signed.
- Communication Channel: Vinnie suggests a shared Slack channel for asynchronous communication, but Thomas and Nabyl are open to email or Google Meet.
- Next Steps for POC: Vinnie will send an NDA. Joseph requests sample documents from Levy Associates with a list of PII to redact, promising to spin up a demo and return results for review before the next call.

Gong-indexed next steps (historical; completion unverified):

- Vinnie will send the NDA to Thomas, and Thomas will review and sign it. — source seconds [1467.7840576171875, 1604.093994140625]
- Thomas will send sample documents and a list of specific items to be redacted to Reducto. — source seconds [969.3040161132812, 1552.7139892578125]
- Joseph will create a demo using the provided documents and return the results for review before the next meeting. — source seconds [1552.7139892578125]
- Nabyl will review Reducto's documentation and prepare to integrate the API into the existing redaction engine. — source seconds [1471.56396484375]
- Vinnie and Joseph will provide API access to Thomas and Nabyl following the initial demo and NDA process. — source seconds [1585.4239501953125]

## 2026-07-31T09:00:05-07:00 — Chat with Reducto (thomas.michael@levylawfirms.com)

[Full available transcript](../transcripts/meetings/gong/8784412688900559524.md) · [Original Gong call](https://us02-20917.app.gong.io/call?id=8784412688900559524)

Gong-generated summary: Vinnie from Reducto, along with Thomas from Levy Associates, discussed Reducto's potential to enhance Levy Associates' high-volume document processing, particularly for PII redaction and data extraction, by providing more accurate and structured data inputs for their internal systems. Thomas, a lawyer with a software background, expressed interest in Reducto's ability to improve their current, human-intensive processes and reduce reliance on existing solutions like Nanonets, aiming for 98-99% classification confidence to eliminate manual review. The call concluded with a plan for Reducto to collaborate with Thomas's engineer on a testing phase using Levy Associates' most challenging documents to validate Reducto's capabilities and facilitate a potential integration.

- Levy Associates' Business: A law firm specializing in high-volume collection litigation, processing numerous PDF documents daily.
- Current Document Processing: They primarily scrape information from court documents and perform extensive redaction of PII from various media files like credit card statements and contracts.
- Internal Redaction Engine: Levy Associates built a custom redaction engine using AWS Textract and Tesseract in Python, which automatically identifies PII using regex patterns, not LLMs.
- Redaction Challenges: The current redaction process is "not great" due to difficulties in accurately identifying data and bounding boxes, especially within tables, and high costs associated with advanced Textract features.
- Document Volume: They process approximately 10,000 documents or 40,000-50,000 pages per month.
- Reducto's Proposed Solution: Reducto offers an agentic document platform that accurately parses and extracts structured data from unstructured documents, including complex tables, aiming to provide better inputs for Levy's redaction engine and other AI agents.
- Classification Needs: Levy Associates requires a document classification layer for inbound court notices to determine appropriate processing schemas, which Reducto offers via a classify endpoint and workflow capabilities.
- Pricing Structure: Reducto's "Growth Plan" involves a $25,000 annual platform fee (preferably upfront) and a credit-based system for usage (approx. $0.0175 per credit for parsing/extraction), including LLM token costs, with zero data retention.
- Current Bottleneck: Existing solutions for redaction and classification (Nanonets) require significant human review, preventing increased volume and full automation, with a target of 98-99% effectiveness to minimize human intervention.
- Next Steps: Thomas will connect Vinnie with his engineer to scope out a testing plan, provide challenging documents, and conduct a POC to evaluate Reducto's effectiveness as a potential replacement for their current stack.

Gong-indexed next steps (historical; completion unverified):

- Thomas will email Vinnie to introduce his engineer and have the engineer review Reducto's documentation. — source seconds [2363.510009765625]
- Vinnie and Thomas will reconvene next week to review parse and extraction examples, and collaborate with their respective engineers to scope out a POC and testing plan using the firm's most challenging documents. — source seconds [1772.9000244140625, 2407.9599609375]

<!-- gong-archive-revision:4d694093ef1ea09d931c2d3e1e944f1589e9be26e185ba6d69b053c35e9361fc -->
# LevyLaw Firms — historical Gong source context

Imported 2026-12-02T03:39:36.182Z. These are Gong-generated summaries, not newly verified deal status. Later customer evidence takes precedence. Seller product/pricing claims are historical statements, not validated commitments. Follow the full transcripts for speaker attribution and timestamps. An action mentioned on a call is not evidence it was completed.

## 2026-11-30T12:02:53-08:00 — Reducto<>LevyLaw Firms Reconnect

[Full available transcript](../transcripts/meetings/gong/6647967942469300988.md) · [Original Gong call](https://us02-20917.app.gong.io/call?id=6647967942469300988)

Gong-generated summary: Joseph and Vinnie from Reducto, along with Nabyl from Levy Associates, discussed the implementation of document classification and downstream routing workflows. Vinnie confirmed that Reducto can support these requirements, and Nabyl committed to coordinating with Thomas to schedule a follow-up meeting to finalize the details.

- Meeting Attendance: The meeting was intended to include Thomas, but he did not join, and Nabyl was unable to reach him, leading Vinnie to suggest rescheduling the call.
- Classification Requirements: Nabyl described a need to implement classification after document extraction, where documents are categorized into buckets based on specific words or context rather than strings present in every document.
- Downstream Workflows: Once documents are classified and labeled, the process requires triggering specific downstream actions, such as routing files to bucket storage or sending emails based on the assigned label.
- Platform Capabilities: Vinnie confirmed that all features are enabled in the platform and that Reducto can support the requested classification and downstream workflow use case.
- Next Steps: Nabyl plans to speak with Thomas to determine his availability and will coordinate with Vinnie and Joseph to reschedule the meeting.

Gong-indexed next steps (historical; completion unverified):

- Nabyl will contact Thomas to determine his availability and communicate a suitable date and time for a follow-up meeting to Vinnie and Joseph. — source seconds [481.1260070800781]
- Vinnie and Joseph will coordinate a follow-up meeting with Nabyl and Thomas once the availability is provided. — source seconds [487.72601318359375]

<!-- gong-archive-revision:dfde8bb0e78da2e9e196f865b1eec622fd4d6458e9761d7a6cc43b9d904f393a -->
# LevyLaw Firms — historical Gong source context

Imported 2026-12-04T20:05:13.066Z. These are Gong-generated summaries, not newly verified deal status. Later customer evidence takes precedence. Seller product/pricing claims are historical statements, not validated commitments. Follow the full transcripts for speaker attribution and timestamps. An action mentioned on a call is not evidence it was completed.

## 2026-12-04T10:59:25-08:00 — Reducto<>LevyLaw Firms Reconnect

[Full available transcript](../transcripts/meetings/gong/3190208704851706963.md) · [Original Gong call](https://us02-20917.app.gong.io/call?id=3190208704851706963)

Gong-generated summary: Ryan and Vinnie from Reducto, along with Thomas from Levy Associates, discussed migrating Thomas to a more efficient extraction endpoint to resolve billing discrepancies. Vinnie proposed a new annual contract for 5,000,000 pages starting in January to reduce costs, while Ryan demonstrated how to normalize model outputs. Vinnie committed to investigating credits for previous overcharges and providing a detailed billing breakdown.

- Billing Issue: Thomas raised concerns about being double-billed because his current pipeline configuration forces him to use "parse pages," which he does not require.
- Technical Solution: Ryan confirmed that Thomas should migrate from the "pipeline" endpoint to the "extract" endpoint to eliminate unnecessary costs, noting that the transition should be straightforward.
- Billing Explanation: Vinnie clarified the billing discrepancy Thomas observed, explaining that the portal displays physical page counts while billing is calculated based on credit usage, with "parse" costing two credits and "extract" costing four credits per page.
- Pricing Proposal: Vinnie proposed a new pricing structure of two cents per page for 5,000,000 pages, totaling $100,000 annually, which would replace the current four-cent rate.
- Contract Alignment: Thomas requested that any new contract or pricing plan be aligned with his company's budget year, which begins in January.
- Zendesk Workflow: Thomas demonstrated his use of Zendesk to triage documents and expressed his intent to use Reducto's API to automate data extraction from these documents, such as court appearance notices, without human intervention.
- Data Normalization: To address Thomas's need to normalize output values, Ryan explained how to use an "enum" property in the code to restrict model responses to a specific subset of concepts.
- Action Item - Vinnie: Vinnie committed to investigating the billing misstep internally to determine if credits can be issued to make Thomas whole.
- Action Item - Thomas: Thomas will consult with Nabil to forecast document processing volume for the upcoming year to determine if the proposed 5,000,000-page commitment is appropriate.
- Action Item - Ryan: Ryan agreed to provide a code example for the normalization process in the chat for Thomas to share with his team.

Gong-indexed next steps (historical; completion unverified):

- Vinnie will investigate and process credits for billing discrepancies and send an email explaining the page count and billing math. — source seconds [450.47198486328125, 671.8820190429688, 761.06201171875, 2169.761962890625]
- Ryan will provide the code example for value normalization in the chat. — source seconds [2140.531982421875]
- Thomas will consult with Nabil to forecast document consumption patterns and assess the timeline for building out new pipelines. — source seconds [2016.06201171875, 2169.761962890625]
- Thomas will verify if he can optimize the extract calls to only process pages where PII is found. — source seconds [493.5719909667969]
- Vinnie and Ryan will assist Thomas in migrating from the pipeline endpoint to the extract endpoint. — source seconds [430.4519958496094, 443.3320007324219, 2169.761962890625]
