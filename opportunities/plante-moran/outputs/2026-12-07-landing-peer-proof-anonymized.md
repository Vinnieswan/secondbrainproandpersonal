# Landing page: how peer tax firms use Reducto (anonymized)

Prepared Dec 7, 2026 at Vinnie's request, for the Plante Moran landing page. Fred asked for 4–5 peer tax-firm examples his tax team could check against their own setup. Source: the internal peer research in [2026-12-03-tax-peer-brief-for-fred.md](2026-12-03-tax-peer-brief-for-fred.md) and the [dossier](dossier/dossier.md).

What changed from the internal version, on purpose:
- Every company and person name is replaced with a description. The two largest firms are first.
- Removed: stage, ARR and contract values, Snowflake page telemetry, Salesforce fields, internal Slack notes, Gong labels and timestamps, shareability notes, competitor names inside quotes, and the runners-up list.
- Questions and comparison lines are written without anything Fred said on the Dec 3 call.
- The fifth example is public (LEA case study). It could be named; it is anonymized here because Vinnie asked for all names to be anonymized.

Quotes are verbatim from customer calls, with speaker names removed. The bracketed words are editorial.

---

## 1. A Big Four accounting firm: 2,500-page K-1 packets, yearly form changes and exception triage

**The friction.** About 15,000 private-client tax returns, with K-1 packets of up to 2,500 pages, and 33,000 mobility returns (450,000–600,000 documents a year), some in French, Korean and Japanese. Extraction logic has to be rebuilt each year when tax forms change, and human triage is slow when a reference document is missing or confidence is low.

**What they used before.** Azure Document Intelligence, plus an in-house LLM framework for ground truth and business rules.

**What they are testing Reducto for.** K-1 packets at full length, form changes handled without rework, and citations that let a reviewer check a low-confidence value quickly. No results are published yet.

**In their words:**
> "private, you know, taxes predominantly have the K ones and they can run into like 2,500 pages to be the complicated ones."

> "If there are tax forms changing next year, that's automatically taken care of. We don't have to like, you know, work our way backwards on that."

> "for exception cases, if you want to really quickly look at the citations... maybe the score is low, in which case a human in the loop wants to take a look at that."

**Question for your tax team:** When K-1 formats change for a new tax year, or a 500–2,500-page K-1 packet is missing a supporting document, does your team have to update prompts and rules, then search the packet by hand to find what's missing?

---

## 2. A top-10 US CPA firm: 90–100-page combined tax returns and dense financial tables

**The friction.** Trial balances, general ledgers, workpapers, and combined tax-return PDFs of 90–100+ pages processed as a single document. They needed reliable numbers and confidence scores for retrieval and audit review downstream.

**What they used before.** Azure Document Intelligence and Microsoft Content Understanding, inside an in-house pipeline that uses an LLM to build ground truth and judge results.

**What changed with Reducto.** In their own head-to-head test of schema extraction on complicated documents, Reducto did "much better" than Microsoft Content Understanding. Reducto now runs their classification and extraction workflows in production, and they are expanding toward millions of documents a year.

**In their words:**
> "we were trying to make a comparison of the two [Content Understanding and Reducto]... with respect to schema extraction... from all these complicated documents. And I found Reducto to be doing much better."

> "we'll also be having like really complicated combined tax forms, just in a single PDF itself like that might span across like, you know, 90 or 100 pages, just one single document."

**Question for your tax team:** When one PDF holds 90–100+ pages of combined returns and dense financial tables, does your pipeline keep the numbers accurate and the field-level confidence scores intact without splitting the file by hand?

---

## 3. An AI-native tax-planning platform: replacing frontier-LLM parsing, with a citation on every field

**The friction.** Parsing tax documents with frontier LLMs was expensive and slow. Their agent couldn't trace a value back to its place on the source page, and building a schema for every form didn't scale across thousands of tax forms and scanned or phone-photo uploads.

**What they used before.** Frontier LLMs (Claude Opus 4.8 and GPT-5.5) converting tax documents to Markdown, embedded in a vector database for an agent that fills tax worksheets.

**What changed with Reducto.** They replaced LLM parsing with Reducto Parse and schemaless bounding-box citations, and went to production on October 12, 2026. They report higher accuracy, a simpler solution, lower cost and much lower OpenAI spend.

**In their words:**
> "really the thing that is expensive and time consuming is parsing"

> "We want to be able to, to really trace each value. That data doesn't exist... And it wouldn't have a great way of describing where it came from."

> "We got the OpenAI spend down quite massively because of this added capability."

> "It seems the accuracy is higher, It's a more straightforward solution and the cost is lower."

> "So, we went to production today... the parsing is an improvement from what we had before."

**Question for your tax team:** When an agent pulls numbers from any tax form or a client's phone photo, with no schema built for that form, can a reviewer click straight to the exact value on the source page? And what does it cost to parse those pages with a general-purpose LLM?

**Versus general-purpose LLMs:** This is a direct replacement in production. Reducto returned word- and cell-level coordinates for every value at lower cost and higher reported accuracy, without spending LLM tokens on parsing or maintaining a schema per form.

---

## 4. An AI tax and accounting automation platform: handwritten scans and bounding boxes at tax-season volume

**The friction.** Two bottlenecks for their tax and accounting agents: difficult handwritten documents and complex government layouts such as K-1s, and drawing an accurate bounding box around each source value so a reviewer can verify it.

**What they tried.** They compared Reducto with other document parsers and an in-house bounding-box citation pipeline, and looked at fine-tuning open-source models.

**What changed with Reducto.** Reducto runs in production at tax-season volume. In their evaluation it beat a competing parser on difficult handwriting; that parser did better on long tables that run across pages without a repeated header.

**In their words:**
> "problem one is actually the OCR. Piece two is that we have to go back and draw bounding boxes around a bunch of the values to be like, this is where this number came from. And so the thing we were actually working is less on the OCR piece and more on getting the bounding box correct."

> "You guys were better at handwritten more difficult handwritten aspects And [the other parser] was better at long tables."

**Question for your tax team:** For scanned or handwritten client documents, and K-1 tables that run across pages without a repeated header, do reviewers have to search the PDF by hand to verify exceptions?

**Where we'd test first:** Multi-page tables without repeated headers. Score them on your own documents and expected answers rather than taking our word for it.

---

## 5. A wealth-management platform for RIAs: mixed tax, trust and brokerage packets with no schema rework

**The friction.** Thousands of mixed client packets (tax returns, trust and estate documents, brokerage statements, private-market documents) for RIA clients managing $10B+, handled by a three-person engineering team.

**What changed with Reducto.** In production in under a week, using Split, Extract and agent-in-the-loop review. Published results:
- 5 hours saved per client per month on document handling
- 50% less manual data entry
- 3x more documents processed from Q1 to Q3
- 65% quarter-over-quarter growth in document volume

**In their words** (published case study):
> "The split processing, agent-in-the-loop feature, and ongoing model improvements from Reducto expand our capabilities without forcing us to refactor our extraction schema."

**Question for your tax team:** When client tax and trust packets arrive as unsplit mixed PDFs and the formats keep changing, how much engineering time goes into maintaining splitting rules and rewriting extraction schemas?

**What it shows:** A small team running splitting, extraction and model upgrades as a managed service instead of maintaining its own splitting and schema code.
