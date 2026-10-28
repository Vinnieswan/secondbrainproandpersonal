# Reducto Account POV: Majesco
_2026-06-23 · 1 companies_

## How fit is scored

Fit combines how well the account matches Reducto's ICP (six signals: AI on documents, complex documents, accuracy stakes, document volume, general AI maturity, compliance) with timing (funding, a shipped document-AI feature, a senior AI hire, or a partnership in the last ~6 months).

- **HOT**: strong fit and a live timing signal. Reach out now.
- **WARM**: strong fit but quiet, or a moderate fit with a timing signal.
- **COOL**: moderate fit, no urgency.
- **COLD**: weak fit and quiet.
- **EXCLUDE**: a competitor or no document workflows.

Each account's "Why this fit" line states what was seen and what was missing.

---

## Majesco
majesco.com · Insurance core software (P&C and L&AH) · ~2,765 people · Buyer: PRODUCT · Fit: HOT

Majesco is a leading insurance core software vendor (cloud-native policy, billing, and claims for P&C and L&AH), serving 200+ carriers globally, ~2,765 employees, owned by Thoma Bravo. It has gone all-in on embedded AI: Copilot GenAI, agentic AI agents, and DocScribe, its document-AI layer.

**Why this fit:** HOT: AI on insurance documents observed (DocScribe ingests claims and underwriting docs into structured data), accuracy-with-citations and compliance both observed, high volume across 200+ carriers observed, and they shipped DocScribe plus 13 AI agents in the Fall '25 and Spring '26 releases. The nuance: they built ingestion in-house, so the wedge is the accuracy ceiling on the hard insurance tail, not absence of a solution.

**Dossier**

- Documents: claims packets (physician statements, policy forms, photos, legacy faxes), underwriting submissions, ACORD forms, loss runs, medical records, benefits and annuity forms, 200+ page case files
- Edge cases: handwritten physician/clinical notes, legacy claim faxes and poor scans, ACORD and policy forms, nested tables in benefits and financial docs, multi-document 200+ page packets that must be split
- Volume: inherently high: claims intake and underwriting submissions across 200+ insurance carrier customers; DocScribe is marketed on processing 200+ page files
- AI / ML use case: DocScribe extracts and validates data from claims and underwriting documents into structured data for adjudication and underwriting; Copilot GenAI and 13 AI agents reason over that data across policy, billing, and claims
- Current approach: built in-house: DocScribe uses 'purpose-built AI models' for ingestion; very likely layered with a cloud OCR (Azure Document Intelligence) and frontier LLMs for the GenAI and agent layer (inferred from enterprise scale and stack)
- Consequence if wrong: as a PRODUCT company the error lands on their carrier customers: a misread value flows into claims adjudication (wrong payout, claims leakage) or underwriting (mispriced risk), and since DocScribe is sold on sentence-level citations and auditability, an ingestion miss is a compliance and trust failure at the carrier
- Signals: ai_ml_on_documents: DocScribe ingests claims and underwriting documents into structured data; 13 AI agents reason over it (observed); accuracy_requirements: sentence-level citations marketed for 'transparency and auditability'; feeds claims adjudication (observed); high_document_volume: 200+ carrier customers, claims/underwriting at scale, 200+ page files (observed); ai_ml_usage_general: Copilot GenAI, agentic AI across the suite (observed); compliance_audit: regulated insurance workflows, auditability emphasis (observed); complex_documents: 200+ page files observed; handwriting, ACORD, legacy faxes inferred from the insurance vertical (mixed)
- Recent events: 2026-04: Spring '26 release, deepening AI agents and intelligent-core capabilities (businesswire.com); 2025-10: Fall '25 release launched DocScribe (next-gen document AI, 200+ pages, sentence-level citations) and 13 AI agents (majesco.com)

**Point of view**

- Biggest pain: DocScribe is built in-house and now staked on accuracy and sentence-level citations, but the hard insurance tail (handwritten physician statements, legacy faxes, ACORD forms) is where in-house parsing accuracy plateaus, and at 200+ carriers that ceiling is now their customers' accuracy
- Where it breaks: the DocScribe ingestion layer, when handwriting, poor scans, or non-standard forms in a claim or underwriting packet are misread before the AI agents ever reason over them
- If unfixed: a misread field flows downstream into a carrier's claims payout or underwriting decision, undercutting the auditability DocScribe is sold on and exposing both Majesco and the carrier to claims leakage and compliance risk
- Why Reducto: Reducto is layout-aware Agentic OCR with per-field confidence and sentence-level bounding-box citations, ~90.2% on RD-TableBench versus 82.7 for Azure and 80.9 for Textract, available on-prem and air-gapped for regulated data, positioned as the higher-accuracy ingestion engine under DocScribe for the hard tail, not a replacement for it
- Recommended angle: lead with the leader who owns DocScribe or AI strategy (CTO, Chief Product Officer, Head of AI/Data), email or LinkedIn, hook on the Fall '25/Spring '26 DocScribe rollout and the accuracy ceiling on handwriting and faxes; offer a head-to-head test on their trickiest claim files

