# next energy — historical Gong source context

Imported 2026-10-28T19:58:20.039779+00:00. These are Gong-generated summaries, not newly verified deal status. Later customer evidence takes precedence. Seller product/pricing claims are historical statements, not validated commitments. Follow the full transcripts for speaker attribution and timestamps. An action mentioned on a call is not evidence it was completed.

## 2026-08-04T11:30:37-07:00 — Reducto & NextEra Energy 

[Full available transcript](../transcripts/meetings/gong/3537185010269865276.md) · [Original Gong call](https://us02-20917.app.gong.io/call?id=3537185010269865276)

Gong-generated summary: Josh and Vinnie from Reducto, along with Oguzhan from Nexteraenergy, discussed a potential partnership to develop a more cost-effective and comprehensive document parsing solution for Nexteraenergy's estimating team, aiming for 95% accuracy across 100% of samples to replace their current vendor and improve efficiency. The project seeks to automate the extraction of critical data from various documents, including boring logs and thermal graphs, to support a RAG application and address current manual, error-prone processes, with a Proof of Concept (POC) timeline proposed for mid-September pending NDA finalization. The primary goal is to demonstrate significant value to secure internal approval and accelerate the adoption of more efficient methods within Nexteraenergy's estimating department.

- NDA Status: The NDA is still pending, with an estimated signing time of up to two weeks.
- Budget Expectations: Nexteraenergy currently pays less than $200K annually for their existing solution and expects Reducto's solution to be more cost-effective.
- Current Capabilities: Oguzhan has developed a custom OCR/LLM script that achieves 100% accuracy for boring logs but needs a broader solution to avoid six months of custom development for other document types.
- Scope of Testing: The POC will include boring logs, thermal and electrical resistivity curves, and all text-based information from geodectical reports, aiming to support a RAG application.
- Performance Priorities: Latency is not critical, but accuracy is paramount, especially given current vendor complaints about data quality.
- Accuracy Targets: The goal is 100% accuracy in extracting all samples (e.g., all 30 boring logs in a file) and 95% accuracy for the associated depth ranges and values within those samples.
- Document Set: Nexteraenergy will provide 10-15 mixed difficulty files, averaging around 300 pages each, with 10-20% of pages containing critical data like boring logs.
- Key Stakeholders: Oguzhan, Tristan (manager), and Ben Lewis (business side) will evaluate the output, with Oguzhan making the final technical call.
- Project Motivation: The primary goal is to transform the outdated estimating process, convince internal teams of the value of automation, and avoid costly errors, though it's not an immediate, demanded need.
- Next Steps: A follow-up meeting with Tristan will be scheduled to firm up the procurement process once the NDA is closer to being signed.

Gong-indexed next steps (historical; completion unverified):

- Oguzhan will follow up on the NDA status and connect Vinnie with the legal team to help accelerate the process. — source seconds [75.14800262451172, 1782.468017578125]
- Oguzhan will clean up and provide the difficult boring log comparison files and the associated rating methodology to Josh and Vinnie for the POC evaluation. — source seconds [520.97802734375]
- Oguzhan will hold a 1-on-1 meeting with Tristan and email Vinnie to coordinate a follow-up meeting with Tristan to discuss the procurement process. — source seconds [1764.0980224609375]

## 2026-07-09T11:00:00-07:00 — Reducto & Nextera

[Full available transcript](../transcripts/meetings/gong/7544601841404699853.md) · [Original Gong call](https://us02-20917.app.gong.io/call?id=7544601841404699853)

Gong-generated summary: Vinnie from Reducto, along with Oguzhan from Nexteraenergy, discussed Reducto's solution for extracting data from boring logs, with Oguzhan expressing satisfaction with the initial results but emphasizing the critical need for accuracy and a cost-effective solution to replace their current manual verification process. They agreed to pursue an NDA to facilitate sharing Nexteraenergy's proprietary data for more accurate testing and to discuss pricing, with a follow-up call scheduled to advance these steps.

- Demo Feedback: Vinnie and Ozzy found the initial demo results for extracting data from boring logs promising and aligned with Ozzy's expectations.
- Accuracy is Key: Ozzy stressed that accuracy is paramount, especially for depth ranges and soil descriptions, as even minor inaccuracies can lead to significant costs.
- Handling Complexity: Ozzy questioned if the extraction agent could handle more complex or merged "black boxes" in boring logs, beyond the simple examples shown.
- Ground Truth Needed: Nikhil requested ground truth data from Ozzy to provide precise accuracy metrics, which would aid in the review process.
- Data Sharing Blockers: Ozzy explained he cannot share internal company data without an NDA, which is why he's limited to public examples.
- Manual Review Burden: Ozzy revealed that a team member spends a significant amount of time (full-time, 40 hours/week) manually verifying extracted data, indicating a strong need for automation.
- NDA and Scoping: Vinnie proposed getting an NDA in place to facilitate sharing internal documents and then conducting a scoping session to define testing parameters and ensure satisfaction with the output.
- Cost Inquiry: Ozzy asked about the financial cost, specifically credit usage for features like parsing and deep extract, and page-wise pricing.
- Document Volume: Ozzy clarified their current data volume: 3,000 PDF files in backlog (averaging 200-300 pages each, with 10-15% being boring logs) and approximately 20 new PDFs monthly.
- Current Solution & Budget: Ozzy mentioned they are currently using "Raw AI" but are looking for a more specialized and cost-effective solution, as the current one is expensive and not meeting expectations.

Gong-indexed next steps (historical; completion unverified):

- Vinnie will send the NDA to Oguzhan, who will then forward it to his legal team for review. — source seconds [680.0900268554688, 1231.8900146484375, 1366.1600341796875]
- Vinnie will provide a ballpark financial estimate via email to assist with internal budgeting. — source seconds [930.1799926757812]
- Vinnie will send a calendar invite for a follow-up meeting on Wednesday at 2 PM ET to conduct a scoping session and review progress. — source seconds [1421.260009765625, 1442.31005859375]
- Josh and Nikhil will assist with prompt engineering and semantic tuning to ensure high accuracy once the NDA is signed and ground truth data is provided. — source seconds [847.1699829101562]

## 2026-06-30T13:00:03-07:00 — Reducto.ai & FPL

[Full available transcript](../transcripts/meetings/gong/7281315811690246428.md) · [Original Gong call](https://us02-20917.app.gong.io/call?id=7281315811690246428)

Gong-generated summary: Vinnie from Reducto, along with Oguzhan from Nexteraenergy, discussed Nexteraenergy's critical need to accurately extract data from complex geotechnical reports, specifically "boring logs," which are currently processed manually and prone to errors costing millions. Oguzhan highlighted the urgency of an "agentic solution" to improve accuracy and speed for their 60-person estimating team, which faces a five-fold increase in requests. Vinnie demonstrated Reducto's superior capabilities in parsing and extracting data from challenging documents, including charts and handwriting, with high accuracy, leading to a plan for Oguzhan to provide sample documents for a tailored demonstration and a potential proof of concept.

- Customer Background: Nextera is an energy company building renewable projects, and Oguzhan's team estimates project costs years in advance, relying heavily on geographical data.
- Vendor Reports: Nextera pays vendors at least $100,000 per geotechnical report (200-300+ pages) for soil analysis, which are difficult to parse for key information.
- Boring Log Challenge: The most critical and difficult part to extract data from is the "boring log" (soil boring log), which contains complex visual and numerical data like depth ranges, sample points, blow counts, water levels, and soil types.
- Accuracy & Cost Implications: Current third-party solutions for boring logs are inaccurate (off by 0.5-1.5 feet), leading to potential multi-million dollar design changes and project delays, requiring 96-97% accuracy.
- Other Extraction Difficulties: Other challenging elements include electrical and thermal resistivity graphs (especially recreating thermal graph curvatures) and handwritten notes within the reports.
- Business Need for Speed: The estimation process, currently taking 3.5 days for 60 people, needs to be significantly faster and more accurate due to an anticipated fivefold increase in estimate requests (60-70k yearly).
- Reducto's Solution Approach: Vinnie explains Reducto uses a layout model to identify document regions (figure, table, text) and dedicated vision language models for accurate parsing, especially for charts and complex tables.
- Schema-Based Extraction: Reducto can leverage existing customer schemas or create new ones to extract specific data points, with a "deep extract" feature offering 99-100% accuracy, albeit with slightly higher latency.
- Third-Party Validation: Vinnie highlights a third-party benchmark where Reducto's deep extract achieved 100% accuracy and high recall, outperforming other models like GPT-4 and Gemini.
- Next Steps: Oguzhan will provide example boring log pages and schemas for Reducto to demonstrate its capabilities, aiming for a solution within 3-6 months to support their agent development initiative.

Gong-indexed next steps (historical; completion unverified):

- Oguzhan will provide sample boring log documents and the corresponding schemas to Vinnie. — source seconds [2029.9599609375, 2039.9599609375, 2204.030029296875]
- Vinnie will prepare Reducto pipelines using the provided documents and schemas and present the results during the next meeting. — source seconds [1999.6099853515625, 2204.030029296875]
- Vinnie will send a follow-up email to Oguzhan after the call. — source seconds [2219.6201171875]
- Vinnie and Oguzhan will meet on Thursday at 2 PM to review the pipeline results. — source seconds [2192.610107421875]

<!-- gong-archive-revision:e4263ce286bf1254adb4f124cf11123f404743a063c3bccb7cac3e31f5c6ec43 -->
# next energy — historical Gong source context

Imported 2026-11-19T23:59:05.975610+00:00. These are Gong-generated summaries, not newly verified deal status. Later customer evidence takes precedence. Seller product/pricing claims are historical statements, not validated commitments. Follow the full transcripts for speaker attribution and timestamps. An action mentioned on a call is not evidence it was completed.

## 2026-11-19T14:01:59-08:00 — NextEra <> Reducto AI- Testing and Use Cases

[Full available transcript](../transcripts/meetings/gong/2004871025972231034.md) · [Original Gong call](https://us02-20917.app.gong.io/call?id=2004871025972231034)

Gong-generated summary: Ryan and Vinnie from Reducto discussed potential use cases for their parsing platform with Sofie from Nextera Analytics, focusing on an AI chatbot for wind turbine maintenance and internal contract analysis. Sofie agreed to introduce a technical lead to facilitate a trial and evaluation of Reducto’s capabilities, with a decision on the pilot expected within two weeks to align with Q1 planning.

- Wind Technician Chatbot: The client is developing an AI chatbot for wind technicians to assist with maintenance and troubleshooting, which requires parsing complex manuals, diagrams, and parts lists.
- Contracts AI Analysis: The client manages an internal tool for analyzing Power Purchase Agreements (PPAs) and is interested in whether Reducto can improve the ingestion of complex schematics found within these documents.
- Excel Ingestion Capabilities: There is interest in exploring Reducto's capabilities for Excel ingestion, particularly for handling messy data, charts, and multi-sheet files, which could potentially support M&A due diligence processes.
- Technical Challenges: The client noted that current AI tools struggle to interpret process diagrams and images, which are critical for the wind technician chatbot's ability to provide accurate maintenance advice.
- Evaluation Methodology: The Reducto team introduced their "Parse Judge" methodology, an open-source tool that allows for comparing parsing performance across different vendors to ensure an apples-to-apples evaluation.
- Project Timeline: The client aims to make a decision on whether to adopt Reducto within the next two weeks to align with upcoming Q1 planning cycles.
- Stakeholder Introduction: The client will coordinate an introduction between the Reducto team and the internal technical lead and product manager responsible for the wind technician project.
- Trial Account Setup: Reducto agreed to provide a trial account to facilitate testing, with the goal of enabling the client's team to evaluate the platform's effectiveness on specific turbine manuals.
- Document Sharing: The client plans to share sample documents, including parts manuals and troubleshooting guides, to help the Reducto team provide tailored recommendations for the evaluation.
- Future Working Session: The parties agreed to schedule a 15-20 minute working session with the client's technical lead once the introduction is made to discuss implementation and testing.

Gong-indexed next steps (historical; completion unverified):

- Vinnie and Ryan will set up a trial account for the team and send the Parse Judge resource as a follow-up. — source seconds [793.2960205078125, 1280.0159912109375]
- Sofie will share example manuals, including parts manuals and troubleshooting guides, with Ryan. — source seconds [1210.365966796875]
- Sofie will consult with the current project team regarding their evaluation methods and report back. — source seconds [681.135986328125, 1120.3360595703125]
- Sofie will introduce the tech lead and product manager to Vinnie and Ryan. — source seconds [1120.3360595703125, 1329.5260009765625]
- Vinnie and Ryan will conduct a 15-20 minute working session with the tech lead to assist with the evaluation. — source seconds [1280.0159912109375, 1329.5260009765625]
