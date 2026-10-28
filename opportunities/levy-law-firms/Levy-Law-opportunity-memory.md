# Levy & Associates — Opportunity Memory

Last consolidated: 2026-08-27 (America/Chicago)

## Executive snapshot

Levy & Associates is a high-volume collections-litigation firm evaluating Reducto first as the PII-identification layer inside its existing automated redaction engine, with a larger phase-two opportunity to replace Nanonets for document classification, extraction, file matching, and workflow automation.

The deal has moved from discovery into technical/business validation. Attio's opportunity record shows **$50,000**, **Most Likely**, stage **3. Technical & Business Validation**, annual term, and a **2026-09-25** close date. The technical POC is promising: Thomas reported the first four documents “worked perfectly,” then expanded testing to roughly 75 documents. The buying question has shifted from “does it work?” to “can it run economically and predictably at production volume?”

The latest pre-call volume estimate is **~5,000 documents/month × ~15 pages = ~75,000 pages/month**. Thomas's main concern is paying for Deep Extract on pages that contain no PII. He wants to know whether Reducto can cheaply flag likely-PII pages first and run Deep Extract only on those pages. A testing-results and next-steps call was scheduled for **2026-08-27, 8:00–8:30 AM CT**, with Thomas, Nabyl, Vinnie, and Joseph all accepted. No post-call notes were available when this memory was consolidated.

## Account and stakeholders

- **Thomas Michael** — President/founder; primary champion, economic buyer, technical decision-maker, and hands-on builder. Lawyer with a software/product background. Strong intent and unusually direct engagement. Email: thomas.michael@levylawfirms.com.
- **Nabyl Bennouri** — Rosewood Advisors; implementation/engineering partner. Expected to review or help replace Levy's PII-identification function and support API integration. Email: nabyl@rosewood-advisors.com.
- **Vinnie Vaswani** — Reducto account owner / AE.
- **Joseph Hartono** — Reducto solutions engineer; owns pipeline configuration, provisioning, latency/capacity guidance, and technical design.
- **Mark Terwilliger** — handled signed NDA/no-train follow-through internally.

Company/account identifiers:

- Company: Levy & Associates; domain `levylawfirms.com`; Columbus, Ohio.
- Attio company record: `ba5102f8-76e6-4312-93a5-ddc3dfd50aac`
- Attio account record: `302b49bc-2ca1-4837-9417-752e44f56321`
- Attio opportunity record: `c6265a01-695a-4806-aca1-095547ed1bb6`
- Attio deal record: `f24f2aa6-29ff-4bdb-b44f-3d3a59078a65`
- Reducto org: `15c01bdd-ef24-44bc-b82c-427929d82f48`

## Business problem and current stack

The firm's operation is document-driven: scanned mail, court emails, Zendesk tickets, statements, contracts, notices, and other PDFs feed litigation workflows.

Current stack:

- **Redaction:** custom engine built with Tesseract + AWS Textract + regex. It finds text and bounding boxes, then draws redaction boxes in Levy's own application.
- **Classification/extraction:** Nanonets, used for roughly two years, costing about **$25K/year**, plus separate Textract costs.
- **Quality control:** reviewers in India manually inspect essentially 100% of outputs because confidence is not high enough to automate straight-through processing.

Primary pain:

- Textract loses table/layout structure, so it may find the right value but attach the wrong bounding box.
- Regex over-redacts institutional contact details because it cannot distinguish a consumer's phone/email from a creditor or help-line number.
- Classification/extraction is not reliable enough to remove human review or consistently match inbound documents to the correct internal file.
- Speed of the legacy redaction batch is no longer the main problem; precision, review load, and scalable economics are.

## Phase-one use case: PII redaction

Reducto replaces only the PII-identification layer. Levy retains its own application/UI and box-drawing logic.

Exact redaction rules:

1. Unredacted account or loan numbers.
2. Unredacted Social Security numbers.
3. A person's date of birth, not arbitrary dates.
4. Personal email addresses, not institutional/support addresses.
5. Personal phone numbers, not institutional/support numbers.

Important exclusions and output requirements:

- Keep names.
- Leave already masked values alone (for example, only the last four digits visible).
- Return every instance as an array with bounding boxes.
- VINs were mentioned as a possible future addition, not current scope.
- Levy's app performs the final redaction; Reducto supplies structured values and coordinates.

Current integration path:

1. Upload document and receive URL.
2. Parse the document and receive a job ID.
3. Extract the defined PII fields and bounding boxes.
4. Levy maps the JSON into `levyDocumentUtilities` and draws boxes in its redactor app.

