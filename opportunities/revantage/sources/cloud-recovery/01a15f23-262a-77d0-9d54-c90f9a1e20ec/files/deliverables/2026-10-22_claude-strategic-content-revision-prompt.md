# claude-strategic-content-revision-prompt

Provenance: exact assistant final response from this chat; not a new draft.
Thread: `01a15f23-262a-77d0-9d54-c90f9a1e20ec`; turn: `01a16199-a76b-7693-963e-6649d156db88`; message: `msg_01707b25eedd15d8016ad97f7384cc8193a31fcac6562f1937`.
Event time: 2026-10-22T03:13:42.000Z; exported: 2026-10-28T15:16:15.799Z.
Status: historical work; later coaching and user revisions supersede earlier proposals where stated.

Paste this into the existing Claude Design conversation:

```text
Update the CONTENT of the existing six-slide Revantage × Reducto deck using the instructions below.

Preserve the existing design and color scheme exactly. Keep all layouts, fonts, font sizes, spacing, backgrounds, shapes, diagrams, icons, and slide count unchanged. Edit text within the existing elements. If replacement copy is too long, shorten it and place supporting detail in speaker notes.

The content should connect the utility-bill POC to Revantage’s broader business purpose.

STRATEGIC FRAMING

Revantage provides shared corporate services across Blackstone’s real estate investments. Its value includes efficient service delivery, consistent reporting, specialist expertise, and support for portfolio operations.

Reliable document extraction could help Revantage:
- Support more assets and workflows with less incremental manual preparation.
- Make operational and contractual information more consistent and traceable.
- Give finance, treasury, risk, sustainability, and investment teams better inputs for their work.

Utility bills remain the scope of this POC. Other document types illustrate potential future applications.

Revantage receives compensation for services. Public disclosures describe cost-recovery and break-even arrangements alongside other fee structures. Avoid claiming it has no revenue or a universal no-profit model.

MAKE THESE SLIDE-BY-SLIDE CONTENT CHANGES

SLIDE 1 — KEEP UNCHANGED

Keep the existing title, subtitle, and supporting copy.

SLIDE 2 — REPLACE THE HYPOTHESIS

Headline:
Turn fragmented documents into trusted portfolio data

Main hypothesis:
By converting difficult documents into standardized, traceable data, Revantage could expand shared-service coverage, lower the cost of supporting additional assets, and provide more timely information for financial and operating decisions. Utility bills are the first measurable proof point.

Three supporting points:
- Scale service capacity: reduce repeated data preparation across assets and teams.
- Improve portfolio visibility: make information more consistent, complete, and accessible.
- Enable action: support reporting, exception investigation, and operating decisions.

Speaker notes:
Explain that Revantage centralizes accounting, treasury, legal, risk, technology, sustainability, and valuation support. Its service economics matter even where charges primarily recover costs: efficiency can benefit the entities paying for those services or release capacity for additional work.

Distinguish the proposed strategic benefit from results already demonstrated.

SLIDE 3 — UPDATE THE IDEAL-STATE CONTENT

Keep the existing current-state facts about:
- Azure OpenAI and PDF-to-image processing.
- The separate LLM-as-judge pass.
- Long, multilingual utility bills.
- Engineering maintenance.

Update the corresponding ideal-state statements to emphasize:
- Consistent utility records ready for downstream use.
- Verified quality with less validation overhead.
- Broader coverage across agreed properties, layouts, and languages.
- Reusable extraction infrastructure that frees engineering for integrations and applications.

Replace the desired-outcome line with:
More usable data. Lower service-delivery effort. Better evidence for decisions.

Speaker notes:
Describe three potential benefits:
1. Revantage: greater service capacity and predictable delivery costs.
2. Portfolio companies: better information for billing, cost investigations, and reporting.
3. Blackstone stakeholders: more timely and comparable portfolio information.

These benefits require successful integration and business adoption.

SLIDE 4 — CONNECT REDUCTO’S CAPABILITIES TO THAT VALUE

Preserve the existing diagram and its visual structure.

Headline:
Make document information usable across shared services

Update supporting copy within the existing elements:
- Complex-document processing: capture information from long bills, tables, scans, and varied layouts.
- Schema optimization: standardize fields, repeating records, units, dates, currencies, and missing values.
- Traceable outputs: connect extracted facts to source evidence for evaluation and exception review.
- Hands-on engineering: support configuration, downstream mapping, and the agreed Databricks handoff.

Speaker notes:
Potential later applications include lease administration, debt compliance, loan onboarding, valuation preparation, and insurance administration.

These are examples grounded in Revantage’s published services, not agreed POC scope. Business rules, entity matching, integrations, and domain review remain necessary.

SLIDE 5 — REFINE THE SUCCESS CRITERIA; PRESERVE THE TIMELINE

Keep the existing timeline, layout, and milestones exactly:
Day 0 scoping; Day 1 kickoff and trial start; Days 2–6 build and schema optimization; Day 7 POC check-in; Days 8–13 validation; Day 14 joint readout.

Keep Day 0 outside the 14 trial days.

Update the four success-criteria text areas to:

1. Extraction quality
Proposed ≥98% accuracy on agreed critical fields and ≥95% across required fields.

2. Usable data and coverage
Measure completeness, source traceability, and the share of bills producing usable downstream records.

3. Delivery economics
Compare cost per accepted bill, time to usable output, and exception effort against the current workflow.

4. Integration and deployment
Demonstrate schema-valid outputs, the agreed Databricks handoff, and an acceptable deployment path.

Keep all targets visibly proposed for agreement on Day 0.

Speaker notes:
Use the same corpus and scoring rules for both workflows. Reserve an unseen evaluation set and use Revantage-verified ground truth. Report by language and document type.

Include the cost and necessity of the second LLM judge. Human review was not established as part of their current workflow.

Identify the business workflow that will consume the results and the person responsible for accepting them.

SLIDE 6 — STRENGTHEN MUTUAL DELIVERABLES

Preserve the two-column layout and existing visual treatment. Condense these into the available text elements.

Revantage provides:
- Approved, representative utility bills, including difficult and multilingual examples.
- Verified ground truth, field definitions, and desired output examples.
- Technical owner and business/domain evaluator with time to review results.
- Property/meter identifiers, normalization rules, and downstream requirements.
- Current outputs, volumes, costs, and batch-processing expectations.
- Security contact, decision owner, timely feedback, and review attendance.

Reducto provides:
- Trial access and agreed usage allowance.
- Hands-on pipeline configuration and engineering support.
- Schema optimization and a versioned final schema for production integration.
- Shared Slack channel, named contacts, and support expectations.
- Traceable outputs, error analysis, and a comparative scorecard.
- Databricks handoff support and documented remaining steps to production.

Retain the Day 1 prerequisite:
Approved documents, verified ground truth, and an available Revantage evaluator.

SOURCES — SPEAKER NOTES ONLY

Use these to support factual statements:
https://www.revantage.com/northamerica/services/
https://www.revantage.com/asiapacific/services/
https://www.sec.gov/Archives/edgar/data/2100161/000119312526225090/d52761d424b4.htm
https://www.sec.gov/Archives/edgar/data/1061630/000106163026000009/R30.htm
https://notes.granola.ai/d/83e8f054-4069-4064-ac7b-3d23edcea7f2

Apply these edits to the existing presentation. Preserve its design and color scheme exactly.
```

