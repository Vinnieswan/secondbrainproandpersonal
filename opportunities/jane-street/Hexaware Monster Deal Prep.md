# Hexaware Monster Deal Prep

Prepared August 21, 2026

## Executive take

Hexaware is a HOT Atlas opportunity with unusually strong technical fit. The working thesis is that Reducto can become Hexaware's reusable document-ingestion and workflow layer across customer programs, replacing a fragmented mix of Unstructured, Azure Document Intelligence, Textract, LlamaParse, local packages, and Hexaware-built orchestration.

The deal is not yet anchored to a measurable, time-bound business problem. Before technical validation, the team needs to determine whether Hexaware wants full provider consolidation or an edge-case layer, what the current failures cost in customer revenue or delivery margin, which customer workload will become the lighthouse POC, and what a passing POC converts into.

## 90-second tee-up

> Hexaware is a roughly 34,000-person global systems integrator building document-heavy AI workflows for its customers. We were introduced through Satya Jeet, a CTO-level sponsor. On July 16, Santhosh, the technical owner, described a fragmented stack across Unstructured, Azure Document Intelligence, Textract, LlamaParse, local packages, and their own orchestration. No single tool handles mixed loan packets end to end.
>
> Their hard cases are classify and split, poor scans, multi-page tables, narrow form fields, image-to-text relationships in service manuals, cross-document rules, and confidence-based human review. The Atlas-style tax workflow landed hardest because it showed source-triggered classify, split, extract, reconcile, route, and write-back without Hexaware building more glue. Santhosh said it was exactly what he was looking for.
>
> The NDA is now fully signed and we reconnect Tuesday. My open questions are: should we position as the standard layer across their document footprint or the premium layer for hard documents; how do we quantify the impact in customer revenue, delivery margin, and vendor spend; and how do we structure one controlled POC that leads to a production and commercial decision?

## July 16 call summary

- Santhosh and Prasanna joined; Satya Jeet was traveling and delegated the meeting.
- Hexaware described the buying sequence as NDA, trial or paid access, POC, then fit evaluation and partner onboarding.
- The current stack changes by document type. Standard documents go to lightweight or local parsing; invoices to Azure Document Intelligence; other workloads use Textract, Unstructured, and LlamaParse.
- The primary gap is one heterogeneous file containing multiple documents that must be split, classified, extracted, and checked across the packet.
- Mortgage and loan workflows include W-2s, pay stubs, rental agreements, invoices, scans, signatures, and consistency checks such as date-of-birth matching.
- Field-service workflows need image extraction that preserves the relationship between figures and surrounding instructions.
- Hexaware needs trustworthy confidence signals so low-confidence fields can route to human review and failures can be diagnosed.
- The Workflows demonstration matched Santhosh's desired pattern: trigger from source storage, execute business logic, extract required fields, route exceptions, and write to a target system without a separate orchestration application.
- Santhosh cited a peak requirement of 1 million documents overnight from a prior US mortgage-servicing engagement. This is evidence of scale, not yet the committed volume for this deal.

## What is confirmed versus still a hypothesis

| Confirmed | Still to validate |
|---|---|
| Multiple IDP vendors and custom orchestration | Whether Hexaware wants consolidation or a hard-document overlay |
| Classify and split is the core technical gap | Monthly committed volume and page profile for the first production workload |
| Confidence-based human review is important | Current accuracy, exception, latency, labor, and cloud-cost baselines |
| Mixed mortgage packets and service manuals are real use cases | Whether parser failures have delayed launches, lost bids, hurt margin, or put customers at risk |
| The Atlas-style workflow matched the desired operating model | Which customer or internal program has an active deadline |
| Mutual NDA was countersigned August 14 | What a passing POC converts into, who approves it, and which incumbent workload moves |
| Reconnect is scheduled August 25 at 9:00 a.m. ET | Santhosh has not accepted; no PM, customer-program owner, or executive sponsor is on the invite |

The reported $100,000 every two weeks of Unstructured spend is secondhand internal context and should not be treated as fact until Santhosh or procurement confirms it.

## The three brainstorm asks for the Monster Deal Prep group

1. **Wedge:** Should the first position be provider consolidation and Atlas standardization, or a lower-risk premium layer for the hard-document tail? What proof would Hexaware need to expand from one to the other?
2. **Business value:** For an integrator, which value model will create the strongest executive pull: customer revenue protected, faster delivery, better gross margin, lower vendor and cloud spend, or fewer manual exceptions?
3. **POC control:** How should the POC be structured so it produces a production decision rather than an uncontrolled free-credit test, while still feeling easy for Santhosh to start?

## Questions to ask before technical validation

### Business issue and timing

- Which live customer program is driving this evaluation now?
- What must launch, renew, or enter production, and by what date?
- When the current stack misses a hard packet, what happens: manual rework, delayed delivery, lower margin, missed SLA, lost bid, or customer escalation?
- Which one of those outcomes is reported to leadership, and what is the current baseline?
- If nothing changes this quarter, what business result is at risk?
- Hexaware's public mortgage work reports 100,000-plus complex loan files monthly, 600 to 1,000 pages each, and a 90% reduction in review time. Is this evaluation tied to that program, a similar customer, or a new opportunity?

### Platform strategy

- Is the target state one standard ingestion and workflow layer across customer programs, or an exception layer only for documents the incumbents miss?
- If Reducto handles the hard tail, who owns routing between Reducto and the incumbent stack?
- If Reducto passes on both accuracy and economics, which incumbent workload would Hexaware move first?
- Does Hexaware intend to resell Reducto, embed it in a managed service, use it internally for delivery, or combine those models?
- Whose brand and support model reaches the end customer?

