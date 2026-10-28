# AmeriHealth opportunity context

As of September 24, 2026. This project is dedicated to Reducto's opportunity with AmeriHealth. Internal working context; facts below are drawn from connected meeting, email and calendar records.

## Current read

**Early technical discovery; a sample evaluation is proposed but not yet evidenced as started.** Lin delivers AI solutions for multiple teams and is evaluating document processing tools. Azure Document Intelligence is the incumbent. The clearest opening is handwritten and messy PDF content, where reported accuracy varies from roughly 85% to 95%; Lin wants over 95%, with accuracy first and cost second. Both RAG ingestion and structured field extraction are relevant. [S1]

The next advance is to get suitable public or approved sample documents, compare outputs against Lin's current pipeline, and involve the director who must weigh in on document sharing. There is no evidenced purchase commitment, approved budget, economic buyer, implementation deadline, or agreed evaluation plan. This is an assessment of the available records, not a verified CRM stage.

**Account identity:** James's internal email calls the account **AmeriHealth Caritas**; the meeting and calendar say **AmeriHealth**. Use AmeriHealth as the project shorthand, retain Caritas as an account alias, and confirm the exact business/legal entity and Lin's corporate address. Do not assume other AmeriHealth entities are the same opportunity. [S2, S3]

## People

| Person | Evidenced role in this opportunity | Contact / next clarification |
| --- | --- | --- |
| Liu Lin, addressed as “Lin” | Technical evaluator; says they deliver AI solutions across different teams. Formal title and purchasing authority unverified. | luckyliulin2022@gmail.com; obtain corporate email and exact title. |
| Lin's director, unnamed | Lin will consult this person before sharing documents and moving the conversation forward. Not yet established as budget owner. | Name, role, priorities and willingness to join a follow-up unknown. |
| Vinnie Vaswani | Reducto discovery/demo lead; owner of benchmark and follow-up actions in Circleback. | vinnie@reducto.ai |
| James Gashi | Reducto outbound source and calendar organizer. | james@reducto.ai |

Calendar lists James, Lin and Vinnie as accepted. The transcript records Lin and Vinnie speaking; an invitation or attendee list alone does not establish James's attendance. [S1, S3]

## Business and technical context

- **Current stack:** Azure Document Intelligence for OCR/document processing. Full architecture, downstream platforms and other tested vendors were not named. [S1, 03:07]
- **Inputs:** PDFs from different years, tables, images and handwritten content; Lin recognized medical-record examples as similar to their documents. Different business units have different templates and standards across more than ten lines of business. [S1, 02:17–05:54; 13:46]
- **Outputs:** Some use cases feed RAG; others extract particular information into tables. [S1, 12:32]
- **Pain:** Clean documents perform better; handwriting is the concrete short-term problem. The share of incoming documents affected by handwriting was asked but not quantified. [S1, 04:07–05:54; 22:29]
- **Accuracy:** Lin described approximately 85% on some data and 95% on other data, targeting over 95%. The measurement unit, labeled dataset, acceptable error types and formal acceptance threshold remain undefined. [S1, 14:41–16:30]
- **Trust concern:** Lin tested an unnamed alternative on public documents and saw fabricated information appear among otherwise correct content. This is a buyer-stated concern, not evidence that Azure caused those hallucinations. [S1, 23:32–25:18]
- **Urgency:** The notes describe an active project that is not an emergency. The opening transcript is imperfect; no firm business deadline, compelling event or quantified impact was established. [S1]
- **Business value hypothesis:** Better extraction could reduce correction work and improve reliability of downstream AI and structured-data workflows. Manual effort, operating cost and error consequences have not been quantified; treat these as discovery topics.

## What was shown and discussed

Vinnie demonstrated Reducto Studio with medical forms containing handwritten wound information, dimensions, codes and checkboxes, plus an old scanned cemetery certificate. These were Reducto demonstration examples, **not an evaluation on AmeriHealth data**. [S1]

