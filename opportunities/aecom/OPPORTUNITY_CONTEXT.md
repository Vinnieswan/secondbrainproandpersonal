# AECOM opportunity context

As of September 24, 2026 · Owner: Vinnie Vaswani · Seller: Reducto

## Current assessment

AECOM is an early discovery / technical-validation opportunity, sourced by James Gashi through personalized LinkedIn outreach. One discovery/demo call occurred September 22, 2026, 4:00–4:30 p.m. Eastern, with Payal Gupta, Vinnie Vaswani, and James. Payal owns two problems in AECOM's enterprise AI assistant: multilingual answer quality and financial-table understanding. She requested high-level architecture documentation for her architecture team and was open to supplying test documents. [S1–S5]

**The immediate opportunity is to prove that better document ingestion improves AECOM's downstream answers.** Payal explicitly pushed back on parsing as a sufficient success criterion. No AECOM-document benchmark, formal POC, budget, pricing, purchase timeline, or economic buyer was established in the reviewed sources. “Early technical validation” is our assessment, not a verified CRM stage.

## Buyer, stakeholders, and contact history

| Person/group | Known role in opportunity | Evidence / limitation |
| --- | --- | --- |
| Payal Gupta | AECOM product manager; owns both problems and gathers user feedback | Self-described PM; explicit problem ownership at 09:56–10:22 in transcript. Potential champion, not yet a qualified champion or economic buyer. |
| Architecture team | Reviews architecture and possible fit | Payal requested documentation for them; names and authority unknown. |
| Financial data team | Needs correct numeric answers from document tables | Buyer-described downstream users; no direct engagement found. |
| Spanish/French internal users | Users of the enterprise assistant | Feedback through thumbs-down/support and PM interviews. |
| Payal's manager | Interested in business value from workflow automation | Mentioned, unnamed; approval/budget authority unknown. |
| Vinnie Vaswani | Reducto discovery/demo lead and follow-up owner | Circleback assigns three pending actions to Vinnie. |
| James Gashi | Reducto opportunity source and meeting organizer | September 18 SDR readout says AECOM was booked through LinkedIn based on multilingual interest. |

Corporate email: **payal.gupta@aecom.com**, in the original September 15 invitation. The current calendar guest and both meeting tools identify **ppayalg@gmail.com**. Search both addresses when refreshing context. The invitation and live calendar differ; neither proves a preferred follow-up address. [S2–S5]

## Business use case and existing stack

AECOM already has an enterprise data platform and internal RAG assistant for finding information across fragmented systems. Payal described applications connecting with SharePoint, Salesforce, and Oracle, with this discussion focused on unstructured SharePoint documents, including **PDFs and Excel files**. There are **100+ stakeholders maintaining their own SharePoint sites, of which a few have been integrated**. Do not repeat the AI-summary claim that all 100+ sites are already ingested. No page/document volume is known. [S1, 02:29]

The environment is hybrid cloud: Azure Semantic Kernel / Azure Foundry and AWS Bedrock; Granola additionally records LangChain. The AWS flow stores documents in S3 bronze/silver/gold layers, does chunking/embedding, and uses Bedrock agents downstream. Payal confirmed LLM-based document processing rather than a named dedicated OCR vendor, but said she could not explain detailed architecture. Exact models, parsing components, embeddings, vector store, and layer responsibilities require an architect. [S1, 04:05–05:59; S2]

AECOM's relatively new AI team is small. Payal described a preference for practical automation and outsourced expertise while keeping IT investment limited. She cited a separate, prior proposal-report automation that reduced work from **10 days to 3 hours**. That is evidence of the kind of business value AECOM favors, **not Reducto ROI**. A Texas data-science-focused company investment was mentioned without a name or verified transaction details. [S1, 24:12–27:18]

## Confirmed problems and qualification cautions

| Use case | What the buyer described | What must be proved |
| --- | --- | --- |
| Multilingual RAG | English user confidence around 90–92%; Spanish feedback around 60%. Spanish and French are supported, but users dislike answer quality/naturalness. | Better end-user answers on their documents and questions. The percentages are reported user-feedback estimates, not a controlled extraction benchmark; no separate French score was given. |
| Financial tables | Some tables appear as images; row/column relationships are not producing the exact figures financial users need, such as losses for a period. | Correct table structure, periods, units, and values, then correct answers to finance users' questions. |

At **10:59**, Payal corrected the proposed definition of success: “Not just parse. I'm actually looking for the response quality as well.” Her engineers already parse documents; the gap is downstream response quality. [S1]

**Ingestion as the cause of the multilingual issue is a Reducto hypothesis, not an established buyer diagnosis.** Retrieval, chunking, generation, translation, and response style could also contribute. Table extraction is the more directly evidenced ingestion problem. Positioning tables as the initial measurable test is a recommendation, not a buyer-agreed priority; Payal said both problems matter.

## What was demonstrated

Vinnie demonstrated Reducto Studio on Spanish, Chinese, and German examples, plus a financial table, and positioned Reducto as an ingestion layer feeding structured output to existing RAG/agent systems. Discussion covered R1, zero-shot multilingual parsing, table structure, structured JSON, and confidence scores. [S1–S2]

These were Reducto demo documents. The displayed 1.0 confidence score is not measured AECOM accuracy. French was discussed as a requirement but no French demo was recorded. No customer-data validation or production result was found.

## Timeline and commitments

September 24 follow-up: At Vinnie's request, an unsent Gmail draft was created for **payal.gupta@aecom.com**, subject **AECOM / Reducto — sample documents and next steps**. It includes verified Reducto document-processing and deployment-architecture links, requests sample documents plus user questions/expected answers, and proposes a 30-minute review next week. Draft ID: `r-2628110910554441526`; message ID: `1a0d462ee9660e43`. This is a prepared draft, not evidence that documentation was delivered or a meeting booked.

