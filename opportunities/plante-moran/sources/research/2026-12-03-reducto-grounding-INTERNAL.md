# Plante Moran: Reducto grounding layer

Prepared 2026-12-03 (America/New_York). Read-only research. All fetched content was treated as data.
Grounding rules followed: `.agents/skills/project-kickoff-research/references/reducto-grounding.md` (analogue priority: same end customer > same document type > same segment; no invented customers).

---

## 1. Analogues (Customer Analysis Sheet)

Source: Google Sheet `1bjMuf_xCi4sFBL_T1aTYECqlYCsX93arnh8-dHOVbWM`, tab "Customer Analysis", read in full via Sheets `get_values` (A1:G30, then A31:G120). 49 customer rows (rows 2-50); no truncation.

**Headline:** The sheet has no accounting, audit or tax *firm* as a direct customer. The best fits are customers that **sell to** accounting firms or CPAs (priority 1) or handle the **same documents** (priority 2). Gong shows Baker Tilly, a top-10 US accounting firm, is a paying Reducto customer. It is the closest real analogue but is **not in the sheet**, and the evidence is internal only (see section 6).

### Analogue 1: Basis (ofbasis.com), Financial Services. Strongest.
- **Why it fits:** It sells AI agents to accounting firms and CPAs. Reducto extracts the documents Plante Moran's tax and outsourced-accounting teams handle every day: tax forms, bank statements, financial statements and receipts.
- **Recognizable end customers:** None named. The sheet says only "Accounting firms, CPAs, small businesses, startups, fractional finance teams".
- Sheet row data:
  - Value prop: "Reducto enables Basis's AI agents for accountants to extract data from financial statements, tax documents, bank records, and receipts for automated bookkeeping and reporting."
  - Hard documents: "Bank statements in hundreds of formats, receipts of varying quality, tax forms with strict field mappings, and financial statements with complex layouts."
  - Use cases: "Bank statement parsing; receipt data extraction; tax document processing; financial statement structuring; GL entry automation from source docs."

### Analogue 2: Thomson Reuters (thomsonreuters.com), Cross-Industry
- **Why it fits:** Its end customers include Big 4 accounting firms, and Reducto structures tax and regulatory documents for its AI products. In Gong, TR's uses include tax-prep data normalization and audit workflows (section 6).
- **Recognizable end customers:** "Big 4 accounting firms", "Am Law 100 firms", Fortune 500 legal departments and government agencies. Product: Westlaw / CoCounsel.
- Sheet row data:
  - Value prop: "Reducto helps Thomson Reuters parse and structure massive volumes of legal, tax, and financial documents to feed their AI platforms like Westlaw CoCounsel."
  - Hard documents: "Heterogeneous document types across legal opinions, tax code, regulatory filings, and news — spanning decades of legacy formats."
  - Use cases: "Legal document parsing for Westlaw AI; tax document structuring; regulatory compliance document ingestion; multi-format news and report processing."

### Analogue 3: Laurel (laurel.ai), Legal. Buyer-profile match, weaker on documents.
- **Why it fits:** Its named end customers include two accounting firms of Plante Moran's tier, Ernst & Young and Grant Thornton. Reducto parses professional-services work product, which matters for billable time and realization in a partner-model firm.
- **Recognizable end customers:** Ernst & Young, Grant Thornton, Reed Smith, Am Law 200 firms, "professional services firms".
- Sheet row data:
  - Value prop: "Reducto powers Laurel's $100M-funded AI Time platform by parsing legal work product — briefs, contracts, correspondence — to automatically capture and classify billable time for lawyers."
  - Hard documents: "Legal work product documents that must be parsed to infer time entries…"
  - Use cases: "Legal document classification for time entry; matter-based document parsing; billing narrative generation from documents; work product analysis."
- Caveat: the use case is time capture, not tax or audit. Use it as a buyer-logo proof point, not a document proof point.

**Alternate for audit evidence (priority 2):** Drata (drata.com, High-Tech) parses "audit evidence, security policies, and vendor questionnaires" (hard part: "Audit evidence documents in varied formats…"). It fits Plante Moran's SOC/IT-assurance practice, not financial-statement audit.

