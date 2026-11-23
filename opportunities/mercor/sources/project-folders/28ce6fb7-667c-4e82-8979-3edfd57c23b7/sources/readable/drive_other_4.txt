# Reducto Knowledge

Single source of truth for everything about Reducto. Do not state a fact about Reducto that is not grounded here. When you map a company need to Reducto, pull the product, the proof point, and the vertical angle from this file.

## Contents
1. What Reducto is
2. Products and APIs
3. Why Reducto wins (differentiation)
4. The problems Reducto solves
5. The six ICP fit signals and fit scoring
6. Competitors (flag, do not pitch)
7. Per-vertical use-case library
8. Pains by persona
9. Proof points and credibility anchors

---

## 1. What Reducto is

Reducto is the agentic document platform for AI teams. It turns messy, real-world documents (PDFs, scans, handwriting, spreadsheets, slides) into clean, structured, LLM-ready data with best-in-class accuracy.

- Founded 2023, Y Combinator, San Francisco, roughly 51 to 200 people.
- Funding: about $108M total. Series B of $75M led by Andreessen Horowitz, October 2025. Earlier: $24.5M Series A (Benchmark), $8.4M seed (First Round).
- Traction: 1B+ pages processed (the homepage cites 3B+), processing volume grew more than 6x in the five months after the Series A.
- Co-founders: Adit Abraham (CEO), Raunak Chowdhuri (CTO).
- The name is from the Harry Potter spell that blasts an object into fragments, which is roughly what it does to a document.

Use these for credibility anchors only when relevant. Do not open with "congrats on the raise"; that is filler.

## 2. Products and APIs

Map a company's need to the specific product, do not list all of them.

- **Parse**: layout-aware OCR using a multi-pass "Agentic OCR" system (layout-first computer vision, then vision-language-model review, then real-time correction). The flagship and the accuracy story.
- **Extract**: JSON-schema structured extraction with per-field confidence scores and page or bounding-box citations. Built for compliance and traceability.
- **Split**: auto-separates multi-document files and chunks for retrieval (RAG) while preserving structure.
- **Edit**: write-back endpoint that fills forms and tables with no predefined template.
- **Studio**: no-code visual workspace to build, evaluate, and deploy pipelines; each pipeline gets an ID for programmatic calls.
- **Agents API Hub**: Detect plus Extract plus Edit composed for agent workflows.

## 3. Why Reducto wins (differentiation)

- **Accuracy on the hard documents.** On RD-TableBench (their open table benchmark of 1,000 complex tables): Reducto about 90.2 percent versus Azure Document Intelligence 82.7, AWS Textract 80.9, Google Document AI 64.6. Extraction accuracy cited at 99.24 percent versus about 85 percent for human teams (Anterior).
- **Citations and provenance** down to sentence-level bounding boxes. This is decisive for regulated buyers who need to trace every output to a source.
- **Deployment and security**: multi-tenant cloud, customer VPC, on-prem and air-gapped (zero egress), EU and AU data residency, SOC 2 Type II, HIPAA with BAAs, zero data retention.
- **Time to value**: self-serve Standard tier with 15k free credits, then about $0.015 per credit. A doer can try it the same day. Growth and Enterprise add volume discounts, ZDR, BAAs, higher rate limits, VPC and on-prem, SSO.
- **The build-versus-buy thesis**: building ingestion in-house takes months, accuracy then plateaus without deep investment in layout models and correction agents, and keeping pace with new vision-language models becomes a full-time job. Reducto is "your dedicated ingestion team."

## 4. The problems Reducto solves

Match these to the company's actual pain. Do not paste them as a feature list.

- PDFs with nested tables, merged cells, and multi-column layouts that break standard parsers.
- Handwritten notes, forms, and mixed-format documents that fail standard OCR.
- Financial statements, contracts, medical records, and legal filings that need structured extraction.
- Brittle regex, RPA, or manual-review workflows that do not scale.
- LLM and RAG pipelines fed noisy, unstructured data that degrades output quality.
- High-stakes workflows where an extraction error creates compliance, legal, or financial risk.
- Document processing at scale that needs consistent, auditable accuracy.

