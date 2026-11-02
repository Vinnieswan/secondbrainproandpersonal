# WPP dossier and invoice automation alignment with Tom Kelshaw goals

Archived from https://chatgpt.com/space/page_f1c0477019a08191b16c6e87cf3c7a7a on 2026-11-02T18:29:49.018Z. Complete available ordinary page content preserved; authored research and inferences have not been independently reverified by this sync.

As of 2 November 2026. **The Reducto invoice-processing project has a strong strategic fit with WPP’s finance automation, cost reduction and operating simplification priorities.** Tom Kelshaw’s stated goals translate directly into fewer invoices requiring human correction, less engineering maintenance and lower cost per successfully processed invoice. The commercial case depends on proving those outcomes against Azure Content Understanding.

This assessment uses WPP’s latest results call, the **29 October 2026 Q3 trading update**, its **2025 Annual Report published 19 March 2026**, and customer conversations with Tom on 5 August and 6 October 2026. Tom’s statements establish his operating priorities; they do not establish his formal compensation scorecard.

# How WPP makes money

WPP sells marketing and transformation services to brands: media planning and buying, creative work, content production, customer experience, commerce and technology services. Clients pay commissions, project fees, retainers and, in some arrangements, performance incentives. When WPP arranges third-party services as an agent, it recognises the amount it retains; when it acts as principal, it recognises gross revenue and associated costs. Media spending flowing through WPP is therefore not equivalent to WPP’s earnings. [2025 Annual Report, accounting policies, pages 142–143](https://www.sec.gov/Archives/edgar/data/806968/000162828026019652/wpp_annualxreportx2025.htm)

For 2025, WPP reported **£13.55bn revenue, £10.18bn revenue less pass-through costs and £1.32bn headline operating profit**, with a **13.0% headline operating margin**. Reported operating profit was £382m. [2025 results](https://www.wpp.com/en/news/2026/02/strategy-update-and-2025-preliminary-results)

**Project implication:** processing media invoices is a cost of supporting this business. Reducing that cost can improve profitability at the same client revenue, while avoiding extra operational hiring as volumes grow.

# Company initiatives and the latest update

WPP’s Elevate28 strategy seeks to stabilise in 2026, return to organic growth during 2027 and accelerate from 2028. It combines four operating units—Media, Creative, Production and Enterprise Solutions—with WPP Open and a target of **£500m gross annualised savings by 2028**. Savings partly fund growth investment rather than all becoming additional profit. [Elevate28 strategy](https://www.wpp.com/en/news/2026/02/strategy-update-and-2025-preliminary-results)

| Initiative | Evidence and recent progress | Project alignment |
| --- | --- | --- |
| Finance and back-office efficiency | The annual report explicitly describes enterprise technology savings, ERP modernisation and AI transformation starting with HR and Finance. | **Direct and strong.** Invoice extraction can reduce review effort and recurring maintenance. |
| A simpler integrated operating model | Elevate28 moves WPP toward a unified company. | **Strong operational fit.** A reusable extraction service with local schemas could replace repeated market-specific engineering. |
| Cost savings and margin recovery | The October call said £100m of 2026 in-year structural savings remained on track; full-year headline margin guidance stayed at 12–13%. | **Direct economic fit.** Demonstrate incremental savings net of platform, integration and transition costs. Attribution to the formal savings programme needs Finance confirmation. |
| Growth through WPP Open, data and integrated services | WPP continues investing in AI and its client proposition. | **Potential enabling fit.** Tom wants document outputs for agentic workflows. The AP project’s integration into WPP Open or a client-facing revenue product is unconfirmed. |

Sources: [Annual Report, page 14](https://www.sec.gov/Archives/edgar/data/806968/000162828026019652/wpp_annualxreportx2025.htm), [October 29 call, pages 4–8 and 13](https://cdn.wpp.com/image/upload/v1793295190/wpp/Investors/Results%20reports%20presentations/cdgtxeqwldd44gtjwhta.pdf).

The latest call shows improving momentum, with Q3 like-for-like revenue less pass-through costs down **2.1%**, Media up **0.3%**, Production up **2.5%** and Creative down **5.1%**. Management still expected a return to growth during 2027. The practical implication is continued pressure to improve efficiency while funding growth. [Q3 call, pages 5 and 11–13](https://cdn.wpp.com/image/upload/v1793295190/wpp/Investors/Results%20reports%20presentations/cdgtxeqwldd44gtjwhta.pdf)

# The project and why Tom cares

**Tom Kelshaw is Head of Enterprise AI**, responsible for back-office and mid-office AI platforms and the AI centre of excellence. He is re-architecting a document-processing capability whose main workload is accounts payable. He wants engineers focused on user experience and integrations, with less time spent tuning OCR and maintaining document-specific fixes. [5 August customer call](https://notes.granola.ai/d/15f5dd41-a737-4a52-b0c5-c64814139cb4)

The immediate use case is multilingual PDF media invoices with market-specific fields and tax conventions. Structured electronic invoices do not need this extraction service. On 6 October, Tom described plans to extend media AP automation to **at least 10 additional markets in 2027** and wanted a provider in place before that rollout. This means expansion of the automation platform; it does not establish that WPP is entering 10 new commercial markets. [6 October customer call](https://notes.granola.ai/d/5baab404-37cb-4e08-8abf-65fb2df745ce)

The relevant alternative is **Azure Content Understanding in Foundry**, supported by favourable WPP pricing. The legacy Azure Document Intelligence system provides useful pain-point context, but winning against that older system alone would not establish the case for switching.

# Tom’s KPIs and their connection to WPP goals

The first two measures below are explicit buying criteria. The others are operational outcomes implied by Tom’s stated objectives, rather than verified personal targets.

| Measure | What Tom has said | Connection to WPP goals |
| --- | --- | --- |
| **First-pass extraction accuracy** | Accuracy is the first gate. New-market starting performance can be around 40%; he wants to start around 90%. These are examples and aspirations, not an agreed acceptance threshold. | Better accuracy should reduce corrections and improve the economics of automation. |
| **Cost per successfully processed invoice** | His stated TCO metric includes engineering labour, support and consumption. | Connects AI investment to operating cost and profitability. |
| **Invoices completing without human intervention** | He wants to cross the reliability threshold that allows straight-through processing. | Supports productivity and avoids scaling review work with volume. |
| **Engineering and support hours** | He wants less retraining and fewer patches, freeing engineers for experience and integrations. | Supports simplification and reallocates scarce capacity. |
| **Time to launch each market** | A new provider should support the planned 2027 rollout. | Enables operating scale with less repeated implementation work. |

Sources: [5 August call](https://notes.granola.ai/d/15f5dd41-a737-4a52-b0c5-c64814139cb4), [6 October call](https://notes.granola.ai/d/5baab404-37cb-4e08-8abf-65fb2df745ce).

Measure accuracy at both field and complete-invoice level. A correct extraction can still require human action because of matching, approval or information outside the document. Tom explicitly noted that historical human corrections sometimes incorporate information from an email rather than correcting OCR. Consequently, extraction accuracy and straight-through processing must be measured separately.

# How the project could save or make money

**The strongest case is lower operating cost.** Better extraction can reduce manual reviews, retries, retraining and engineering support. Scaling the same service across markets could also avoid incremental hiring. Redeployed staff time is a capacity benefit; it becomes cash savings only where WPP can remove or avoid spending.

**Revenue impact is indirect.** More scalable AP operations could support additional client activity without proportional overhead. Broader document capabilities could eventually support other AI workflows, but no incremental client revenue is established for this project.

Tom estimated roughly **10–15m PDF invoices annually across the top markets**, subject to his product manager confirming the count. The approximately 80m figure discussed in earlier discovery must not be treated as committed Reducto volume: the October conversation clarified that many invoices are electronic and outside this extraction workload. [6 October call](https://notes.granola.ai/d/5baab404-37cb-4e08-8abf-65fb2df745ce)

**Illustrative sensitivity, not a forecast:** at 10m eligible invoices a year, every **$0.01 reduction in fully loaded cost per invoice is worth $100,000 annually**. A 10-percentage-point reduction in review rate removes 1m reviews; at an assumed one minute per review, that frees approximately 16,667 hours. Value those hours using WPP’s actual labour cost, and avoid counting them again if already included in TCO.

Use this business case:

**Annual net benefit = current annual operating cost minus proposed annual operating cost minus transition costs.**

Both operating-cost totals should include software, consumption, manual review, engineering, support and retained infrastructure. Account for hyperscaler commitments that remain payable after switching. Tom’s August estimate of about **$0.04 per page TCO** and October quote of about **$0.01 per page provider cost** describe different cost scopes; their difference is not demonstrated savings. Convert pages to invoices using actual page counts. [August call](https://notes.granola.ai/d/15f5dd41-a737-4a52-b0c5-c64814139cb4), [October call](https://notes.granola.ai/d/5baab404-37cb-4e08-8abf-65fb2df745ce)

# What would establish the case

1. **Agree the evaluation with Tom and the product team.** The October discussion proposed about 2,500 representative invoices. Use a held-out set, score by market and document type, and separate extraction errors from business-rule overrides.

2. **Benchmark the actual alternative.** Compare Reducto with WPP’s configured Azure Content Understanding service using the same documents, schemas and validation rules.

3. **Measure business outcomes.** Record complete-invoice accuracy, review rate, review minutes, engineering hours, cost per successful invoice and implementation effort. Agree the acceptance thresholds before scoring.

4. **Validate the economics with Finance or AP leadership.** Confirm eligible volumes, pages per invoice, avoidable costs, the budget owner and which benefits are cash savings versus capacity.

5. **Tie rollout to readiness.** Confirm the current evaluation status and market timetable. Tom accepted a pre-Thanksgiving completion objective on 6 October; that conversation does not establish that the evaluation has since finished.

**Suggested positioning to Tom:** Reducto could help you launch AP automation across additional markets with higher first-pass accuracy, fewer manual exceptions and less engineering maintenance. The proof is a lower fully loaded cost per successful invoice against Azure Content Understanding. That would support WPP’s finance transformation and structural efficiency goals, while freeing capacity for its growth priorities.