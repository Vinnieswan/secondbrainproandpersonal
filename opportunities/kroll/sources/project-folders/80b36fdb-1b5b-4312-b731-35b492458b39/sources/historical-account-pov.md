# Reducto Account POV: Kroll
_2026-07-07 · 1 companies_

## How fit is scored

Fit combines how well the account matches Reducto's ICP (six signals: AI on documents, complex documents, accuracy stakes, document volume, general AI maturity, compliance) with timing (funding, a shipped document-AI feature, a senior AI hire, or a partnership in the last ~6 months).

- **HOT**: strong fit and a live timing signal. Reach out now.
- **WARM**: strong fit but quiet, or a moderate fit with a timing signal.
- **COOL**: moderate fit, no urgency.
- **COLD**: weak fit and quiet.
- **EXCLUDE**: a competitor or no document workflows.

Each account's "Why this fit" line states what was seen and what was missing.

---

## Kroll
kroll.com · Risk & Financial Advisory / Investigations / eDiscovery / Valuation · ~6,500+ people · Buyer: INTERNAL · Fit: HOT

Kroll (formerly Duff & Phelps) is a global risk and financial advisory firm, ~6,500 experts across 30+ countries, spanning valuation, transaction advisory, cyber risk, eDiscovery, investigations, and compliance.

**Why this fit:** HOT: document AI on eDiscovery and contract review (DataminerAI, Relativity aiR for Review, Relativity Contracts) observed, high document volume observed (tens of millions of records in one matter, 15,000+ legacy contracts in another), compliance and regulatory stakes observed, and two dated AI-strategy events in the last 6 months (Economics and Decision Intelligence practice launch in January, Greenboard compliance partnership in March); nothing material missing.

**Dossier**

- Documents: legacy paper contracts, forensic records and internal communications collected in investigations, financial statements, CIMs and deal documents, litigation productions and ESI, background screening and due diligence reports, KYC/AML files
- Edge cases: scanned legacy contracts that predate digital originals, multi-format forensic collections pulled from many source systems, multilingual documents given 30+ country footprint, financial statements and CIMs with nested footnoted tables
- Volume: tens of millions of internal records and communications forensically collected and reviewed in a single regulatory matter; 15,000+ legacy contracts reviewed in one Relativity Contracts engagement (both cited on kroll.com)
- AI / ML use case: DataminerAI (LLM-based sensitive-data mining, built with Dauntless Discovery), Relativity aiR for Review and Relativity Contracts (AI-assisted document and contract review), a Databricks-based Enterprise Data Group, and a new Economics and Decision Intelligence practice combining data science and AI for advisory work
- Current approach: RelativityOne ecosystem (aiR for Review, Relativity Contracts with custom AI prompts) for eDiscovery and contract review, layered on top of whatever ingestion pipeline gets source documents into Relativity; DataminerAI for sensitive-data classification; Databricks for enterprise data. The AI review layer is well invested; the OCR/ingestion layer under it (scanned legacy paper, messy forensic collections) is not described anywhere as a distinct, hardened capability.
- Consequence if wrong: in litigation and regulatory productions, bad ingestion text quietly increases privilege-review risk and missed responsive documents; in valuation and transaction advisory work, a misread figure in a financial statement or CIM flows into a valuation opinion Kroll puts its name behind, which is the trust the firm is hired for
- Signals: ai_ml_on_documents: DataminerAI and Relativity aiR for Review / Relativity Contracts (observed, kroll.com/en/about-us/news/kroll-launches-ai-powered-document-review-fixed-fee-cost and kroll.com/en/publications/cyber/case-studies/accelerating-contract-review-from-months-to-weeks); complex_documents: 15,000+ legacy contracts and tens of millions of forensic records/communications (observed, same sources); high_document_volume: tens of millions of records in one matter (observed); ai_ml_usage_general: dedicated AI/data science hiring including a Director of AI Strategy and Data Scientist roles on an Enterprise Data Group, plus a Databricks case study (observed, careers.kroll.com and databricks.com/customers/kroll); compliance_audit: regulatory submissions, AML/KYC, litigation and investigations work across 30+ countries (observed); accuracy_requirements: valuation opinions and regulatory submissions carry material financial/legal consequence (observed/inferred)
- Recent events: 2026-01-29: launched Kroll Economics and Decision Intelligence practices, combining financial expertise with data science and AI (kroll.com/en/newsroom/kroll-launches-new-practices-leveraging-technology-and-ai); 2026-03-25: Kroll and Greenboard launch a partnership for a unified AI-driven compliance platform for financial institutions (prnewswire.com)

**Point of view**

