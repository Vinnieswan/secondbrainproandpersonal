# Wiley AI research: retained excerpt from the Devin brief

Provenance: the section below is copied from retained tool output of a previous read of `/workspace/wiley-reducto-devin-brief.md`. The original file and its separate research-notes file are absent from the current filesystem. This is a verbatim research-section excerpt, not the complete handoff or original research write-up. Its historical source-access statements and factual claims have not been rechecked during recovery.

---

## 3. Wiley research and the strategic connection

### Research conclusion

Wiley's public strategy increasingly treats scholarly publishing as **licensed, citable knowledge for researchers, enterprise R&D teams, AI developers, and agents**. The call's parsing problem fits that direction: tables, formulas, figures, and scientific context have to remain usable during content transformation. This is a strong reason to evaluate a specialized parsing component for difficult inputs.

There is also an important architectural fact: Wiley already offers machine-readable feeds and AI content-delivery products. The page should show how Reducto could supplement that infrastructure where a usable structured source is absent or incomplete. It should not pitch converting an entire publisher from “PDFs to AI” as though Wiley has no existing technology.

The following connects **public company strategy**, **call-confirmed challenges**, and **proposed demonstrations**. A public initiative does not establish the contact's responsibility for it, nor does it establish that Reducto is integrated with Wiley.

### 3.1 AI Gateway: preserve the scientific context during transformation