## 5. The six ICP fit signals and fit scoring

These define whether a company is a Reducto fit. During research, mark each signal observed (a page states it and you can quote the source), inferred (industry or positioning strongly implies it, no quotable source), or none.

1. **ai_ml_on_documents** (the direct buying signal): AI that ingests, parses, extracts from, retrieves over, classifies, or reasons about documents. RAG over documents, "chat with documents," document Q&A, vector search over documents, intelligent document processing.
2. **complex_documents**: named document types with structural complexity (nested tables, multi-column layouts, scans, handwriting, mixed formats, multi-document packets). "Uses PDFs" alone is too generic.
3. **accuracy_requirements**: material consequence if extraction is wrong (bad investment decision, wrong dosage, missed contract clause, failed audit).
4. **high_document_volume**: explicit volume (thousands, millions), institutional scale, or an inherently high-volume process (claims, loan processing, AP at scale, large diligence operations, KYC).
5. **ai_ml_usage_general**: any AI or ML capability not specifically on documents (data science team, forecasting models, a chatbot, "AI-powered" positioning). A maturity signal.
6. **compliance_audit**: named regulations (HIPAA, SOC 2, GDPR, SEC, FINRA, FDA, PCI-DSS, FedRAMP) or explicit audit-trail or data-residency needs.

### How the fit ranking works (HOT / WARM / COOL / COLD / EXCLUDE)

The ranking answers two questions at once: how well does the account match Reducto's ICP (substance), and is there a reason to reach out now (timing). Always report the band together with a one-sentence reason that says what you saw and what you did not see.

**1. Fit score (substance), 0 to 75.** Score each of the six signals by its evidence. Observed (you read and can quote a page) is worth about double inferred (industry or positioning implies it, no quotable source). None scores zero.

| Signal | observed | inferred | none |
|---|---|---|---|
| ai_ml_on_documents | 20 | 10 | 0 |
| complex_documents | 13 | 7 | 0 |
| accuracy_requirements | 13 | 7 | 0 |
| high_document_volume | 13 | 7 | 0 |
| ai_ml_usage_general | 10 | 5 | 0 |
| compliance_audit | 6 | 3 | 0 |

Fit score is the sum. **Fit band**: HIGH if 50 or more, MEDIUM if 25 to 49, LOW if under 25. A document-heavy company can reach HIGH on substance even without document AI yet.

**2. Timing (situational events in the last ~6 months).** Count dated, cited events: funding, a shipped document-AI feature, a senior AI hire, an AI partnership. **Timing band**: HIGH if 2 or more events, or any shipped document-AI feature; MEDIUM if exactly 1; LOW if none. A shipped document-AI feature is the strongest single signal, because it means they are building on documents right now.

**3. The band is the 2x2 of fit and timing.**

| | Timing HIGH | Timing MEDIUM | Timing LOW |
|---|---|---|---|
| **Fit HIGH** | HOT | HOT | WARM |
| **Fit MEDIUM** | WARM | COOL | COOL |
| **Fit LOW** | COOL | COLD | COLD |

A COMPETITOR (document parsing or OCR is their product) or a NOT_RELEVANT company (no document workflows) is **EXCLUDE**, regardless of the grid.

**What each band means for the seller:**
- **HOT**: strong fit and a live reason to reach out now. Prioritize, lead with the trigger.
- **WARM**: strong fit but quiet, or a moderate fit with a timing signal. Worth a tailored touch.
- **COOL**: moderate fit, no urgency. Lower priority, nurture or wait for a trigger.
- **COLD**: weak fit and quiet. Deprioritize.
- **EXCLUDE**: a competitor or no document workflows. Do not pursue.

**Always give the reason.** The fit line must state what drove the band: which signals were observed or inferred, whether a timing event exists, and what was missing. "HOT: document AI on filings and complex tables both observed, high volume observed, and they shipped a contracts module last month" is useful. So is "COOL: only general AI use inferred, no evidence the AI touches documents, and no events in the last 6 months", because it tells the seller exactly why to wait. A band without a reason is not acceptable.

