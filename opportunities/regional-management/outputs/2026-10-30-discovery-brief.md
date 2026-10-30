# Regional Management October 30 discovery brief
Friday October 30, 2026 · noon–12:30 p.m. EDT · Prabhash Verma, Salesforce title “Lending Products” · Vinnie Vaswani

## Quick pre-meeting bullets — October 30

**Context:** Prabhash Verma works in Lending Products, has apparently tested Reducto before, and submitted an estimate of 50–150k pages/month. His actual responsibilities and the earlier test outcome are still unknown.

**How they make money**

- Regional Finance makes consumer installment loans and earns interest and fees. Insurance-related income and fees from its Column bank partnership add revenue.
- Profit depends on balancing loan growth with funding costs, credit losses and operating expense.
- Reducto's likely contribution is less manual reading/keying of income, identity and residence documents, with traceable extracted values.

**Key initiatives to align to**

- **Q4 origination-platform rollout:** ask where borrower-document data enters the new system and which handoffs remain manual.
- **Digital lending growth:** explore extraction from uploaded paystubs, IDs and address evidence, including poor-quality images.
- **Stronger fraud controls:** their program includes third-party scores, step-up verification and central fraud operations. Position extraction as evidence feeding those controls; authentication is a separate requirement.
- **Bank-partnership expansion and operating efficiency:** test whether document processing can support more volume with less rework.

These are company initiatives from October28 earnings materials, not confirmed drivers of this opportunity.

**Questions to ask**

1. What did you test with Reducto previously, and what brought you back now?
2. What part of lending do you own, and which outcome are you trying to improve?
3. Walk me through one application: which documents arrive, who reads them, and where do extracted values go?
4. Where is the biggest pain today—manual effort, wrong fields, repeat uploads or turnaround time? What is the baseline?
5. Does 50–150k pages/month cover all incoming documents or only the portion you want automated? Which document types and fields matter most?
6. What does fraud detection mean here, and does SDK capture mean a camera interface or processing images you already have?
7. Is this tied to the Q4 platform rollout? Who owns technical evaluation and risk acceptance, and can we agree representative samples and a follow-up date?

**Meeting goal:** identify one document workflow, its owner, the important fields and a measurable success criterion. Keep current preparation to the simple Atlas parsing/extraction scope.

