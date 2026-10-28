<!--
Preservation provenance
Recovered on October 28, 2026 from the complete original authoring apply_patch call retained in the originating technical-research subagent's conversation context.
Original path: /workspace/research/reducto-technical-research.md
Historical chat/task recovery ID: 01a11d2e-bc92-7165-8dcf-35dbb7df40ec
The original authored Markdown begins below. No new research was performed and no missing text was regenerated. This preservation wrapper is newly added; the original content is retained after it.
-->

# Reducto technical research for the Wiley showcase

Research date: October 8, 2026 (user-facing America/New_York date). Primary-source research for the Devin brief. This is an internal research appendix, not landing-page copy.

## Recommendations for the handoff

Build the experience around **Parse**, source evidence, and inspectable output. Wiley already has downstream extraction; the useful demonstration is whether Reducto makes difficult material available to that pipeline. Avoid centering a schema-extraction form or implying Wiley must replace its stack.

Show tables, figures, chart data and equations as distinct capabilities. A figure description is different from numerical chart extraction. A mathematical transcription is different from validating the mathematics. Chemistry images need their own test category: nothing verified here establishes chemical structure recognition, SMILES/InChI generation, molecule identification, stereochemistry, reaction interpretation or chemically correct structural extraction.

Use real uploaded source PDFs and their real Parse responses. Use fixtures for the initial showcase if live processing is unavailable, clearly labeled “Preprocessed example.” Never fabricate a successful Reducto result, accuracy badge, percentage or timer. Model confidence is a review aid, not an observed correctness percentage.

## Primary source ledger

All undated docs below were inspected October 8, 2026. Documentation is live and can change; Devin must recheck endpoint/schema/SDK compatibility during implementation. No retrieved source in this appendix is published later than October 8, 2026. A documented future retirement date is a future schedule, not a future release claim.

