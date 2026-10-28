# Chat with Reducto (ggalley@ascentfunding.com) — meeting notes

Provider: Circleback. Meeting ID: `ONpuPDlFAlTfRxMzqr9P9`. Meeting: 2026-08-12T17:01:30.233Z. Recovered: 2026-10-28T15:10:39Z.

These are AI-generated meeting notes, not a full transcript. See the separately archived full available provider transcript. Provider action statuses may be stale; the historical source register reconciles some handoffs against later email.

#### Overview
* Ascent's underwriters manually review the majority of loan docs — the goal is to automate extraction and reduce or eliminate that manual review
* Reducto demoed parse, extract, and Atlas workflows against driver's licenses, pay stubs, and transcripts; Ascent is interested in the API-first path given their complex, bank-partner-specific loan origination logic
* Volume is roughly **40,000–50,000** docs/year; Chris wants to parse and extract ~**30,000** and parse-only the remaining ~**20,000**
* Rough pricing landed around **$25,000** platform fee/year plus per-credit usage — Landon estimated just under **$30,000** total annually at ~**40,000** docs
* Vinnie committed to sending a deck by end of day **August 12th**; Ascent will circle back on sharing sample hard docs for a tailored follow-up demo

#### Ascent's current doc review process
* Underwriters manually review the vast majority of incoming loan docs — only ~**15–20%** of applicants don't require doc collection
* The three main doc buckets are basic income docs (W-2s, bank statements — over half of volume), transcripts (a few thousand/year), and KYC docs (driver's licenses, passports)
* Most income docs and all driver's licenses come in as photos or photos converted to PDFs, not clean scans
* Chris thinks Ascent is only verifying a minimum threshold (e.g. borrower makes X) rather than capturing the full data available — employer name, actual income, and other fields aren't being pulled
* Seasonal volume is heavily skewed — roughly **70%** of annual work happens in August

#### Reducto parse & extract demo
* Vinnie walked through Studio as a visual layer on top of the API endpoints, showing parse and extract pipelines for a driver's license, pay stub, and a Chinese academic transcript
* Parse reads a document the way a human would — decomposing it into regions (title, key-value, table, figure) and routing each to a dedicated vision language model for that region type
* Extract uses a schema on top of parse output to pull only the fields that matter; schemas can be built via JSON upload, natural language, or auto-inferred from the document
* Tables are handled with a three-pass approach (rows, columns, merge cells) that keeps structure intact and outputs bounding boxes and confidence scores
* Reducto supports **100+** languages — the Chinese transcript demo showed subject names and grades extracted correctly with confidence scores
* Chris asked whether foreign-language docs could be flagged as such (e.g. "this document contains non-English characters") — Vinnie confirmed that's supported
* Confidence scores can gate automation — Chris noted a threshold like **90%** to auto-approve and flag below that for human review is exactly the kind of logic they'd want

#### Document integrity and fraud signals
* Ascent's underwriting team has manual rules around doc integrity — checking fonts on social security cards, flagging "picture of a picture" submissions — which Chris thinks may be excessive but acknowledges they have low fraud as a result
* Landon raised whether Reducto can surface metadata about what surrounds a document image — whether it's a screenshot vs. a photo, whether a hand or table is visible in the background — as a fraud signal
* Garrett explained the rationale: AI-generated or synthetic IDs typically appear as a clean image with no background, whereas a real photo usually has a surface or hand visible
* Vinnie said he'd follow up on this — he thinks it's doable but wants to confirm the right config rather than commit on the spot

#### API vs. end-to-end workflow
* Garrett's preference is to start with the API endpoints rather than Atlas, because Ascent's loan origination logic is complex — routing rules vary by bank partner and tasks are dynamically generated based on where a loan is headed
* Vinnie confirmed the API and Atlas are closely related and both paths are available

#### Atlas workflow demo
* Vinnie demoed Atlas using a financial statement spreading workflow — source docs feed into an extract step, ratios are calculated, and an if/else routing rule sends flagged cases for human review (e.g. revenue below **60%** of operating income, or missing key fields)
* Output is a populated spreadsheet with one row per borrower/entity, showing extracted financials with confidence indicators and citations back to the source doc
* Garrett asked whether the workflow is triggered via API — Vinnie confirmed docs can be fed in via file upload, Google Drive, S3/webhook, or email
* Customers who don't need the spreadsheet view can receive output via webhook directly to their database or dashboard

#### Pricing
* Reducto is usage-based, priced per credit: parse = **1** credit, extract = **2** credits, each credit = **$0.0175**
* At Ascent's estimated volume — **30,000** docs parsed and extracted (**3** credits each = **90,000** credits) plus **20,000** parse-only (**1** credit each = **20,000** credits) — total credits would be ~**110,000**
* Zero data retention (required given Ascent's business) qualifies for the Growth plan, which carries a **$25,000** annual platform fee
* Landon estimated total annual cost at just under **$30,000** based on ~**40,000** docs at **80,000** credits plus the platform fee

#### Next steps
* Vinnie committed to sending a deck to Garrett and Chris by end of day **August 12th** so Chris can pass it to the analyst building the business case
* Ascent will circle back on providing sample difficult docs for Reducto to build pipelines against and demo results
* Vinnie offered to give Ascent access to run those pipelines internally once they're ready
* Vinnie will follow up separately on the document background/metadata question for fraud detection

## Returned attendees

- Vinnie Vaswani <vinnie@reducto.ai>
- Garrett Galley <ggalley@ascentfunding.com>
- Landon Anderton <landerton@ascentfunding.com>
- Reducto
- Chris Boynton

## Returned action items (provider snapshot)

- 24287318: Send Reducto deck to Garrett — PENDING. Garrett requested a deck to pass to an analyst building the business case.
- 24287319: Follow up on document background/metadata detection for fraud use case — PENDING. Landon and Garrett asked about detecting document context/background metadata (e.g., screenshot vs. photo, what's in the background) for fraud detection purposes — Vinnie said he'd look into what configs are needed.
- 24287320: Send sample difficult documents to Vinnie for a tailored demo — PENDING. Vinnie offered to build sample pipelines using Ascent's hard/edge-case documents and let them run internally. Garrett said they'd circle back on this.