Source: existing [master dossier](dossier/dossier.md), researched October29, including the [October28 issuer release](https://www.nasdaq.com/press-release/regional-management-corp-announces-third-quarter-2026-results-2026-10-28) and private CRM/calendar evidence. No new customer commitments or fresh deal-source check are claimed.

**Latest seller preparation:** a simple Atlas Source → Extract draft for individually supplied borrower documents. The [Devin prompt](atlas/Devin-prompt.md) uses the existing full [master Markdown dossier](dossier/dossier.md) as context and requests configuration only, without classification, splitting or demo execution now. Broader prospect requirements below remain discovery topics.

**Go in as a warm product conversation.** Prabhash has apparently tested Reducto before. The account has 205 lifetime pages recorded and Chibuzo followed up in October. His new form specifies 50–150k pages/month across classification, fraud detection, extraction and SDK image capture. The $100k opportunity is at Meeting Set; budget and evaluation terms are unconfirmed. [CRM](https://reducto.my.salesforce.com/006an00000zI5PVAA0) · [Form](https://www.google.com/calendar/event?eid=bXYwZ281b2ZrcDIzbXVkdTU1MThjazl1dnMgdmlubmllQHJlZHVjdG8uYWk) · [Prior emails](../sources/email/2026-10-29-salesforce-email-history.json)

**What they do:** consumer installment lending through Regional Finance. The likely starting workflow is borrower-document intake. Their published document examples include ID, income and residence evidence. [Borrower requirements](https://regionalfinance.com/support/frequently-asked-questions)

**Timely hook:** the October 28 earnings materials discuss stronger fraud controls and origination technology. Ask how this initiative relates; public news does not prove why Prabhash booked the meeting. [Company release](https://www.nasdaq.com/press-release/regional-management-corp-announces-third-quarter-2026-results-2026-10-28)

## Suggested opening

“Before we jump into a demo, I saw that you had tried Reducto previously. What did you test, what worked or didn’t, and what brought you back now? Your form mentions classification, fraud detection, extraction and image capture. Which one is driving this project?”

## Thirty minute flow

| Minutes | Goal |
| --- | --- |
| 0–5 | Prior test and reason for meeting; confirm Prabhash’s role |
| 5–13 | Walk one actual document from capture to final lending-system use |
| 13–21 | Discuss parsing/extraction on the relevant individual documents and clarify fraud/capture boundaries |
| 21–27 | Baseline effort, volume, integration and acceptance criteria |
| 27–30 | Agree the sample owner, technical participants and next date |

## Questions that decide fit

1. Does 50–150k mean all pages arriving monthly, pages currently reviewed, or the part you want automated? How many applications, document types and pages per application?
2. Where does the workflow lose time today: capture, misclassification, extraction, verification or review? What system/vendor handles each step?
3. Which fields must be correct, and what happens if one is wrong? Who reviews exceptions?
4. Does fraud mean altered income documents, forged identity documents, liveness, duplicate submissions or contradictory information? How do you label and measure that today?
5. Does “SDK capture” mean a mobile camera UI with quality checks, or sending existing images through an API? Which platforms and latency constraints?
6. Who owns the technical evaluation, fraud acceptance, operating results and purchase? Is the origination-system rollout a dependency?
7. What did the earlier test prove or fail to prove? Can we evaluate the same difficult examples against agreed expected outputs?

## How to position Reducto

Use the simple Atlas extraction handoff for current preparation. Verify real samples and desired fields before an evaluation. Production integration and the broader classification request remain to be qualified separately. [Atlas guide](https://app.notion.com/p/3ab4a78a1c8780a383aaf889fd181b65) · [Extraction](https://docs.reducto.ai/extract/overview)

Backend SDK support does not establish guided mobile capture. Document extraction does not establish fraud authentication. Those two requirements need an explicit SE review.

For relevant examples, the internal customer sheet supports Greenlite/Bretton for varied KYC/financial-crime inputs and Basis for tax/financial records. Use the document similarities without claiming they validate Regional’s fraud use case. [Internal sheet](https://docs.google.com/spreadsheets/d/1bjMuf_xCi4sFBL_T1aTYECqlYCsX93arnh8-dHOVbWM/edit)

## Added by the updated dossier skill

Use the hypotheses as prompts, not claims about Prabhash's scorecard. His six likely outcomes are application completion, decision turnaround, manual-review rate, document resubmission, processing cost per completed application and approved-to-funded conversion. Ask which two or three he actually owns and how they are measured today. [Full contact KPI tables](dossier/dossier.md)

Ask whether this needs to run inside their lending application (API) or whether an operations team needs a workspace for cross-document checks and cited exception review (Atlas). Both require representative documents; neither establishes mobile camera capture or fraud authentication. Atlas retention and broader embedded-review availability need separate validation.

Possible introductions to validate: Dave Cinti (digital originations product), Sundhar Venkataraman (software engineering), Prasanna Vasudevan (data engineering) and Eric Bowers (operations), all from provider title data. Canini starts November 2; ask who owns risk criteria during the transition. Harpreet Rana is a possible economic stakeholder, not an established budget approver. No outreach has been sent.

## Desired close

Agree one workflow, two or three document classes, representative samples, exact output fields, a customer technical owner and an evaluation review date. Measure field correctness, routing errors, reviewer effort, latency and cost; keep fraud/capture criteria separate. These are proposed outcomes, not existing commitments.

After the call, add the actual evidence and decisions to [CURRENT](../CURRENT.md), [TIMELINE](../TIMELINE.md) and [NEXT-STEPS](../NEXT-STEPS.md).
