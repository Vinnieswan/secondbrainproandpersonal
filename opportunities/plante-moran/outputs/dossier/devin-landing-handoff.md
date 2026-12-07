# Plante Moran landing page: hand-off dossier for Devin

Prepared Dec 4, 2026 for Vinnie to give Devin. This is the landing-page cut of the [full dossier](dossier.md). It contains only what the page may use, plus framing that shapes the page but must not be printed. Structured inputs: [landing-inputs.json](landing-inputs.json). Rate-card and benchmark evidence: [verified Dec 4](../../sources/research/2026-12-04-reducto-public-rate-card-and-benchmarks.md).

**Everything in Sections 1–6 is public or Reducto's own published material.** Section 7 is framing for Devin only. Section 8 lists what must never reach the page.

---

## 1. Reader and goal

- **Primary reader:** Frederique (Fred) De Letter, Head of Data, Analytics & AI at Plante Moran. A technical buyer who builds his own platform and scores vendors against his own ground truth. Fred discounts any claim he can't check.
- **Likely forwards:** the tax technology team, CIO Paul Blowers (AI cost governance), the CISO's team (client data handling).
- **The page must do two things:**
  1. **Show** that Reducto is the strongest document processor, on Plante Moran's own public documents and on realistic tax pages, with every value cited back to its page.
  2. **Prove the rate card.** Every price on the page is the published list price, and every demo run shows its measured page count and the API's reported usage next to its list-price cost.
- **The ask at the end:** a bounded side-by-side on a document set Plante Moran chooses, scored against their own expected answers (see Section 6).

## 2. Hero facts (public; pick one for the headline)

