# six-slide-content-proposal

Provenance: exact assistant final response from this chat; not a new draft.
Thread: `01a15f23-262a-77d0-9d54-c90f9a1e20ec`; turn: `01a16166-0ef4-73b3-b5ce-69aec73e897f`; message: `msg_01707b25eedd15d8016ad97299a41881939b7c82bc54b37221`.
Event time: 2026-10-22T02:17:21.000Z; exported: 2026-10-28T15:16:15.799Z.
Status: historical work; later coaching and user revisions supersede earlier proposals where stated.

I’d build the deck around this idea: **prove utility-bill extraction first, with the potential to become a reusable shared service across Revantage’s portfolio companies.**

The research supports your instinct about the economics, with some nuance. Revantage provides centralized corporate services—including technology, finance, reporting, and sustainability—to Blackstone’s real estate investments. Blackstone filings describe cost-recovery and break-even arrangements, alongside other fee structures. For this deck, the strongest business case is **lower total cost of delivering reliable portfolio data**, rather than revenue growth for Revantage itself. [Revantage](https://www.revantage.com/) · [Blackstone filing](https://www.sec.gov/Archives/edgar/data/2100161/000119312526151238/d52761ds11.htm)

Here’s the content I’d recommend for each slide.

**1. Title — Revantage × Reducto: Utility-Bill Extraction POC**

Subtitle: **A proposed 14-day evaluation of accuracy, operating cost, and readiness for Databricks integration**

This makes the scope clear immediately. We can introduce broader document use cases as the potential next step.

**2. Hypothesis — Reliable utility data as a repeatable shared service**

Suggested slide copy:

> By improving extraction from complex, multilingual utility bills, Revantage can deliver more reliable data into Databricks, reduce dependence on a separate LLM validation pass, and free engineering capacity for portfolio-specific applications and integrations.
>
> Proving this on utility bills could establish a repeatable approach for additional portfolio companies and document workflows.

Three supporting points belong underneath:

- **Repeated demand:** Edward described utility-bill extraction requests across multiple portfolio companies.
- **Existing friction:** bills can reach 80 pages, include Danish and Dutch, and currently require a second LLM review pass.
- **Business value:** a consistent extraction service could reduce duplicated engineering effort and make delivery costs more predictable.

Those points come directly from the [discovery call](https://notes.granola.ai/d/83e8f054-4069-4064-ac7b-3d23edcea7f2).

There is also a relevant sustainability connection: Revantage supports real estate decarbonization and sustainability governance. Reliable utility data could support that work, although Edward’s team should confirm the specific reporting applications. [Revantage sustainability](https://www.revantage.com/europe/london/team/corin-wates/)

**3. Current state → Ideal state**

I’d use a simple comparison:

| Current state, based on discovery | Proposed ideal state |
|---|---|
| PDFs converted to images and processed through Azure OpenAI | Utility bills processed into a consistent, agreed extraction schema |
| A second LLM-as-judge pass checks results | Less dependence on a separate validation pass, demonstrated through testing |
| Long bills, varied layouts, and multiple languages | Reliable extraction across the agreed document types and languages |
| Engineering maintains extraction and evaluation logic | Engineers spend more time on integrations and portfolio applications |
| Databricks is the primary intended destination | Validated, traceable records ready for the agreed Databricks workflow |
| Processing costs include multiple passes | A measured, predictable total cost per accepted bill |

One detail matters: Edward’s “at least 10%” estimate described unsatisfactory results; he explicitly said he didn’t have the metrics. We should label it as a discovery estimate if included, rather than presenting it as a measured 90% accuracy baseline. [Call transcript](https://notes.granola.ai/d/83e8f054-4069-4064-ac7b-3d23edcea7f2)

**4. How Reducto can help — From utility bill to usable data**

The slide should show this flow:

**Utility bills → Reducto parsing and extraction → Schema validation and exception handling → Databricks**

Four capabilities to emphasize:

- **Complex-document processing:** extract from long bills, tables, scans, and varied layouts; validate multilingual performance on Revantage’s examples.
- **Schema-driven extraction:** configure and optimize field definitions, repeating records, dates, units, currencies, and missing-value handling.
- **Traceability:** provide source citations so evaluators can inspect extracted values.
- **Hands-on implementation:** help configure the pipeline, test the Databricks handoff, and map deployment requirements to Revantage’s Azure and UK/EU constraints.

Reducto documents schema-based extraction, citations, and multiple deployment options. The POC should establish which configuration works for Revantage. [Reducto Extract](https://reducto.ai/extract) · [Deployment options](https://reducto.ai/developers)

**5. Suggested success criteria + 14-day timeline**

Label the criteria **“Proposed—confirm together during Day 0 scoping.”**

| Dimension | Suggested success criterion |
|---|---|
| **Accuracy and completeness** | Starting proposal: ≥98% accuracy on agreed critical fields and ≥95% across required fields, counting missing expected values as errors. Report results by language and document type. |
| **Workflow simplification** | Demonstrate whether agreed quality thresholds can be met without the separate LLM judge on the tested workflow. Document exceptions that still require review. |
| **Economics** | Meet an agreed total-cost-per-accepted-bill target, compared with the current workflow—including second-pass processing, retries, and engineering effort. |
| **Integration and deployment** | Deliver schema-valid outputs, demonstrate an agreed Databricks handoff, and document the acceptable residency, retention, and deployment path. |

Use the same documents and scoring rules for both workflows. Keep a separate, unseen evaluation set for the final assessment, with expected results verified by Revantage.

The timeline should be **14 trial days, with Day 0 scoping before the trial**:

| Day | Activity and output |
|---|---|
| **Day 0 — Scoping** | Agree documents, fields, ground truth, success criteria, owners, security requirements, and evaluation method. |
| **Day 1 — Kickoff** | Trial begins. Confirm access, shared Slack channel, engineering contacts, and baseline workflow. |
| **Days 2–6 — Build and optimize** | Configure extraction; optimize schema using development examples; investigate errors. |
| **Day 7 — POC check-in** | Review interim results, evaluator feedback, costs, and blockers. |
| **Days 8–13 — Validate** | Finalize schema; evaluate unseen documents; test downstream handoff; complete the cost comparison. |
| **Day 14 — Joint readout** | Review the scorecard, deliver the optimized schema, and agree the production path and next decision. |

We should specify calendar or business days during scoping; the presentation date doesn’t need to become the trial start date automatically.

**6. Mutual deliverables — What each team contributes**

I’d present this as two columns:

| Revantage provides | Reducto provides |
|---|---|
| **Approved utility bills:** representative examples plus difficult, long, and multilingual documents | **Trial access:** workspace/API access and an agreed usage allowance |
| **Ground truth:** human-verified expected outputs tied to document IDs | **Hands-on engineering:** pipeline configuration, troubleshooting, and extraction guidance |
| **Schema requirements:** required fields, critical fields, units, date formats, and business rules | **Schema optimization:** tested field descriptions, types, arrays, normalization, and missing-value rules |
| **Named evaluators:** a technical owner and utility-bill/sustainability domain expert with time to review results | **Support:** shared Slack channel, named contacts, and agreed response expectations |
| **Baseline and integration inputs:** current outputs, costs, volumes, batch window, and Databricks requirements | **Evaluation evidence:** structured outputs, citations, error analysis, and comparative scorecard |
| **Security and decision owners:** approval for document processing, timely feedback, and participation in both reviews | **Production handoff:** versioned optimized schema, integration guidance, cost estimate, and remaining deployment requirements |

Your September follow-up already proposed **20–30 difficult utility bills**. I’d retain that request and add representative examples plus a separate evaluation set, with the final quantity agreed during scoping.

The most important dependency to make visible on this slide is: **documents, verified ground truth, and an available Revantage evaluator should be ready for Day 1.** That gives the 14-day trial enough time for meaningful schema optimization and validation.

