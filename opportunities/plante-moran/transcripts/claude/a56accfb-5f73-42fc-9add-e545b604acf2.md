# Fred De Letter research brief

Claude chat `a56accfb-5f73-42fc-9add-e545b604acf2` (desktop `local_e0e80758-348c-4d5c-b5dd-c3f6eaa2180f`)
Account: `plante-moran` (assigned by account folder it worked in) · Started 2026-12-07 16:27 EST · Last message 2026-12-07 16:34 EST

**Coverage:** visible user messages and Claude replies only. Tool calls and their output, internal reasoning, system instructions, subagent work and injected reminders are left out; recognizable credentials are redacted, and colleagues' full names are replaced with their coaching codes. Files the chat created are in the account folder, not here.

---

## User — 2026-12-07 16:27 EST

<pasted_content id="11fa">
This is what Fred wanted. Anonymize all names. Place EY and Baker Tilly at the top so they appear as the first major names. He should infer by anonymizing the names. Remove the stage. I’ll use this on the landing page.
</pasted_content id="11fa">

1. Instead (formerly Corvee) — Replacing frontier-LLM parsing + adding schemaless field-level citations across thousands of tax forms

Friction point: Parsing tax documents with frontier LLMs was expensive and slow, their agent had no field-level bounding-box lineage back to source pages, and pre-building per-form schemas did not scale across thousands of tax forms and scanned/mobile-photo uploads.
Tried first: Frontier LLMs directly — Claude Opus 4.8 and GPT-5.5 parsing tax documents to Markdown, embedded into a vector DB for an agent populating tax worksheets.
What changed with Reducto: Replaced frontier-LLM parsing with Reducto Parse + Annotated Parse (schemaless bounding-box citations) and went live in production on Oct 12, 2026. Customer reported higher accuracy, lower cost, and massively lower OpenAI spend. Metric: no metric stated in calls (internal Snowflake billing telemetry shows 6.7M pages in the last 90 days; $265K Closed Won ARR).
Evidence (customer — Michael Bergman, across 3 calls):
Aug 6 Gong [09:28]: "really the thing that is expensive and time consuming is parsing" and [11:58–12:14]: "We want to be able to, to really trace each value. That data doesn't exist... And it wouldn't have a great way of describing where it came from."
Sep 24 Gong [00:20]: "We got the OpenAI spend down quite massively because of this added capability." and [02:53]: "It seems the accuracy is higher, It's a more straightforward solution and the cost is lower."
Oct 12 Gong [01:53]: "So, we went to production today... the parsing is an improvement from what we had before."
Stage: Production.
Shareability: Anonymized only (pending confirmation). Salesforce has CASE_STUDY_C = True and LOGO_RIGHTS_C = True, but no published case study or explicit reference approval was found in Gong/Slack/Notion.
Yes/no question for Fred's tax team: "When your agents pull numbers from arbitrary tax forms or client mobile scans without a pre-built per-form schema, can reviewers click straight to the exact value's bounding box on the source page — and what is your frontier-LLM token spend just to parse those pages?"
Why it beats frontier models + custom harness: Directly replaced Opus 4.8 / GPT-5.5 parsing in production at lower cost and higher accuracy, while returning schemaless word/cell coordinates natively instead of burning frontier tokens or maintaining thousands of per-form schemas.
2. Basis — Handwritten tax/accounting scans + bounding-box grounding at high tax-season volume (with an honest multi-page table caveat)

Friction point: Two core bottlenecks for tax/accounting agents: (1) difficult handwritten documents and complex government layouts like K-1s, and (2) accurately drawing bounding boxes back to source values for reviewer verification.
Tried first: Evaluated Reducto R-1 against Extend, LlamaParse, an in-house bounding-box citation pipeline, and explored fine-tuning open-source models on Baseten.
What changed with Reducto: Kept Reducto as primary production parser (internal Slack notes ~90/10 primary/failover split; $1.4M–$1.5M annual commit). Customer confirmed Reducto beat Extend on difficult handwriting, though Extend edged Reducto on long multi-page tables without repeated headers on their small eval set. Metric: no accuracy metric stated (Snowflake telemetry shows 37.1M pages in the last 90 days).
Evidence (customer — across 2 calls):
Oct 16 Gong [08:51] (Jesse Greenberg, Head of Eng): "problem one is actually the OCR. Piece two is that we have to go back and draw bounding boxes around a bunch of the values to be like, this is where this number came from. And so the thing we were actually working is less on the OCR piece and more on getting the bounding box correct."
Oct 27 Gong [02:55] (Thomas Hu): "You guys were better at handwritten more difficult handwritten aspects And Xtend was better at long tables." and [10:43]: "if it's a table that extends across pages without a column header on each page, would it still know that the columns are the same?"
Stage: Production.
Shareability: Not cleared. No reference, logo, or case-study approval found.
Yes/no question for Fred's tax team: "On scanned or handwritten client tax documents and K-1 tables that span multiple pages without repeated column headers, do reviewers have to manually hunt the PDF to verify exceptions?"
Why it beats frontier models + custom harness: Inference: Proves value on handwritten scans and image-grounded bounding boxes over building an in-house citation pipeline, but Basis did not benchmark directly against OpenAI/Anthropic vision models here, and their long-table caveat means you should not overclaim multi-page table superiority without testing Plante Moran's own ground truth.
3. Baker Tilly (Top-10 US CPA Firm) — 90–100+ page combined tax returns & complex financial tables vs Azure / Microsoft Content Understanding

