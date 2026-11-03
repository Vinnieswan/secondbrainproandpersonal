# Reducto Grounding

Source-of-truth references for the Reducto synthesis layer. Load this in Step 5. Never fabricate analogues or capabilities — if a source is unreachable, flag it in Source Coverage and proceed.

## Customer Analysis Sheet (analogues — single source of truth)

- **URL**: https://docs.google.com/spreadsheets/d/1bjMuf_xCi4sFBL_T1aTYECqlYCsX93arnh8-dHOVbWM/edit
- **Sheet ID**: `1bjMuf_xCi4sFBL_T1aTYECqlYCsX93arnh8-dHOVbWM`
- **Canonical tab**: "Customer Analysis" — one row per customer. Other tabs are pre-aggregated industry views, useful for fast scanning.
- **Columns**: `Customer Name`, `Domain`, `Industry Segment`, `Reducto Value Proposition`, `End Customers Served`, `What Is Hard About Their Documents`, `Use Cases Reducto Enables`.
- **How to fetch**: `Google Drive:read_file_content` with the Sheet ID.
- **If it truncates** (large sheets can get cut off): fall back to the browser CSV-export trick — open `https://docs.google.com/spreadsheets/d/1bjMuf_xCi4sFBL_T1aTYECqlYCsX93arnh8-dHOVbWM/gviz/tq?tqx=out:csv&sheet=Customer%20Analysis` and read the CSV.
- **If unreachable**: proceed without analogues, flag it in Source Coverage. Never invent a customer.

Industry segments in the sheet (~49 customers): Legal, Financial Services, Insurance, Healthcare, High-Tech, Cross-Industry. Recognizable end customers that carry social proof include names like Harvey, Legora, Bridgewater, Robinhood, Mercury, A&O Shearman — name them when an analogue serves a prospect-relevant logo.

## Analogue priority order

Pick 1–3 analogues, strongest first:

1. **Same end-customer profile** — prospect sells to law firms → pick a Reducto customer that also sells to law firms. Documents and buyers rhyme. Strongest.
2. **Same document type and complexity** — same hard-document profile (e.g., nested redlined contracts; ACORD/SOV tables; handwritten field forms), regardless of industry.
3. **Same industry segment** — weakest fallback; still useful when 1 and 2 don't match.

A forced weak analogue is worse than honesty. If none fit cleanly, say so and note what shape of analogue would help.

## Reducto capabilities (capability claims — single source of truth)

Canonical: https://docs.reducto.ai/overview — `web_fetch` it at the start of Step 5 to ground capability claims. If unreachable, use this list:

- **Precise document parsing** — text + layout + reading order preserved across multi-column, dense, mixed-format PDFs.
- **Table extraction** — nested tables, merged cells, financial tables with footnotes and cross-references.
- **Handwriting recognition** — physician notes, field forms, annotated contracts, signatures.
- **Form parsing** — fixed and semi-structured forms (ACORD, KYC packets, claims forms, regulatory submissions).
- **Chunking for downstream LLM use** — semantically coherent chunks with metadata for RAG / agent pipelines.
- **Schema-based extraction** — pulling specific fields into a defined JSON schema.
- **Citation grounding** — output preserves source location for downstream Q&A and agents with provenance.

## The wedge logic (how to map all of this)

- An **agent** is only as reliable as the parsing under it — garbage extraction → hallucinated or wrong agent actions. That's why a prospect building document agents (research Section 4) is a strong Reducto fit: Reducto is the accuracy layer their agent depends on.
- **High-volume + high-stakes documents** are where misparse cost compounds: a 1% error rate over millions of documents, on documents that drive revenue or regulatory exposure, is a real number. Lead the business case there.
- The **likely incumbent** is usually legacy OCR (AWS Textract, Adobe Extract, Tesseract), an in-house parser, or a general-purpose LLM (e.g. GPT-4V) misused for extraction. Reducto's win is accuracy on *their specific* hardest documents, not a generic comparison.