On **October 14, 2025**, Wiley announced AI Gateway, an interoperable endpoint intended to connect scholarly content with AI tools including Claude, AWS Marketplace, Mistral Le Chat, and Perplexity. The release describes content transformation that retains citation integrity and methodological context, MCP-based access, and publisher control over content use. [W1 — Wiley AI Gateway announcement](https://newsroom.wiley.com/press-releases/press-release-details/2025/Wiley-Launches-Interoperable-Platform-to-Power-Scientific-Discovery-in-Worlds-Leading-AI-Technologies/default.aspx).

**Connection to the call:** A scientific table's meaning can depend on a continued header or footnote; an equation depends on surrounding definitions; a figure depends on its caption and experimental context. Those are concrete instances of the broader fidelity problem.

**What Devin should show:** One source page and its transformed content together, with an obvious route back to the relevant table/figure/equation. The proposed benefit is to improve inspectability and evaluate whether difficult structure can survive conversion. Do not claim that a source location alone resolves all methodological meaning or eliminates hallucinations.

**Customer-facing copy:** “Scientific content carries more than text. Inspect the table structure, figures, and source context that can support your existing AI workflows.”

### 3.2 AWS life-sciences agents: details beyond an abstract

Wiley's **May 5, 2025** AWS announcement described a literature-search agent accessing full article content, including methods and results, rather than only abstracts. At launch, the described content was Creative Commons-licensed research. AWS's **May 19, 2025** technical account corroborates that agent within a broader Bedrock research-agent toolkit. [W4 — Wiley/AWS release](https://newsroom.wiley.com/press-releases/press-release-details/2025/Wiley-Announces-Collaboration-With-Amazon-Web-Services-AWS-to-Integrate-Scientific-Content-Into-Life-Sciences-AI-Agents/), [W5 — AWS technical account](https://aws.amazon.com/blogs/industries/accelerating-life-sciences-innovation-with-agentic-ai-on-aws/).

**Connection to the call:** The most useful experimental information may be inside a table, visual plot, or mathematical expression. A document that is discoverable but whose results are inaccurately represented can still be a poor input to an agent.

**What Devin should show:** A methods/results example with a unit-bearing table, footnote, or figure. Pair the source detail with an illustrative research question, such as “Which condition produced this result?” A verified example answer must cite the actual element and retain qualifications. Until checked against reference evidence, present the question as a use case rather than a measured downstream improvement.

### 3.3 Claude/Scholar Gateway and Perplexity: research in existing tools

The **July 9, 2025** Wiley/Anthropic announcement outlined MCP-based research access with attribution and appropriate context, with the original pilot subject to definitive agreement. Anthropic subsequently named Wiley-developed Scholar Gateway in its **October 20, 2025** life-sciences connector announcement. Separately, Wiley's **May 8, 2025** Perplexity announcement described licensed institutional content access and citations. [W2 — Wiley/Anthropic](https://newsroom.wiley.com/press-releases/press-release-details/2025/Wiley-Partners-with-Anthropic-to-Accelerate-Responsible-AI-Integration-Across-Scholarly-Research/default.aspx), [W3 — Anthropic connector confirmation](https://www.anthropic.com/news/claude-for-life-sciences), [W7 — Wiley/Perplexity](https://newsroom.wiley.com/press-releases/press-release-details/2025/Wiley-and-Perplexity-Announce-New-AI-Search-Partnership/default.aspx).

**Connection to the call:** The contact described both Wiley's own agents and content consumed by customers' agents. A reusable representation of a difficult document may have value across delivery channels, subject to compatibility and rights.

**What Devin should show:** A short proposed flow from parsing to Wiley's existing ingestion/validation to authorized applications. Show source-backed content as the common input layer. Do not build a fake Claude/Perplexity integration, claim Reducto is the connector, or place these companies in a Reducto customer-logo strip.

### 3.4 Licensed knowledge feeds and enterprise R&D: a real business direction

Wiley's **January 13, 2026** AI/data leadership announcement explicitly connected AI-ready content products to developers and corporate R&D teams. Its **June 16, 2026** results reported **$49 million in fiscal-2026 AI revenue, up 23%**. The **September 3, 2026** SEC-filed quarterly release reported **$14 million in AI licensing revenue** and a pipeline spanning model training, commercial licensing, and subscription knowledge feeds. Fiscal 2027 here refers to a quarter ending July 31, 2026; it is not a future calendar-year claim. [W9 — AI/data commercialization](https://newsroom.wiley.com/press-releases/press-release-details/2026/Wiley-Appoints-Armughan-Rafat-as-Chief-AI-and-Data-Services-Officer/default.aspx), [W10 — fiscal-2026 results](https://newsroom.wiley.com/press-releases/press-release-details/2026/Research-and-AI-Momentum-Record-Margins-and-Cash-Flow-Growth-Highlight-Wileys-Fourth-Quarter-and-Fiscal-2026-Results/default.aspx), [W11 — current SEC earnings exhibit](https://www.sec.gov/Archives/edgar/data/107140/000162828026060252/ex991earningsrelease.htm).

**Connection to the call:** The B2B licensing use case belongs within a documented commercialization effort. The useful business hypothesis is that more faithful inputs could increase the usability of eligible scientific content or reduce specialized conversion work. It must be measured; public Wiley revenue is not a Reducto budget or contract-size estimate.

**What Devin should show:** A small “Fits your existing workflow” explanation and reusable example outputs. Keep corporate financial figures in these internal research notes; they add context for Vinnie but would distract from the visitor's technical evaluation.

### 3.5 Chemistry/materials and spectral APIs: relevant, with a clear scope

On **August 19, 2026**, Wiley announced a Spectral Analysis API portfolio covering reference-spectrum search, spectrum/structure validation, compound classification, and spectrum prediction. The September earnings release also identifies Wiley as a founding data partner in CuspAI's materials foundry. [W12 — Spectral Analysis APIs](https://newsroom.wiley.com/press-releases/press-release-details/2026/Wiley-Launches-Its-First-Spectral-Analysis-API-Portfolio-Giving-Labs-a-Faster-Path-from-Unknown-Substance-to-Validated-Answer/default.aspx), [W11 — materials partnership confirmation](https://www.sec.gov/Archives/edgar/data/107140/000162828026060252/ex991earningsrelease.htm).

**Connection to the call:** The contact's interest in chemical compounds is commercially and scientifically plausible within Wiley's broader portfolio. It does not establish that this caller works on these products or that Reducto can perform their domain-specific analytical tasks.

**What Devin should show:** Chemical drawings, schemes, labels, conditions, and captions as source evidence. An optional spectroscopy-chart example can test documented chart support. Keep domain interpretation or identity validation separate from parsing. Proposed copy should say “evaluate scientific diagram fidelity,” not “identify every molecule accurately.”

### 3.6 Verifiable evidence in clinical and scientific discovery workflows

Wiley's **March 3, 2026** OpenEvidence announcement licensed research, including Cochrane material, for point-of-care evidence retrieval and emphasized transparent citations. Its **July 22, 2026** DOE Genesis consortium release emphasized evidence-linked content, provenance, reproducibility, and domain expertise. [W8 — Wiley/OpenEvidence](https://newsroom.wiley.com/press-releases/press-release-details/2026/Wiley-and-OpenEvidence-Partner-to-Deliver-Trusted-Research-to-Physicians-at-the-Point-of-Care/default.aspx), [W13 — DOE consortium](https://newsroom.wiley.com/press-releases/press-release-details/2026/Wiley-Joins-U-S--Department-of-Energys-Genesis-Mission-Consortium-to-Advance-AI-Powered-Scientific-Discovery/default.aspx).

**Connection to the call:** A clean, inspectable source-and-output view is consistent with Wiley's public emphasis on verifiable evidence. It can support evaluation of parsing fidelity; it does not validate a clinical conclusion or prove scientific correctness.

**What Devin should show:** Source page navigation, figure/table identifiers, title/DOI metadata, and actual output with review observations. Keep optional clinical questions illustrative and avoid medical advice or claimed clinical outcomes.

### 3.7 Existing structured content: find the actual residual gap

The Wiley-authored [AWS Marketplace Life Sciences knowledge-base listing](https://aws.amazon.com/marketplace/pp/prodview-264vbui4jkfk2) describes **280+ journals**, API-delivered machine-readable content, recurring updates, and entitlement-aware access. Its content API returns excerpts and source URLs; download availability depends on entitlements. [W6].

Official Wiley product-page search excerpts additionally describe **XML feeds containing metadata, tags, and tables**, as well as Cochrane content in **XHTML and AI-optimized chunks**. Direct retrieval of those product pages returned access errors, so treat those details as indexed evidence pending recheck. [WX2 — Wiley licensing](https://www.wiley.com/en-us/research-intelligence/ai-solutions/licensing), [WX3 — Cochrane content delivery](https://www.wiley.com/en-us/insights/building-better-healthcare-ai-with-cochrane-library).

**Implementation implication:** Ask which content has an authoritative structured original and where remaining failures arise: PDF backfiles, supplementary files, embedded figures, external documents, or particular conversions. Use Reducto selectively where a real problem remains. Retain Wiley-provided DOI, rights, and source identity rather than inventing them from a PDF.

### 3.8 Additional context to retain in research, rather than crowd the page

- **Emerald acquisition, June 2, 2026:** Wiley connected the expansion of its journal/book/backfile portfolio to AI/data opportunities. Heterogeneous archives are a reasonable evaluation consideration, but the caller's scope was not established. [W14](https://newsroom.wiley.com/press-releases/press-release-details/2026/Wiley-Acquires-Emerald-Expanding-Research-Scale-and-Deepening-Proprietary-Content-Across-the-AI-Driven-Knowledge-Economy/default.aspx).
- **Researcher attitudes, October 7, 2025:** Wiley's survey of 2,430 respondents reported rising AI adoption alongside greater concern about inaccuracies and privacy. This supports an inspectable, careful presentation; it is not a parser-performance measure. [W15](https://newsroom.wiley.com/press-releases/press-release-details/2025/AI-Adoption-Jumps-to-84-Among-Researchers-as-Expectations-Undergo-Significant-Reality-Check/default.aspx).
- **Technology transformation, February 10, 2026:** Wiley/Virtusa described a multiyear infrastructure/application partnership enabling focus on customer platforms and AI solutions. Specialized parsing may reduce a specific engineering burden, but that benefit needs measurement. [W16](https://newsroom.wiley.com/press-releases/press-release-details/2026/Virtusa-and-Wiley-Form-a-Multi-Year-Partnership-to-Accelerate-Wileys-Technology-Transformation/default.aspx).
- **Wiley/IQVIA, June 15, 2026:** A cross-sector report described structured evidence and curated aggregation among AI opportunity areas. This is executive-report context, not a Reducto product endorsement. [W17](https://newsroom.wiley.com/press-releases/press-release-details/2026/Wiley-and-IQVIA-Release-Cross-Sector-Report-on-AIs-Promise-and-Pressure-Points-Across-Healthcare-Value-Chain/default.aspx).
- **ESA Earth Virtual Expert, October 8, 2026:** ESA describes present-day text/RAG access to authoritative sources including Wiley and a planned future multimodal phase. Keep supported text retrieval separate from future capabilities. [W18](https://www.esa.int/Applications/Observing_the_Earth/FutureEO/Introducing_ESA_s_Earth_Virtual_Expert).

### Strategic mapping that should drive the page

| What the contact needs | Public Wiley parallel | Concrete proof to put on the page | Benefit to evaluate |
| --- | --- | --- | --- |
| Continued tables with correct headers/columns | Full methods/results access; licensed knowledge feeds | A real cross-page table with retained units, headers, and source fragments | More usable experimental evidence and less manual reconstruction. |
| Equations and notation | Gateway transformation with methodological context | Actual math output, original crop, numbering, and nearby definitions | Scientific relationships remain inspectable through conversion. |
| Difficult charts/figures | Scientific evidence consumed in agent workflows | Crop/caption association and supported numerical results, with limitations | Evaluate whether visual evidence is accessible and faithfully represented. |
| Chemical representations | Chemistry/materials data products | Real schemes and associated conditions/labels | Preserve context while identifying specialist interpretation requirements. |
| Internal and licensed customer agents | Gateway, Scholar Gateway, API knowledge feeds | An integration proposal into the existing ingestion/validation layer | A reusable component rather than an isolated demonstration. |
| Held-back difficult categories | Broader AI-content commercialization | Approved failure cases with actual outputs, including failures | Measure what portion of otherwise eligible content becomes usable. |

### Questions for the next conversation

1. Which internal and licensed-content applications are actually in this evaluator's scope?
2. Which inputs start as native structured content, and which start as PDFs or visual assets?
3. Where is scientific fidelity lost: detection, reading order, cell structure, context association, chart values, or downstream representation?
4. What output form does the existing pipeline consume, and which metadata/rights fields must survive?
5. How large is the relevant failure subset, and what would justify routing additional content through Reducto?
6. Who can supply reference data and adjudicate equation/chemistry correctness?
7. What criteria make an example acceptable for a trial and for customer-facing display?

Keep these questions in the internal handoff; use them to make the evaluation useful rather than displaying an intake questionnaire on the landing page.