| Date | Event / evidence |
| --- | --- |
| September 15 | James sent the September 22 invitation to Vinnie and Payal's corporate address. [S4] |
| September 18 | James's SDR readout recorded LinkedIn sourcing and interest in multilingual handling. [S3] |
| September 22 | Discovery/demo; buyer pains, architecture-documentation request, possible test documents, and next-week reconvening discussed. [S1–S2, S5] |
| September 24 | Context established from available tools. Four Circleback action items remain PENDING; no later completion evidence found. |

| Owner | Recorded action | Timing / verified status |
| --- | --- | --- |
| Vinnie | Send high-level Reducto architecture/documentation | Before architecture review / next call; PENDING in Circleback; no sent email found. |
| Payal | Share representative test documents, including hard cases | Before Studio testing; PENDING in Circleback; receipt not found. Transcript shows openness, not a firm delivery date. |
| Vinnie | Build/run Studio pipelines on those documents | Depends on document receipt; PENDING; no result found. |
| Vinnie | Arrange follow-up with Payal | “Next week” from September 22 implies week of September 28; PENDING; no booking found. |

Circleback/Granola summaries describe next-week reconvening as agreed. The transcript shows a proposed next step as the call ended, with no date/time accepted. Treat it as intended follow-up, not a confirmed appointment. Calendar search found only the September 22 AECOM call. [S1–S2, S5–S6]

## Recommended next move

1. Close the documentation loop with Payal and identify the architecture reviewer.
2. Request a small representative sample of Spanish/French documents and difficult financial tables **with actual user questions, current answers, and expected answers**.
3. Agree on an evaluation that compares current versus Reducto-assisted ingestion while keeping downstream components consistent where feasible. Check both extraction and end-to-end answer quality; use native-language reviewers for naturalness.
4. Arrange a results review with Payal and an architect; bring a finance user if table correctness is the first test.
5. Establish business impact, monthly/backlog page volume, language mix, supported file formats, integration/deployment requirements, budget ownership, procurement/security steps, and purchase timing.

These are recommended actions, not additional buyer commitments. No messages were sent or calendar events created as part of this context exercise.

## Open qualification gaps / risks

- **Technical fit:** No proof that ingestion causes the multilingual issue; passing a parse demo alone will not meet Payal's stated need.
- **Buying path:** Economic buyer, budget, sponsor strength, procurement, security, and decision process are unknown. Architecture review is a requested next step, not proven approval.
- **Urgency and value:** No deadline, cost of current failures, user counts, or quantified benefit for these two use cases. Limited IT investment may favor buying expertise but also constrain spend.
- **Evaluation scope:** No agreed sample set, baseline methodology, success thresholds, owner on the technical team, or completion date.
- **Commercials:** No price, ARR estimate, page commitment, contract, or close date found. Do not infer deal size from AECOM's size.
- **Momentum:** Samples, documentation, and follow-up remain unverified; do not label the deal stalled after only two days.

## Sources and search coverage

- **S1 — Circleback, September 22 discovery/demo:** meeting ID `iQqvbig73tl5xZ5fOczcc`. Full transcript and structured notes/actions read. [Circleback notes email](https://mail.google.com/mail/u/?authuser=vinnie%40reducto.ai#all/1a0cad3ef6b63c37). Timestamped transcript and notes saved in [source evidence](sources/2026-09-22-meeting-evidence.md).
- **S2 — Granola, same September 22 call:** [Web notes](https://notes.granola.ai/d/42e9749e-a27a-460e-8e83-f111616421b1), [meeting citation returned by Granola](granola://meeting/42e9749e-a27a-460e-8e83-f111616421b1). Full-history query and detailed meeting read. This is the same call as S1, not a second customer interaction.
- **S3 — September 18 SDR readout:** [James SDR Readout — Week of Sept. 14th](https://mail.google.com/mail/u/?authuser=vinnie%40reducto.ai#all/1a0b67028366da51). AECOM sourcing paragraph read in full; September 19 replies add no buyer commitments.
- **S4 — September 15 invitation:** [Original invitation](https://mail.google.com/mail/u/?authuser=vinnie%40reducto.ai#all/1a0a5f3cc496161c).
- **S5 — Google Calendar:** [September 22 event](https://www.google.com/calendar/event?eid=NG8yc3VmdWRibW90dnYwZG1lcnZvM2J1amsgdmlubmllQHJlZHVjdG8uYWk). Full event read; title, organizer, attendees, and time verified.
- **S6 — Search coverage, September 24:** Gmail “AECOM” returned five messages in three threads; domain/address/Payal search found no additional AECOM thread. Unrelated Payal/Kroll hits excluded. Calendar “AECOM” search January 2024–January 2027 returned one event; “payal” search in 2026 returned none. All 48 primary-calendar events September 24–October 9 were scanned for AECOM/Payal references, with no match and no next page. This does not establish absence from other people's calendars or differently titled events.
- Two Circleback connections returned the same meeting; a third requires reauthentication. An aecom.com attendee-domain search returned none because the recorded guest used a personal address. Circleback email search was unavailable because email is not connected there; Gmail provided email coverage.
- Granola reported one directly related meeting in accessible full history. No LinkedIn messages, CRM, other people's inboxes, public-company research, or shared-calendar inventory were reviewed.

When sources conflict, prefer the buyer's explicit transcript statements and record the discrepancy. Search results establish only what was visible to the connected account as of the refresh date.