For production batches, internal guidance favors async submission plus webhooks rather than holding synchronous pipeline connections open.

## POC evidence and success criteria

Original validation plan:

- Spot-check roughly 20 difficult documents.
- Run a defined live batch of a few hundred files.
- Measure failures using Levy's existing human-review rejection mechanism.
- If redaction is materially better than the current stack, Thomas intends to sign.

Evidence to date:

- Aug. 12 live demo on Levy documents correctly identified unredacted account numbers, names, and phone numbers; prompt refinement immediately stopped over-redaction of institutional phone numbers.
- Aug. 24 first four API-driven documents “worked perfectly.”
- Testing then expanded to a 15-document batch and approximately 75 documents total.
- Internal log review found 86 Levy pipeline runs with zero failures, zero 429s, and negligible queue wait; the observed ~74-second job was extraction-bound, not throttled.

Remaining validation questions:

- Accuracy/rejection rate across a representative production-sized batch.
- Average credit consumption per page and per document under the final configuration.
- Cycle time distribution for 1–5, 5–10, and 10–15 page documents with Levy's actual schema.
- Whether a high-recall, lower-cost first pass can safely filter no-PII pages before Deep Extract.

## Scale, latency, and capacity

Latest customer architecture:

- Redaction batches can contain hundreds of documents.
- Production uses 10 concurrent workers.
- Each document is processed synchronously inside a worker, so Thomas cares about per-document cycle time and aggregate batch completion—not interactive latency.

Internal/communicated guidance:

- API edge limit: roughly 1,000 submissions/second.
- Parallel processing capacity: roughly 3,500 pages at once initially, with earned capacity growth.
- Excess parallel work queues rather than failing with 429s; 10 workers are well within capacity.
- Expected Deep Extract turnaround for this schema: roughly **60–90 seconds for 1–10 pages** and **90–150 seconds for 10–15 pages**.
- Growth is sublinear, not exponential; in a comparable fixed configuration, ~15 pages ran about 1.5× a one-page document.
- Schema complexity and the number of values/citations drive latency more than page count. Agentic verification that values are not already blacked out adds cost and time.
- The batch parse endpoint trades time for cost and can take up to 12 hours; it is not the recommended path for time-sensitive redaction. Async jobs + webhooks are the preferred production pattern.

## Commercial picture

- Attio opportunity: **$50,000**, Most Likely, Technical & Business Validation, annual term, close date 2026-09-25.
- Initial commercial framing: **$25,000 annual platform fee** plus usage credits; zero data retention included.
- Thomas is comfortable with the general pricing structure but asked for **quarterly payments on an annual commitment**, especially in year one, to bridge the transition away from Nanonets.
- Current Nanonets spend is approximately **$25K/year**, plus Textract.
- Slack and meeting notes refer to Deep Extract at **4 credits**, but the exact all-in charge per page and any pricing change still need confirmation.
- Thomas reported ~2,500 credits for ~75 test documents (~35 credits/document). Attio separately shows 531 pages and 1,752 credits in the last 30 days (~3.3 credits/page). These snapshots may cover different windows/configurations and should not be treated as a final quote.
- Earlier meeting arithmetic around dollar-per-credit and monthly usage does not reconcile cleanly. Use the approved pricing calculator/rate card before quoting a monthly or annual usage number.

## Security and procurement

- NDA fully signed on 2026-08-07; this unlocked unredacted client samples.
- Zero data retention/no-training handling was requested and discussed.
- Thomas asked for SOC 2 and other relevant compliance evidence before putting client data into production.
- The open commercial term is quarterly billing on an annual agreement.

## Opportunity health

**Strengths**

- Strong technical/economic champion with authority and hands-on urgency.
- Clear, measurable pain tied to manual review, redaction accuracy, and production throughput.
- First POC result was explicitly successful.
- Low integration friction: Thomas expects the API wiring to be straightforward and already has downstream redaction code.
- Natural expansion into Nanonets replacement and broader document automation.

**Risks**

- The main blocker is now unit economics, especially paying Deep Extract rates on no-PII pages.
- Small-sample success is not yet a production rejection-rate result.
- Cycle time is acceptable only if the full batch completes predictably with 10 workers.
- Pricing messages are inconsistent across meetings, test usage, and CRM snapshots.
- Attio's legacy deal object is stale at `$0 / Freemium`, while the opportunity object correctly shows `$50K / Technical & Business Validation`.
- Phase two could distract from closing phase one; keep Nanonets replacement positioned as expansion, not a prerequisite.

