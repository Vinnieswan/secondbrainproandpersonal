# DHL Supply Chain — Kristin and Filipe meeting preparation

Prepared 2 October 2026 for Vinnie and Adit. Recommendations below are proposed, not customer commitments. Source IDs resolve in SOURCES.md.

## Meeting outcome

Reserve minutes 20–30 for evaluation design. Aim to leave with one priority workflow, a DHL owner, a permissioned sample plan, a baseline and scorecard, and a dated results review. A completed evaluation or funded pilot has not been agreed.

Calendar: Wednesday 7 October, 09:30–10:00 America/Cancun; 16:30–17:00 Europe/Berlin (CEST); 10:30–11:00 America/New_York. Kristin, Filipe, Adit and Vinnie have accepted. Christophe is invited but has not responded; prepare a meeting that succeeds without him. Cherrica's closing email says Tuesday, while Filipe requested Wednesday and the accepted event is Wednesday. Use the live event as the current scheduling reference. [E06, K06]

## What changes the approach

- Adit's voice note points to schema-based extraction, internal knowledge, charts and PowerPoint processing. It is his recap, not a customer transcript. The tender and knowledge projects may have different owners. [V01]
- His September 30 follow-up explicitly proposes challenging extraction workflows first and PPTX editing eventually. Distinguish reading decks, using their content in a knowledge system, and editing decks. They require different tests. [E06]
- Kristin directly requested the presentation and included Filipe in the follow-up. Vinnie sent the attachment September 30. Reuse that shared context; keep the company overview brief. [E06]
- Filipe's current email signature is **Continuous Improvement and Innovation Lead**. His indexed LinkedIn profile describes intelligent automation experience with UiPath expertise. Public CoE posts associate him with Kristin and leadership strategy discussions. Treat him as a prospective evaluation partner who can connect process value and implementation; ownership, purchasing authority and direct reporting line remain unverified. [E06, P02, P03]
- Kristin publicly advocates choosing the appropriate degree of AI and retaining predictable automation where it works. Show where extraction ends, business rules validate, and people handle exceptions. [P03]
- DHL publicly announced internally built RFQ/proposal applications with BCG X support in 2024. Ask what remains difficult in the current workflow; the announcement does not establish current architecture or dissatisfaction. [P04]

## Opening talk track

“Adit came away hearing three areas of interest: extracting complex requirements into a schema, making internal presentations usable as knowledge, and understanding charts. We'd like to identify which is most valuable for your team, show a relevant example, and use the last ten minutes to outline a test on your documents.”

Then: “Filipe, how are you involved in these projects, and which one would you most want us to prove?”

## Thirty-minute run of show

| Minutes | Purpose | Lead and intended result |
|---|---|---|
| 0–3 | Reconnect and confirm priorities | Adit recaps the Munich conversation; Vinnie confirms the desired outcome and evaluation time. |
| 3–11 | Understand one workflow | Vinnie leads; ask Kristin about business priority and Filipe about process, current approach, failures and ownership. Choose the primary example by minute 11. |
| 11–18 | Demonstrate relevant evidence | Adit shows one prepared example, with source, output and a hard case. Keep a second example available if their priority differs. |
| 18–20 | Check fit | Ask what is useful, what is missing, and whether it warrants comparison on their documents. |
| 20–28 | Design the evaluation | Agree workflow, sample owner, expected output, baseline, review metrics, access constraints and decision enabled by success. |
| 28–30 | Confirm commitments | Recap named owners, sample/approval dates and a results-review date. If samples cannot be released, name the approver and next checkpoint. |

At minute 20, transition even if the demo is unfinished: “Let's use the remaining ten minutes to define what this would need to prove on your documents.”

## Discovery questions to prioritize