Friction point: Complex financial tables (trial balances, general ledgers, workpapers) and 90–100+ page combined tax return PDFs passed whole into Azure, needing reliable numeric extraction and confidence scores for downstream RAG and audit review.
Tried first: Azure Document Intelligence and Microsoft Content Understanding + in-house Databricks pipeline (using GPT-5.5 for ground truth/judging).
What changed with Reducto: In their head-to-head schema extraction test on complicated documents, Baker Tilly found Reducto performed "much better" than Microsoft Content Understanding; now live in production on Classify/Extract and in Stage 4 expansion ($279.8K Project Pluto, targeting ~6M docs/yr). Metric: no accuracy metric stated in transcripts (Snowflake telemetry shows 90.8K pages in last 90 days; customer projected 6M docs/yr in prod).
Evidence (customer — Shiyam Cumar; direct comparison appears in one call):
Aug 14 Gong [03:30]: "we were trying to make a comparison of the two [Content Understanding vs Reducto]... with respect to schema extraction... from all these complicated documents. And I found Reducto to be doing much better."
Aug 10 Gong [10:19]: "we'll also be having like really complicated combined tax forms, just in a single PDF itself like that might span across like, you know, 90 or 100 pages, just one single document."
Stage: Production (initial workflows) + late-stage evaluation (Project Pluto expansion).
Shareability: Not cleared. Salesforce has CASE_STUDY_C = False, LOGO_RIGHTS_C = False; no approval found.
Yes/no question for Fred's tax team: "When a single PDF bundles 90–100+ pages of combined tax returns and dense financial tables, does your current pipeline keep numeric accuracy and field-level confidence scores intact without manual chunking?"
Why it beats frontier models + custom harness: Cannot make that case from this evidence alone. Baker Tilly compared Reducto against Azure DI / Microsoft Content Understanding (which Fred already beat with OpenAI/Anthropic). Its value to Fred is peer credibility as a top-10 CPA firm running SME ground-truth evals on 90–100p combined tax PDFs.
4. LEA — Multi-document tax return, trust & brokerage packets in production with zero schema refactoring (only named public reference)

Friction point: Manually processing thousands of heterogeneous client packets (tax returns, trust/estate materials, brokerage statements, private-market docs) across $10B+ RIA clients with a 3-person engineering team.
Tried first: Not stated in the case study.
What changed with Reducto: Production deployment in under a week using Split + Extract + agent-in-the-loop. Metrics (published case study): 5 hours saved per client/month on document logistics; 50% reduction in manual data entry; 3x increase in total documents processed (Q1 to Q3); 65% QoQ document volume growth; 3-person team (Snowflake telemetry shows 2.52M pages in last 90 days).
Evidence (customer quote in Reducto-published case study, not a raw Gong call):
LEA Case Study (Chuck Blake, LEA): "The split processing, agent-in-the-loop feature, and ongoing model improvements from Reducto expand our capabilities without forcing us to refactor our extraction schema."
Stage: Production.
Shareability: Named reference approved — publicly published on reducto.ai.
Yes/no question for Fred's tax team: "When client tax/trust packets arrive as unsplit mixed PDFs and formats drift, how much engineering time goes into maintaining splitting rules and refactoring extraction schemas?"
Why it beats frontier models + custom harness: Cannot make that case directly. The case study does not state whether LEA tested frontier LLMs first. Inference: The angle for Fred is engineering leverage — managed splitting and model upgrades without maintaining custom harness/schema glue.
5. Ernst & Young (EY) — 2,500-page K-1 packets, annual tax-form layout changes, missing reference docs & multilingual exception triage

