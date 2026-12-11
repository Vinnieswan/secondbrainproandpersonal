# Instead — historical Gong source context

Imported 2026-10-28T19:58:20.039779+00:00. These are Gong-generated summaries, not newly verified deal status. Later customer evidence takes precedence. Seller product/pricing claims are historical statements, not validated commitments. Follow the full transcripts for speaker attribution and timestamps. An action mentioned on a call is not evidence it was completed.

## 2026-10-12T13:30:15-07:00 — Annotated Parse Follow-up

[Full available transcript](../transcripts/meetings/gong/1222352567107009603.md) · [Original Gong call](https://us02-20917.app.gong.io/call?id=1222352567107009603)

Gong-generated summary: Vinnie, Alex, Joseph and Grace from Reducto, along with Michael and Ashwin from Instead, discussed Instead's positive experience with Reducto's parsitations, which are now in production, and addressed concerns regarding usage visibility, rate limits, and concurrency. Reducto committed to providing better tooling for monitoring these metrics and clarified billing inquiries, while also announcing upcoming improvements to their parsing models and features.

- Production Status: Instead has successfully moved to production with Reducto's parsing, noting it's an improvement over their previous system.
- Citation Mapping: While not all citations are perfectly mapped, Instead believes the remaining issues are on their side (preparation module) rather than Reducto's parsing.
- Capacity Planning: Instead plans to investigate capacity and parallel processing needs, particularly for Q1, but it's not an urgent concern for Q4.
- Dashboard Visibility: Ashwin and Michael requested better visibility into rate limits, concurrency, and detailed usage metrics on Reducto's dashboard.
- Account Ownership: Michael requested that the account owner be changed from Andrew to himself.
- Reducto's Capacity: Joseph clarified Reducto's capacity: 1,000 job submissions per second and 3,500 pages processing concurrently, with automatic scaling based on usage.
- Customer Throttling: Michael inquired about tooling to manage large batches from individual customers to prevent bottlenecks, and Joseph suggested implementing a queue on Instead's side, while Alex mentioned Reducto has tenant throttling.
- Billing Clarification: Michael confirmed the payment method and clarified a decimal point error on a pending invoice, confirming it was $54, not $54,000.
- Upcoming Model Update: Alex announced a new, more accurate model for parsing, especially for forms, expected to be released soon with automatic upgrades.
- New Features: Alex mentioned new features like cell-level citations to simplify anchor construction, with updated documentation coming soon.

Gong-indexed next steps (historical; completion unverified):

- Grace will investigate the billing/invoice issue and confirm the status of the payment method on file. — source seconds [795.1640014648438, 851.323974609375]
- Joseph will coordinate with the engineering team to provide the client with tooling for better visibility into usage and concurrency. — source seconds [686.823974609375]
- Alex will update the documentation regarding the new model, tenant throttling, and cell-level citations, and send the information to the team. — source seconds [1045.10400390625, 1087.6939697265625, 1188.154052734375]

## 2026-09-17T11:00:07-07:00 — Vinnie Vaswani and Michael Bergman

[Full available transcript](../transcripts/meetings/gong/7781724222939418163.md) · [Original Gong call](https://us02-20917.app.gong.io/call?id=7781724222939418163)

Gong-generated summary: Joseph, Vinnie, Grace and Alex from Reducto, along with Michael from corvee.com, discussed Reducto's new "annotated parse" feature, which provides bounding boxes for parsed words, aiming to improve citation accuracy and reduce costs for corvee.com's agentic system. Michael expressed enthusiasm for the feature, particularly if it can integrate with HTML tables, and Reducto offered a 30-day free alpha trial to gather feedback and ensure a smooth integration for corvee.com's upcoming product launch. The teams agreed on async feedback and a monthly check-in call to monitor progress and address any issues.

- Meeting Agenda: Vinnie outlines the meeting's purpose: getting Michael's team into production, addressing existing gaps, and introducing a new "annotated parse" feature as a more cost-effective alternative to their previous plan.
- Annotated Parse Overview: Alex explains the "annotated parse" feature provides bounding boxes for parsed words, allowing agents to cite specific words with visual bounding boxes.
- Endpoint Functionality: Joseph clarifies that the new feature will output OCR boxes for high-quality parses by calling parse with a Boolean flag, replacing his previous expensive and slow script.
- Michael's Script Enhancements: Michael shares improvements to Joseph's original script, significantly reducing OpenAI costs and adding a "citation mode" with anchors for agent context.
- Citation Mode Details: Michael explains his citation mode uses anchors (e.g., `@1-A`) to map parsed text to bounding boxes, making it accessible for agents without cluttering context.
- Alex's Demo & Improvements: Alex demonstrates the improved mapping consistency and quality of the annotated parse, showing how it cites pieces and visualizes bounding boxes.
- Access to Alpha Feature: Joseph confirms an alpha flag is available for the annotated parse, allowing Michael's team to test the JSON output immediately.
- Agent Integration: Alex clarifies that the feature provides the mapping, but the agent is responsible for context management and determining which words to cite, improving grounding efficiency.
- HTML Table Request: Michael requests the output to include HTML tables with citations, as it's valuable for agents to understand rows and columns, and would improve accuracy over their current coordinate-based algorithms.
- Cost and Feedback: Vinnie offers 30 days of free usage for the alpha feature to gather feedback, and Michael suggests reducing costs for pages with minimal content.

Gong-indexed next steps (historical; completion unverified):

- Joseph will send the configurations for the annotated parse feature to Michael and Ashwin. — source seconds [926.5479736328125]
- Michael and Ashwin will test the annotated parse feature and apply their own layer to provide feedback. — source seconds [1559.8780517578125]
- Vinnie will add Alex to the team's communication channel. — source seconds [1568.7979736328125]
- Grace will schedule a standing check-in call with Michael and Ashwin to discuss progress and feedback. — source seconds [1578.5179443359375]

## 2026-08-12T15:30:00-07:00 — Reducto<>Instead.com in person meeting with Adit Abraham

[Full available transcript](../transcripts/meetings/gong/1596558912191299080.md) · [Original Gong call](https://us02-20917.app.gong.io/call?id=1596558912191299080)

Gong-generated summary: Apurv and Vinnie from Reducto, along with Michael from Instead, discussed Instead's need for Reducto to efficiently parse tax documents and link extracted values to their original locations for their AI agents. They explored solutions for generating citations, with Reducto proposing a post-processing markdown approach for cost-effectiveness and quicker implementation, which Instead preferred due to their urgent need for traceability features. Reducto committed to providing annotated markdown and schemaless extraction options, aiming for a rapid turnaround to support Instead's upcoming product release.

- Customer Context: Instead is building a tax and accounting platform for CPA firms, handling thousands of tax forms and various financial documents, aiming to automate tax work for taxpayers and firms.
- Core Problem: Instead needs to efficiently parse documents and link extracted values to their bounding boxes on the original page for their automated agents, without relying on passive search.
- Citation Requirement: They require citations (bounding boxes) for all key entities in documents to be generated at the indexing/upload stage, before their automated agent processes the files.
- Reducto's Current Solution: Apurv describes Reducto's structured extraction with citations for JSON schema, and suggests pre-populating citations for everything to allow agents to look up specific values.
- Reliability Concerns: Instead expresses concern that searching for values alone is unreliable due to potential duplicate values; contextual embeddings are proposed by Reducto to address this.
- Automated Agent: Instead clarifies their agent is fully automated and does not directly query Reducto for citations; all citation generation must occur during file upload.
- Proposed Solutions: Reducto offers two paths: annotated markdown (post-processing parse output) or schemaless extraction (generating key-value pairs with citations).
- Cost and Preference: Annotated markdown is expected to be cheaper and is Instead's preferred solution if viable, as it requires fewer changes on their end.
- Next Steps: Reducto will provide outputs for Instead's sample documents using both annotated markdown (with a script) and schemaless extraction for evaluation.
- Urgency: Instead is actively building traceability features and aims to integrate a solution within the next two weeks, indicating high urgency.

Gong-indexed next steps (historical; completion unverified):

- The Reducto team will provide sample documents with annotated markdown and the associated script, and provide the schemaless extraction option after resolving the configuration issue. — source seconds [1638.5860595703125, 1679.0260009765625, 1717.916015625]
- Michael and the Instead team will test the provided annotated markdown and schemaless extraction solutions with their agents within the next two weeks. — source seconds [1559.2359619140625, 1819.43603515625]
- Vinnie will schedule a follow-up meeting using Michael's calendar link. — source seconds [1844.0760498046875]

## 2026-08-11T13:00:02-07:00 — Vinnie Vaswani and Michael Bergman

[Full available transcript](../transcripts/meetings/gong/5871164267554096488.md) · [Original Gong call](https://us02-20917.app.gong.io/call?id=5871164267554096488)

Gong-generated summary: Joseph and Vinnie from Reducto, along with Ashwin and Michael, discussed Reducto's solution for extracting and citing values from documents, with Michael expressing concerns about its accuracy and the lack of key-value pair metadata. They agreed to a follow-up meeting with Reducto's CTO to address these concerns and discuss future roadmaps, while Joseph committed to providing a more comprehensive demo with metadata. Pricing for Reducto's services was also discussed, including a $25,000 annual platform fee and a per-page cost of $0.022 for 1,000,000 pages, totaling approximately $24,000 per month.

- Demo Purpose: Vinnie introduces a demo to showcase how Reducto can cite values from customer-submitted documents, either in chat or spreadsheet form.
- Technical Demo: Joseph demonstrates an app that extracts values like "cost of goods sold for 2025" from a document and cites them back, explaining the process involves OCR, an agentic pass, embedding chunks, and fuzzy lookup with weighted averages for value retrieval and bounding box identification.
- Bounding Box Detail: Ashwin inquires about getting bounding boxes for text blocks/values rather than individual characters, which Joseph and Vinnie confirm the current demo already provides for specific values.
- Solution Approach: Michael notes the demo uses Reducto's parse endpoint, not the extract endpoint, which implies a lower cost.
- Confidence & Accuracy Concerns: Michael and Ashwin express reservations about the solution's robustness for complex forms, handling multiple similar values, fragmented values (e.g., decimals, signs), and the absence of a direct, end-to-end key-value extraction from Reducto.
- Reducto's Rationale: Joseph explains that the extract endpoint might miss fields due to on-the-fly schema creation, whereas the parse endpoint with agentic correction ensures near 100% accuracy for all values and their bounding boxes.
- Pricing Details: Vinnie quotes $0.022 per page (2 credits for parse + agentic) for 1 million pages/month, totaling $22,000/month, plus a $25,000 annual platform fee, equating to approximately $24,000/month.
- Optimization & Rate Limits: Joseph suggests optimizing costs with a classified endpoint (0.5 credits/page) and mentions Reducto's ephemeral data handling for sensitive information. Ashwin asks about rate limits, and Joseph confirms 350 concurrent workers (3,500 pages) for enterprise, with automatic increases based on usage.
- Commitment & Future Concerns: Michael expresses a need for internal discussion, questioning if the solution is optimal for a year-long commitment given evolving models and desiring a solution that improves over time.
- Next Steps: Vinnie offers to arrange a meeting with Reducto's CEO or CTO to discuss future roadmaps and address Michael's concerns, with Joseph promising a better demo showing metadata extraction.

Gong-indexed next steps (historical; completion unverified):

- Joseph will create an improved demo that displays metadata for each field and share the "vibe coded" app code with the team. — source seconds [2132.343994140625]
- Vinnie will schedule and coordinate an in-person meeting for Michael and Ashwin with the Reducto CTO at 77 Geary Street for tomorrow at 3:30 PM. — source seconds [2083.823974609375, 2106.1640625, 2117.464111328125, 2147.634033203125]

## 2026-08-06T10:00:16-07:00 — Joseph Hartono and Michael Bergman

[Full available transcript](../transcripts/meetings/gong/4215862547850288674.md) · [Original Gong call](https://us02-20917.app.gong.io/call?id=4215862547850288674)

Gong-generated summary: Vinnie and Joseph from Reducto, along with Michael from corvee.com, discussed Reducto's ability to provide accurate data extraction with bounding boxes and citations, which is crucial for corvee.com's need for traceability in their document processing. Michael emphasized that while cost is a factor, the ability to provide a complete, traceable solution with bounding boxes is paramount for them to consider Reducto as a valuable partner. Reducto committed to demonstrating this capability, with Michael expressing increased interest due to Reducto's work with industry leaders.

- Output Review: Joseph demonstrates Reducto's outputs, highlighting the effectiveness of agentic features in handling challenging documents like crumpled scans and watermarks, ensuring high OCR accuracy.
- OCR vs. Hybrid OCR: A discussion arises about the trade-offs between pure OCR (visible text) and hybrid OCR (visible + embedded text), especially concerning adversarial text and the "best accuracy" setting.
- Current Accuracy: Michael notes that their existing models (Opus 4.8, GPT 5.5) already provide "quite good accuracy," making it difficult to immediately discern a significant difference.
- Bounding Box Requirement: Michael emphasizes the critical need for bounding boxes and metadata to reference where extracted values originate on a page for traceability.
- Current Workflow Demo: Vinnie demonstrates their current process of uploading documents, parsing them, and using an agent to populate a tax worksheet, noting the absence of citations for extracted values.
- Agent's Extraction Method: Michael explains their agent parses documents into Markdown, embeds it, and then uses a vector database to find and populate values, but lacks specific source tracking.
- Dynamic Schema Challenge: Joseph suggests dynamically generating schemas for extraction, but Michael rejects this, preferring a flexible solution for diverse documents rather than form-specific pipelines, and wants a perfect representation of PDFs for various uses.
- Parse Endpoint for Traceability: Joseph clarifies that their parse endpoint provides bounding boxes for all content, including tables (row-by-row), which can serve as citations for downstream agents.
- Value Collision Concern: Michael raises a concern about value collisions (identical numbers in different contexts) and the need for column context beyond just row-level bounding boxes for accurate traceability.
- Homework & Success Criteria: Reducto agrees to do homework by building a mini-app to demonstrate how their product can highlight the correct value with its bounding box, which Michael confirms would meet their success criteria for traceability.

Gong-indexed next steps (historical; completion unverified):

- Joseph will build a mini app to demonstrate citation and bounding box extraction, prepare the necessary configurations, and present these to Michael during a follow-up meeting scheduled for Tuesday or Wednesday. — source seconds [1485.0799560546875, 1510.6199951171875, 1878.530029296875, 1945.5799560546875]
- Michael will schedule the next follow-up meeting on the calendar. — source seconds [1959.0799560546875]

<!-- gong-archive-revision:19717a37f7ffdc16193f6971b7b13db16efce690419f0df916f616629a50a044 -->
# Instead — historical Gong source context

Imported 2026-12-11T00:05:25.817Z. These are Gong-generated summaries, not newly verified deal status. Later customer evidence takes precedence. Seller product/pricing claims are historical statements, not validated commitments. Follow the full transcripts for speaker attribution and timestamps. An action mentioned on a call is not evidence it was completed.

## 2026-12-10T15:01:19-08:00 — Reducto <> Instead

[Full available transcript](../transcripts/meetings/gong/5301785588687446795.md) · [Original Gong call](https://us02-20917.app.gong.io/call?id=5301785588687446795)

Gong-generated summary: Joseph and Grace from Reducto, along with Michael and Ashwin from Instead, discussed optimizing concurrency and auto-router performance ahead of tax season. The parties agreed to explore custom capacity solutions and queuing strategies to manage increased volume, and Michael confirmed interest in a co-marketing case study. Grace committed to consulting her engineering team on these proposals and following up early the following week.

- Model Roadmap: Grace explained that R1 remains the primary focus for the pipeline, while R1 Mini is intended for specific document sets. Michael reported that R1 Mini has provided a 40 to 60 percent cost reduction with only a minor impact on accuracy.
- Concurrency and Routing: Joseph noted that 70 percent of traffic currently routes from R1 Mini to R1 due to concurrency limits rather than quality. Michael expressed a preference for queuing documents rather than automatically escalating them to R1.
- Tax Season Projections: Michael anticipates a 50 to 100 times increase in volume during the two weeks leading up to the tax filing deadline. Grace noted that Instead has consumed 35 percent of their commitment with 25 percent of the term elapsed.
- Parse Citations Feedback: Michael described Parse Citations as a highly valued feature. Ashwin reported that the auto router returns more blocks than expected, which increases costs for the Luna model, and agreed to provide statistics for investigation.
- Downstream Processing: Grace inquired about potential needs for downstream document tasks like splitting or classifying. Michael indicated that while they do not currently have specific requirements, they may have needs in the future as they expand into audit.
- Meeting Cadence: Grace proposed moving to a monthly meeting schedule to keep Instead updated on new developments and to track progress. Michael agreed to this frequency.
- Co-marketing Opportunities: Grace invited Instead to participate in a case study focused on accuracy and cost optimization. Michael expressed interest and agreed to connect with the marketing team.
- Capacity Solutions: Michael expressed openness to paying additional fees for priority processing or on-demand capacity to manage high volume during tax season. Grace agreed to take these options back to the team for consideration.
- Engineering Planning: Grace will consult with the engineering team regarding capacity planning and potential solutions for concurrency limits. Michael agreed to provide rough estimates to assist with this planning.
- Follow-up: Grace committed to following up early next week after discussing the discussed topics with the engineering team.

Gong-indexed next steps (historical; completion unverified):

- Michael and Ashwin will provide examples of R1 model mistakes and statistics regarding citation blocks and cost increases. — source seconds [275.1940002441406, 1206.823974609375, 1616.0040283203125, 1692.2840576171875]
- Michael will provide rough estimates for anticipated tax season volume to assist with capacity planning. — source seconds [881.7039794921875]
- Joseph will consult with the engineering team to explore adjusting concurrency limits and queuing for R1 Mini. — source seconds [570.2540283203125]
- Grace will post capacity planning questions in the channel for the Instead team to review. — source seconds [881.7039794921875, 978.3040161132812]
- Grace will introduce Michael to Adele Wu from the marketing team to initiate a co-marketing case study. — source seconds [1508.0340576171875]
- Grace will consult with the Reducto team regarding potential priority/on-demand capacity and SLA options for tax season. — source seconds [1901.364013671875]
- Grace will send a summary of the meeting and follow up early next week with feedback after consulting with the engineering team. — source seconds [1992.1240234375]