## 6. Competitors (flag, do not pitch)

If document parsing or OCR **is** the company's core product, it is a competitor, not a prospect. Test: "Would a customer say I am buying this specifically to parse or extract documents?" Stop and tell the seller.

Known competitors: AWS Textract, Google Document AI, Azure Document Intelligence, ABBYY, LlamaParse (LlamaIndex), Hyperscience, Instabase, UiPath Document Understanding, Automation Anywhere IQ Bot, Kofax, Rossum, Docsumo, Nanonets, Unstructured.io, Sensible, Veryfi, Affinda, Base64.ai, Mindee, Landing AI ADE, Extend, Parsewise.

**These same tools are also what a prospect is likely using today.** During research, identify or infer the company's current approach (one of the tools above, an in-house OCR pipeline, or manual review plus RPA) so the seller can position Reducto against the real alternative rather than a generic one. The pitch against in-house OCR (the hard tail is your accuracy ceiling) differs from the pitch against manual review (this is the headcount you keep adding) differs from the pitch against a frontier model called directly (no citations, no schema control, drifts on hard layouts).

A company that merely *uses* a parser or has document AI in its product is a prospect (often a strong one), not a competitor. The line is whether parsing is what they sell.

**NOT_RELEVANT**: the business genuinely has no document workflows. Flag and explain rather than forcing a POV.

## 7. Per-vertical use-case library

Use this to be specific even when company research is thin (the INDUSTRY DEFAULT path). Name the real document types; do not say "documents."

**Legal AI / Legal Tech / eDiscovery**
- Docs: court filings, contracts with redlines, case law, privilege-review productions, multilingual discovery sets.
- Pain: multi-column contracts and scanned or image-heavy productions break standard OCR; the last 10 to 15 percent of hard documents; tables in contracts.
- Angle: parse filings and contracts for RAG; table accuracy for AI contract analysis; multilingual OCR with source-linked citations.
- Proof: Harvey, Legora, Supio, August (cracked the last 10 to 15 percent of scanned and multilingual docs).

**Healthcare AI**
- Docs: medical records, prior-authorization packets, handwritten clinical notes, lab reports, EOBs, CMS-1500 and UB-04 forms.
- Pain: handwriting that fails OCR, fragmented histories, high-stakes accuracy where an error creates liability.
- Angle: extract from medical records for clinical AI; handle handwritten physician notes; sentence-level citations for traceable decisions.
- Proof: Anterior (99.24 percent extraction accuracy, 95 percent of documents within a 1-minute SLA, fewer than 0.1 percent of reviews flawed by ingestion), Medallion.

**Financial services / PE / VC / hedge funds / investment platforms**
- Docs: CIMs, pitch decks, 10-Ks, financial statements with nested footnotes, Excel models, contracts.
- Pain: real-world Excel and complex tables break standard tools; extracting charts and figures for diligence.
- Angle: parse CIMs and financials for due diligence; handle nested footnotes and merged-cell tables; feed clean data into deal-screening or IC models.
- Proof: Benchmark (3.5M pages per year; IC material creation cut from one week to under 2 hours), Rogo, Vise, a top-5 global hedge fund.

**Insurance / claims / TPAs**
- Docs: claim packets (legacy faxes, forms, photos), ACORD forms, policies, bound PDFs.
- Pain: messy multi-format and scanned files; handwriting; high volume; audit evidence.
- Angle: process every claim document including legacy faxes; structured evidence with bounding boxes; run portfolio audits far faster.
- Proof: Elysian (claims audited up to 16x faster, average claim over 5,400 pages), Newfront.

**Wealth management / RIA back-office**
- Docs: custodial statements, account-opening forms, tax documents.
- Pain: heavy manual data entry, compliance-grade accuracy, cannot share client data freely.
- Angle: extract custodial statements; split multi-document uploads; export clean data to planning tools.
- Proof: LEA (50 percent reduction in manual data entry, 5 hours saved per client per month, integrated in under one week, serving RIAs with $10B+ AUM).