Friction point: Processing 15,000 private tax returns (K-1s up to 2,500 pages) and 33,000 mobility returns (450K–600K docs/yr), including French, Korean, and Japanese docs; rebuilding extraction logic every year when tax forms change; and slow human exception triage when a reference document is missing or confidence is low.
Tried first: Azure Document Intelligence + in-house Copilot/LLM ground-truth & business-rule framework.
What changed with Reducto: Active Stage 4 evaluation ($249.7K Negotiation; 21.1K pages in last 90 days). Metric: no Reducto lift metric stated yet.
Evidence (customer — single discovery call for workflow friction, plus K-1 office hours):
Oct 28 Gong [21:54] (Anshul): "private, you know, taxes predominantly have the K ones and they can run into like 2,500 pages to be the complicated ones."
Oct 28 Gong [23:47] (Anshul): "If there are tax forms changing next year, that's automatically taken care of. We don't have to like, you know, work our way backwards on that."
Oct 28 Gong [20:18] (Laxmi Rao): "for exception cases, if you want to really quickly look at the citations... maybe the score is low, in which case a human in the loop wants to take a look at that."
Stage: Evaluation only.
Shareability: Not cleared.
Yes/no question for Fred's tax team: "When IRS/state K-1 formats change each tax year or a 500–2,500-page K-1 packet is missing a supporting reference document, does your team have to update skills/prompts and manually hunt the packet to confirm what's missing?"
Why it beats frontier models + custom harness: Cannot prove lift yet (evaluation only). Included because it surfaces concrete Big Four K-1 scale/maintenance failure modes (2,500-page K-1s, annual form drift, foreign languages, low-confidence exception citations) that Fred's tax team can immediately test against their setup.
Runners-Up (Why They Ranked Lower)

K1x (K-1 vendor, Stage 3 eval): Pure K-1s using Deep Extract with one unified schema across varying K-1 formats and state counts (Jun 16 Gong [01:20]). Ranked lower because it is eval-only and K1x's ML advisor explicitly challenged Reducto's F1 math on the follow-up call (see Gaps).
Thomson Reuters / CoCounsel Tax (Production, 7.36M pages/90d): Massive tax-tech production deployment, but reviewed Gong calls (Aug 7, Sep 30) were purely on-prem latency/throughput troubleshooting with no customer-spoken accuracy lift quote, and not cleared to name.
Fieldguide (Audit/advisory CPA SaaS, Production, 5.1M pages/90d, LOGO_RIGHTS_C = True): Primarily audit/control testing (just entering tax advisory, Oct 12 Gong [21:43]); praised R-1 semantic date/unit bounding boxes (Oct 28 QBR [22:05]), but no tax-specific lift or frontier-LLM baseline.
DataSnipper (Audit workpapers, Stage 3 POC): Strong customer quote on Azure DI failing on long tables and dropping bounding boxes needed for auditor reconciliation (Sep 8 Gong [12:33], [16:45]), but audit-only, eval-only, and Azure baseline.
Wiss (Top-100 CPA firm, Stage 3 POC): Uses Basis in production; hit heavy schema-maintenance pain with Azure DI + Pulse across 70+ broker statement formats (Aug 20 Gong [07:49], [18:31]), but no Reducto eval results yet.
Financial Gravity (Production customer, CASE_STUDY_C = True, LOGO_RIGHTS_C = True): Migrated tax returns + custodian statements off GetOmni AI after GetOmni pivoted away from OCR (Aug 6 Gong [02:35]); no frontier-LLM comparison or post-go-live accuracy metric recorded.
Aprio (Top-30 CPA firm, Stage 2) & H&R Block (Closed Lost): Early discovery only; no Reducto benchmark outcomes.

---

## Claude — 2026-12-07 16:29 EST

Saved the anonymized peer section. Syncing to GitHub now.

The landing-page version is ready: [2026-12-07-landing-peer-proof-anonymized.md](opportunities/plante-moran/outputs/2026-12-07-landing-peer-proof-anonymized.md).

**Order and labels:**
1. A Big Four accounting firm (EY)
2. A top-10 US CPA firm (Baker Tilly)
3. An AI-native tax-planning platform (Instead)
4. An AI tax and accounting automation platform (Basis)
5. A wealth-management platform for RIAs (LEA)

The details are kept specific so Fred can tell who they are: 2,500-page K-1s and mobility returns in several languages for the Big Four firm, and 90–100-page combined returns compared against Microsoft Content Understanding for the CPA firm.

**What I removed besides the names and stage**, because it shouldn't be on a page Fred can forward:
- ARR and contract amounts, Snowflake page counts and Salesforce case-study flags
- Internal Slack notes, Gong timestamps, speaker names and the "shareability" lines
- Competitor names inside quotes ("Xtend" is now "[the other parser]")
- The runners-up list, including H&R Block (Closed Lost) and K1x's dispute of our F1 math
- Mentions of Fred's own stack, taken from the call, in the questions for his tax team and the "why it beats" lines. Those lines are now framed against general-purpose LLMs.
- One sentence I had drafted saying Reducto is working on long tables, because no record supports it

