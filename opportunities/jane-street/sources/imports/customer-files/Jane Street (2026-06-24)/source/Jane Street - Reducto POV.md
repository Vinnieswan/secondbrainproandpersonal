# Reducto Account POV: Jane Street
_2026-06-24 · 1 companies_

## How fit is scored

Fit combines how well the account matches Reducto's ICP (six signals: AI on documents, complex documents, accuracy stakes, document volume, general AI maturity, compliance) with timing (funding, a shipped document-AI feature, a senior AI hire, or a partnership in the last ~6 months).

- **HOT**: strong fit and a live timing signal. Reach out now.
- **WARM**: strong fit but quiet, or a moderate fit with a timing signal.
- **COOL**: moderate fit, no urgency.
- **COLD**: weak fit and quiet.
- **EXCLUDE**: a competitor or no document workflows.

Each account's "Why this fit" line states what was seen and what was missing.

---

## Jane Street
janestreet.com · Quantitative trading / proprietary trading firm · ~3,000 people · Buyer: INTERNAL · Fit: WARM

One of the world's largest quantitative and ETF market-making firms, ~3,000 people across NY, London, Hong Kong, Singapore and Amsterdam. Deep-learning models drive trading strategies; the firm is investing billions in AI compute (CoreWeave, Nvidia).

**Why this fit:** WARM: ML maturity observed (deep-learning trading models, tens of thousands of GPUs, multi-billion AI compute commitments) and compliance scale observed (FINRA/SEC broker-dealer, X-17A-5, ISDA), with complex financial documents and high volume inferred; downgraded from HOT because there is no observed evidence their AI touches documents (their alpha is on numerical market data, not filings), so the document need is real but peripheral. A tailored touch, not a hot lead.

**Dossier**

- Documents: SEC filings (10-K, 10-Q, 8-K, 13F/13G), earnings reports, ETF prospectuses and index methodology documents, structured-product and bond term sheets, regulatory filings (X-17A-5, FINRA), ISDA master agreements and counterparty legal docs
- Edge cases: nested footnotes and merged-cell tables in financial statements, multi-column filing layouts, dense ETF prospectus tables, scanned and older filings, multilingual filings from their non-US markets
- Volume: No explicit document volume disclosed; implied very high: largest global ETF liquidity provider trading thousands of securities, ML built on trillions of historical events, plus the full SEC filing universe as a research input
- AI / ML use case: Deep-learning and ML models that directly power trading strategies; build on the latest LLM, CV and RL research. Heavily on numerical market/microstructure data; whether the AI ingests documents is inferred, not confirmed
- Current approach: Almost certainly in-house: famously builds everything in OCaml plus Python (JSQL, Incremental), strong engineering culture. Document parsing likely in-house OCR/pipeline or frontier models called directly. Wedge is the accuracy ceiling on the hard financial-table tail, not absence of a solution
- Consequence if wrong: A figure misread off a filing or prospectus becomes a wrong feature in a model, which becomes a mispriced position or a bad trade at scale; for a regulated broker-dealer, a parsing error in compliance documents is also audit and reporting risk
- Signals: ai_ml_usage_general: deep-learning trading models, tens of thousands of GPUs, multi-billion AI compute commitments (observed); compliance_audit: FINRA/SEC registered broker-dealer, X-17A-5 filings, ISDA master agreements (observed); ai_ml_on_documents: quant research over filings/fundamental data is plausible but their core ML is on market data, not documents (inferred, weak); complex_documents: SEC filings with nested tables, ETF prospectuses, term sheets (inferred); accuracy_requirements: a misread figure feeds a wrong trading signal (inferred); high_document_volume: largest global ETF trader, full filing universe as input (inferred)
- Recent events: 2025: committed ~$7B to CoreWeave and ~$6B to compute infrastructure including next-gen Nvidia chips for deep-learning trading models (ainvest, press); 2025: expanding the AI/ML team, leaning on Python alongside OCaml for ML work (efinancialcareers); 2025: headcount growth accelerated past 20 percent (industry reporting)

**Point of view**

