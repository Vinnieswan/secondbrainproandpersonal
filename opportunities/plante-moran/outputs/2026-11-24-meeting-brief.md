# Plante Moran meeting brief: December 3, 2026

Prepared November 23, 2026; updated November 24 after the calendar change and November 27 with a proposed fallback test; December 1 reschedule and attendee changes verified. Internal sales preparation; hypotheses and proposed tests are not customer commitments.

**Approach:** Earn a comparison on one real workflow by showing how Reducto could preserve their existing quality while reducing total processing cost. Their incumbent is working well according to the booking-call summary. Establish the output and economics before choosing a demo.

**Meeting:** Thursday, December 3, 3:45–4:15 p.m. ET. The previously adjacent Blue Cross NC meeting moved to December 22. Fred De Letter, Arth Bohra and Vinnie accepted; Omar is optional and pending. James is no longer on the [calendar event](https://www.google.com/calendar/event?eid=Nmtlczc2bmE2b3JoM20wOWNoc3BycjBvaHAgdmlubmllQHJlZHVjdG8uYWk). Use that event for joining details.

## What we know

- Frederique leads the firm's Data, Analytics & AI function according to his [own public announcement](https://www.linkedin.com/posts/freddeletter_careerupdate-activity-7341802037124218884-e1Ek). The existing Nooks Salesforce-sourced contact is titled “Analytics & Ai Head of Data,” contact ID `003an00000yTEjOAAW`. James calls him CDAIO in his handoff; use the supported functional remit rather than assume an exact C-suite title or budget authority.
- The November 12, 102-second [Nooks booking-call note](../sources/nooks/2026-11-12-booking-call.md) says Frederique is satisfied with an existing document extraction solution and agreed to a later conversation after James introduced lower-cost r-1 mini. This is an AI summary, not Frederique's verbatim language.
- James's November 13 [SDR readout](../sources/email/1a1d6f6003185f1f.md) characterizes the existing solution as “flawless for complex documents.” Treat this as James's report. Do not assume a known accuracy problem.
- The November 12 [intro email](../sources/email/1a1d1951b0cff502.md) promises 10 minutes on current setup, 10 minutes of demo and 10 minutes on fit/next steps. It requests a messy sample for a demo. The invitation pitches processing at 10% of current cost; no incumbent quote or comparable output has been supplied to substantiate that claim.
- The retrieved Gmail search returned four matching messages, with no customer reply or customer sample found. No verified incumbent name, volume, document family, budget, renewal date, deployment requirement or evaluation owner is established.

## Account-specific angles to validate

Plante Moran publicly offers audit, tax, consulting and wealth services. Those services suggest financial statements, audit evidence and tax documents as discovery examples, not confirmed use cases for Frederique. [Audit overview](https://www.plantemoran.com/services/audit).

The firm currently promotes [Northstar](https://www.plantemoran.com/northstar), a public AI answer agent. Ask: “Is the extraction you mentioned feeding a knowledge or AI application such as Northstar, an audit or tax workflow, or something else?” Public availability does not establish Northstar's architecture, document inputs, performance or Frederique's ownership.

In a June 30, 2026 [CIO article](https://plantemoran.com/explore-our-thinking/insight/2026/06/from-ai-excitement-to-ai-value), Paul Blowers emphasizes realizing business value and adoption from AI, alongside substantial planned technology investment. Use this as company context for asking about measurable outcomes. It is not a budget commitment to Reducto or a reporting-line map.

## Suggested opener

“Frederique, James mentioned you're happy with the way your current system handles complex documents. I'd like to understand what it's doing well, then see whether we can preserve that quality at a lower total cost. Which workflow would be most useful to use as the example today?”

If the savings promise comes up: “The invitation set a very aggressive cost expectation. Let's compare the same input, output and review standard before we put a savings number on it.”

## Run the 30 minutes

| Time | Purpose | Desired result |
| --- | --- | --- |
| 0–3 min | Confirm what prompted interest and the desired outcome | Cost, capacity, new workflow or curiosity identified |
| 3–10 min | Map one current workflow and its quality bar | Input, output, provider, volume, cost and reviewer role |
| 10–20 min | Show the relevant output against a document | Buyer can assess quality and verification effort |
| 20–27 min | Define whether a fair comparison is worth doing | Corpus, baseline, success measures and technical owner |
| 27–30 min | Agree the next action | Named owner and dated review, if interest is real |

## Questions to prioritize

1. **Workflow:** “Walk me through one document, from arrival to where its output gets used. Is this internal delivery, client work, or an AI application?” Follow with document families, PDFs/scans/images/spreadsheets, pages per document and the downstream system.
2. **Required output:** “Does your application need readable text and tables, or named fields in a schema? Do reviewers need the source page and exact location?” This determines the product and comparison price.
3. **Incumbent success:** “What makes the current solution work so well? How do you measure that quality, and what review happens before an output is accepted?” Establish errors that matter: amounts, signs, row associations, missing values, source references and silent omissions. Do not insist there must be a failure.
4. **Economics:** “What are you processing each month, what do you pay for that workflow, and how much human checking is included?” Separate pages from files, average from peak volume, and provider fee from downstream model/review cost. Ask whether savings would be meaningful enough to justify engineering time.
5. **Practical constraints:** “Who owns the integration, and what would they need to validate a comparison?” Identify data-sharing approval, hosting/retention requirements and migration effort as they apply to the actual workflow. No particular deployment or SLA has been requested.
6. **Decision:** “If we match the quality you need and the savings justify the effort, who else would need to agree, and when would you consider a change?” Determine decision process, renewal constraints and whether this is an existing or future workflow.

## Demo preparation

Use an approved customer sample if one becomes available and inspect the output before the meeting. Nothing in the retrieved email history supplies one. Start by establishing whether Frederique needs Parse or Extract; [current documentation](https://docs.reducto.ai/overview) describes Parse as layout-aware text/tables and Extract as schema-defined structured JSON.

For parsing, inspect table structure, reading order and source evidence. For extraction, agree a small schema and inspect values, nulls, signs, row associations and source references. Show the input beside the output and include a manual check. The first demo is a fit discussion, not proof of production performance.

The existing synthetic invoice/credit-memo idea in [CURRENT.md](../CURRENT.md) remains a fallback illustration. It has not been created or run. Label it synthetic, explain the mechanics briefly, then return to their documents. Do not imply invoices are a confirmed Plante Moran requirement.

### Optional discovery example: benefits audit only

If Frederique identifies benefits or assurance intake, [Plante Moran’s own Form 5500 article](https://www.plantemoran.com/explore-our-thinking/insight/2026/08/form-5500-filings-in-the-age-of-ai) describes a useful quality test: source figures can each be accurate yet conflict across the filing and audit report. In a fictional, unrun packet, [Schedule H](https://www.dol.gov/sites/dolgov/files/ebsa/employers-and-advisers/plan-administration-and-compliance/reporting-and-filing/form-5500/2025-schedule-h.pdf) shows $1.25M in year-end total assets and $1.15M at the beginning of the year. The audited statement shows $1.23M for the same plan, year-end date, currency and asset scope. Preserve both year-end figures and their source locations, flag the $20,000 difference for review, and do not compare the opening balance or differently scoped net assets. Ask: “What would the reviewer need to see to clear this, and who signs off?” This is not a confirmed Plante Moran workflow or a tested Reducto result. If the use case differs, stay with the general comparison.

### If the workflow is PDF parsing: test the fallback

If Frederique is open to a comparison, agree on one approved batch of the same PDFs for both systems. Include ordinary pages and the complex tables his incumbent handles well. Ask his team to name one critical failure (for example, a value tied to the wrong row or a dropped minus sign), set the acceptable error threshold, and identify who will score both outputs and when to review the results.

- Agree what can be spotted at intake and what only shows up after parsing. Define when to use full r-1, keep the incumbent, or flag a document for a person. Check a sample of outputs that were not flagged for fallback as well, so silent errors are counted.
- For each document, log the critical errors, route, billed pages and reruns, reviewer minutes, and whether the final output was accepted. Compare critical errors and total cost per accepted output to the incumbent on that same batch.
- Ask: “Which failures would make you keep the incumbent for that document, and who on your team could score one batch with us next week?”

At [published standard rates](https://docs.reducto.ai/reference/credit-usage#parse-endpoint), 1,000 pages through r-1 mini plus 100 of those pages rerun through r-1 costs **$2 in base Parse usage**. If those 100 pages go directly to r-1, it costs **$1.90**. Both are illustrations, not a quote or an observed fallback rate; neither includes add-ons, incumbent fees, or review. If he needs schema-defined fields, compare Extract on equivalent outputs instead. No buyer-approved sample, measured result, or savings baseline is available in the prep evidence.

## Price and business-case guardrails

As checked November 23, [published pricing](https://docs.reducto.ai/reference/credit-usage) lists r-1 mini Parse at **$1/1,000 pages**, with OCR data and/or Parse citations at **another $1/1,000 pages**. Extract is **$20/1,000 pages** and Deep Extract **$40/1,000 pages**, with no additional Parse charge for those endpoints. Contracts govern actual rates; options can change cost. r-1 mini does not process spreadsheets.

“The starting Parse rate is $1 per thousand pages. Let's establish whether you need parsing, structured extraction or additional evidence, then price that configuration against the equivalent result you get today.”

Use a buyer-owned baseline:

`Monthly total cost = API/provider fees + downstream model/compute cost + review hours × loaded hourly rate + operating cost`

`Net monthly benefit = current total cost − proposed total cost`

`Payback months = one-time implementation cost ÷ positive net monthly benefit`

Count migration effort explicitly. Saved staff time is capacity unless it actually reduces expense. Unknown inputs remain blank; no ROI or savings percentage has been verified.

## Proposed next step and responses

If there is genuine interest: “Would it be useful to compare one representative workflow with your technical owner? We can agree the sample set and output, keep the quality bar explicit, and review total cost together. Who should own that on your side, and what date works for reviewing the result?”

Propose a small representative approved corpus plus known difficult documents; agree sample size together. Measure task-relevant correctness, missing/incorrect values, reviewer minutes, latency/throughput and total cost. An illustrative demo does not replace that evaluation. Require quality to hold before interpreting savings.

| Buyer response | Suggested reply |
| --- | --- |
| “Our current solution is excellent.” | “That gives us a clear standard. What savings would make a comparison worthwhile, assuming we preserve it?” |
| “Switching would take too much work.” | “What would it cost to integrate a different processor? Is there a new workflow where that hurdle would be smaller?” |
| “We can't share documents.” | “We can begin with a synthetic walkthrough, then have your team decide what sample and environment can be approved.” |
| “Just give me a price.” | “For which output—parsed content or extracted fields—and at what page volume? I'll price the equivalent configuration.” |
| “We are only exploring.” | “Which future workflow or cost threshold would make this useful to revisit?” Record that signal without treating it as an evaluation. |

## Frederique's likely priorities — internal hypotheses

No personal KPI, numeric target or buying authority was confirmed. These six hypotheses follow the verified functional remit. The CIO's outcomes/adoption emphasis is related company context; it does not establish personal ownership.

| Inferred likely KPI / direction | Improvement and possible Reducto contribution | Validation |
| --- | --- | --- |
| Cost per accepted document/output ↓ | Compare equivalent output with fewer processing/review costs; API contribution depends on the chosen endpoint | What is the full current cost and minimum worthwhile saving? |
| Critical document errors per 1,000 outputs ↓ or held at baseline | Inspect Parse/Extract accuracy on representative inputs; quality is workflow-dependent | What errors are unacceptable, and who establishes ground truth? |
| Reviewer minutes per accepted output ↓ | Usable output and source references may reduce checking; must measure human effort | Who reviews, and how much time is spent checking versus correcting? |
| Time from approved AI use case to production ↓ | An API integration may shorten document preparation; migration can offset gains | Where does the current delivery process slow down? |
| Adoption of useful AI workflows / active eligible users ↑ | Better document inputs may help usefulness; Reducto's effect is indirect | Is document quality or cost limiting any adopted application? |
| Measured benefit realized across the AI portfolio ↑ | Lower unit cost may free capacity, subject to actual adoption and implementation cost | How does the firm judge realized benefit and who validates it? |

API is the relevant hypothesis given the incumbent extraction discussion. Atlas applicability was not evaluated or proposed. No customer analogue is asserted; the emailed logo/volume claims were not needed for this preparation. Existing participant identity was sufficient: no new Deepline, Clay or Apollo enrichment was run, and this was not a lead hunt.

## Evidence coverage

Reviewed current account files; live calendar event; all four Gmail search matches (three relevant threads read in full); Nooks prospect, three call records and the complete returned November 12 AI note; signed-out public role announcement; official company pages and Reducto documentation. [Source registry](../sources/meeting-prep-2026-11-23.json) records IDs, retrieval time and limitations.

The custom Gong archive returned no calls for account and attendee filters. Nooks marked the three calls transcribed, but the transcript tool returned “Tool getCallTranscript not found”; no full transcript was obtained. No recording media was fetched. No Slack search or live Salesforce record review was performed. Earlier Slack-brief claims remain attributed to the pre-existing CURRENT.md. Claude history was unavailable, and broader ChatGPT history was not reviewed. The current Codex chat capture is preserved separately with its coverage limits.
