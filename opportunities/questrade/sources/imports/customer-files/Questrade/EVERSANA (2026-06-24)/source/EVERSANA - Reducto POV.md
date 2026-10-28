# Reducto Account POV: EVERSANA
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

## EVERSANA
eversana.com · Life Sciences Commercialization / Pharma Tech · ~5,000 people · Buyer: PRODUCT · Fit: HOT

Global life sciences commercialization platform serving 670+ pharma and biotech companies. Provides integrated commercial services including regulatory support, market access, patient programs, and AI-powered platforms. Their ORCHESTRATE MLR product uses AI to extract and validate marketing claims from promotional documents for pharmaceutical MLR review, and is available on AWS Marketplace.

**Why this fit:** HOT: ai_ml_on_documents observed (ORCHESTRATE MLR shipped April 2025, extracting claims from pharma promotional docs via Amazon Textract), complex_documents observed (multi-column detail aids, annotated graphics, scientific tables), accuracy_requirements and compliance_audit both observed (FDA regulatory stakes, 86% submission error reduction target), ai_ml_usage_general observed (ACTICS, AI Accelerator, Gemini-powered AI Agency); 3 timing events including a shipped document-AI product.

**Dossier**

- Documents: Pharma promotional materials (detail aids, patient brochures, digital ads), annotated marketing content with claim markers and footnote references, scientific literature and medical journals (for systematic literature reviews), regulatory submissions, medical claims reference packages
- Edge cases: Multi-column pharma detail aids with annotated graphics and footnote-linked claim markers, scientific tables with efficacy and clinical trial data, cross-referencing visual elements to textual claims, mixed-format promotional pieces with images and callouts interleaved with regulatory claims
- Volume: 670+ pharma clients each generating thousands of promotional materials per year requiring MLR review; scale implied by enterprise pharma client base and platform built to reduce reviews from weeks to days for teams of 8-10 reviewers
- AI / ML use case: ORCHESTRATE MLR: AI extracts, annotates, and cross-references claims from promotional documents for pharma regulatory compliance review. Also: Gemini/Google Cloud AI Marketing Agency (80% automated), ACTICS (AI/ML for product lifecycle intelligence), systematic literature review AI with LLMs via Nested Knowledge partnership
- Current approach: Amazon Textract for document extraction in ORCHESTRATE MLR (confirmed via AWS TensorIoT case study and Modus Create case study), plus Amazon Bedrock for LLM layer; Google Cloud/Vertex AI/Gemini for AI Agency arm
- Consequence if wrong: A mis-extracted or misattributed pharmaceutical claim that passes through MLR review undetected is an FDA regulatory violation for their pharma client. That directly undercuts the compliance promise ORCHESTRATE MLR is sold on, and exposes EVERSANA's reputation as the platform that caused the breach.
- Signals: ai_ml_on_documents: ORCHESTRATE MLR ships April 2025, extracts claims from promotional documents via AI on Textract (observed, AWS TensorIoT case study); complex_documents: multi-column pharma detail aids, annotated creative, scientific tables with efficacy data (observed, AWS/Modus Create case studies); accuracy_requirements: FDA compliance stakes; 86% submission error reduction target; 'complies with all regulatory requirements' (observed, EVERSANA press release April 2025); compliance_audit: explicit FDA/MLR regulatory compliance built into product; human-in-the-loop for regulatory accuracy (observed, EVERSANA press release); ai_ml_usage_general: AI Accelerator center of excellence, ACTICS, Gemini-powered AI Agency, SLR AI with LLMs (observed, EVERSANA website and press); high_document_volume: 670+ pharma clients, each with high promotional material output; scale implied by enterprise client base (inferred)
- Recent events: 2025-04: Shipped ORCHESTRATE MLR, AI document claims extraction product on Amazon Textract (eversana.com/2025/04/10/...); 2025-08: Merged with Waltz Health in ~$6B deal, new CEO Mark Thierer, expanding AI capabilities (eversana.com/2025/08/26/...); 2026-06: Appointed Jen Norton as President of Market Access, expanding commercialization platform (eversana.com)

**Point of view**