| Fact | Source | Date |
| --- | --- | --- |
| About 1,000 team members proposed 2,000 AI agents | [Accounting Today op-ed](https://www.accountingtoday.com/opinion/from-ai-excitement-to-ai-value-why-the-biggest-unlock-is-human-change-not-large-budgets) | Jun 23, 2026 |
| More than $500 million in planned technology investment over several years | [Plante Moran insight](https://plantemoran.com/explore-our-thinking/insight/2026/06/from-ai-excitement-to-ai-value) | Jun 30, 2026 |
| 1,400+ employee benefit plans audited a year | [EBP audit page](https://plantemoran.com/services/audit/employee-benefit-plan-audit) | checked Dec 3, 2026 |
| 600+ single audits a year, $12B+ in federal expenditures | [Single audit page](https://plantemoran.com/services/audit/single-audit) | checked Dec 3, 2026 |

The headline is one of Plante Moran's own facts, not a Reducto statistic. Public names the page may use: **AI Center of Excellence**, **AI Ambassadors**, **Northstar** (their public AI answer agent).

**Public policy lines to answer on the page:**
- Plante Moran's AI disclaimer says answers *"should not be relied upon without independent verification by a qualified professional"* ([disclaimer](https://plantemoran.com/disclaimer)). **Our answer:** every extracted value carries a page and bounding-box citation, so a professional can verify it in one click ([Extract citations docs](https://docs.reducto.ai/configs/extract/citations)).
- The CIO describes *"introducing monthly limits"* on AI spend ([InformationWeek, Aug 2026](https://www.informationweek.com/machine-learning-ai/clawing-out-of-the-ai-budgeting-bog)). **Our answer:** published per-page prices, a $1-per-1,000-pages tier and a 20% batch discount, all forecastable before a run.

## 3. Proof documents

**Their own public PDFs. Use these first and render real crops.**

| Document | Page | What a weak parser gets wrong (hypothesis: confirm by running it) |
| --- | --- | --- |
| [2026 Year-end Tax Guide](https://go.plantemoran.com/rs/946-CTY-601/images/TAX_2026_Year_end_Tax_Guide_Interactive.pdf?version=0) | 39 (rate schedules) | The text layer separates rates from filing-status ranges, so the rate-to-bracket mapping is lost |
| Same guide | 18 (capital gains table) | Footnotes come before the table body, so exclusion rates attach to the wrong window |
| [Audit transparency report](https://go.plantemoran.com/rs/946-CTY-601/images/PM_AA_Transparency_Report.pdf) | 11 (fee-income chart) | The text layer pairs "Tax Services" with Advisory's 30% (Tax is 34%) |

**Synthetic tax packet: tax is the first workflow.** Build a packet of W-2, consolidated 1099 (INT/DIV/B), 1098 and a **Schedule K-1** (blank IRS forms filled with invented data). Label every page and screen "Synthetic data." Show the following:
- Classify and Split separating the packet.
- Extract with citations.
- One reconciliation catch, such as a K-1 figure that disagrees with the organizer, or an SSN/TIN transposition, routed to preparer review.

Don't imply any of it came from Plante Moran.

**Optional, financial statements.** A public company 10-K balance sheet where "long-term debt, current portion" must land in current liabilities despite its label. This mirrors the reclassification example that worked on the call.

## 4. Rate card: what to show and how to prove it

**List prices** ([docs.reducto.ai/reference/credit-usage](https://docs.reducto.ai/reference/credit-usage), effective Sept 1, 2026; [reducto.ai/pricing](https://reducto.ai/pricing)):

| Product | List per 1,000 pages |
| --- | --- |
| Parse r-1 (citations and OCR data included) | $10 |
| Parse r-1 mini | $1 (+$1 for citations/OCR data). Doesn't process spreadsheets |
| Extract | $20 |
| Deep Extract | $40 (not batch-eligible) |
| Split / Deep Split | $20 / $40 |
| Classify | $7.50 |
| Batch queue | −20% on Parse and Extract, 12-hour guarantee |
| Free usage | $150 on Standard; migration credits up to $5,000 |

**Prove it, don't just print it:**
- **Receipts:** every live or recorded run on the page shows four things:
  - pages processed;
  - the usage the API response reports;
  - the endpoint and settings;
  - the list-price cost computed from the table above.

  If the response doesn't report usage, say the cost was computed from the page count.
- **Calculator:** monthly pages × product mix × batch toggle → list-price cost. Footnote: "List prices, effective Sept 1, 2026. Contracted rates may differ."
- **Per-page versus tokens:** include a frontier-model comparison only if Devin actually runs the same pages through a frontier model's API, records the real token counts, and prices them at that provider's published rate on the run date. Show the date and the model, and count retries. Otherwise, omit it.
  - Don't say Plante Moran uses any particular model.
  - Don't print "1/10th the cost."
- **Don't quote Deep Classify:** docs.reducto.ai lists $30 per 1,000 pages and reducto.ai/pricing lists $15.

## 5. "Best in document processing": the evidence allowed

**Lead with the side-by-side on their own pages.** Published claims support it; they don't replace it:

| Claim | Source | Caveat the page must keep |
| --- | --- | --- |
| RD-TableBench: 90.2% average table similarity on 1,000 hand-labelled complex tables, against Azure, Textract, GPT-4o, Google Document AI and others | [reducto.ai/blog/sota-table-parsing](https://reducto.ai/blog/sota-table-parsing) | Results as of Nov 4, 2024; date it |
| r-1: 20% lower error rate than Reducto's legacy agentic pipelines; 1 cent per page all-in | [reducto.ai/blog/parse-r-1-model](https://reducto.ai/blog/parse-r-1-model) | Comparison against Reducto's own legacy pipelines |
| BenchBench: parser rankings across 12 public benchmarks under slight page tilt | [reducto.ai/blog/benchbench-document-parsing-benchmarks](https://reducto.ai/blog/benchbench-document-parsing-benchmarks) | Authors disclose they sell Reducto and wrote the judge |

**Public customer proof the page may name:** LEA, a wealth-management platform for RIAs, went to production in under a week. It splits and extracts mixed client packets (tax returns, trusts, brokerage statements) without rewriting schemas: 5 hours saved per client per month, 50% less manual data entry, 3x more documents processed from Q1 to Q3 ([case study](https://reducto.ai/blog/lea-reducto-case-study); re-check the live page before quoting). **Anonymized peer section (Vinnie, Dec 7, later the same day; replaces the earlier LEA-only decision):** Fred asked for peer tax-firm examples, so the page carries five anonymized peers, with the Big Four firm and the top-10 CPA firm first. Use only the approved text in [2026-12-07-landing-peer-proof-anonymized.md](../2026-12-07-landing-peer-proof-anonymized.md): no names, stage, contract values, telemetry or Gong timestamps. Don't add any detail from the full dossier beyond that file.

**One honest line about where we lose is required.** If our runs show a page where Reducto misses, say so. Don't show a 100% scoreboard.

**Security panel** ([trust.reducto.ai](https://trust.reducto.ai), [pricing](https://reducto.ai/pricing)):
- SOC 2 Type 2 and HIPAA attestation.
- Zero data retention, BAA, and EU/AU data residency (Growth).
- VPC and on-prem deployment (Enterprise).
- Don't claim ISO 27001.

## 6. Call to action

*"Pick 50 of your hardest pages and the answers you expect. We'll run them through the same schema in your pipeline, changing only the document step. Then we'll show you critical-field accuracy, the citation for every value, reviewer effort, and total cost per accepted output at list price."*

The CTA goes to Vinnie (no form that collects client documents).

## 7. Framing for Devin only (shapes the page; don't print it)

These come from a private call and must not appear on the page in any form that reveals what Plante Moran said:
- **Fred's team built its own extraction harness.** Position Reducto as **the document step his pipeline calls (API)**, not as an agent platform or a replacement for his harness. Show citations feeding lineage and audit trails.
- **He measures against expert-labelled ground truth.** Nothing on the page should be an unmeasured accuracy claim. Measured runs and dated public benchmarks only.
- **Tax is the first workflow he wants to test; financial statements and diligence are next.** Order the page that way.
- **He cares about workflow outcomes, not page rates.** Frame cost as cost per accepted output, with the rate card as the verifiable input.

## 8. Do not use

- Anything Fred said on the Dec 3 call, including his stack, models, volumes, accuracy figures, workflow names or timelines.
- Customer names from Gong or internal notes (Baker Tilly, Aprio, Frazier & Deeter, Goldburd, EY, Thomson Reuters), and any peer detail not in the approved anonymized peer file.
- The internal initiative names "AI Agent Store" and "AI Control Tower" (they come from a private profile source), unless Vinnie approves.
- Contact emails or phone numbers, the buying-committee names beyond Fred, and KPI hypotheses or value-model figures from the full dossier.
- "1/10th the cost," "flawless," any unmeasured "more accurate than X" claim, Deep Classify pricing, and anything priced off-list.
- Plante Moran logos or branding presented as an endorsement. Their public documents appear only as test inputs, clearly attributed.

## 9. Open decisions for Vinnie

1. **Hosting and access:** can Fred open the site where this is hosted? Reducto Access sites default to Reducto staff only.
2. **Call content:** may the page refer to anything from the call (for example, "built for teams that run their own harness")? Default: no.
3. **Timing:** send it with the tax-peer brief (C-0027) or after it?
4. **Review:** Vinnie reviews the page before anything is sent. Nothing has been built or sent yet.