### Controlled POC

- Which single lighthouse workflow should be tested first: mixed mortgage packets or field-service manuals?
- What exact document mix, document count, average pages, and worst-case files will be included?
- What are the current baseline results by classify, split, field extraction, table continuity, and image linkage?
- How will confidence quality be judged: calibration, threshold precision, percentage auto-approved, or reduction in human review?
- What throughput requirement is real for the first production workload, separate from the 1-million-overnight anecdote?
- What ground truth exists, who owns it, and how will disagreements be resolved?
- What security and deployment constraints come from the end customer?
- Can the group agree before testing that a passing result moves a defined workload into a paid production or partner agreement?

### Stakeholders

- Who is the PM Santhosh said would join the process?
- Who owns the customer program, delivery margin, and production architecture?
- What role will Satya Jeet play after making the introduction?
- Who decides whether Hexaware standardizes, and who approves commercial partner terms?

## Traps to avoid and traps to set

### Avoid

- Do not mistake "this is exactly what I was looking for" for quantified business urgency. It validated the workflow shape, not a purchase.
- Do not treat 1 million documents overnight as forecasted production volume.
- Do not repeat the Unstructured spend estimate as fact until it is validated.
- Do not run a broad demo or test across mortgage, service manuals, invoices, and tax at once.
- Do not hand over free credits before the dataset, baseline, decision criteria, owners, and post-test action are agreed.
- Do not promise generic confidence scores or VLM retraining without defining how the customer will use and evaluate them.
- Do not let Santhosh remain the only active stakeholder. He is a strong technical owner, but not yet a confirmed business or commercial owner.
- Do not casually reaffirm 1 million documents overnight without pages, file sizes, completion window, concurrency, deployment, and SLA.

### Set

- "If we pass technically, which existing workload moves first, and who approves that move?"
- "Would you rather prove Reducto as the hard-document layer or test replacing the four-provider workflow end to end?"
- "What would cause this project to stop even if our accuracy wins?"
- "Can we agree on the current baseline before we run, so the result is a decision rather than another benchmark?"
- "Which metric must improve for the project owner to call this successful: customer SLA, launch time, manual-review rate, vendor spend, or delivery margin?"

## Value points to emphasize

- **One end-to-end layer:** Split, Parse, Extract, confidence, citations, conditional logic, and human review address the fragmented stack and custom glue together.
- **Hard-document accuracy:** Mixed packets, poor scans, split fields, page-spanning tables, and image-to-text relationships are the exact tail that standard OCR and point tools miss.
- **Customer-facing auditability:** Per-field confidence and source-linked evidence let Hexaware route exceptions instead of reviewing everything.
- **Repeatable delivery:** A reusable Atlas pattern can reduce bespoke engineering across customer programs and improve delivery economics.
- **Expansion path:** Start with one lighthouse mortgage workflow, then expand to adjacent loan, service-manual, and regulated document programs after the production decision.
- **Relevant proof:** Stack AI has processed more than 5 million documents with Reducto. Hexaware's Carlyle relationship may also offer a warm internal reference, subject to confirming the reference is appropriate to use.

## Recommended August 25 agenda

1. **5 minutes:** Restate the desired production outcome and choose one lighthouse workflow.
2. **10 minutes:** Quantify the customer, deadline, current stack, cost, review burden, and consequence of failure.
3. **10 minutes:** Map the current pipeline and decide whether the test is replacement or hard-tail augmentation.
4. **12 minutes:** Define dataset, baselines, success thresholds, throughput, confidence evaluation, and security.
5. **5 minutes:** Identify PM, executive sponsor, technical owners, and commercial approver.
6. **3 minutes:** Agree that passing criteria trigger a named production and commercial next step.

## Sources

- [Circleback: July 16 Hexaware call](https://circleback.ai/meetings/dQNPuD9LCMpJeEsYmUzNs)
- [Internal Monster Deal Prep thread](https://reductoai.slack.com/archives/C0B2A12EJUR/p1787267283854579?thread_ts=1787261231.727409&cid=C0B2A12EJUR)
- [Gmail NDA and follow-up thread](https://mail.google.com/mail/#all/19f6c3b53f847f66)
- [August 25 reconnect](https://www.google.com/calendar/event?eid=MW9tZ2tubzRiaHVjcG0yMnRjNTZvMXBpNTggdmlubmllQHJlZHVjdG8uYWk)
- [Hexaware agentic mortgage review case study](https://hexaware.com/case-study/agentic-ai-for-post-funding-mortgage-loan-reviews/)
- [Hexaware Agentverse client impact series](https://cdn.hexaware.com/wp-content/uploads/2026/04/AgentverseTM-Client-Impact-Series-Flipbook.pdf)
- [Hexaware Generative AI offerings](https://hexaware.com/offerings/generative-ai/)
- [Hexaware Tensai for Reasoning Ops announcement](https://cdn.hexaware.com/wp-content/uploads/2025/02/Press-Release_Tensai_June-30.pdf)
- [Hexaware Q4 2025 earnings-call transcript](https://cdn.hexaware.com/wp-content/uploads/2025/02/Intimation-Q4_2025-Earnings-Call-Transcript.pdf)
- [Hexaware security and compliance posture](https://hexaware.com/about-us/information-and-cyber-security/)