- Biggest pain: Amazon Textract plateaus on complex pharma promotional layouts, multi-column detail aids with annotated images and footnote-linked claim markers, exactly the documents where a parsing error becomes a regulatory compliance failure for their pharma client.
- Where it breaks: The claim extraction layer of ORCHESTRATE MLR, where complex visual layouts cause Textract to lose document structure and misattribute or miss claim markers and their linked references.
- If unfixed: A wrong or missed claim that passes through to regulatory review is an FDA compliance violation for their pharma client, the exact failure ORCHESTRATE MLR promises to prevent, which erodes both the product's value and EVERSANA's reputation.
- Why Reducto: Layout-aware OCR at 90.2% table accuracy vs Textract's 80.9% on RD-TableBench, plus sentence-level bounding-box citations for every extracted claim, which is the audit trail pharma regulatory review requires. Reducto understands document structure; Textract reads flat text. Against Textract, the wedge is structural accuracy on the hard pharma creative tail.
- Recommended angle: Lead with the DOER (AI/ML engineer or tech lead who owns the ORCHESTRATE MLR parsing layer), email first, hook on the fact that Textract's accuracy ceiling on complex pharma creative is the failure mode their product is designed to prevent.

**3 ways Reducto helps**

1. Parse pharma promotional materials and extract claims for MLR review automation.
   Why: upstream parsing accuracy determines whether claim extraction in ORCHESTRATE MLR is right or wrong
2. Handle multi-column detail aids and annotated graphics that flatten in Textract.
   Why: complex pharma creative layouts are where Textract loses structure and Reducto holds
3. Provide bounding-box citations for every extracted claim for FDA audit trail.
   Why: claim provenance is a compliance requirement; Reducto's citation layer is built for exactly this

**Messaging building blocks**

Leader opener: When a claim fails MLR review, how often does the root cause trace back to the parsing layer? Asking because complex pharma creative layouts are usually where claim extraction quietly breaks.
Doer opener: How much of your week goes to the pharma promotional layouts that don't parse cleanly? Asking because multi-column detail aids and annotated graphics tend to be where claim extraction breaks first.

Extra angles:
- Trigger event: You launched ORCHESTRATE MLR in April 2025. As that scales across pharma clients, how are you holding claim extraction accuracy on the complex creative layouts, the ones with multiple columns and annotated images?
- Peer / proof: Anterior runs Reducto on 20,000+ clinical documents at 99.24% extraction accuracy, where a parsing error carries the same kind of regulatory liability stake.
- Insight line: Most MLR compliance failures trace back to parsing, not the AI model on top of it.
- Value hypothesis: If your claim extraction is wrong, your compliance promise is wrong.
- Subject lines: claim extraction on complex pharma layouts; the parsing layer under ORCHESTRATE MLR; Textract's ceiling on pharma promotional docs

**Example messages** (rewrite in your own voice, swap in your real offer)

Example LinkedIn message:
Hi {first}, nice to connect. Working on ORCHESTRATE MLR? Curious how claim extraction holds on the complex creative layouts, the multi-column and annotated-image formats where parsing usually breaks first. Open to comparing notes on the accuracy layer?

Example email:
Subject: claim extraction on complex pharma layouts

Hi {first},

How much of ORCHESTRATE MLR's extraction accuracy depends on Textract holding structure on complex pharma creative? Asking because multi-column detail aids and annotated promotional pieces are where claim extraction breaks first, and a missed or wrong claim is the exact failure the product is designed to prevent.

Most parsers handle clean formats and plateau on the messy, structured ones. A layout-aware approach with bounding-box citations on every claim holds accuracy where Textract loses the thread.

Worth a short technical walkthrough, or a test on a few of your trickiest promo docs? Not a pitch, and you'd keep the comparison.

**Paste-ready**
USE_CASE_1: - Parse pharma promotional materials and extract claims for MLR review automation.
USE_CASE_2: - Handle multi-column detail aids and annotated graphics that flatten in Textract.
USE_CASE_3: - Provide bounding-box citations for every extracted claim for FDA audit trail.
OPENER (leader): When a claim fails MLR review, how often does the root cause trace back to the parsing layer? Asking because complex pharma creative layouts are usually where claim extraction quietly breaks.
OPENER (doer): How much of your week goes to the pharma promotional layouts that don't parse cleanly? Asking because multi-column detail aids and annotated graphics tend to be where claim extraction breaks first.

**Sources**

- https://www.eversana.com/
- https://www.eversana.com/about/
- https://www.eversana.com/2025/04/10/eversana-unveils-eversana-orchestrate-mlr-an-ai-powered-solution-to-transform-the-medical-legal-regulatory-process/
- https://aws.amazon.com/partners/success/eversana-tensoriot/
- https://www.moduscreate.com/work/eversana
- https://www.eversana.com/2025/08/26/eversana-merges-with-waltz-health-to-create-a-new-force-in-pharma-commercialization-and-prescription-drug-access/
- https://www.eversanaintouch.com/blog/press-releases/eversana-announces-development-of-end-to-end-ai-powered-life-sciences-marketing-agency-built-on-google-cloud-technology/
- https://www.mmm-online.com/news/eversana-orchestrate-mlr-ai-tool/

---