Vinnie showed model confidence scores and discussed a micro1 extraction benchmark. These are seller-presented evidence, not measured AmeriHealth accuracy. The Circleback summary includes detailed benchmark figures not spoken in the retrieved transcript; they may have come from screen content. During follow-up drafting on September 24, the [published micro1 report](https://www.micro1.ai/benchmark/long-extraction) was located: it discloses that Reducto commissioned the benchmark and authored parts of the methodology, while micro1 sourced documents, verified ground truth and published the results. Do not describe it as wholly independent of Reducto. Sending it to Lin remains a pending Circleback action. [S1]

**Pricing discussed September 22:** $0.01 per page to parse and $0.02 per page to extract, with volume discounts discussed but not specified. This is a record of the conversation, not a current validated quote. Whether charges combine for the proposed workflow, applicable tiers and commercial terms remain open. Lin did not recall Azure's current unit cost and said they would check. [S1, 21:31–22:28]

**Volume requires confirmation:** Circleback's summary says more than 1M documents/month. In the transcript, Lin says “that's a lot,” and the “more than ... a million documents a month? Yeah” exchange is captured under Vinnie's speaker label. Treat 1M+ as tentative, not an independently quantified buyer commitment. Confirm documents versus pages, average pages/document, affected use-case volume and volume available to Reducto before sizing revenue. [S1, 22:02–22:28]

## Chronology

| Date (Eastern) | Event | Meaning |
| --- | --- | --- |
| September 18 | James's SDR readout names AmeriHealth Caritas, booked by phone following LinkedIn outreach, using a personal email. It says the meeting was planned for Monday. | Outbound origin. The email does not name the prospect; linkage to this call is inferred from account, James and personal-email details. [S2] |
| September 21 | James sent the invitation for Tuesday, September 22, 2:00–2:30 p.m. | This invitation and the actual call supersede the earlier Monday expectation; a reschedule explanation was not found. [S3] |
| September 22 | Discovery/demo; recording duration about 28 minutes. Lin discussed accuracy, cost, document-sharing constraints and testing other tools. | Initial discovery completed; buyer-specific test not yet run. [S1] |
| September 24 | Context review across available connectors. Circleback actions still pending; no later matching buyer correspondence or additional meeting found. | Follow-up execution remains unverified. [S4] |
| September 29–October 6 | Implied window from “in a week or two” after September 22. | Proposed follow-up window only; not a booked appointment or firm deadline. [S1] |

## Commitments and recommended next moves

The first four actions below are from Circleback. “Pending” reflects its status on September 24 and does not prove no work happened outside the searched records.

| Action | Owner | Status / dependency |
| --- | --- | --- |
| Send the micro1 benchmark report | Vinnie | Pending; verify original report/link before sending. No matching sent follow-up found. |
| Arrange follow-up in one to two weeks | Vinnie | Pending; suggested window September 29–October 6. No matching next event found. |
| Discuss document sharing and the product with director | Lin | Pending; director identity and feedback unknown. |
| Share suitable sample documents | Lin | Pending and conditional on approval. Real documents include provider-contract material; NDA/redaction was discussed, not accepted. Public examples were explicitly offered as an alternative at the end. |
| Build example Studio pipelines and review against current results | Vinnie | Offered, contingent on receiving suitable samples. Not evidenced as begun. |

Recommended sequence, not additional buyer commitments:

1. Follow up on the promised benchmark and ask for the director's feedback. Confirm the business entity and corporate contact details.
2. Agree on one representative handwriting-heavy workflow and suitable public, redacted or otherwise approved samples.
3. Define ground truth and score field accuracy, missing fields and fabricated fields separately against Azure. Confirm the buyer's meaning of “over 95%.”
4. Clarify the director's role, project deadline, operational impact, volume in pages and current fully loaded processing cost.
5. Book a results review with Lin and, if appropriate, the director; agree what result would justify a broader evaluation.

## Qualification gaps

- **Sponsor and buying process:** Lin is engaged technically; champion strength, economic buyer, procurement path and decision process are unknown.
- **Success criteria:** Accuracy target is directional; sample set, critical fields, evaluation owner and pass/fail criteria are not agreed.
- **Commercial fit:** Volume, pages/document, addressable workload, budget, incumbent cost and discount terms need validation.
- **Timing and impact:** No quantified rework, error cost or deadline established.
- **Access to evidence:** Document sharing needs director input; no sample receipt found. Lin specifically mentioned provider contracts.
- **Competition:** Azure is incumbent; additional tested tools are unnamed.
- **Deployment requirements:** Hosting, integration and data-handling requirements have not been discovered.

## Source index and coverage

- **S1 — September 22 Circleback notes and full transcript:** meeting ID `vlI9Dbcl47qeiDQsF45Ce`. [Notes email](https://mail.google.com/mail/u/?authuser=vinnie%40reducto.ai#all/1a0ca6a20394bd19). Local preserved notes and timestamped transcript: [meeting source](sources/2026-09-22-circleback.md).
- **S2 — September 18 James SDR readout:** [email thread](https://mail.google.com/mail/u/?authuser=vinnie%40reducto.ai#all/1a0b67028366da51). Relevant excerpt saved in [email and calendar evidence](sources/email-calendar-and-coverage.md).
- **S3 — September 22 calendar event and September 21 invitation:** [calendar event](https://www.google.com/calendar/event?eid=MDUzMWIwaHRmdGZiYmxiOGpncDYwYnRmM3MgdmlubmllQHJlZHVjdG8uYWk), [invitation email](https://mail.google.com/mail/u/?authuser=vinnie%40reducto.ai#all/1a0c54f55f23630e).
- **S4 — September 24 search coverage:** Gmail searched without a date restriction using AmeriHealth, Ameri Health, Caritas, Lin's known email/name variants and relevant domains. Five matching messages in three threads were found. Primary calendar searched January 1, 2025 through January 1, 2027 using account and known-email variants; one event found. Two Circleback connections returned the same meeting; a third required reauthentication.
- **Granola unavailable:** Keyword search, natural-language query, date-range listing and account-info retrieval all returned internal errors. No Granola content was retrieved; this is a coverage gap, not a finding of no meetings. Retry after connector recovery and reconcile any additional notes.

This review covers Vinnie's connected Gmail and primary calendar, not James's separate mailbox, LinkedIn messages or a CRM. Absence from these searches does not establish absence elsewhere. No outreach was sent and no calendar events were created.

## Follow-up draft — September 24, 2026

At Vinnie's request, saved an unsent Gmail draft to Liu Lin <luckyliulin2022@gmail.com>, subject “AmeriHealth follow-up: handwriting accuracy and sample testing.” It includes the micro1 report link, requests public examples or redacted documents approved for sharing after director consultation, offers a Studio comparison with Azure, and proposes reconnecting next week or the following week. It contains no benchmark performance claims or unconfirmed volume figures. Draft ID: `r-4783882605046553699`; message ID: `1a0d47f48d72722b`. Saving a draft does not complete the send-benchmark or schedule-follow-up actions. Gmail contact search was refreshed before drafting; no additional buyer correspondence was found.