- Biggest pain: Complex financial-document tables (filing footnotes, ETF prospectuses, term sheets) are exactly where in-house parsing plateaus, and a misread number quietly becomes a wrong feature feeding a trading model
- Where it breaks: The data-ingestion layer that turns filings and prospectuses into structured inputs: nested footnotes, merged-cell tables and multi-column layouts are misread before the model ever sees them
- If unfixed: Silent extraction errors propagate into model features and mispriced positions at scale, and on the compliance side become reporting and audit exposure for a regulated broker-dealer
- Why Reducto: Layout-aware Agentic OCR leads RD-TableBench on complex tables (about 90.2 percent vs Azure 82.7, Textract 80.9, Google 64.6), with per-field confidence and bounding-box citations for traceability, positioned against an in-house pipeline or frontier model that plateaus on the hard financial-table tail
- Recommended angle: INTERNAL. Lead with a doer (ML researcher or data engineer who owns the research data pipeline) on the table-heavy financial-document tail; for a leader (Head of ML Research / Data), hook on the billions going into deep-learning compute and that the models are only as clean as the document data feeding them. Channel: email or LinkedIn.

**3 ways Reducto helps**

1. Extract data from SEC filings and ETF prospectuses for signals.
   Why: Filings and ETF docs are a natural structured-data input for research signals.
2. Handle nested footnotes and merged-cell tables in financial statements.
   Why: Complex financial tables are exactly where in-house parsing accuracy drops.
3. Stop bad extractions from feeding wrong features into trading models.
   Why: A misread figure becomes a wrong model feature and a mispriced position.

**Messaging building blocks**

Leader opener: When a model uses a wrong figure, how often does it trace to a number misread off a filing? Asking because financial-table parsing errors tend to be a quiet ceiling on data quality.
Doer opener: How much of your pipeline time goes to filings and prospectuses that don't parse cleanly, the table-heavy ones? Asking because complex financial tables tend to eat more engineering time than the volume suggests.

Extra angles:
- Trigger event: You're committing billions to deep-learning compute. The models are only as clean as the data feeding them, and financial-document tables are where that quietly breaks before the model sees it.
- Peer / proof: A top-5 global hedge fund runs Reducto on its complex financial documents.
- Insight line: Most AI accuracy problems are not model problems, they are parsing problems one layer down.
- Value hypothesis: If deep learning is your edge, the document data feeding it is your accuracy ceiling.
- Subject lines: the filings that don't parse cleanly; table accuracy on financial filings; what feeds the trading models

**Example messages** (rewrite in your own voice, swap in your real offer)

Example LinkedIn message:
Hi {first}, nice to connect. With the deep-learning push, guessing some research inputs lean on filings and ETF docs. Complex financial tables are where parsing quietly drops accuracy. Open to comparing notes on the ingestion layer feeding those models?

Example email:
Subject: the filings that don't parse cleanly

Hi {first},

How much of your data pipeline goes to the financial documents that don't parse cleanly, the table-heavy filings and ETF prospectuses? Asking because that tail tends to eat more engineering time than the volume suggests, and a misread figure quietly becomes a wrong feature in a model.

Most parsing setups handle the clean 85 percent and plateau on complex tables and nested footnotes. We took a different approach, layout-aware models plus vision-language review, that holds accuracy on exactly those documents, with citations back to the source.

Worth a short walkthrough with the engineer behind it, or a test on a few of your trickiest filings? Not a pitch, and you'd keep the comparison either way.

**Paste-ready**
USE_CASE_1: - Extract data from SEC filings and ETF prospectuses for signals.
USE_CASE_2: - Handle nested footnotes and merged-cell tables in financial statements.
USE_CASE_3: - Stop bad extractions from feeding wrong features into trading models.
OPENER (leader): When a model uses a wrong figure, how often does it trace to a number misread off a filing? Asking because financial-table parsing errors tend to be a quiet ceiling on data quality.
OPENER (doer): How much of your pipeline time goes to filings and prospectuses that don't parse cleanly, the table-heavy ones? Asking because complex financial tables tend to eat more engineering time than the volume suggests.

**Sources**

- https://www.janestreet.com/join-jane-street/machine-learning/
- https://www.janestreet.com/quantitative-research/
- https://en.wikipedia.org/wiki/Jane_Street_Capital
- https://www.ainvest.com/news/jane-street-ai-strategy-shines-trading-spotlight-2606/
- https://www.efinancialcareers.com/news/python-ocaml-jane-street-ai
- https://blog.janestreet.com/deep-learning-experiments-in-ocaml/
- https://files.brokercheck.finra.org/firm/firm_103782.pdf

---
