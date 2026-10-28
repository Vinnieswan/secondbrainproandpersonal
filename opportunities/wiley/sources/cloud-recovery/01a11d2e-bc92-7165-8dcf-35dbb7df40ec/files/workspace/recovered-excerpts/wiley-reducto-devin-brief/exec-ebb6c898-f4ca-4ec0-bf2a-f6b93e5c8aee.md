# Historical file excerpt: wiley-reducto-devin-brief

Original path: /workspace/wiley-reducto-devin-brief.md
Source: Codex app command-output record exec-ebb6c898-f4ca-4ec0-bf2a-f6b93e5c8aee in turn 01a11e63-3766-75b3-bbc3-c835835d9e0e.
Read command: `/bin/bash -lc "sed -n '220,260p' /workspace/wiley-reducto-devin-brief.md"`
Provider truncation: false.
This is a retained file read/excerpt, not a complete current file or meeting transcript. Source text follows without editorial repair.

---

This model/version detail belongs in internal preparation and the expandable provenance panel. The main visitor flow can simply say “Actual Reducto output” with processing metadata available.

#### Tables: merging is a feature to test

The [table-output documentation](https://docs.reducto.ai/configs/parse/table-output-formats) supports multiple output formats. HTML is useful for spanning cells and complex headers. `formatting.merge_tables` evaluates consecutive tables for continuation, and the docs explicitly warn that incorrect merges can occur. Include both a true continuation and adjacent similarly shaped tables that should remain separate. Preserve source fragments for the logical merged table; do not invent fragment anchors if the response does not provide them.

`jsonbbox` is documented as unsupported on r-1. An HTML table rendering and a separate cell export must represent actual outputs or clearly labeled transformations; they should not be mislabeled as a native format the model did not return.

#### Charts: descriptions and numerical extraction are separate

The [chart configuration](https://docs.reducto.ai/configs/parse/chart-extraction) documents three different things: native figure descriptions, prompted figure processing, and advanced numerical chart extraction. The numerical setting is `enhance.agentic: [{ "scope": "figure", "advanced_chart_agent": true }]`.

Current documented numerical support includes vertical bars, lines, areas, combinations, and time/log/dual-axis cases. Sparse scatter is partial. The advanced pipeline skips or falls back for some types, including horizontal bars, pie/radar/density/flow charts, and multi-chart images. Dense overlapping scatter and same-color dashed/solid series can be difficult. A multi-panel scholarly figure may need separately identified/cropped plots before a numerical experiment.

Advanced output is a Markdown table: x-axis values appear in rows and series in columns. Some bars use `(bottom, top)` ranges; decode these correctly before replotting. Do not treat absence as zero. Distinguish “returned figure description” from “recovered numeric series.”

The [December 3, 2025 chart research post](https://reducto.ai/blog/reducto-chart-extraction) explains component-specific models for axes, ticks, legends, and series, and demonstrates replotted difficult charts. Use it as technical explanation and vendor-published example evidence, not an independent comprehensive accuracy benchmark. The viewer should make numerical inspection possible rather than merely draw a convincing graph.

#### Equations and chemistry remain empirical evaluation tasks

The primary documentation reviewed does not establish a universal LaTeX-output guarantee or equation-specific accuracy benchmark. Actual mathematical content can still be showcased if returned and reviewed. Source crops, raw strings, rendered notation where supported, and human-review observations together make an honest demonstration.

Similarly, no verified general Parse capability here establishes chemically correct molecular graphs, SMILES/InChI, stereochemistry, or reaction interpretation. Use the chemistry lane to show source preservation and context, then evaluate any specialist representation separately.

#### Three distinct evidence sources

| Evidence | What it supports | How to present it |
| --- | --- | --- |
| [micro1 LongExtractionBench](https://www.micro1.ai/benchmark/long-extraction) | Deep Extract structured extraction on long, dense documents. Main table: 225/225 completions, 99.6% precision, 99.6% recall, 99.3% leaf accuracy. Corpus averages 358 pages/document. | “Evidence on long, dense extraction workloads.” State task and corpus; link methodology. |
| [RD-TableBench](https://reducto.ai/blog/rd-tablebench) and [official repository](https://github.com/reductoai/rd-tablebench) | Vendor-created open benchmark of 1,000 human-annotated complex table images, with hierarchical row/cell similarity evaluation. | “Table parsing research and reproducible evaluation.” Explain that table similarity is not per-cell accuracy or proof of full-article continuation performance. |
| [GDP.pdf downstream experiment](https://reducto.ai/blog/reducto-raises-frontier-model-accuracy) and [harness](https://github.com/reductoai/gdp-pdf-benchmark) | Reducto reports improved professional-document question answering when parsed context is added, including a reported 13.6-percentage-point STEM/Research improvement. | Optional evidence-library material. Say “Reducto reports,” retain methodology caveat, and avoid forecasting the same improvement for Wiley. |

**micro1 governance:** Reducto commissioned the benchmark and created components of the methodology. micro1 sourced documents, reconciled/verified model-drafted ground truth, performed diligence, and published the results. Disclose that sponsorship in the benchmark card's context rather than implying an entirely unaffiliated evaluation. Use the main full-corpus result table; adjacent common-subset prose contains inconsistent values. No metric from this benchmark proves Wiley-specific parsing, equation, chemistry, or chart performance.

**GDP.pdf method caveat:** The June 16, 2026 article describes matched experiments in prose, but chart captions also attribute native-PDF baselines to Surge's leaderboard. The repository has a two-arm runner, but the research did not locate published result artifacts establishing those exact headline comparisons. This is useful hypothesis support; the site's main proof should remain actual scientific examples and a controlled Wiley evaluation. Omit the numerical uplift from the hero.

#### Async, batch capacity, and pricing

[Async docs](https://docs.reducto.ai/workflows/async-overview) document `POST /parse_async`, job IDs, and retrieval through `GET /job/{job_id}`. Support pending/running/completing/completed/failed states. Polling with backoff is sufficient for a small preparation workflow; signed webhooks and idempotent handling are appropriate when an owner ingestion service needs them.

[Request rate limits](https://docs.reducto.ai/reference/rate-limits) and [execution concurrency](https://docs.reducto.ai/reference/throttling) describe different controls. Queue acceptance is not proof of completed throughput. Assess the agreed document set and available account capacity rather than extrapolating from customer examples or marketing volume.
