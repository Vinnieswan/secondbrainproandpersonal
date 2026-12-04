# Reducto public rate card, benchmarks and security: verification for the Plante Moran landing page

Retrieved Dec 4, 2026, 5:05 p.m. ET by a web-fetch subagent of this session reading the public pages directly. This is a structured summary with exact figures, not a copy of the pages. Contracted rates can differ from list; Growth and Enterprise rates are custom.

## Rate card: https://docs.reducto.ai/reference/credit-usage (effective Sept 1, 2026)

| Product | List price | Notes on the page |
| --- | --- | --- |
| Parse r-1 | $10 / 1,000 pages | OCR data, `embed_pdf_metadata` and Parse citations included |
| Parse r-1 mini | $1 / 1,000 pages | OCR data/citations add-on $1 / 1,000 pages. **Does not process spreadsheets** |
| Legacy Parse | $15 standard / $30 complex per 1,000 pages | 2x for agentic modes |
| Prompted blocks / custom regions | $5 / 1,000 blocks | Add-on, r-1 and r-1 mini |
| Advanced chart agent | $0.06 per chart | On top of the page rate |
| Extract | $20 / 1,000 pages | Surcharge above 100 fields per page; no extra parse cost |
| Deep Extract | $40 / 1,000 pages | Not eligible for the batch queue |
| Split / Deep Split | $20 / $40 per 1,000 pages | No extra parse cost |
| Classify | $7.50 / 1,000 pages | First 5 pages by default |
| Deep Classify | **$30** / 1,000 pages on docs; **$15** on reducto.ai/pricing | **Conflict: don't quote until resolved** |
| Edit | $60 / 1,000 pages; $15 prefilled | — |
| Batch queue | 20% off Parse (r-1, r-1 mini) and Extract | 12-hour completion guarantee; Deep Extract excluded |
| Spreadsheets | Cells converted to pages | 1,000 cells/page (accurate clustering), 5,000 (fast/disabled) |

## Pricing page: https://reducto.ai/pricing

- **Standard:** pay-as-you-go, $150 in free usage.
- **Growth:** custom pricing; volume discounts, ZDR, BAA, EU/AU data residency, premium rate limits.
- **Enterprise:** custom pricing; VPC and on-prem, custom MSA and SLA, SSO/SAML.
- **Migration credits:** up to $5,000 for customers moving from another document processor.
- **Concurrency (Standard):** 500 pages for r-1, 50 for r-1 mini (US; EU is half).

## Public benchmarks and claims

| Claim | Source | Date | Caveat |
| --- | --- | --- | --- |
| RD-TableBench: 1,000 hand-labelled complex tables; Reducto 90.2% average table similarity, vs Azure, Textract, GPT-4o, Google Document AI, Unstructured, Chunkr, LlamaParse | https://reducto.ai/blog/sota-table-parsing ; https://reducto.ai/blog/rd-tablebench | Results as of Nov 4, 2024 | Competitor scores are only in images. Two years old |
| r-1: 20% lower error rate than legacy agentic pipelines; "1 cent per page, all in"; "up to 6x cheaper" | https://reducto.ai/blog/parse-r-1-model | Sept 2026 | Self-comparison; chart is an image |
| BenchBench: 8 parsers × 12 public benchmarks, tilt robustness | https://reducto.ai/blog/benchbench-document-parsing-benchmarks | Nov 17, 2026 | Authors disclose that they sell Reducto and wrote the judge; scores are in images |
| GDP.pdf: frontier models score under 30% on 100 real professional documents; +9 points with Reducto parse | Blog listing excerpt only | Jun 16, 2026 | Post not fetched; verify before use |

## Security: https://trust.reducto.ai

SOC 2 Type 2 and HIPAA attestation, with a SOC 2 bridge letter through Nov 30, 2026. Subprocessors include AWS, Google Cloud, OpenAI and Anthropic (Anthropic not used on the EU endpoint). Baseten will be added around Dec 19, 2026 for the US endpoint. Deployment options are on the pricing page (ZDR, BAA, EU/AU residency, VPC and on-prem).

## Not available

https://reducto.ai/benchmarks returns 404. The RD-TableBench Hugging Face card has no README or scores (license CC BY-NC-ND 4.0).
