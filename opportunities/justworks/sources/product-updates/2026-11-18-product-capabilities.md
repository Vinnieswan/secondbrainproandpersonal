# Product update evidence — November 18, 2026
Retrieved November 18, 2026. Scope: four requested updates and their proposed relevance to Justworks. This is a drafting task, not a deployment evaluation or a complete release history since June.

## Account evidence
- Full available October 16 Gong transcript: ../../transcripts/meetings/gong/7287640347411777841.md, call ID 7287640347411777841, 105 utterances through 29:06. Already archived October 28. Source: https://us02-20917.app.gong.io/call?id=7287640347411777841
- Customer statements: payroll history is the main existing use case (03:14–04:24); automated EIN/KYB was planned, with separate verification service (04:26); onboarding speed and fewer manual interventions are the company goal (08:50); overlapping inputs feed eight workstreams (10:51); a refreshed golden dataset across teams is desired (12:53–15:26).
- Latest local account context and November 17 onboarding brief were read after identifying canonical Justworks mapping. Git fetch and fast-forward confirmed repository already current; no unpublished commits or local changes at baseline.
- Atlas/Document Agents Hybrid VPC compatibility remains unverified. Studio is unsupported in the existing Hybrid VPC org per preserved November 3 evidence. Do not invite customer-data testing in another org or promise rollout.

## Product sources
- r-1 mini announcement, published November 5, 2026: https://reducto.ai/blog/reducto-r-1-mini-parse-model . Official source states public price $1/1,000 pages and lower-cost high-quality parsing. It also states flagship r-1 has lower latency; draft does not call mini faster. Account savings are an evaluation hypothesis, not a contract amendment or measured result.
- Model Versions: https://docs.reducto.ai/reference/model-versions . Official current page marks r-1 mini generally available and Extract v4 current default. Deep Extract v4 is separately listed as alpha; draft refers to ordinary Extract v4.
- Extract overview: https://docs.reducto.ai/extract/overview.md . Official docs describe schema-defined fields and optional citations.
- Citation docs: https://docs.reducto.ai/configs/extract/citations.md . Optional source locations support review; citations can be empty. No assertion of perfect citation coverage.
- Internal primary product explanation: Omar, November 2, 2026, #sales-eng-asks, human reply at 22:44:59 ET: https://reductoai.slack.com/archives/C09UM59D9DY/p1793677499127779 . Explains document agents can use Parse/Split/Extract/Edit/Classify, workflows and other integrations to complete document tasks.
- Complete relevant retrieved Slack thread, November 2: https://reductoai.slack.com/archives/C09UM59D9DY/p1793674461704529 . Parent plus five replies, no more messages. Preserved adjacent JSON. Bot synthesis distinguishes fixed Atlas process from flexible agents and cautions Document Agents were not GA/self-service as of November 2; treated as secondary evidence. Draft uses “working with teams” and proposes fit without asserting universal availability.
- Human engineering update, Alex Zhu, October 29: https://reductoai.slack.com/archives/C0CBN0RNKG8/p1793309976651389 . Describes first customer agent reading documents, producing a cited memo and PDF; early 0–1 development, not broad GA. Retrieved via public Slack search; only relevant source excerpt used, not an exhaustive channel review.
- Atlas workflow evidence is also visible in the October 16 Justworks transcript at 17:07–20:48: classify/split, per-type extraction, assemble outputs, apply business logic and inspect source citations. Seller demonstration was generic loan underwriting, not an implemented Justworks workflow.

## Drafting decisions and limits
- Requested four short descriptions with Justworks-specific value; framed as an email to the team, unsigned recipient names.
- Uses the user's June baseline as a recap window; exact launch dates for Atlas and Document Agents were not independently established.
- Describes proposed relevance, does not claim production launch of Justworks EIN/KYB, achieved savings, autonomous KYB clearance, current signed terms or agreed meeting.
- No email or Slack message sent, no external draft created, no customer documents processed, no CRM changed.