**3 ways Reducto helps**

1. Accurately parse claims packets and underwriting submissions for DocScribe extraction.
   Why: DocScribe's output is upstream of every claims and underwriting decision their carriers make
2. Hold accuracy on handwritten physician statements and legacy claim faxes.
   Why: the handwritten and faxed tail is exactly where in-house parsing accuracy drops first
3. Back sentence-level citations with extraction your carriers can audit.
   Why: auditability is the promise DocScribe is sold on, so the citation has to trace to a correctly read field

**Messaging building blocks**

Leader opener: As DocScribe scales across your carriers, how often does the handwritten or faxed tail of a claim still drop accuracy? Asking because in-house parsing tends to plateau on exactly those documents.
Doer opener: How much of your week goes to the claim docs DocScribe can't parse cleanly, the handwriting and faxes? Asking because that tail tends to eat more engineering time than its volume suggests.

Extra angles:
- Trigger event: You launched DocScribe and 13 AI agents in the Fall '25 release and deepened them in Spring '26. As that rolls out across 200+ carriers, how are you holding extraction accuracy on the messy claim and underwriting documents?
- Peer / proof: Elysian runs Reducto on insurance claims (audits up to 16x faster, average claim over 5,400 pages), and Anterior hits 99.24% extraction accuracy on physician statements and medical records, the same hard documents inside L&AH claims.
- Insight line: Most AI accuracy problems are not model problems, they are parsing problems one layer down, and for a platform like DocScribe your parsing accuracy becomes your customers' accuracy.
- Value hypothesis: If DocScribe's sentence-level citations are the product, the parsing layer underneath is your accuracy ceiling.
- Subject lines: the claim docs that don't parse cleanly; DocScribe's accuracy on handwriting and faxes; the parsing layer under DocScribe

**Example messages** (rewrite in your own voice, swap in your real offer)

Example LinkedIn message:
Hi {first}, nice to connect. With DocScribe scaling across your carriers, I'd guess handwritten physician statements and legacy faxes are where accuracy quietly drops. Open to comparing notes on the parsing layer underneath it?

Example email:
Subject: the claim docs that don't parse cleanly

Hi {first},

As DocScribe rolls out across your carriers, how often does the handwritten or faxed tail of a claim still drop accuracy? Asking because in-house parsing tends to handle the clean 85 percent and plateau on exactly those documents, and at your scale that ceiling becomes your customers' accuracy.

We took a different approach, layout-aware models plus vision-language review, that holds accuracy on the messy insurance tail, with per-field confidence and sentence-level citations built in.

Worth a short test on a few of your trickiest claim files? Not a pitch, and you'd keep the comparison either way.

**Paste-ready**
USE_CASE_1: - Accurately parse claims packets and underwriting submissions for DocScribe extraction.
USE_CASE_2: - Hold accuracy on handwritten physician statements and legacy claim faxes.
USE_CASE_3: - Back sentence-level citations with extraction your carriers can audit.
OPENER (leader): As DocScribe scales across your carriers, how often does the handwritten or faxed tail of a claim still drop accuracy? Asking because in-house parsing tends to plateau on exactly those documents.
OPENER (doer): How much of your week goes to the claim docs DocScribe can't parse cleanly, the handwriting and faxes? Asking because that tail tends to eat more engineering time than its volume suggests.

**Sources**

- https://www.majesco.com/
- https://www.majesco.com/core-software-overview/
- https://www.majesco.com/press/majesco-launches-fall-25-release-with-ai-agents-to-transform-intelligent-insurance-operations/
- https://www.businesswire.com/news/home/20260407227940/en/Majesco-Launches-Spring-26-Release-Redefining-What-Insurers-Should-Expect-from-Their-Core-Solutions-in-an-Intelligent-Era-of-Insurance
- https://www.majesco.com/wp-content/uploads/2025/10/Sell-Sheet_DocScribe_2025.pdf
- https://www.thomabravo.com/portfolio/majesco

---