**Banking / lending / mortgage (INTERNAL)**
- Docs: loan files, mortgage packets, bank statements, KYC documents, invoices.
- Pain: multi-format mortgage docs, manual review of exceptions, KYC at scale, SEC 17a-4 record-keeping.
- Angle: parse loan documents at scale; reduce manual review of extraction exceptions; consistent accuracy across formats.
- Proof: a Fortune 10 enterprise, large-bank loan workflows.

**Accounting / AP automation / tax tech**
- Docs: invoices, receipts, purchase orders, tax forms.
- Pain: format variation across vendors, line-item extraction, feeding ERP or AP systems.
- Angle: extract invoice and PO line items; handle format variation; feed clean data into AP and accounting workflows.

**KYC / identity / AML**
- Docs: IDs, proof-of-address, corporate formation documents.
- Angle: extract identity and corporate documents with the accuracy and audit trail compliance demands.

**Workflow automation / horizontal platforms**
- Docs: whatever the platform's users upload (PDFs, spreadsheets, Drive and Gmail attachments).
- Pain: in-house PDF support breaks on edge cases; juggling multiple unreliable parsers; fragmentation.
- Angle: one reliable parsing layer that "just works" across every customer vertical; agent-ready outputs with schema and citations.
- Proof: Stack AI (5M+ documents processed), Gumloop (used by teams at Instacart and Webflow).

**Government / defense / public sector**
- Docs: forms, filings, records, often in environments with no external egress.
- Angle: on-prem and air-gapped parsing with zero egress and custom SLAs.
- Proof: Scale AI runs Reducto on-prem inside air-gapped environments for public-sector work.

**AI infrastructure / dev tools / vertical AI agents**
- Docs: their customers' documents flowing through a RAG or agent pipeline.
- Pain: building and maintaining ingestion in-house pulls engineers off the product; accuracy plateaus; keeping pace with new VLMs is a full-time job.
- Angle: stop building ingestion in-house; Reducto as the dedicated ingestion team; schema-enforced, citation-backed outputs for agents.
- Proof: Mercor, Scale AI, the build-versus-buy thesis.

## 8. Pains by persona

For the openers. The opener's job is to make the reader recognize a pain they already have, not to sell.

**DOER pains**
- Parsing edge cases (tables, handwriting, multi-column, rotated text) eating more engineering time than anyone budgeted.
- Brittle regex or RPA that breaks when a document format shifts.
- Maintaining OCR and chasing new vision-language models instead of shipping features.
- Noisy, badly parsed data quietly degrading their RAG or LLM output.
- Exception handling where the real work hides; being the bottleneck.

**LEADER pains**
- AI giving a wrong answer that traces back to a parsing or extraction failure (the silent killer of AI accuracy).
- Engineers spending time on undifferentiated ingestion infrastructure instead of the product.
- Scaling document volume without adding headcount.
- Embarrassing, visible failures (a wrong number surfaced to a customer or to leadership).
- Compliance and audit risk; needing every output traceable to a source.
- Accuracy as a competitive edge they can sell to their own customers.

## 9. Proof points and credibility anchors

Named customers shown publicly: Harvey, Scale AI, Vanta, Toast, JLL, Vise, Mercor, Rogo, Newfront, Medallion, Legora, Levelpath, Laurel, Zip, Anterior, Supio, Airtable, plus an undisclosed Fortune 10.

Quantified outcomes (cite only the one that fits the target's vertical):
- Anterior (healthcare prior auth): 99.24 percent extraction accuracy, 95 percent of documents within a 1-minute SLA, fewer than 0.1 percent of reviews flawed by ingestion, 20,000+ clinical documents.
- Benchmark (investment diligence): 3.5M pages per year, IC material creation cut from one week to under 2 hours.
- Elysian (insurance claims): audits up to 16x faster, average claim over 5,400 pages.
- LEA (wealth management RIA): 50 percent less manual data entry, 5 hours saved per client per month, integrated in under one week.
- Stack AI (workflow automation): 5M+ documents processed.
- Vanta: "the most accurate document parsing solution we've evaluated."

Rule: only name a customer or metric when it genuinely matches the target's space. A relevant proof point builds trust; a generic or mismatched one reads as a template.