1. “Of tender extraction and internal PowerPoint knowledge, which has a live project, a business owner and a reason to act now?”
2. “Walk us through one document from arrival to the decision or system it supports. Where does someone still have to read, correct or re-enter information?”
3. “What do you use today, and where does it fall short—missing requirements, tables, chart interpretation, slide context, or something else?” For RFQs: ask how this relates to their existing in-house applications, without assuming BCG X remains involved.
4. “For PowerPoints, do you need facts extracted, answers across decks, or the deck itself updated? Could you describe one question or change the system must handle?”
5. “What is the consequence of a miss, and how much review time does a typical document take? Which errors would make an output unusable?”
6. “Who would supply the documents, judge the output and integrate a successful result? Filipe, would that sit with you or another team?”

Use these conversationally. Do not turn the first half into a checklist. Security, sample permission and the next decision belong in the evaluation segment if time is limited.

## What to prepare with Adit

Prepare two short demonstration paths; expect to show one. Use approved or clearly labeled illustrative material if DHL samples are unavailable. Confirm the demonstrated functionality and output format internally before the call.

**Tender path:** a customer RFQ/RFP plus an amendment or service appendix. Show requirements and a table mapped to a small schema, with source references. Example fields: requirement, service scope, location, volume, unit, period, deadline and source page. Include one missing value and one changed requirement. Demonstrate how these are represented or reviewed; do not imply extraction alone supplies amendment precedence or a complete decision workflow. Ask where this output would enter their existing process.

**PowerPoint/chart path:** one chart-heavy slide and a slide with essential qualifying context. Show the relationship between a number, its series, units, time period, title and footnote. A useful illustrative question is “What changed in throughput at this site, over which period, and what source supports it?” Include an ambiguous case; an unlabeled chart value should not become a falsely exact number. Check native PPTX versus PDF-exported slides, embedded chart data versus screenshots, and speaker notes if relevant to their real materials.

For a knowledge workflow, show or discuss how extracted content feeds DHL's intended system and preserves source context. Do not present a finished enterprise knowledge base as equivalent to parsing. For editing, let Adit establish present availability and scope; his email positioned it later.

Bring one simple integration sketch: document/deck → extraction → validation and exception handling → existing automation or knowledge system. UiPath is a relevant discovery topic, not a confirmed component in this specific workflow.

Vinnie owns time, business discovery and the close. Adit owns continuity from Munich, product questions and the demonstration. Agree privately which claims and roadmap statements are supportable. Keep HappyRobot to a short credibility reference if useful: Adit says it sends Reducto a subset of documents; that does not establish that DHL documents reach Reducto.

## Proposed evaluation charter

Offer this as a starting point for discussion, subject to DHL's workflow and sample constraints.

| Decision | Proposed starting point |
|---|---|
| Scope | One workflow and one target output. Keep unrelated tender and knowledge tests separate. |
| Sample | Roughly 20–30 representative documents for an initial diagnostic, including typical and difficult cases. If decks are selected, agree a sensible slide count and chart mix. This is not a production-certification sample. |
| Ground truth | DHL reviewer approves expected fields/answers and which failures are critical. Define treatment of missing, conflicting and unanswerable content. |
| Method | Use part of the sample for configuration; retain unseen documents for scoring. Compare with today's tool and human review on the same inputs. |
| Quality | Tender: critical-field correctness, requirement/table completeness, source-reference correctness and silent errors. Charts: values within agreed tolerances, correct series/units/periods and preserved context. |
| Business value | Reviewer minutes, correction burden, processing time, cost per usable document and implementation/configuration effort. Agree thresholds with DHL rather than importing another division's targets. |
| Knowledge extension | If selected, use a fixed question set with source-grounded expected answers, including unanswerable questions. Keep downstream retrieval/generation settings consistent when comparing ingestion. |
| Access | Identify sample-release owner, NDA/security requirements, approved transfer route, retention and deployment constraints. No approved DSC sample set or signed NDA is evidenced. |
| Owners | Named DHL process owner, technical counterpart and reviewer; named Reducto technical owner. Ask whether Filipe should coordinate, do not assign him unilaterally. |
| Timing | Suggest a 1–2 week test after sample access, expected outputs and criteria are ready; validate effort and availability before agreeing dates. |
| Decision | “If the test meets these measures, what happens next, who approves it, and who funds the next stage?” Schedule a joint results review. |

