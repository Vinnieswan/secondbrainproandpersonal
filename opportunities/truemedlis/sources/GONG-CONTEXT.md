# truemedlis — historical Gong source context

Imported 2026-10-28T19:58:20.039779+00:00. These are Gong-generated summaries, not newly verified deal status. Later customer evidence takes precedence. Seller product/pricing claims are historical statements, not validated commitments. Follow the full transcripts for speaker attribution and timestamps. An action mentioned on a call is not evidence it was completed.

## 2026-08-18T12:31:48-07:00 — Reducto<> TrueMedlis Reconnect on Pricing and Next Steps

[Full available transcript](../transcripts/meetings/gong/2355912259611475257.md) · [Original Gong call](https://us02-20917.app.gong.io/call?id=2355912259611475257)

Gong-generated summary: Vinnie from Reducto, along with Bahir from Truemedlis, discussed pricing for Reducto's document parsing and extraction services, with Bahir expressing his team's reluctance to commit to the $25,000 annual platform fee due to their current experimental phase and the availability of a cheaper, no-upfront-cost alternative. Vinnie explored a startup program to offer concessions on the platform fee, and Bahir enthusiastically indicated that a complete removal of the platform fee, or a significantly reduced per-page cost, would secure their commitment, leading Vinnie to promise a follow-up on potential concessions.

- Current Status: Vinnie confirms understanding that Reducto's solution can parse documents, extract key values, and accelerate lab requisitions for Truemedlis.
- Pricing Presentation: Vinnie presents Reducto's "Growth Plan" pricing, including a $25,000 annual platform fee and a per-page cost of approximately 5 cents (3 credits for parse+extract).
- Plan Inclusions: The Growth Plan offers BAA, HIPAA compliance, data retention, higher rate limits, and priority support with a dedicated Slack channel.
- Customer's Main Concern: Bahir states his team is not ready for the $25,000 platform fee, viewing the current project as an "AI experiment" or prototype.
- Alternative Solution: Truemedlis found a competitor offering a similar solution at 10 cents per page with no upfront cost, which is also BAA and HIPAA compliant.
- Future Intent: Bahir indicates they will use the competitor for initial volume (up to 10,000 requisitions/month) and may switch to Reducto once they have sufficient volume and are ready for a platform fee.
- Startup Program Inquiry: Vinnie asks if Truemedlis is venture-backed to check eligibility for Reducto's startup program, which could offer monetary concessions on the platform fee.
- Ideal Scenario: Bahir expresses that if the platform fee were removed, or significantly reduced to a pay-per-page model (e.g., 10 cents per page, with the option to switch to the platform fee later), they would sign immediately.
- Cost-Effectiveness: Bahir emphasizes that the per-page cost is less of a concern as they make money on each processed page, but the upfront platform fee is the barrier for an initial experiment.
- Next Steps: Vinnie will check internally about a concession on the platform fee, aiming for a response by tomorrow morning, with Bahir ready to sign if a suitable deal is offered.

Gong-indexed next steps (historical; completion unverified):

- Vinnie will check with internal stakeholders regarding the startup program and potential monetary concessions on the platform fee to address the $25,000 annual fee barrier. — source seconds [371.57000732421875, 549.1900024414062, 604.219970703125]
- Vinnie will follow up with Bahir by tomorrow morning regarding the status of the requested pricing concession. — source seconds [627.3400268554688]
- Bahir will sign the agreement by next week if the requested pricing terms are approved. — source seconds [616.8400268554688]

## 2026-08-11T11:00:05-07:00 — Reducto<>TrueMedlis Reconnect on Pipelines

[Full available transcript](../transcripts/meetings/gong/9104727988998566600.md) · [Original Gong call](https://us02-20917.app.gong.io/call?id=9104727988998566600)

Gong-generated summary: Vinnie and Nikhil from Reducto, along with Asim and Bahir from Truemedlis, discussed Reducto's document parsing and extraction capabilities, focusing on handling complex documents with numerous checkboxes and varying formats. Reducto demonstrated its ability to accurately extract data, including from poorly scanned documents, and proposed a pricing model that included a $25,000 annual platform fee and a per-page cost, which Bahir needs to internally justify due to the platform fee's unexpected high cost. A follow-up call is scheduled for the following week to present a formal proposal.

- Meeting Purpose: Vinnie outlines the meeting's goal: to demonstrate Reducto's parse and extract output, assess if it meets Truemedlis's use cases, and discuss next steps.
- Document Challenges: Bahir highlights that their documents contain numerous checkboxes and varying "panels," which are the main variable, while other data like patient demographics remains consistent.
- Reducto's Solution: Nikhil explains they used an alpha parsing model focusing on change tracking (checkboxes, strikethroughs) and a latest extraction model for optimal results, including handling handwritten text and redactions.
- Template-Free Processing: Nikhil clarifies that Reducto's model does not require templates and can dynamically capture varying numbers of checkboxes and document structures, regardless of orientation.
- Handling Large Documents: For multi-page or multi-patient PDFs (e.g., 300 pages), Nikhil recommends using Reducto's "deep extract" feature to maintain accuracy and potentially simplify Truemedlis's current splitting process.
- Accuracy and User Review: Bahir stresses the need for high accuracy in medical data and suggests color-coding results based on confidence scores for user review. Nikhil confirms Reducto provides bounding box confidence scores for this purpose.
- API Payload and UI Integration: Asim requests the API to provide a specific payload structure including confidence scores and bounding box coordinates to facilitate UI mapping and human review.
- Schema Management: Bahir suggests creating six different templates for different departments due to varying structures, while Vinnie and Nikhil discuss the possibility of a single, larger schema.
- Pricing Discussion: Vinnie proposes a pricing model including a $25,000 annual platform fee for a growth plan (HIPAA compliant, zero data retention) plus a per-credit charge, totaling approximately 5.25 cents per page for parse and extract.
- Internal Justification: Bahir expresses concern about the $25,000 platform fee, stating he needs to justify it internally to stakeholders like the Director of IT, CEO, and Director of Ops.

Gong-indexed next steps (historical; completion unverified):

- Nikhil will provide the processing time for the current document after the call. — source seconds [929.4140014648438]
- Vinnie will create a business case and value proposition for Bahir to use for internal stakeholder discussions. — source seconds [1567.6939697265625]
- Bahir will discuss the proposed pricing and annual platform fee with his internal team, including the director of IT, CEO, and director of operations. — source seconds [1497.2640380859375, 1555.6639404296875]
- Vinnie and Bahir will meet on Tuesday, the 18th, to review the proposal and discuss next steps. — source seconds [1624.0340576171875]

## 2026-08-10T10:30:00-07:00 — Chat with Reducto (asim.hayat@truemedlis.com)

[Full available transcript](../transcripts/meetings/gong/4051324873012341920.md) · [Original Gong call](https://us02-20917.app.gong.io/call?id=4051324873012341920)

Gong-generated summary: Reducto team members discussed a potential partnership with a company seeking to automate the extraction of patient data from paper lab requisitions. The client, currently testing Reducto's API, aims to move to a growth plan to test with real patient data due to compliance issues. They are particularly interested in Reducto's ability to accurately extract data from complex documents, including checkboxes, and are looking for pricing for both "deep" and "simple" extraction methods to serve their many clients.

- Compliance & Testing: The customer wants to move to a growth plan to test Reducto's API with real patient data, as current testing is limited to dummy data due to compliance issues.
- Current Testing Scope: Phone Caller #3 has tested the API with open-source, handwritten documents like lab results and registration forms.
- Customer's Motivation: The customer (Truemedlis) wants to leverage Reducto as a service for their AI path, avoiding rebuilding solutions internally despite being heavily embedded in Azure.
- Primary Use Case: The main use case involves scanning paper lab requisitions (orders) and extracting data, as much of the world still relies on paper-based processes.
- Key Extraction Challenge: The most difficult and crucial part of extraction is accurately capturing data from checkboxes and selections on these paper orders, with accuracy being more important than speed.
- Anticipated Volume: Initial processing volume is estimated at 3,000-10,000 pages per month, with potential to scale significantly to 100,000-1,000,000 pages monthly.
- Document Pre-processing: The customer currently splits multi-page PDFs on their end before sending individual pages to Reducto for processing.
- Extraction Method Preference: Phone Caller #3 found deep extract more suitable than simple extraction due to the complexity of data points (e.g., checkboxes, multiple tests) and the high accuracy requirement.
- Pricing & Optimization: Reducto (Phone Caller #1) wants to understand the exact data points needed to determine if simple or deep extraction is most cost-effective, especially for basic patient demographics.
- Action Items: Phone Caller #3 will provide a sample document and a JSON payload of expected data points, particularly focusing on complex checkboxes, for Reducto to configure a pipeline and provide pricing for both deep and simple extraction.

Gong-indexed next steps (historical; completion unverified):

- Asim will send sample de-identified PDF documents, including those with checkboxes, and a JSON payload containing the expected data points and fields to Vinnie. — source seconds [560.0800170898438, 723.6799926757812, 760, 852.8499755859375]
- Vinnie will collaborate with a solutions engineer to analyze the provided materials and determine the optimal extraction pipeline and pricing configuration. — source seconds [513.97998046875, 684.7000122070312]
- Vinnie and Asim will meet tomorrow at 2:00 PM to review the pipeline configuration and discuss pricing. — source seconds [829.1799926757812]