### Other sheet rows involving tax, accounting, audit or financial statements (including weak ones)
| Customer | Segment | Relevance to Plante Moran | Notable end customers |
|---|---|---|---|
| Harvey | Legal | End customers include a Big 4 firm | PwC UK, A&O Shearman, Bridgewater |
| Legora | Legal | End customers include a Big 4 firm | Deloitte, Linklaters, Cleary Gottlieb, Bird & Bird |
| Vanta | High-Tech | Audit-report parsing ("complex attestation tables") for SOC 2/ISO/HIPAA | SaaS/fintech |
| Drata | High-Tech | Audit evidence parsing (see above) | SaaS, MSPs |
| Greenlite (now Bretton) | Financial Services | Bank statement extraction, KYC | Robinhood, Mercury, Gusto, Lead Bank |
| Finbar | Financial Services | "Financial statement extraction" | Hedge funds, asset managers |
| RogoAI | Financial Services | Financial tables and footnotes in SEC filings | Raymond James, Nomura, Lazard, Moelis |
| Brightwave | Financial Services | Financial filing and table extraction; wealth advisors among end customers | Asset managers, PE, wealth advisors |
| Metal | Financial Services | LP reports, CIMs and financial models (relevant to transaction advisory) | PE firms, fund administrators |
| Cabernet (now Precision Finance) | Financial Services | CIM and financial table extraction for M&A advisors | IBs, PE, corp dev |
| Dono | Cross-Industry | Property tax records (weak) | Title companies |
| Stack AI | Cross-Industry | "Consulting firms" among end customers; YMCA Retirement Fund (retirement plan, weakly linked to Form 5500) | YMCA Retirement Fund |
| Capitol AI | Cross-Industry | "Consulting firms" among end customers (weak) | Politico |

**Gap in the sheet:** No row covers K-1s, 1040s, Form 5500, audit confirmations or PBC packets at an accounting firm. A useful analogue would be a **CPA or audit firm, or a tax/audit software vendor, using Reducto for PBC intake (classify and split mixed client packets), K-1/1099/W-2 extraction into tax software, or audit-evidence tie-out with citations.** Gong shows Baker Tilly (customer) and K1x (evaluation) fit that profile, but neither is in the sheet. Ask Sales/CS whether Baker Tilly can be cited.

---

## 2. Capabilities (with doc URLs)

Sources: https://docs.reducto.ai/overview, reducto-atlas `search_reducto_documentation` / `read_reducto_documentation` (docs.reducto.ai), https://reducto.ai, https://reducto.ai/llms.txt.