Do not use iCAP's indicative 98–99% target, page volumes, CargoWise requirements or pending NDA as Supply Chain facts. Emon's September 28 message says DGF progress will take time; it does not establish a shared procurement. [E07]

## Closing talk track

“Would it make sense to pick one workflow and compare Reducto with your current approach on a small representative set? We'd agree the expected output and success measures before running it. Who should own the documents and review on your side, what needs to happen to share them, and when could we review the results together?”

Before ending, read back the actual agreement. A useful fallback is a scheduled technical scoping session with the document owner and a date for resolving sample access. Do not record a proposed test as an agreed evaluation.

## Ten KPIs to discuss with Filipe

These are proposed metrics inferred from his continuous-improvement/automation remit, not a verified daily dashboard. Operational metrics can be monitored daily; cost and realized benefits usually need weekly/monthly trend reviews. Validate his ownership, definitions and cadence. For document workflows, use business cases/documents as the denominator; do not equate a successful bot/API execution with a correct business outcome.

| # | KPI | Working definition and reason it matters |
|---|---|---|
| 1 | End-to-end cycle time | Median and 90th-percentile time from input arrival to an accepted, usable output. Includes queue and review time, not just API latency. |
| 2 | SLA attainment | Percentage of due cases completed by the agreed deadline; count unfinished overdue cases as misses. Shows whether automation improves business responsiveness. |
| 3 | Backlog age | Count of open cases beyond an agreed age plus oldest-case age. Reveals review queues and capacity constraints hidden by average processing speed. |
| 4 | Straight-through processing | Percentage of eligible cases completed correctly without human touch. Track correctness separately so silently wrong output cannot inflate automation success. |
| 5 | First-pass yield | Percentage of outputs accepted without correction or rework. For extraction, diagnose critical-field correctness and completeness underneath this measure. |
| 6 | Exception rate and cause | Percentage of cases requiring intervention, segmented into source-data, extraction, business-rule and technical causes. Distinguishes problems Reducto can address from other bottlenecks. |
| 7 | Technical automation success | Percentage of scheduled/triggered runs completed without technical failure; separately track retries and recovery time. Measures reliability, not semantic correctness. |
| 8 | Human handling minutes per case | Active review, correction and follow-up time per document/case, including cases with zero handling. Directly measures effort remaining after automation. |
| 9 | Fully loaded cost per usable case | Processing/API, infrastructure, human handling and allocated support cost divided by accepted usable outputs. Prevents cheap but error-prone extraction from looking economical. |
| 10 | Realized capacity released | Baseline handling hours for comparable completed work minus current handling and incremental operating/maintenance hours. Validate that freed time is redeployed; distinguish capacity benefit from cash savings. |

Best opening: “Which two measures are you personally accountable for improving this quarter, and how do you measure them today?” Prioritize first-pass yield, human handling time and correctly completed straight-through processing for an extraction test. Use chart/field accuracy as diagnostic measures explaining business results. If the selected workflow is internal knowledge, add answer correctness, citation quality and time to find a trustworthy answer to that specific evaluation.

## Source coverage

Gmail and the live calendar establish the follow-up and RSVPs. Circleback surfaced only earlier DGF meetings. Granola keyword search failed; its alternate query found no relevant September 23–October 2 DSC notes. LinkedIn profile opening failed, but indexed profile text was available; the current role is corroborated more directly by Filipe's email signature. No customer meeting transcript from Munich, approved samples, DSC budget or evaluation commitment was recovered. Adit's original supplied transcript is preserved unchanged.