- Biggest pain: the AI review layer Kroll has invested in (Relativity aiR, Relativity Contracts, DataminerAI) sits on top of whatever ingestion pipeline feeds it, and the ingestion layer itself, scanned legacy contracts, messy multi-source forensic collections, financial statements with nested tables, is the accuracy ceiling nobody has publicly hardened
- Where it breaks: contract review and financial due diligence engagements where source documents are scanned paper contracts, forensic records pulled from dozens of disparate systems, or CIMs and financial statements with nested footnoted tables; garbage text in means the AI review layer is coding against noise
- If unfixed: a wrong clause slipping through a production risks privilege exposure and regulatory findings; a misread figure in a financial statement or CIM lands in a valuation opinion, which is Kroll's core credibility with clients and regulators
- Why Reducto: Reducto's layout-aware Agentic OCR is built for exactly the tail Relativity's AI-review layer assumes is already clean text, scanned legacy contracts, multi-column filings, nested-table financials, at RD-TableBench-leading accuracy (90.2% vs. Azure Document Intelligence 82.7%, AWS Textract 80.9%, Google Document AI 64.6%), with sentence-level citations for the defensibility litigation and regulatory work demands. Positioned as the ingestion layer under Relativity and DataminerAI, not a replacement for either.
- Recommended angle: lead with the doer, an engineer or data scientist on the Enterprise Data Group or eDiscovery technology team who owns ingestion, over email, hooked on the 15,000-legacy-contracts case study and what happens to the ones that don't scan cleanly; a leader opener works too given the January AI-practice launch and the new Director of AI Strategy role

**3 ways Reducto helps**

1. Accurately extract data from legacy contracts and forensic records.
   Why: parsing quality gates every downstream AI review decision
2. Feed Relativity aiR and DataminerAI clean text, not raw OCR.
   Why: their AI review layer is only as good as the ingestion beneath it
3. Parse CIMs and financial statements with nested footnoted tables.
   Why: a misread figure flows straight into a valuation opinion

**Messaging building blocks**

Leader opener: When aiR for Review flags something wrong, how often does it trace back to a scanned contract that didn't OCR cleanly? Asking because that tends to be the quiet ceiling under any AI review layer.
Doer opener: How much of your week goes to legacy contracts and forensic files that don't scan cleanly? Asking because that tail tends to eat more review time than the aiR layer on top ever shows.

Extra angles:
- Trigger event: You launched the Economics and Decision Intelligence practice in January and the Greenboard compliance partnership in March, both leaning on AI and data. As that AI footprint grows, how is the ingestion layer underneath holding up on the messiest source documents?
- Peer / proof: Teams doing similar scanned and multilingual document work, like August in legal AI, hit the same wall on the last 10 to 15 percent of hard documents before solving it at the parsing layer.
- Insight line: An AI review layer is only as trustworthy as the OCR underneath it, and most teams have invested in the top of that stack, not the bottom.
- Value hypothesis: If aiR for Review and DataminerAI are trusted, the parsing layer under them is your real accuracy ceiling.
- Subject lines: the legacy contracts aiR doesn't see cleanly; ingestion under Relativity; nested tables in the CIMs

**Example messages** (rewrite in your own voice, swap in your real offer)

Example LinkedIn message:
Hi {first}, nice to connect. Saw the Relativity Contracts case study, 15,000 legacy contracts in weeks. Curious how the ones that don't scan cleanly get handled underneath aiR. Open to comparing notes on the parsing layer under it?

Example email:
Subject: the legacy contracts aiR doesn't see cleanly

Hi {first},

How much of the team's time goes to the legacy contracts and forensic records that don't scan cleanly before they ever reach aiR for Review? Asking because that tail tends to eat more time than the volume suggests, and it's usually where a wrong clause or figure sneaks into a production or a valuation file.

Most parsing setups handle the clean majority and plateau on the rest. We took a different approach, layout-aware models plus vision-language review, that holds accuracy on exactly those hard documents.

Worth a short walkthrough with the engineer behind it, or a test on a few of your trickiest contracts? Not a pitch, and you'd keep the comparison either way.

**Paste-ready**
USE_CASE_1: - Accurately extract data from legacy contracts and forensic records.
USE_CASE_2: - Feed Relativity aiR and DataminerAI clean text, not raw OCR.
USE_CASE_3: - Parse CIMs and financial statements with nested footnoted tables.
OPENER (leader): When aiR for Review flags something wrong, how often does it trace back to a scanned contract that didn't OCR cleanly? Asking because that tends to be the quiet ceiling under any AI review layer.
OPENER (doer): How much of your week goes to legacy contracts and forensic files that don't scan cleanly? Asking because that tail tends to eat more review time than the aiR layer on top ever shows.

**Sources**

- https://www.kroll.com/en
- https://www.kroll.com/en/about-us/news/kroll-launches-ai-powered-document-review-fixed-fee-cost
- https://www.kroll.com/en/publications/cyber/case-studies/accelerating-contract-review-from-months-to-weeks
- https://www.kroll.com/en/newsroom/kroll-launches-new-practices-leveraging-technology-and-ai
- https://www.prnewswire.com/news-releases/kroll-and-greenboard-launch-partnership-to-deliver-unified-compliance-platform-for-financial-institutions-302724316.html
- https://www.databricks.com/customers/kroll
- https://careers.kroll.com/en/job/india/data-scientist/21014104
- https://hcxs.fa.us2.oraclecloud.com/hcmUI/CandidateExperience/en/sites/CX_1/job/21013813
- https://www.kroll.com/en/services/valuation-services
- https://www.kroll.com/en/services/transaction-advisory-services/financial-due-diligence
- https://www.kroll.com/en/services/background-screening-market-intelligence-investigative-due-diligence/investigative-due-diligence

---