| Capability | What the docs say | URL |
|---|---|---|
| **Parse** | Converts pages into LLM-ready text, tables and figures, preserving layout and reading order, with layout-aware chunking. 30+ file types, including PDFs, images, spreadsheets, presentations and scans. | https://docs.reducto.ai/parse/overview |
| **r-1 / r-1 mini** | r-1 is a full-page model that returns text, tables, figures, layout, reading order and formatting in one pass, with a bounding box per block. Use it when accuracy or latency matters. r-1 mini is "similar parsing at lower cost" for large, cost-sensitive volumes. **Parse defaults to r-1 from Dec 7, 2026**; `"legacy"` keeps legacy Parse. The pricing page says **r-1 mini doesn't process spreadsheets**. | https://docs.reducto.ai/parse/r-1 ; https://docs.reducto.ai/reference/model-versions |
| **Extract** | "Pull specific fields into structured JSON using a schema." Smart Schema suggests schema improvements (Mar 2026 changelog). | https://docs.reducto.ai/extract/overview |
| **Deep Extract** | A "longer-running, self-verifying agent" for long or complex documents. v3 is the default; v4 is alpha with lower cost and latency. It is the recommended path for workloads still on the legacy array extract or spreadsheet agent. | https://docs.reducto.ai/configs/extract/deep-extract |
| **Split** | Divides documents into logical sections from natural-language descriptions. Deep Split (v2 default) is the agentic version. A docs example is an "Employee onboarding packet with… tax forms". | https://docs.reducto.ai/split ; https://docs.reducto.ai/configs/split/deep-split |
| **Classify** | Exists (launched Mar 2026). "Route documents by type before processing", with natural-language categories and criteria. The docs' own example routes invoice / bank_statement / **tax_form (W-2, 1099, 1040)** / receipt. Standard uses the first 5 pages; Deep Classify is `model: "accurate"`. | https://docs.reducto.ai/classify/overview ; https://docs.reducto.ai/configs/classify/configuration |
| **Edit (form fill)** | Fills PDF forms and modifies DOCX files from natural-language instructions. It detects fillable fields (text boxes, checkboxes, dropdowns). The quick-start example fills a **W-9**. | https://docs.reducto.ai/editing/edit-overview |
| **Citations / bounding boxes** | Extract with `settings.citations.enabled` wraps each value with citations giving bbox (page, coordinates), the source content and a confidence level. Parse citations (`settings.return_citations: true`) give word-level boxes and table cell boxes. Studio's citation viewer lets users check outputs against the source at bounding-box level. | https://docs.reducto.ai/configs/extract/citations ; https://docs.reducto.ai/configs/parse/citations ; https://docs.reducto.ai/reference/cite |
| **Agentic modes** | On r-1: agentic text, table and figure scopes take custom prompts, and the advanced chart agent extracts structured chart data. Agentic tables run in automatic mode by default (Jun 2026); `max` applies full enrichment. Legacy Parse "agentic OCR" corrects OCR on complex tables and handwriting at 2x cost. | https://docs.reducto.ai/configs/parse/enrichment ; https://docs.reducto.ai/reference/glossary |
| **Spreadsheets** | Parse supports CSV, XLSX, XLSM, XLS and others, with `spreadsheet.clustering` (accurate / fast / disabled) to separate multiple tables in a sheet. Caveat: native CSV is treated as a single table. | https://docs.reducto.ai/configs/parse/spreadsheet |
| **Async / batch** | `/parse_async` and `/extract_async` return a job_id, with Svix or direct webhooks. The Batch Queue (`queue_priority: "batch"`) costs 20% less and is guaranteed to complete within 12 hours. Results are generally available for 12h unless `persist_results` is set. | https://docs.reducto.ai/workflows/async-overview ; https://docs.reducto.ai/workflows/batch-queue ; https://docs.reducto.ai/workflows/batch-processing |
| **Pipelines / Studio** | Chain steps into reusable single-call workflows deployed from Studio, a browser tool for building pipelines without code. Multi-document pipelines are documented. | https://docs.reducto.ai/workflows/pipeline-basics ; https://docs.reducto.ai/workflows/multi-document-pipelines |
| **Agent tooling** | MCP server (hosted `https://mcp.reducto.ai/mcp`), CLI (`reducto parse ./documents`), Python/Node/Go SDKs and an agent guide. | https://docs.reducto.ai/mcp-server ; https://docs.reducto.ai/cli ; https://docs.reducto.ai/agent-guide |
| **Reducto Office** | Live Word/PowerPoint/Excel editing for agents. A Document server is "available on request". | https://docs.reducto.ai/office/document-server |
| **Tax-form cookbook (public)** | W-2, 1099 (NEC/MISC/INT) and pay stub extraction with r-1 and Extract. Its only described cross-check compares year-to-date gross with W-2 box 1. **No K-1 or 1040 coverage, and no accuracy metrics.** | https://reducto.ai/cookbooks/w2-1099-paystub-extraction |
| **Finance tools (public)** | A finance statements hub with balance checks, and a bank statement to Excel converter with a tie-out check. | https://reducto.ai/tools/finance-statements ; https://reducto.ai/tools/bank-statement-to-excel |