**Two things to know before you publish:**
- **EY is still in evaluation.** With the stage gone, the entry says "what they are testing Reducto for" and "no results are published yet," so the page doesn't suggest EY is in production.
- **Neither EY nor Baker Tilly is cleared as a reference.** The Dec 4 note says EY needs the account owner's sign-off even when anonymized, and a reader can work out both names. I haven't seen that sign-off. A quick OK from each account owner would cover you.

This reverses this morning's LEA-only decision. I updated the Devin hand-off (Sections 5 and 8), `landing-inputs.json` and the snapshot to point to the new file, and synced them (commit 4f7862e). Nothing has been sent to Fred or Devin.

---

## User — 2026-12-07 16:34 EST

bro please give me the revised output I asked for I want to copy and paste into a devin session please

---

## Claude — 2026-12-07 16:34 EST

```markdown
## How peer tax firms use Reducto

### 1. A Big Four accounting firm: 2,500-page K-1 packets, yearly form changes and exception triage

**The friction.** About 15,000 private-client tax returns, with K-1 packets of up to 2,500 pages, and 33,000 mobility returns (450,000–600,000 documents a year), some in French, Korean and Japanese. Extraction logic has to be rebuilt each year when tax forms change, and human triage is slow when a reference document is missing or confidence is low.

**What they used before.** Azure Document Intelligence, plus an in-house LLM framework for ground truth and business rules.

**What they are testing Reducto for.** K-1 packets at full length, form changes handled without rework, and citations that let a reviewer check a low-confidence value quickly. No results are published yet.

**In their words:**
> "private, you know, taxes predominantly have the K ones and they can run into like 2,500 pages to be the complicated ones."

> "If there are tax forms changing next year, that's automatically taken care of. We don't have to like, you know, work our way backwards on that."

> "for exception cases, if you want to really quickly look at the citations... maybe the score is low, in which case a human in the loop wants to take a look at that."

**Question for your tax team:** When K-1 formats change for a new tax year, or a 500–2,500-page K-1 packet is missing a supporting document, does your team have to update prompts and rules, then search the packet by hand to find what's missing?

---

### 2. A top-10 US CPA firm: 90–100-page combined tax returns and dense financial tables

**The friction.** Trial balances, general ledgers, workpapers, and combined tax-return PDFs of 90–100+ pages processed as a single document. They needed reliable numbers and confidence scores for retrieval and audit review downstream.

**What they used before.** Azure Document Intelligence and Microsoft Content Understanding, inside an in-house pipeline that uses an LLM to build ground truth and judge results.

**What changed with Reducto.** In their own head-to-head test of schema extraction on complicated documents, Reducto did "much better" than Microsoft Content Understanding. Reducto now runs their classification and extraction workflows in production, and they are expanding toward millions of documents a year.

**In their words:**
> "we were trying to make a comparison of the two [Content Understanding and Reducto]... with respect to schema extraction... from all these complicated documents. And I found Reducto to be doing much better."

> "we'll also be having like really complicated combined tax forms, just in a single PDF itself like that might span across like, you know, 90 or 100 pages, just one single document."

**Question for your tax team:** When one PDF holds 90–100+ pages of combined returns and dense financial tables, does your pipeline keep the numbers accurate and the field-level confidence scores intact without splitting the file by hand?

---

### 3. An AI-native tax-planning platform: replacing frontier-LLM parsing, with a citation on every field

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

### 4. An AI tax and accounting automation platform: handwritten scans and bounding boxes at tax-season volume

**The friction.** Two bottlenecks for their tax and accounting agents: difficult handwritten documents and complex government layouts such as K-1s, and drawing an accurate bounding box around each source value so a reviewer can verify it.

**What they tried.** They compared Reducto with other document parsers and an in-house bounding-box citation pipeline, and looked at fine-tuning open-source models.

**What changed with Reducto.** Reducto runs in production at tax-season volume. In their evaluation it beat a competing parser on difficult handwriting; that parser did better on long tables that run across pages without a repeated header.

**In their words:**
> "problem one is actually the OCR. Piece two is that we have to go back and draw bounding boxes around a bunch of the values to be like, this is where this number came from. And so the thing we were actually working is less on the OCR piece and more on getting the bounding box correct."

> "You guys were better at handwritten more difficult handwritten aspects And [the other parser] was better at long tables."

**Question for your tax team:** For scanned or handwritten client documents, and K-1 tables that run across pages without a repeated header, do reviewers have to search the PDF by hand to verify exceptions?

**Where we'd test first:** Multi-page tables without repeated headers. Score them on your own documents and expected answers rather than taking our word for it.

---

### 5. A wealth-management platform for RIAs: mixed tax, trust and brokerage packets with no schema rework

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
```

This is the full page text, ready to paste, without the internal notes I wrote for you at the top of the saved file. EY and Baker Tilly still aren't cleared as references, and nobody has signed off on EY yet.