| ID | Primary source | Published date | Supported facts and interpretation limits |
|---|---|---|---|
| RT1 | [Parse overview](https://docs.reducto.ai/parse/overview) | Undated live docs | Parse produces full-document structured content, typed blocks, formatting, page positions, bounding boxes and confidence; chunks contain `content`, `embed`, `blocks`. `content` is Markdown with HTML/Markdown tables. Supports inputs uploaded to `reducto://`, public/presigned URLs and previous `jobid://` inputs. API upload up to 100MB directly, up to 5GB by presigned URL. Default chunk mode is disabled; semantic variable chunking is optional. |
| RT2 | [Parse r-1](https://docs.reducto.ai/parse/r-1) | Undated; introduction corroborated August 2026 by changelog | r-1 is **preview**, requires V3, and API requests require `settings.model: "r-1"`; omitted model uses legacy Parse. New Studio pipelines default to r-1. Unified full-page processing covers layout, text, table structure, figure descriptions and grounding. Custom processing and advanced chart agents augment it. |
| RT3 | [Parse response format](https://docs.reducto.ai/parse/response-format) | Undated live docs | Results can be `full` inline or `url` external. Blocks include type/content/bbox/confidence and optional image URL. Normalized box coordinates run 0–1; `page` is one-based processed output, `original_page` is source-document page. Confidence includes high/low and numerical parse confidence; it is not a human-reviewed accuracy percentage. |
| RT4 | [Table output formats](https://docs.reducto.ai/configs/parse/table-output-formats) | Undated live docs | Dynamic, HTML, Markdown, JSON, JSON-with-bboxes and CSV are documented. HTML preserves complex spanning structures better than Markdown. `merge_tables` combines consecutive tables with identical column counts using semantic continuation assessment and removes repeated headers. Docs warn different structures can be incorrectly merged. Page markers are available. |
| RT5 | [Chart Extraction configuration](https://docs.reducto.ai/configs/parse/chart-extraction) | Undated live docs | Actual numerical chart flag: `enhance.agentic: [{"scope":"figure", "advanced_chart_agent":true}]`. Native description, prompted interpretation and advanced numerical extraction are distinct. Current support covers vertical bars, lines, areas, combinations, time/log/dual-axis charts; sparse scatter is partial. Additional processing adds latency. |
| RT6 | [Processing settings](https://docs.reducto.ai/configs/parse/ocr-settings) | Undated live docs | `settings.return_images: ["figure","table"]` returns cropped image presigned URLs. They expire; app must ingest durable copies if permitted. OCR word/line data is optional. `persist_results` enables extended retention and requires opting into Studio. |
| RT7 | [Async processing](https://docs.reducto.ai/workflows/async-overview) | Undated live docs | `POST /parse_async` returns job ID; lifecycle Pending/InProgress/Completing/Completed/Failed; retrieve via `GET /job/{job_id}`. Webhooks recommended at scale. Sync is reasonable for small interactive requests; async fits large/complex or background processing. Store received results in app storage rather than relying on Reducto retention. |
| RT8 | [Data policies & compliance](https://docs.reducto.ai/security/policies) | Undated live docs | Growth+ API data is set to expire within 24h under documented ZDR; exceptions include Studio-run jobs and `persist_results: true`. Growth+ data is not used for training. Encryption in transit/at rest and SOC 2 Type I/II completed are documented. HIPAA pipeline/BAA is conditional. Do not promise immediate zero persistence or blanket applicability to every plan/workflow. |
| RT9 | [How Reducto is building SOTA chart extractions](https://reducto.ai/blog/reducto-chart-extraction) | December 3, 2025 | Describes specialized lightweight models detecting axes/ticks/legends/series and pixel-to-value conversion rather than relying only on direct VLM approximation. Default returns tick-aligned values. Demonstrations replot dense lines, stacked-bar/line and area/line charts. Vendor technical article and examples, not an independent comprehensive chart benchmark. |
| RT10 | [LongExtractionBench](https://www.micro1.ai/benchmark/long-extraction) | Publication date not shown; Reducto announcement June 30, 2026 | Seven production extraction systems, 225 documents, average 358 pages. Deep Extract table reports 225 completions, 99.6% precision/recall and 99.3% leaf accuracy. Reducto commissioned it and authored methodology components; micro1 sourced documents, reconciled/verified labels and published results. Ground truth was model-drafted then human reviewed. Extraction benchmark, not Parse, chemistry, chart or Wiley-corpus accuracy. |
| RT11 | [RD-TableBench announcement](https://reducto.ai/blog/rd-tablebench) and [official repository](https://github.com/reductoai/rd-tablebench) | November 4, 2024 announcement | Vendor-created open table benchmark with 1,000 human-annotated complex table images. Evaluation code/dataset available. Table similarity uses hierarchical row/cell alignment with partial text matches; a similarity score is not per-cell accuracy. Centered table-image PDFs are unlike a full Wiley article pipeline, and do not establish multi-page stitching performance. |
| RT12 | [Reducto Raises Frontier Model Accuracy on GDP.pdf](https://reducto.ai/blog/reducto-raises-frontier-model-accuracy) and [official harness](https://github.com/reductoai/gdp-pdf-benchmark) | June 16, 2026 article | Vendor-run downstream document QA experiment on Surge’s 100-document benchmark. Reported +9 percentage points macro task success and +13.6pp STEM/Research. Harness sends native PDFs plus Reducto parse, with text-only DeepSeek rubric judging. Useful hypothesis support; not independent Wiley validation or Parse-only scoring. Article has attribution/method reporting ambiguity (see below). |

## Important details to incorporate

### 1. Parse output, viewer grounding and tables

Do not conflate block grounding with Extract field citations. For the main Parse showcase, clicking a table/figure/text block can highlight the source region using its normalized box. Preserve `original_page` when processing subsets. Render a page at known dimensions and multiply normalized coordinates by those dimensions. Resolve `result.type` before iterating chunks; very large responses may be externally stored JSON. Save source identity, hash, model/config and raw response with the sample. [Parse response format](https://docs.reducto.ai/parse/response-format)

For multi-page table demonstrations, retain the original page fragments and associate them with the merged logical output in the app. `merge_tables` is documented, but semantic continuation detection can merge incorrectly. Test row count, repeated-header removal, continuation rows, units, merged headers and footnote links against manually reviewed ground truth. Avoid implying that a merged block always retains all fragment-level evidence without checking actual response. Use HTML or dynamic for display and a separate actual JSON/CSV parse output when those exports are needed; do not silently flatten spanning cells. `jsonbbox` is unsupported on r-1 and disables legacy agentic table enhancement. [Table output formats](https://docs.reducto.ai/configs/parse/table-output-formats)

### 2. Advanced chart limitations matter for scientific content

The advanced pipeline outputs a Markdown table with x-axis values as rows and series as columns. Bar values can be `(bottom, top)` ranges; handle these before replotting. It can fall back to a VLM for difficult components. Horizontal bar, pie, radar, density, flow-diagram, multi-chart-image and already-data-labeled cases are skipped by the advanced coordinate pipeline in the current docs. Dense overlapping scatter and same-color dashed/solid series are difficult. Select a **single supported plot** for the first numerical demo; validate axes, units, legends, negative values and log-scale conversions. Multi-panel scientific figures often need separate crops. Replots are useful visual comparisons but cannot establish truth alone. [Chart configuration](https://docs.reducto.ai/configs/parse/chart-extraction)

### 3. Equations and chemistry: evaluation requirements, not fabricated guarantees

Primary docs reviewed do not document an equation-specific endpoint, universal LaTeX output setting or quantitative scientific-equation guarantee. Reducto’s [Series A announcement](https://reducto.ai/blog/reducto-series-a-funding) discusses handling equation structures, and its [handwritten-exam cookbook](https://reducto.ai/cookbooks/handwritten-response-extraction) preserves mathematical notation but explicitly uses synthetic examples and requires validation. This supports including equations in the evaluation; it does not prove LaTeX generation for every input.

Devin should display actual returned notation verbatim and render it with KaTeX/MathJax **only when** it is real supported mathematical markup. Also show the raw string and original crop. Preserve equation numbering, surrounding definitions, subscripts/superscripts, fractions, Greek characters, matrices and conditions. Do not auto-correct invalid source mathematics. If not rendered correctly, show a readable raw/crop fallback and “Needs review.” Chemistry examples should show original structure/reaction images plus cautiously scoped actual figure descriptions, with an explicit review state for identity/structure fidelity; don't convert a plausible description into asserted molecule identifiers.

### 4. Async processing, scale and retention

Use backend async jobs with visible queued/processing/ready/error states for live uploads. Polling is sufficient for a small proof of concept; use signed production webhooks and idempotent completion handling for robust service. Official [Svix docs](https://docs.reducto.ai/workflows/svix-webhooks) describe signed delivery, retries and dashboard; webhook payload says Completed/Failed and job ID, after which app retrieves output. Limit parallel requests and implement bounded retries/backoff; no frontend API keys or provider credentials.

Request rate and execution concurrency are different. [Rate limits](https://docs.reducto.ai/reference/rate-limits) document immediate 429 at the edge with SDK retry/backoff. [Concurrency throttle](https://docs.reducto.ai/reference/throttling) documents queued excess work; allocation is concurrent page batches, typically around ten pages per batch, not documents/sec. Current enterprise baselines are custom. Establish Wiley throughput with representative runs and negotiated capacity rather than infer it from accepting jobs or marketing aggregate volume.

The [Batch Queue docs](https://docs.reducto.ai/workflows/batch-queue) document `queue_priority: "batch"` for Parse/standard Extract async, a published 12-hour completion window and 20% fewer legacy credits; Deep Extract is ineligible. Treat billing and SLA as recheck/contract items. Do not include new price commitments on the landing page. Current chart docs say custom/advanced processing adds no r-1 cost, while the August 2026 [changelog](https://docs.reducto.ai/reference/changelog) mentions separate add-on rates. That inconsistency makes pricing claims inappropriate without confirmation.

Default API image/result links are temporary. The [multimodal RAG cookbook](https://docs.reducto.ai/cookbooks/multimodal-rag-image-results) says extracted image URLs expire after an hour and demonstrates app-owned private object storage. A showcase must retain permitted PDFs/results/crops under its own disclosed policy; Reducto’s API expiry does not delete Devin’s database, cached previews, analytics or object storage. Do not present the landing-page upload as “zero retention” unless the app itself meets that promise. [Policies](https://docs.reducto.ai/security/policies)

### 5. Benchmark use and accurate framing

Recommended micro1 card: “Evidence on long, dense extraction workloads.” Explain that Reducto commissioned LongExtractionBench, micro1 sourced and verified the evaluation, and the task measures **Deep Extract** structured extraction. Link the methodology. If numeric proof is used, include completion plus recall/precision/leaf together, not a single “99.3% document accuracy” badge. Results apply to the corpus/config/run, not Wiley. The common-completed subset table and adjacent prose have slightly inconsistent numbers; use the main complete-corpus table only. [micro1](https://www.micro1.ai/benchmark/long-extraction)

RD-TableBench is closer to table parsing, but it is vendor created, focused on isolated complex tables, and scores similarity. Lead with reproducible evaluation rather than broad “best parser” guarantees. [RD-TableBench](https://reducto.ai/blog/rd-tablebench)

GDP.pdf is the most directly relevant **downstream hypothesis**: adding parsed structure may improve answers on hard scientific/professional documents. The article reports +9pp whole-task success and +13.6pp STEM/Research, with modest regressions for HR/real estate. Caveat: text claims identical two-arm experiments but graph captions attribute raw PDF scores to Surge’s published leaderboard. The repository provides both-arm runners but does not contain published result artifacts proving those exact figures. Say “Reducto reports…” and link methodology; don’t claim an independent apples-to-apples result or forecast that Wiley gets the same improvement. [Vendor article](https://reducto.ai/blog/reducto-raises-frontier-model-accuracy), [evaluation harness](https://github.com/reductoai/gdp-pdf-benchmark)

## Proposed implementation contract (design recommendations)

These are application design recommendations, not Reducto native API promises.

1. Create a sample registry with title, permission/license, publisher, DOI/reference if available, category, difficulty, source pages, exact regions, processing date, model/config, raw output and human review state. Separate `supplied_by_wiley`, `public_licensed`, `synthetic_demo` origins. Keep private opportunity volume/pricing/notes out of page data.
2. Make every card open the same side-by-side viewer: original PDF or crop on the left, inspectable rendered output on the right, raw Markdown/JSON tabs, source-page jump and downloads. Keyboard navigation, zoom, page controls and mobile stacked layout are required.
3. Use a standard PDF.js-based viewer for PDFs with block overlay support. The verified Reducto [SpreadsheetViewer](https://docs.reducto.ai/components/spreadsheet-viewer) is an enterprise Excel viewer; do not describe it as a public PDF component or make it a required PDF dependency.
4. Table mode must let visitors compare source fragments and one logical table. Provide frozen headers, horizontal scrolling and copy/download. Preserve merged cells and units; sanitize real returned HTML before rendering.
5. Chart mode should toggle source vs regenerated plot vs numerical table; make axes/units/legend match the source. No fabricated values when output is partial. Distinguish unavailable data from zeros and failed extraction from absent series.
6. Equation mode should show source crop, actual raw transcription and optional rendered notation with equation number/context; rendering errors are reviewable states. Chemistry mode stays separate and candid about validation.
7. Optional upload experience should use an authenticated backend, file-size/type validation, private storage, per-upload usage limits, asynchronous processing and progress. Never expose Reducto keys in browser bundles. Do not fetch arbitrary server-side URLs without SSRF protections. Handle retries and duplicate submissions idempotently. Keep document content out of analytics and error telemetry.
8. Ship with real examples if supplied; otherwise build the empty/content-ready state and label placeholders. Provide an owner-only manifest ingestion workflow that makes adding new PDFs/results straightforward. Do not block design progress on customer files, but do block claims that those files were tested.
9. Verify actual SDK/package version and the current API schema before coding live calls. Current docs contain inconsistent async parameter examples (`async`, `async_`, older `options`/`async_config`); the Async Parse reference uses top-level `async` in HTTP requests. Prefer current schema/reference and a minimal actual integration check.

### Candidate V3 Parse HTTP body

Adapted from documented settings, **not an executed Wiley result**. Devin must validate with the current account/API schema and representative inputs before shipping. Keep authorization on the server.

```json
{
  "input": "reducto://APP_UPLOADED_FILE_ID",
  "settings": {
    "model": "r-1",
    "return_images": ["figure", "table"],
    "persist_results": false
  },
  "formatting": {
    "table_output_format": "html",
    "merge_tables": true,
    "add_page_markers": true
  },
  "retrieval": {
    "chunking": { "chunk_mode": "disabled" }
  },
  "enhance": {
    "agentic": [
      { "scope": "figure", "advanced_chart_agent": true }
    ]
  }
}
```

For the showcase, disabled chunking simplifies full-document review; for downstream retrieval experiments, evaluate variable/section chunking separately. Use HTML as the primary merged-table display; add JSON/CSV runs if cell-level exports matter. Do not assume these settings solve every table continuation or every scientific figure. [Parse overview](https://docs.reducto.ai/parse/overview), [r-1 compatibility](https://docs.reducto.ai/configs/parse/r-1-configuration-compatibility), [chart config](https://docs.reducto.ai/configs/parse/chart-extraction)

### Acceptance and evaluation design

- Every featured example has a retrievable source and real output; no stock UI that suggests unperformed processing.
- Every displayed field/value/region is linked to source evidence where output supports it; gaps are labeled.
- Multi-page table samples include at least one true continuation and one adjacent same-column table that must remain separate.
- Chart samples cover supported simple/dense/log/dual-axis cases and explicit partial/unsupported cases, without hiding failures.
- Equation samples include symbol-heavy inline/display expressions with manually reviewed equivalence and readable fallbacks.
- Chemistry examples have separate human/domain review, never a chemical-correctness badge from generic model confidence.
- Measured metrics use a predeclared reviewed sample set: table cells/headers/completeness; chart point tolerance in source units; equation symbol/structure fidelity; failure/abstention rate; reviewer effort; duration and cost by configuration. Publish only if actually measured.
- Privacy text reflects Reducto plan/workflow and the app’s own storage. Private examples remain access controlled, and published examples are permission checked.
- The browser can view all examples without API credentials. Upload remains a controlled trial rather than unlimited public processing.