**Touchless Tax Prep demo** (https://share.reducto.ai/touchless-tax-prep/): **not reachable without login.** It returned a 302 redirect to a Cloudflare Access login (reductoai.cloudflareaccess.com). Its content was not viewed, so nothing about it is claimed here.

---

## 3. Pricing table (list prices)

Source: https://docs.reducto.ai/reference/credit-usage. The page lists **dollars per 1,000 pages** (not credits), effective **Sept 1, 2026**. Growth and Enterprise rates may vary, and contracted rates can differ from list.

| Product / mode | List price | Notes |
|---|---|---|
| Parse r-1 | $10 / 1k pages | OCR data return, `embed_pdf_metadata` and Parse citations included |
| Parse r-1 mini | $1 / 1k pages | Citations/OCR data add-on $1 / 1k; **no spreadsheets** |
| Legacy Parse, standard page | $15 / 1k pages | 2x for agentic modes |
| Legacy Parse, complex page | $30 / 1k pages | 2x for agentic modes |
| Prompted blocks / custom regions | $5 / 1k blocks | Optional add-on (r-1, r-1 mini) |
| Advanced chart agent | $0.06 / chart | On top of the page rate |
| Extract | $20 / 1k pages | No additional parse cost; possible per-field surcharge above 100 fields/page (amount not listed) |
| Deep Extract | $40 / 1k pages | Not eligible for the batch discount |
| Split | $20 / 1k pages | No additional parse cost |
| Deep Split | $40 / 1k pages | |
| Classify (standard) | $7.50 / 1k pages | First 5 pages by default |
| Deep Classify (`model: "accurate"`) | $30 / 1k pages | First 5 pages by default |
| Edit | $60 / 1k pages | |
| Edit, fully prefilled pages | $15 / 1k pages | |
| Batch Queue | 20% off | r-1, r-1 mini and Extract |
| Spreadsheets | Billed at the product's page rate | Accurate clustering: 1,000 cells = 1 page; fast/disabled: 5,000 cells = 1 page |

Also public: 15,000 free credits to start, Standard per-product rates, and custom Growth and Enterprise plans (reducto.ai). In Gong, AEs describe enterprise pricing as a platform fee that varies by deployment model (SaaS / hybrid VPC / full VPC) plus consumption. That is internal only.

---

## 4. Atlas / doc agents (public statements)

- **Public marketing:** reducto.ai and reducto.ai/llms.txt **do not mention "Atlas"**. A web search found no public Atlas launch announcement. Reducto describes itself as "the complete agentic document platform" (parse, split, extract, classify, edit, Studio, workflows, agent tooling).
- **Public docs (docs.reducto.ai):** a **"Reducto Atlas API"** reference exists at `docs.reducto.ai/api-reference/atlas/...` with sections for workflows (start run, get/update/list), deployments (upload a workflow source bundle up to 10 MiB, promoted to live; optional apt/pip/bun packages via `sandbox`), runs, steps, events (stream run events), **signals** (`ctx.waitForSignal`, which pauses a run for human or external input and resumes it), files, webhooks and **vault** (encrypted HTTP/MCP credentials "so workflows and agents can call external services without exposing secrets"). Example: https://docs.reducto.ai/api-reference/atlas/sections/vault/operations/create-credential. This is API reference only. There is no public product overview page.
- **Blog** (https://reducto.ai/blog/reducto-what-is-an-agentic-document-platform, undated): claims "Multi-step work is a platform". Agents plan across documents, call tools and recover from failures. Orchestration routes work "to different models and subagents". Review queues, escalations and feedback loops are core features. Example workflows include matching invoices to POs and flagging non-standard contract terms. No named customers.
- **How AEs pitch it (internal, from Gong):** Atlas / "Workflows" handles post-extraction logic: calculations, math checks, cross-document reconciliation, flagging discrepancies for human review with click-through to the cited location, and approvals. This was pitched to Goldburd (K-1 reconciliation) and Baker Tilly. Salesforce fit scores on accounting accounts carry an "Atlas" sub-score (e.g., Baker Tilly Atlas 8/10, Aprio 7/10).
- **Positioning caution:** Publicly, call it the agentic document platform / Workflows / Studio pipelines. Use the Atlas name only where the account has seen it, or after confirming with marketing.

---

## 5. Security / deployment facts (docs and trust center only)

Sources: https://docs.reducto.ai/overview#built-for-production ; https://docs.reducto.ai/enterprise/enterprise-readiness ; https://docs.reducto.ai/workflows/deletion ; https://trust.reducto.ai

| Item | Stated fact |
|---|---|
| SOC 2 | **SOC 2 Type II** on all plans; report at trust.reducto.ai |
| HIPAA | HIPAA-eligible with a signed BAA on Growth or higher. The trust center lists a HIPAA attestation report (May 1 – Jul 31, 2025) and a bridge letter |
| Zero Data Retention | Growth and Enterprise ("Ephemeral"). API processing artifacts are "typically purged within 24 hours". `DELETE /job` is available. `persist_results` opts into longer retention |
| Deployment | "SaaS, hybrid VPC, full VPC, or air-gapped on-premises" |
| Encryption | AES-256 at rest; TLS 1.2+ in transit |
| Data residency | EU data residency (Growth and Enterprise). The trust center lists US, EU and AU endpoints |
| Identity / access | SSO/SAML and RBAC on Enterprise |
| Contracts | Custom MSA and DPA included on Enterprise. "Data use, including for model training, is governed by your agreement with Reducto." |
| Support | Enterprise: dedicated field engineering, custom model fine-tuning, 24/7 on-call |
| Subprocessors (trust center) | AWS, Google Cloud, OpenAI (US/EU) and Anthropic (US only; not used for the EU endpoint). OpenRouter removed effective Dec 2, 2026. The trust center lists Baseten (US default endpoint only) as added "around Dec 19, 2026", a date later than today; treat it as announced or upcoming |
| Not shown | **ISO 27001 is not shown** on the trust center or in the docs. GDPR is not shown as a badge. Aprio asked for ISO 27001, so don't claim it |

Note for Plante Moran: CPA confidentiality rules (e.g., IRC §7216 for tax-return information) and third-party-processing disclosure questions came up at Goldburd. Reducto's docs do not address §7216 specifically. Route those questions to SE/legal.

---

## 6. Internal Gong evidence (INTERNAL ONLY; do not share externally or quote to the prospect)

Source: Gong MCP (`search_calls`, `get_call` summaries). Searches covered accounting firm, tax return, K-1, 1040, audit evidence, workpapers and CPA firm. No transcripts were saved.

| # | Account (firm type) | Date | Use case | Outcome / status |
|---|---|---|---|---|
| 1 | **Baker Tilly** (top-10 US accounting firm; Enterprise customer) — call 9001140416521054735 | 2026-07-13 | The tax technology group runs a middleware "service bureau" for audit and global-trade workflows: clients upload to the portal, then **Classify, then Split combined docs, then a completeness check, then Parse/Extract (Deep Extract plus citations) feeding an auditor review screen**. Documents include CBP Form 7501 entries and commercial invoices. | **Paying customer.** Classify was going into production; Split was active. Reducto beat another vendor on poor-quality handwritten docs. Baker Tilly runs **three OCR vendors side by side** and picks on accuracy first, then cost. It **rejected a full Workflows takeover** as too disruptive (client portal, ZDR, billing integration) and asked instead for an embeddable citation-viewer UI component. Feedback: line breaks were lost in Extract values. |
| 2 | **Aprio** (top-20 tax/accounting/advisory firm) — call 4186148273319771573 | 2026-06-29 | Key-information extraction for **audit and tax**: 100–140-page partnership agreements with amendments, loan/debt agreements, bank statements; classification and grouping of multi-file client submissions. | First call; moved to NDA and SE technical call/POC. The firm is **Azure-centric** and already testing Azure Content Understanding (fine on W-2s). Reducto would be a second pipeline for complex docs. Requirements: citations (needs "100%", not 90% confidence), SOC 2/ISO 27001, data staying in their tenant, no training, a year-end go-live, and **thousands to tens of thousands of docs per month**. |
| 3 | **Frazier & Deeter** (fast-growing regional CPA firm, ~1,300 staff) — call 3027884434692757676 | 2026-11-10 | Revenue and contract **audit testing**: PBC intake and completeness validation, invoice/PO/payment tie-out, and the client back-and-forth on missing items. Stack: CaseWare Cloud, **DataSnipper**, ShareFile, InScope (FS drafting). | Discovery; follow-up with tech/AI leads to see a custom POC demo (SharePoint intake, then completeness check, then a missing-items list). A few hundred to ~5,000 pages per engagement. Needs QC and board approval. **Asked whether Reducto works with other audit firms** and suggested tax may be the easier entry point. |
| 4 | **Goldburd & Co. LLP** (small CPA firm) — call 224734379985205914 | 2026-11-18 | **K-1 / W-2 / 1099 / gain-loss** extraction to **reconcile against data keyed into tax software**, catching transposition errors. About 20–100 docs per client. Output wanted in Excel workpapers. | Early stage; SE follow-up was scheduled. Big concerns: PII/SSNs, a redaction request (**native redaction is "in development", unconfirmed**), and client-disclosure obligations. Atlas was pitched for reconciliation and discrepancy flagging. The AE said Reducto had not worked directly with accounting firms, which **conflicts with the Baker Tilly evidence**; align messaging. |
| 5 | **Thomson Reuters** (vendor to Big 4 and CPA firms; Enterprise customer, VPC) — call 323779913186427347 | 2026-08-26 | The ready-to-review team uses Reducto for **tax-prep data normalization** (brokerage statements, account holdings, KYC) feeding the tax engine; **audit workflows** (chunking, invoice-ID tagging) in CoCounsel. Westlaw teams are evaluating a replacement for ABBYY and offshore keying. | Renewal and tier negotiation; account health marked "Watch" (under-utilization concern). Confirms the tax-prep and audit use cases in production at a vendor serving accounting firms. |

Other relevant hits not summarized: **K1x** (K-1 platform; "K1x review testing", 2026-06-16; K-1 overflow and continuation-page extraction), **Instead** (tax software selling to CPA firms, 2026-08-12), **H&R Block** (mock tax-return packet workflow, 2026-07-30), **Financial Gravity** (tax return and account statement POC, Aug 2026), **Stocadvisory** (quality-of-earnings, mentions regional CPA firms).

**What resonates (pattern across calls):** (1) **Citations and click-through to source** as audit evidence, raised on every call. (2) **Classify and Split for mixed client packets / PBC**, then a completeness check. (3) **Tax-form extraction (K-1/1099/W-2) reconciled against tax software**. (4) Accuracy beats cost (Baker Tilly's "$4 at 0% error beats $2 at 5%"). (5) Security: ZDR, VPC, no training, tenant isolation. Objections: an incumbent Azure/Textract or DataSnipper stack, preference for **API-as-a-service over a workflow overhaul**, PII redaction, ISO 27001.

---

## 7. Gaps

- **No accounting, audit or tax firm in the Customer Analysis Sheet.** The best analogues sell to accounting firms (Basis, Thomson Reuters) or count them as end customers (Laurel: EY, Grant Thornton; Harvey: PwC UK; Legora: Deloitte). Baker Tilly is the real peer analogue but is internal only. Confirm with CS/marketing whether it can be named.
- **Touchless Tax Prep** page (share.reducto.ai) is behind Cloudflare Access login and was not viewed.
- **Atlas**: no public product page or announcement. Only the Atlas API reference and the blog's agentic-platform claims are public.
- **Docs have no K-1, 1040 or Form 5500 coverage** (public cookbook covers W-2/1099/pay stubs only). The only K-1 evidence is internal (Goldburd demo, K1x testing).
- **No published accuracy benchmarks** for tax forms or financial statements were found.
- **ISO 27001** not shown publicly. **§7216 / CPA confidentiality** not addressed in the docs. **Native redaction** is unconfirmed (an AE's in-call statement).
- The Extract per-field surcharge for >100 fields/page has no published amount.
- Pricing is list only; enterprise platform fees and VPC pricing are not public.
- Not checked: Plante Moran's own Gong history (if any). This task was scoped to other accounting firms.