Overall assessment: **positive, technically validated but commercially gated**. The deal is more likely to be won by solving the cost architecture transparently than by doing another generic product demo.

## Recommended next move

Use the Aug. 27 call (or immediate follow-up) to agree on a short, quantified production-economics test:

1. Pull the exact test cohort: document count, page count, pages containing PII, final credits, per-document cycle time, and rejection results.
2. Benchmark three configurations on the same representative sample:
   - current Deep Extract configuration;
   - a tuned configuration with only required fields/citations;
   - a two-stage, high-recall page gate followed by Deep Extract only on flagged pages.
3. Require the page gate to optimize for recall, not precision; a missed PII page is worse than an unnecessary Deep Extract call.
4. Return a one-page business case with cost/document, cost/month at 75K pages, expected batch completion, and comparison with Nanonets + Textract + human review.
5. Confirm quarterly billing, annual commitment, final Deep Extract credit rate, security docs, and the path to a September 25 signature.
6. Update Attio so the deal/opportunity records agree on value, stage, forecast, and current blocker.

Suggested close-plan language: “Accuracy has cleared the first bar. The remaining decision is the lowest-cost production design that preserves recall. Let’s use your own 75-document batch to agree on cost per document and batch cycle time, then convert that into the annual order form.”

## Timeline

- **2026-07-18** — inbound/form activity and first account interaction captured in Attio.
- **2026-07-31** — discovery: 10K docs / 40–50K pages per month initially estimated; PII redaction plus classification/extraction identified; rough commercial framing discussed.
- **2026-08-06** — scoping: redaction narrowed as phase one; NDA/security required before sample sharing; Nabyl/Joseph integration path defined.
- **2026-08-07** — NDA fully signed.
- **2026-08-10** — Thomas confirms NDA and sample docs are in place and asks to schedule next steps.
- **2026-08-12** — live pipeline demo; exact redaction rules confirmed; Thomas creates account; quarterly-payment request raised; phase-two Nanonets replacement deferred.
- **2026-08-14** — Nabyl access added; account/config provisioning issues addressed.
- **2026-08-17–18** — configs delayed for accuracy tuning; pipeline shared on Aug. 18.
- **2026-08-21** — API key/access issue resolved; Joseph sends integration starter ZIP.
- **2026-08-24** — four-document test works perfectly; Thomas starts larger batch and asks about scalability, throttling, and cycle time.
- **2026-08-25** — roughly 75 docs / 2,500 credits reported; Aug. 27 testing-results call booked.
- **2026-08-26** — technical capacity/latency guidance sent; Thomas updates volume to 5K docs / 75K pages monthly and makes per-page cost the primary concern; asks about filtering likely-PII pages before Deep Extract.
- **2026-08-27** — 8:00 AM CT testing-results/next-steps call scheduled with all four key participants accepted; outcome not yet captured in connected meeting notes.

## Source map

- Granola meetings: `39ddf755-825b-47c1-beb5-db746650f953`, `ba0b0759-4a15-4911-8411-07e3de81e24e`, `d90e05f0-1d00-4de1-bb0b-af59b812c683`
- Circleback meetings: `8NFFBCzONJJ73PZVfpQc3`, `uR3OFbCejbcnJJNn7HEYu`, `54pJeLYzuB5BTSWNPKtlN`
- Gmail opportunity thread: [next steps](https://mail.google.com/mail/#all/19fedb9f9863d9d3)
- Gmail signed NDA: [Fully signed — Levy & Associates LLC](https://mail.google.com/mail/#all/19fde41a4ef62b39)
- Slack SE scoping thread: [LevyLaw solutions request](https://reductoai.slack.com/archives/C0ANVJKFVF0/p1785945148104649)
- Slack production diagnostics: [Levy scalability and latency thread](https://reductoai.slack.com/archives/C09UM59D9DY/p1787618833140099)
- Slack latest daily context: [Aug. 27 plan](https://reductoai.slack.com/archives/C0BDD08CXJS/p1787834542634929)
- Calendar event: Circleback event `12094a11-0d83-4c6a-b6a1-1873383e64ca`

## Refresh triggers

Refresh this memory after any of the following:

- Aug. 27 call notes become available.
- Pricing/credit rate is confirmed.
- Two-stage page filtering is benchmarked.
- A representative rejection-rate result is available.
- Quarterly billing is approved or rejected.
- Attio stage/value/forecast changes.
