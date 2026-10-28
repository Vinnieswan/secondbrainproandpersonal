# claude-original-design-prompt

Provenance: exact assistant final response from this chat; not a new draft.
Thread: `01a15f23-262a-77d0-9d54-c90f9a1e20ec`; turn: `01a16169-d318-74e0-b3c3-4ed48bd91a89`; message: `msg_01707b25eedd15d8016ad97331fe04819397511c025621d5ce`.
Event time: 2026-10-22T02:21:27.000Z; exported: 2026-10-28T15:16:15.799Z.
Status: historical work; later coaching and user revisions supersede earlier proposals where stated.

Copy this into Claude:

```text
Create a polished, client-facing, six-slide presentation for Reducto to share with Edward and the Revantage team before our Friday discussion.

Use the Claude design system throughout. Follow its typography, color palette, spacing, components, and visual hierarchy. Make the deck feel thoughtful, restrained, and executive-ready, with generous whitespace, strong headlines, and clear diagrams.

Format: 16:9, exactly six editable slides.
Audience: Revantage’s AI engineering, architecture, and business stakeholders.
Tone: collaborative, specific, technically credible.
Purpose: align on a proposed utility-bill extraction POC and the commitments needed from both teams.

Keep slide copy concise. Put supporting detail, qualifications, and source links in speaker notes. Clearly distinguish current-state facts, our hypothesis, and proposed targets.

CORE NARRATIVE

Prove reliable utility-bill extraction first, with the potential to establish a reusable shared service across Revantage’s portfolio companies.

Revantage provides centralized corporate services for Blackstone’s real estate investments, including technology, finance, reporting, and sustainability. Frame the business value around reliable portfolio data, efficient service delivery, and engineering capacity.

Public filings describe cost-recovery and break-even arrangements alongside other fee structures. Avoid presenting Revantage as having no revenue or universally operating without profit.

CALL CONTEXT TO USE

From our September discovery call:
- Edward described repeated utility-bill extraction requests across multiple portfolio companies.
- Bills include electricity, natural gas, wastewater, and other utilities.
- Some cover entire communities and reach 80 pages.
- Documents include Danish and Dutch examples.
- The primary technology stack is Azure and Databricks, with some AWS across portfolio companies.
- The current workflow converts PDFs into images, processes them through Azure OpenAI, and uses a second LLM-as-judge pass.
- Edward estimated at least 10% of results were below the desired quality, but said he did not have measured metrics. Do not convert this into a formal accuracy baseline.
- Revantage was also exploring Databricks ParseDocument and AIExtract. Its mentioned accuracy claims were unverified.
- Databricks is the primary intended downstream destination, supporting dashboards and potentially Genie spaces.
- Monthly utility bills are suitable for batch processing; real-time latency is not the main evaluation priority.
- UK/EU data residency, processing costs, and build-versus-buy economics matter.
- The team wants to reduce extraction maintenance and focus engineering on integrations and portfolio-specific applications.
- The second review pass is automated; human review was not established as an existing workflow.

SLIDE 1 — TITLE

Title:
Revantage × Reducto

Subtitle:
Utility-Bill Extraction POC

Supporting line:
A proposed 14-day evaluation of accuracy, operating cost, and readiness for Databricks integration.

Use a simple, confident opening composition.

SLIDE 2 — OUR HYPOTHESIS

Headline:
Make reliable utility data a repeatable shared service

Main hypothesis:
By improving extraction from complex, multilingual utility bills, Revantage can deliver more reliable data into Databricks, reduce dependence on a separate LLM validation pass, and free engineering capacity for portfolio-specific applications and integrations.

Three supporting ideas:
1. Repeated demand across portfolio companies.
2. Complex documents create extraction and validation overhead.
3. A reusable approach could make delivery more consistent and costs more predictable.

Use a clear visual hierarchy with the hypothesis as the focal point.

Speaker notes:
Revantage’s sustainability services make reliable utility data strategically relevant. Confirm the specific reporting applications with Edward’s team. Treat wider portfolio adoption as potential expansion following a successful utility-bill POC.

SLIDE 3 — CURRENT STATE → IDEAL STATE

Headline:
From multi-pass extraction to reliable downstream data

Build a clean comparison with four parallel rows:

Current:
PDF-to-image processing through Azure OpenAI.
Ideal:
Consistent, schema-driven extraction from utility bills.

Current:
A separate LLM judge checks results.
Ideal:
Reduced dependence on a second pass, validated against agreed quality criteria.

Current:
Long documents, varied layouts, and multiple languages create complexity.
Ideal:
Reliable coverage across the agreed document types and languages.

Current:
Engineering maintains extraction and evaluation logic.
Ideal:
More engineering capacity for Databricks integrations and portfolio applications.

Include a concise desired-outcome line:
Traceable records. Predictable processing economics. A reusable implementation pattern.

Keep these outcomes visibly aspirational.

SLIDE 4 — HOW REDUCTO CAN HELP

Headline:
A supported path from utility bill to structured data

Use a central architecture diagram:
Utility bills → Reducto parsing and extraction → Validation and exception handling → Databricks

Support it with four concise capabilities:
- Complex-document processing: long bills, tables, scans, and varied layouts.
- Schema optimization: field definitions, repeating records, dates, units, currencies, and missing-value handling.
- Traceability: source citations for inspecting extracted values.
- Hands-on engineering: configuration, troubleshooting, downstream handoff, and deployment guidance.

Speaker notes:
Validate Danish/Dutch performance on Revantage documents. Confirm the actual Azure integration, regional processing, retention, and deployment configuration with Revantage’s security stakeholders. Show Databricks as an agreed integration destination, without implying a prebuilt connector.

SLIDE 5 — SUCCESS CRITERIA + 14-DAY TRIAL

Headline:
Agree the scorecard, then prove it in 14 days

Label:
Proposed targets — confirm together on Day 0

Use four compact success criteria:
1. Quality:
Starting proposal of ≥98% accuracy on agreed critical fields and ≥95% across required fields.
2. Simpler workflow:
Demonstrate whether quality thresholds can be met without the separate LLM judge; document remaining exceptions.
3. Economics:
Meet an agreed total-cost-per-accepted-bill target against the current workflow.
4. Integration:
Produce schema-valid outputs, test the Databricks handoff, and document an acceptable deployment path.

Below the criteria, create a highly legible timeline:

Day 0 — Scoping
Agree documents, schema, ground truth, evaluators, targets, security requirements, and evaluation method.

Day 1 — Kickoff
The trial begins. Confirm access, shared Slack channel, engineering contacts, and baseline.

Days 2–6 — Build and optimize
Configure the pipeline and optimize the schema using development examples.

Day 7 — POC check-in
Review interim results, feedback, costs, and blockers.

Days 8–13 — Validate
Finalize the schema, evaluate unseen documents, test the handoff, and complete the cost comparison.

Day 14 — Joint readout
Review the scorecard, deliver the optimized schema, and agree the production path and next decision.

Important:
Day 0 is outside the 14 trial days. Day 1 is the actual kickoff. Use relative days; calendar dates and calendar-versus-business-day counting will be confirmed during scoping.

Speaker notes:
Compare both workflows using the same documents and scoring rules. Count missing expected values as errors. Agree numerical tolerances and normalization rules. Reserve an unseen evaluation set, use Revantage-verified ground truth, and report results by language and document type. Include second-pass costs, retries, and engineering effort in the economic comparison.

SLIDE 6 — MUTUAL DELIVERABLES

Headline:
What each team brings to a successful POC

Use two balanced columns with short, concrete bullets.

REVANTAGE PROVIDES
- Approved documents: representative bills plus difficult, long, and multilingual examples.
- Verified ground truth: expected values linked to document IDs.
- Schema requirements: critical fields, business rules, units, dates, and sample desired outputs.
- Named evaluators: a technical owner and utility-bill or sustainability domain expert.
- Baseline and integration inputs: current outputs, costs, volumes, batch window, and Databricks requirements.
- Timely decisions: security contact, decision owner, agreed feedback turnaround, and attendance at midpoint and final reviews.

REDUCTO PROVIDES
- Trial access and an agreed usage allowance.
- Hands-on engineering for pipeline setup and troubleshooting.
- Schema optimization and a versioned final schema prepared for production integration.
- Shared Slack channel, named support contacts, and agreed response expectations.
- Structured outputs, citations, error analysis, and comparative evaluation scorecard.
- Databricks handoff support, cost estimate, and documented steps to production.

Emphasize a short prerequisite:
Documents, verified ground truth, and an available Revantage evaluator ready for Day 1.

Speaker notes:
Our earlier follow-up proposed 20–30 difficult utility bills. Confirm the final corpus size during scoping and include representative examples plus a separate evaluation set. The final handoff includes the optimized schema and any remaining security, integration, or operational requirements for production.

SOURCES

Use discreet source footers where relevant and full links in speaker notes:
- Discovery call:
  https://notes.granola.ai/d/83e8f054-4069-4064-ac7b-3d23edcea7f2
- Revantage overview:
  https://www.revantage.com/
- Revantage London services:
  https://www.revantage.com/europe/london/
- Revantage sustainability:
  https://www.revantage.com/europe/london/team/corin-wates/
- Blackstone filing, business-model context:
  https://www.sec.gov/Archives/edgar/data/2100161/000119312526151238/d52761ds11.htm
- Reducto extraction:
  https://reducto.ai/extract
- Reducto developer and deployment information:
  https://reducto.ai/developers

FINAL DESIGN REQUIREMENTS

Use the Claude design system consistently.
Give every slide a clear takeaway.
Prefer diagrams, comparisons, and concise labels over paragraphs.
Keep source details and evaluation methodology in speaker notes.
Maintain readable typography, especially on the timeline and deliverables slides.
Present performance targets, support arrangements, and deliverables as proposals for mutual agreement.
Deliver the six-slide presentation with complete speaker notes.
```

