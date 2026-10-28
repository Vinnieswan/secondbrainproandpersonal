# Reducto Account POV: Majesco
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

## Majesco
majesco.com · Insurance software / InsurTech core systems (P&C and L&AH) · ~2,400+ people · Buyer: PRODUCT · Fit: HOT

Cloud-native, AI-native core insurance software for P&C and L&AH carriers, used by 120+ insurers. Brings Policy, Billing, and Claims onto one platform with embedded analytics, a GenAI Copilot, and 13 AI agents.

**Why this fit:** HOT: document AI on insurance documents is observed (DocScribe extracts and validates data from submitted docs), complex documents observed (physician statements, policy forms, claims packets, 200+ page files), accuracy and compliance observed (underwriting and claims decisions, sentence-level citations for auditability), and high volume inferred from 120+ carriers; they shipped DocScribe in the Fall '25 release (Oct 2025) and are actively expanding it (DocScribe Vol. 2 sell sheet), so timing is live. Nothing material missing; the only open question is which parser sits under DocScribe.

**Dossier**

- Documents: submitted underwriting documents, physician statements, policy forms, claim packets, ACORD forms, loss-control reports, billing and cash-application documents
- Edge cases: handwritten physician statements, legacy faxes and scanned claim files, nested medical and financial tables, multi-document packets, 200+ page files, mixed-format submissions across 120+ carriers
- Volume: 120+ insurance carriers on the platform; DocScribe processes 200+ page files; claims and underwriting intake are inherently high-volume processes, so document throughput is large though no exact page figure is published
- AI / ML use case: DocScribe ingests, reviews, and converts submitted documents into structured data for underwriting and claims, with sentence-level citations; 13 AI agents automate quoting, claims triage, billing, and underwriting; Copilot GenAI across the suite
- Current approach: in-house document-AI layer inside DocScribe, likely atop a cloud OCR service or a frontier VLM, plus partner integrations through EcoExchange (a Docsumo OCR integration is documented); inferred, not confirmed, so the parser under DocScribe is the open question
- Consequence if wrong: a wrong extraction in DocScribe feeds a wrong underwriting decision or a wrong claims adjudication for their insurer customers, which means claims leakage, a wrong payout, or a failed audit, and it lands on Majesco's product reputation across 120+ carriers
- Signals: ai_ml_on_documents: DocScribe extracts and validates data from submitted documents for underwriting and claims (observed, majesco.com); complex_documents: physician statements, policy forms, claim packets, 200+ page files (observed, DocScribe sell sheet); accuracy_requirements: underwriting and claims decisions, sentence-level citations for provable accuracy and auditability (observed, Fall '25 release); compliance_audit: insurance regulatory and audit-trail needs, traceability to source sentences (observed); high_document_volume: 120+ carriers, claims and underwriting intake at scale (inferred); ai_ml_usage_general: Copilot GenAI and 13 AI agents across the suite (observed)
- Recent events: 2025-10: Launched Fall '25 release with DocScribe (200+ page files, sentence-level citations) and 13 AI agents (majesco.com/press); 2025-10: Published DocScribe Vol. 2 sell sheet, signalling active expansion of the document-AI product (majesco.com); 2026: Announced record FY25 and positioned as a catalyst for insurance-industry AI innovation in 2026 (majesco.com/press)

**Point of view**

- Biggest pain: DocScribe promises provable, citation-backed extraction on 200+ page insurance documents, but the hard tail (handwritten physician statements, legacy faxes, nested medical and financial tables) is exactly where parsing accuracy plateaus.
- Where it breaks: the DocScribe ingestion layer, when a handwritten note, a scanned legacy fax, or a nested claims table is misread before the structured data reaches underwriting or claims adjudication
- If unfixed: a misread field flows into an underwriting or claims decision their carrier customers act on, causing claims leakage, wrong payouts, or failed audits, and undermining the sentence-level-accuracy promise DocScribe is sold on across 120+ carriers
- Why Reducto: Reducto is layout-aware Agentic OCR with per-field confidence and sentence-level bounding-box citations, leading RD-TableBench at ~90.2% vs Azure 82.7 and Textract 80.9, and it already powers insurance and clinical document workflows (Elysian audited claims up to 16x faster on 5,400-page average claims; Anterior hit 99.24% extraction accuracy on physician documents). It is the higher-accuracy parsing layer under DocScribe for the hard tail their current approach misses, not a replacement for the product.
- Recommended angle: lead with a leader who owns DocScribe or the AI platform (VP/Head of Product, AI, or Data Science), email or LinkedIn, hook on the exact tension between DocScribe's sentence-level-accuracy promise and the handwritten/scanned tail where that promise is hardest to keep; offer a test of Reducto on their trickiest claim and underwriting documents

**3 ways Reducto helps**

1. Parse and extract data from physician statements and claim packets for DocScribe.
   Why: DocScribe's structured output is only as good as the parse upstream of it
2. Hold accuracy on handwritten notes and legacy faxes that break standard OCR.
   Why: the handwritten and scanned tail is where citation-backed accuracy plateaus
3. Back every underwriting field with sentence-level citations carriers can audit.
   Why: auditability across 120+ carriers depends on traceable, provable extraction

**Messaging building blocks**

Leader opener: DocScribe promises sentence-level citations on 200+ page files. When accuracy slips, how often does it trace back to a handwritten note or scanned fax that parsed badly? Asking because that tail is usually the quiet ceiling.
Doer opener: How much of DocScribe's review effort goes to the documents that don't parse cleanly, the handwritten physician statements and legacy faxes? Asking because that tail tends to eat more engineering time than the volume suggests.

Extra angles:
- Trigger event: You shipped DocScribe in the Fall '25 release and are already on Vol. 2. As carriers push their messiest claim and underwriting files through it, how are you holding citation accuracy on the handwritten and scanned tail?
- Peer / proof: Insurance and clinical-document teams hit the same wall: Elysian audits claims up to 16x faster on 5,400-page average claims, and Anterior hit 99.24% extraction accuracy on physician documents using Reducto.
- Insight line: Most document-AI accuracy problems are not model problems, they are parsing problems one layer down, and citations are only as trustworthy as the parse under them.
- Value hypothesis: If DocScribe's promise is provable, citation-backed extraction, the parsing layer under it is your accuracy ceiling on the hard insurance tail.
- Subject lines: the claim docs DocScribe can't parse cleanly; sentence-level citations on handwritten notes; DocScribe's accuracy ceiling on the hard tail

**Example messages** (rewrite in your own voice, swap in your real offer)

Example LinkedIn message:
Hi {first}, nice to connect. Saw DocScribe ships sentence-level citations on 200+ page files. Guessing the handwritten physician statements and legacy faxes are where that accuracy quietly slips. Open to comparing notes on the parsing layer under it?

Example email:
Subject: the claim docs DocScribe can't parse cleanly

Hi {first},

DocScribe promises sentence-level citations on 200+ page files, which is a sharp bar. How often does accuracy slip on the hard tail, the handwritten physician statements, legacy faxes, and nested claims tables? Asking because that tail tends to eat more review effort than the volume suggests, and it is usually where a wrong field sneaks into an underwriting or claims decision your carriers act on.

Most parsing setups handle the clean 85 percent and plateau on the rest. We took a different approach, layout-aware models plus vision-language review, that holds accuracy and citations on exactly those documents. It leads RD-TableBench at about 90 percent, and it already powers claims and physician-document workflows at teams like Elysian and Anterior.

Worth a short test on a few of your trickiest claim and underwriting files, or a walkthrough with the engineer behind it? Not a pitch, and you'd keep the comparison either way.

**Paste-ready**
USE_CASE_1: - Parse and extract data from physician statements and claim packets for DocScribe.
USE_CASE_2: - Hold accuracy on handwritten notes and legacy faxes that break standard OCR.
USE_CASE_3: - Back every underwriting field with sentence-level citations carriers can audit.
OPENER (leader): DocScribe promises sentence-level citations on 200+ page files. When accuracy slips, how often does it trace back to a handwritten note or scanned fax that parsed badly? Asking because that tail is usually the quiet ceiling.
OPENER (doer): How much of DocScribe's review effort goes to the documents that don't parse cleanly, the handwritten physician statements and legacy faxes? Asking because that tail tends to eat more engineering time than the volume suggests.

**Sources**

- https://www.majesco.com/
- https://www.majesco.com/core-software-overview/
- https://www.majesco.com/press/majesco-launches-fall-25-release-with-ai-agents-to-transform-intelligent-insurance-operations/
- https://www.majesco.com/wp-content/uploads/2025/10/Sell-Sheet_DocScribe_2025.pdf
- https://www.majesco.com/analytics-solutions-insurance-solutions/insurance-data-analytics/copilot-genai/
- https://www.majesco.com/press/majesco-delivers-record-fy25/
- https://www.thomabravo.com/press-releases/thoma-bravo-completes-acquisition-of-majesco

---
