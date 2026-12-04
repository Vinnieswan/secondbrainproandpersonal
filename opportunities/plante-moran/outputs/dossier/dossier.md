# Plante Moran — Reducto Project Kickoff Dossier
*Generated 2026-12-03 (ET) · plantemoran.com · Research method: `project-kickoff-research` initial mode (full rebuild of the [Nov 23 deep dossier](../2026-11-23-deep-account-dossier.md), which is preserved). Deal-state sweep, then three parallel research passes: public web (about 120 tool calls, 151 open postings scanned, own PDFs parsed), stakeholder discovery (Deepline + Apollo + ZeroBounce + Nooks), and Reducto grounding (Customer Analysis Sheet, docs, internal Gong). Source coverage: Section 10.*

**Labels used throughout:** **Confirmed** (a first-party or reputable source says it, cited) · **Seller report** (Reducto-internal characterization) · **Inference** (analyst conclusion) · **Speculation** (a plausible initiative with no direct evidence, offered because you asked for it) · **INTERNAL** (never share with the prospect).

---

## 0. Deal State

> **Post-call update, Dec 4, 2026.** This section and the passages marked *Dec 3 call* below now reflect the first discovery call, using the [full Gong transcript](../../transcripts/meetings/gong/5538403571705691608.md), the [Granola notes](../../transcripts/meetings/granola/2026-12-03-plante-moran.md) and the [internal call review](../2026-12-03-call-review.md). The rest of the dossier is still the pre-call research. **Recording caution:** Fred asked for the note-taker to be turned off at 16:42, but the archive continues. Use anything Fred said after that point for internal planning only. Don't quote or share it.

- **Opportunity:** no Salesforce opportunity verified. The Salesforce connector (`reducto-atforce`) wasn't authorized in this session, so stage, amount, close date and MEDDPICC fields weren't checked. CRM link: Fred's Salesforce contact `003an00000yTEjOAAW`, visible through Nooks. Treat this as **early discovery, unforecast**.
- **Source:** cold outbound. James Gashi booked the meeting on a 102-second call on Nov 12, pitching r-1 mini at "1/10th the cost."

| Date (ET) | What happened | Source |
| --- | --- | --- |
| Nov 12 | Booking call: Fred is satisfied with the current extraction tool and willing to talk about r-1 mini's lower cost | [Nooks AI summary](../../sources/nooks/2026-11-12-booking-call.md) (summary, not a transcript) |
| Nov 12 | Invite titled "r-1 mini - Documents at 1/10th the cost," asking for 1–2 messy sample docs | [Calendar](https://www.google.com/calendar/event?eid=Nmtlczc2bmE2b3JoM20wOWNoc3BycjBvaHAgdmlubmllQHJlZHVjdG8uYWk); [intro email](../../sources/email/1a1d1951b0cff502.md) |
| Nov 13 | SDR readout: the current solution is "flawless for complex documents" (James's words) | [Email](../../sources/email/1a1d6f6003185f1f.md) |
| Nov 23 | Seller email asking for samples. No reply | [Email](../../sources/email/1a20a2aa77be657e.md) |
| Nov 24 → Dec 1 | First reschedule | [CURRENT.md](../../CURRENT.md) |
| Dec 1 | Fred: "Sorry have an escalation going on." Moved to Dec 3 | [Email](../../sources/email/1a23347d6889dded.md) |
| Dec 1 | Internal: Arth and Omar added with the touchless tax-prep doc agent as an optional demo | [Slack excerpts](../../sources/slack/2026-12-01-internal-doc-agent-prep.md) |
| **Dec 3, 3:45–4:15 p.m.** | First discovery call. Fred joined about 8 minutes late and stayed about 28 minutes. Discovery on his stack, a financial-statement demo, then the touchless tax-prep agent | [Gong transcript](../../transcripts/meetings/gong/5538403571705691608.md); [Granola](https://notes.granola.ai/d/not_jkxpuja6q6qa6z) |
| Dec 3 (33:53–35:41) | **Fred's ask:** 4–5 concrete items from **peer tax firms** on where they saw lift, to test with his tax team. A joint follow-up happens only if tax recognizes a friction point. He did **not** commit to sending samples or to a Dec 9/10 call | [Call review](../2026-12-03-call-review.md) (Granola's summary overstates both as agreed) |
| Dec 3, after the call | Internal: Omar offers to assemble accounting-firm examples. Vinnie decides to lead with the API, and Doc Agents only if the workflow needs them. [Peer brief](../2026-12-03-tax-peer-brief-for-fred.md) and Gmail recap drafted | [CURRENT.md](../../CURRENT.md) |
| Dec 4 (checked 12:10 a.m.) | Nothing sent to Fred since the call; no reply; no follow-up on the calendar | Gmail, Calendar |

- **What we owe:** the 4–5 point tax-peer brief. It's drafted, but the EY material needs sign-off from its owner, and Baker Tilly can't be named without approval. Ledger: C-0027. The Gmail recap is still a draft. **What Fred owes, none of it committed:** feedback from his tax team; possibly sample documents; a follow-up date. Ledger: C-0049.
- **Proof built:** none on Plante Moran documents. No NDA, security review or pricing has been requested. Prep: [Dec 3 run sheet](../2026-12-03-call-prep-fred.md), [meeting brief](../2026-11-24-meeting-brief.md).
- **Not qualified yet:** who owns the tax workflow, the decision process, budget, timeline, and who would score a comparison.
- **Teammate collisions:** none found in Gong, Granola or Slack. Nooks shows James Gashi's "Finance SDR '26" sequence touched Paul Blowers (paused) and Devon Babjac (finished Nov 6). Coordinate with James before contacting either again.
- **The deal in one line (after the Dec 3 call):** early discovery, low urgency, and no pain Fred will admit to yet. Fred runs extraction on frontier models inside his own harness and expects a quality wall later, around 88% accuracy against a 99% bar. The next gate is his tax team recognizing a friction point in the peer brief. After that, the realistic entry is **Reducto's API as a step inside his harness**, scored against his own SME ground truth.

---

## 1. Executive Summary

- **Who they are.** Plante Moran is the **#13 US accounting firm** ($1.296B revenue, IPA 2026 list). It is a self-funded partnership with no private-equity evidence, about 4,500 professionals and more than 400 partners. FY24 fee mix: **36% audit and assurance, 34% tax, 30% advisory**. Its wealth affiliate, PMFA, manages **$26.9B AUM**. ([Going Concern, Aug 5, 2026](https://www.goingconcern.com/ipas-top-500-is-out-and-everybodys-measuring/); [transparency report p.11](https://go.plantemoran.com/rs/946-CTY-601/images/PM_AA_Transparency_Report.pdf))
- **The AI posture is aggressive and governed.**
  - The CIO cites a **$500M+ multi-year technology investment** and top-10% Copilot usage.
  - About **1,000 staff proposed 2,000 AI agents** in an "agent builder" campaign. Practice **AI Ambassadors** feed an **AI Center of Excellence**.
  - Spend is governed through **monthly limits and business cases**.
  - Fred's own profile describes running **AI Readiness, an AI Control Tower, AI Ambassadors and a firm-wide AI Agent Store**.
- **Wedge.** Position Reducto as the **governed document layer under the AI Agent Store and the Fabric lakehouse**: one API, with citations, that every scaled agent and data product calls for documents. *Dec 3 call:* the "incumbent" turned out to be frontier models (Anthropic and OpenAI on Azure) inside Fred's own harness, which already has a versioned skill library and full lineage. So the entry is a **one-step swap inside that harness**. Change only the document step, use the same schema and Fred's SME ground truth, and compare critical-field accuracy, reviewer effort and total cost per accepted output. Don't pitch a competing agent harness. Fred raised this framing himself. Tax goes first (Fred's ask), then financial due diligence (his named 10–20-day workflow).
- **Highest-value document workflows (inference, ranked):**
  1. **Employee benefit plan audits:** 1,400+ plans a year, recordkeeper and trustee statements, SOC 1 reports, census data.
  2. **Complex tax packets the CCH Axcess 1040 agent won't cover:** K-1 packages, trusts, composite 1099s.
  3. **Single audits:** 600+ a year, $12B+ in federal expenditures audited.
  4. **Audit evidence and PBC intake** generally.
- **Strongest analogues.**
  - Sheet (shareable): **Basis**, which sells AI agents to accounting firms and CPAs on tax, bank and financial statements.
  - Sheet (shareable): **Thomson Reuters**, whose end customers include the Big 4 and which uses Reducto for tax-prep normalization and audit workflows.
  - **INTERNAL:** **Baker Tilly**, a top-10 US firm, runs Classify → Split → Deep Extract with citations for audit intake in a hybrid VPC on its own Azure tenant feeding Databricks. It is the closest architectural twin to Plante Moran's Fabric/Azure stack. Don't name it externally without approval.
- **The Dec 3 call in brief** (from the [Gong transcript](../../transcripts/meetings/gong/5538403571705691608.md); the [call review](../2026-12-03-call-review.md) has the detail):
  - **Stack:** Fred's team extracts with Anthropic and OpenAI models on Azure, inside its own harness. The harness has a versioned skill library and traces every output back to its source document. It all feeds a firm-wide context layer.
  - **How they test:** against ground truth labelled by subject-matter experts, roughly every six months. Current frontier models beat their earlier custom OCR-plus-vision ensemble.
  - **Where it works and where it doesn't:** single documents extract well. A template run of about 4,000 documents does not hit their bar in one pass.
  - **Workflows named:** financial due diligence (about 15 outputs, formerly 10–20 days and several people) and tax. Tax runs on a domain SaaS tool, name unverified.
  - **What Fred asked for:** 4–5 tax-peer lift and friction items to test with his tax team. No samples and no date were committed.
  - **What landed:** the citation trail, and the financial-statement reclassification example. **What didn't:** pain put in Fred's mouth, unsupported accuracy claims, and a harness that competes with his.
  - **Landing page:** a visual, rate-card-proving page is being briefed to Devin (see Section 9, *Landing page*).
- **Verified peer quotes (INTERNAL, Dec 3 search):** five tax and accounting peers with call-checked quotes are in Section 9, *Peer evidence*, and the full brief for Fred is in Appendix A. The closest to Fred is **Instead**, an AI tax-prep platform that replaced frontier-model parsing with Reducto and cut its OpenAI spend.
- **Value-prop anchor:** *"Your Agent Store will only be as reliable and affordable as the documents going into it. Reducto gives every Plante Moran agent and data product one governed, cited document layer, priced per page so the CoE can forecast it."*

---

## 2. Business & Revenue Lines

| Line | Size / evidence | What they sell | Document intensity |
| --- | --- | --- | --- |
| **Audit, assurance & accounting** | ~36% of FY24 fees (~$375M of $1.046B) | Financial statement audits; **employee benefit plan audits (1,400+ plans/yr; 450+ EBP professionals)**; **single audits (600+/yr, $12B+ federal spending)**; SOC/IT assurance; outsourced accounting | Very high: PBC packets, statements, confirmations, contracts, SOC 1s |
| **Tax** | ~34% (~$356M) | Individual/HNW/trust, business and partnership, credits (R&D, energy, credit transferability), state and local, international, M&A tax. Platform: **CCH Axcess**. A Mumbai team supports US compliance | Very high: K-1s, 1099s, prior returns, organizers, credit studies |
| **Advisory / consulting** | ~30% (~$315M) | Management consulting, technology and **AI consulting** (agents, Copilot Studio, Fabric, Databricks, Snowflake, Informatica, UiPath), cyber, transaction advisory (serves PE firms), healthcare, public sector | Medium to high: diligence data rooms, client records, reimbursement documents |
| **Wealth (PMFA affiliate)** | **$26.9B AUM** (Jun 30, 2026); 250+ professionals; #2 on Accounting Today's AUM list | Investment advisory, trust, family office, tax and estate | Medium: custodian statements, trust instruments, transfer forms |
| **Other affiliates** | 8 affiliated entities under P&M Holding Group, LLP (Realpoint, P&M Corporate Finance, Trust, benefits and insurance) | Real estate project management, investment banking, benefits | Varies |

Sources: transparency report ([p.5, 7, 11](https://go.plantemoran.com/rs/946-CTY-601/images/PM_AA_Transparency_Report.pdf), Aug 2024); [EBP audit](https://plantemoran.com/services/audit/employee-benefit-plan-audit); [single audit](https://plantemoran.com/services/audit/single-audit); [PMFA](https://www.plantemoran.com/explore-our-thinking/areas-of-focus/wealth-management-about-us); [alliances](https://www.plantemoran.com/services/consulting/technology-consulting/strategic-alliances); [JA Del Río](https://www.cpapracticeadvisor.com/2026/05/07/plante-moran-expands-south-of-the-border/182971/).

**Scale and model.** Revenue grew from $1.046B (FY24) to about $1.30B (2026 list), roughly +24% over two cycles, partly through acquisitions: Tonneson + Co in July 2025 and JA Del Río in July 2026 (500+ people in Latin America). The firm is a PLLC funded by its equity owners ([transparency report p.7](https://go.plantemoran.com/rs/946-CTY-601/images/PM_AA_Transparency_Report.pdf)). *Inference:* it buys on partner economics and multi-year value, not quarterly earnings. Margins come from leverage (more output per professional) and realization. Saved hours matter only if they become capacity or fixed-fee margin.

**Contracting caution:** the services are delivered by legally separate entities. Confirm which entity contracts and which practices may use the service.

---

## 3. What's New — Last ~3 Months (since 2026-09-04)

| Date | Item | Why it matters | Status |
| --- | --- | --- | --- |
| Sep 1 | Firm page "Inside our approach to scaling AI responsibly," linking to the CIO's InformationWeek interview (monthly AI limits, business cases through SDLC, opt-in vendor terms) | Cost governance is a buying criterion; Reducto's per-page pricing is easy to forecast | Confirmed ([firm](https://www.plantemoran.com/get-to-know/news/2026/09/inside-our-approach-to-scaling-ai-responsibly), [interview](https://www.informationweek.com/machine-learning-ai/clawing-out-of-the-ai-budgeting-bog)) |
| Oct 1 | Insight on PE and alternative ownership structures in professional services | Ownership pressure across the industry; Plante Moran states no position | Confirmed ([link](https://www.plantemoran.com/explore-our-thinking/insight/2026/10/rethinking-ownership-structures-in-professional-services)) |
| Oct 2 | 2026 year-end tax guide (40 pp.) | Their own hard-to-parse PDF (Section 9 proof pages) | Confirmed ([link](https://plantemoran.com/explore-our-thinking/insight/2026/10/year-end-tax-guide)) |
| Oct 13 | **AICPA practice aid on AI for financial statement auditors** (peer/regulator context) | Audit AI needs evaluated accuracy and completeness, which points to citations | Confirmed ([JofA](https://www.journalofaccountancy.com/news/2026/oct/ai-and-the-audit-aicpa-publishes-practice-aid-to-assist-auditors.html)) |
| **Oct 23** | **Wolters Kluwer adds agentic 1040 preparation to CCH Axcess**: classifies, extracts and links source documents (peer/vendor context) | Plante Moran runs CCH Axcess, so simple 1040 intake may go to the incumbent. Aim Reducto at K-1s, trusts, composites and non-CCH work | Confirmed ([CPA Practice Advisor](https://www.cpapracticeadvisor.com/2026/10/23/cch-axcess-adds-agentic-ai-for-tax-preparation/192395/)); CCH use confirmed in tax postings |
| **Oct 26** | **Fred listed at CDAO Fall Boston**: "The CDAO as Change Agent," on balancing control and enablement | Fred's public framing: centralize vs. decentralize, adoption, shadow data. Attendance not confirmed | Confirmed listing ([agenda PDF](https://cdao-fall.coriniumintelligence.com/hubfs/1124-26%20CDAO%20Fall%20Latest%20Agenda%20(51).pdf?hsLang=en)) |
| Nov 30 | Insight "5 questions … to build AI momentum" (Moshier, Zellars, Cassidy): governance scaled to "reach, reliance and consequence"; small, fast pilots | The consulting team's language. Mirror it: a small pilot, governance proportional to risk | Confirmed ([link](https://www.plantemoran.com/explore-our-thinking/insight/2026/11/5-questions-business-leaders-should-ask-to-build-ai-momentum)) |
| **Dec 2** | Insight "What public sector leaders are asking about AI" (Macyda, **Weinman**, Cassidy): names "documents pile up" as a strain signal | Two committee-adjacent authors writing about document backlogs, which is a client-delivery angle | Confirmed ([link](https://www.plantemoran.com/explore-our-thinking/insight/2026/12/what-public-sector-leaders-are-asking-about-ai)) |
| Ongoing (closes Dec 2026–Feb 2027) | Hiring: **AI Data Engineer** (Fabric Medallion, "AI agentic workloads"), **Full Stack Developer** (agentic AI with human oversight, evaluation), **Data Architect**, **Audit and Tax Technology PMs** ("broader operating model transformation") | The platform and product owners are being built now | Confirmed (careers JR-03394, 03454, 03226, 03230, 03229) |

Not found since Sep 4: acquisitions, AI product launches or AI leadership announcements. Newsroom paging was incomplete.

---

## 4. Where to Anchor Reducto's Value Prop

Plante Moran has decided to run on agents. A thousand people proposed 2,000 of them, an AI CoE scales the winners, and Fred runs a firm-wide **Agent Store** plus an **AI Control Tower** for governance. Nearly every audit, tax and advisory agent starts by reading a client document. If each agent builder solves document ingestion separately, through Copilot connectors, the CCH platform or the current extraction vendor, the firm gets inconsistent accuracy, no audit trail back to the page, and unpredictable token spend. That is the "chaos" side of Fred's own control-vs-enablement framing.

Reducto's wedge is to be **the shared, governed document service under the Agent Store and the Fabric lakehouse**: Parse into Bronze/Silver, Extract with citations for agents, Classify/Split for client packets, and per-page pricing the Control Tower can forecast. Enter through cost (Fred's stated reason for taking the meeting) on one existing workflow. Expand through a practice workflow that has no incumbent, probably EBP audit or K-1-heavy tax.

**Dec 3 call, what changed:** Fred described a firm-wide context layer (an ontology over the lakehouse, Microsoft 365 and semantic layers) that AI services sit on top of. Extraction runs on frontier models. Their earlier custom ensemble of stacked vision models plus OCR was outperformed by current frontier models in their own tests, and they re-benchmark about every six months against SME-labelled ground truth. Single-document extraction works well; running about 4,000 documents through a template in one pass does not yet hit their bar. Fred hasn't hit quality outliers yet but expects a wall at about 88% accuracy against a 99% requirement. So the value prop moves from "cheaper pages" to **"the step that gets you from 88% to 99% on hard pages, measured on your ground truth, at a predictable per-page cost."** Per-page versus token pricing still matters, but Fred measures workflow outcomes, not page rates.

> **Lead sentence:** "You're scaling thousands of agents. Every one that touches a client document needs the same thing: accurate, cited, cost-predictable extraction. Let us be that one layer, and prove it first on the workflow you're already paying for."

---

## 5. Document Sources — Volume × Revenue-Impact (+ what's inside each)

| Document source | Where in workflow | Est. volume | Impact if misparsed | Priority | Evidence |
| --- | --- | --- | --- | --- | --- |
| **EBP audit packets** | Audit fieldwork: test contributions, distributions, investments | **1,400+ plans/yr** (confirmed). Pages per plan unknown; assume several hundred to 1,000+ (assumption) | Wrong participant, fund or column → failed reconciliations, late 5500 filings, rework under deadline | **High: volume and deadline** | [EBP page](https://plantemoran.com/services/audit/employee-benefit-plan-audit) |
| **Complex tax packets (K-1 packages, composite 1099s, trusts)** | Tax prep input → CCH Axcess | Tax is ~34% of fees; HNW/trust/partnership roles open; return counts not published | Wrong box codes or entity → wrong return, amendments, client exposure | **High: stakes and seasonality** | Tax postings (CCH Axcess); [CCH agentic 1040](https://www.cpapracticeadvisor.com/2026/10/23/cch-axcess-adds-agentic-ai-for-tax-preparation/192395/) |
| **Single-audit packages (SEFA, grants)** | Uniform Guidance compliance testing | **600+ audits/yr; $12B+ federal spending** (confirmed) | Program attribution errors → findings on the wrong program, rework | **High: regulated volume** | [Single audit page](https://plantemoran.com/services/audit/single-audit) |
| **Financial statement audit PBC** | Audit planning and substantive testing | ~36% of fees; documents per engagement unknown | Period/sign/footnote errors flow into workpapers | **High: core business** | [Audit page](https://www.plantemoran.com/services/audit) ("AI-powered software identifies risks in data and documentation") |
| **Transaction diligence data rooms** | QoE, working capital, diligence reports | Serves PE firms; volume unknown | Mis-periodized EBITDA and pegs → advisory liability | Med: high stakes, lower volume | TAS pages; new TAS leader Jul 2026 |
| **Wealth onboarding (PMFA)** | Account opening, transfers, planning | $26.9B AUM; account counts unknown | Holdings and basis errors → fiduciary risk | Med | PMFA page |
| **Consulting client records (public sector, healthcare)** | Client AI and RAG delivery | Engagement-specific | Wrong grounding → bad client-facing answers | Med: delivery, not internal | Dec 2 public-sector insight; AI consulting page |
| **Firm knowledge content (Northstar, insights)** | Public answer agent | Mostly web content | Low; the disclaimer already hedges answers | Low | [Disclaimer](https://plantemoran.com/disclaimer) |

### Inside each input — document anatomy

**EBP audit packet** (packet contents `[industry-standard]`). Target output: tested balances and samples tied to source pages.

| Component | Structure | Parsing challenge | Reducto capability |
| --- | --- | --- | --- |
| Recordkeeper/trustee statements | Table-heavy, multi-page | Per-fund columns, page-spanning tables, subtotals | Parse (r-1) tables; Extract with citations |
| SOC 1 report | Free-text plus tables | Long; controls tables; carve-outs | Parse + chunking; Extract of control exceptions |
| Plan document and amendments | Free-text narrative | Effective dates, eligibility and match formulas buried in prose | Extract with schema; citations |
| Payroll registers, census | Table-heavy, often spreadsheet | Large grids; native XLSX | Parse spreadsheet clustering (**not r-1 mini**) |
| Distribution/loan reports | Semi-structured | Mixed layouts per recordkeeper | Classify → Extract |
| Prior Form 5500 / Schedule H | Fixed form | Line mapping; prior vs. current year | Extract; cross-year comparison (agent) |

**Complex tax packet** `[industry-standard]`. Target output: CCH Axcess input lines plus a prior-year variance list.

| Component | Structure | Parsing challenge | Reducto capability |
| --- | --- | --- | --- |
| K-1 (1065/1120S/1041) plus supplemental statements | Fixed form plus free-text/table footnotes | Box codes continuing onto statements; multi-entity packages | Split by entity → Extract with citations |
| Composite brokerage 1099 (30–100+ pp.) | Table-heavy | Sub-sections (DIV/INT/B), wash-sale columns | Split + Parse tables + Extract |
| Prior-year return | Fixed form, often a scanned PDF | Comparison baseline | Parse/Extract; tax-prep agent comparison |
| Client organizer, 1098s, property tax | Semi-structured, scanned, handwritten notes | Mixed quality | Classify; r-1 handwriting |
| Trust accountings | Table-heavy | Principal vs. income columns | Parse tables; Extract |

**Single-audit package** `[industry-standard]`. Target output: a SEFA-to-ledger tie-out and a program test list.

| Component | Structure | Parsing challenge | Reducto capability |
| --- | --- | --- | --- |
| SEFA | Table-heavy, page-spanning | Assistance Listing numbers, pass-through IDs, subtotals | Parse tables; Extract with citations |
| Grant agreements | Free-text | Terms, allowable costs, periods | Extract |
| Drawdown/expenditure reports | Semi-structured | Agency-specific layouts | Classify → Extract |
| ACFR excerpts | Table-heavy, long | Fund columns, footnotes | Parse (r-1) |

---

## 6. Document-Interacting Agents They're Likely Building

| Agent | Document dependency | Evidence it's real or likely | Reducto capability that de-risks it |
| --- | --- | --- | --- |
| **AI Agent Store (custom Plante Moran agents)** | Any agent that reads client or firm documents | **Confirmed:** Fred's profile ("firm-wide AI Agent Store including both off-the-shelf … and custom developed Plante Moran AI Agents"); 2,000 agent proposals ([op-ed](https://www.accountingtoday.com/opinion/from-ai-excitement-to-ai-value-why-the-biggest-unlock-is-human-change-not-large-budgets)) | A shared Parse/Extract service; the [MCP server](https://docs.reducto.ai/mcp-server) so Copilot or custom agents call one tool |
| **Discovery Agent** (requirements and documents for the consulting product team) | Meeting notes, requirements documents | **Confirmed name** (JR-03506) | Parse + chunking for RAG |
| **Northstar** (public answer agent) | Web/insight content | **Confirmed** | Low fit; mostly web content |
| **Audit evidence / PBC agent** (classify, split, completeness check, extract, tie-out) | PBC packets, statements, contracts | Inference: audit page claims AI on "documentation"; Audit Tech PM role; peers EY, Deloitte and KPMG launching evidence agents | Classify, Split, Extract with citations, Deep Extract |
| **Tax intake + prior-year comparison agent** | K-1s, 1099s, prior returns | Inference: tax ops roadmap ("automate, streamline, standardize"); new Director of Tax Ops & Innovation (Jul 2026). **Competing pressure: CCH's agentic 1040** | Split/Extract; the touchless tax-prep agent (Atlas/Workflows) for reconciliation |
| **EBP reconciliation agent** | Recordkeeper statements vs. census/payroll | Speculation: high volume, repetitive, deadline-bound | Extract with citations, spreadsheet parse, cross-document checks |
| **Diligence first-look agent** | Data-room documents | Speculation: TAS growth with PE clients; Reducto's internal "first-look memo agent" demos exist | Parse, Split, Extract; chart agent |
| **Client public-sector records agents** (consulting delivery) | Case files, permits, policies | Inference from the Dec 2 insight and agent-blueprint role (JR-02182) | Reducto as an embedded component in client builds |

---

## 7. Document-Processing Workflows (Business-Case Spine)

| Workflow | Document inputs | Current approach (best inference) | What breaks if misprocessed | Reducto fit + analogue |
| --- | --- | --- | --- | --- |
| **Fred's existing extraction workflow** *(Dec 3 call)* | Client documents into the context layer, about 4,000 per template run; **financial due diligence** (about 15 defined outputs, formerly 10–20 days and several people) | Frontier models (Anthropic, OpenAI) on Azure, inside their own harness with a versioned skill library and full lineage. SME ground truth, re-benchmarked about every 6 months. Tax uses a domain SaaS (transcript says "abacus"; **verify**) | Accuracy stuck around 88% when 99% is needed. Hard-page outliers at volume | Swap in Reducto Parse/Extract as one harness step with citations, scored on their ground truth. Cost: per page versus token billing |
| EBP audit testing | See Section 5 | Manual tie-out plus audit software; possibly DataSnipper-type tools (not confirmed) | Reconciliation failures, late filings | Extract with citations, spreadsheet parse · analogue **Basis** (statements to accountants); **INTERNAL:** Baker Tilly audit intake |
| Tax intake (complex) | K-1/1099/trust packets | CCH Axcess Scan plus manual keying; Mumbai offshore compliance (confirmed team) | Wrong returns, amendments | Split + Extract; tax-prep agent · analogue **Thomson Reuters** (tax-prep normalization); **INTERNAL:** Goldburd and K1x demand |
| Single audit | SEFA, grants | "Proprietary compliance audit programs and tools" (confirmed) | Findings on the wrong program | Parse tables + Extract |
| Financial statement audit PBC | Statements, contracts, confirmations | AI-enabled audit software (vendor unknown); CoCounsel for research | Workpaper errors | Classify/Split/Extract · **INTERNAL:** Baker Tilly, Frazier & Deeter interest |
| Diligence (TAS) | Data rooms | Analyst-heavy, Excel | Valuation errors | Parse + Extract; analogues Metal, Cabernet (sheet, weaker) |
| Wealth onboarding | Custodian statements, trusts | Unknown | Fiduciary errors | Extract; analogue Brightwave (weak) |
| Consulting client AI builds | Client records | Copilot Studio / Power Platform blueprints | Bad answers to clients | Embedded API; analogue Stack AI (sheet, weak) |

---

## 8. Buying Committee & Workflow Owners

Titles were verified on Dec 3 through Deepline and Apollo unless noted. Committee roles and workflow ownership are **inferences**; reporting lines are **unverified** unless stated. Work emails were validated with ZeroBounce. No mobile numbers were revealed.

| Person | Title | Committee role | Owns (workflow / use case) | Why now / hook | Contact | In Salesforce? (owner) | Source |
| --- | --- | --- | --- | --- | --- | --- | --- |
| **Frederique (Fred) De Letter** | Head of Data, Analytics & AI (since Jun 2025); self-described as "Reporting into CxO" | Technical champion / sponsor | AI Agent Store, AI Control Tower, AI Readiness, AI Ambassadors, data strategy; the incumbent extraction workflow | Live first call Dec 3; CDAO Fall speaker on "control vs. enablement" | fred.deletter@plantemoran.com (Salesforce; ZB valid) | Yes, `003an00000yTEjOAAW` (James Gashi activity) | [LinkedIn](https://www.linkedin.com/in/freddeletter/) via Deepline; [CDAO agenda](https://cdao-fall.coriniumintelligence.com/hubfs/1124-26%20CDAO%20Fall%20Latest%20Agenda%20(51).pdf?hsLang=en) |
| **Paul Blowers** | Partner, CIO (since 2014) | Economic buyer | Technology spend, AI cost governance, vendor approval | $500M+ tech plan; monthly AI limits | paul.blowers@plantemoran.com (Apollo verified; ZB valid) | Yes, `003an00000yU51JAAS` (Finance SDR '26 sequence paused, James) | [Article](https://plantemoran.com/explore-our-thinking/insight/2026/06/from-ai-excitement-to-ai-value) |
| **Ben Abler** (new) | Exec. Director, AI Digital Solutions Engineering & Enablement (since Nov 2025); profile says the role reports to the CIO with a team of about 90 | Technical champion / platform budget influencer | App development, AI solutions, platform engineering, Copilot/Power Platform | New leader (ex-AWS regional CTO); the builders likely sit here | ben.abler@plantemoran.com (Apollo verified; ZB valid) | Yes, `003fn00000G0OB9AAN` (no sequence) | [LinkedIn](https://www.linkedin.com/in/benabler) via Deepline |
| **Jeff Degroot** (new) | Director of Audit and Tax Technology (since Jul 2021) | Operational owner (tech) | Audit and tax technology portfolio; likely home of the open audit and tax PM roles (inference) | Audit and tax PM postings live (close Jan–Feb 2027) | jeff.degroot@plantemoran.com (Apollo verified; ZB valid) | No | [LinkedIn](https://www.linkedin.com/in/jeff-degroot-a82a715) via Deepline/Apollo |
| **Gerry Stein** | Partner, Tax Technology & Innovation Practice Leader (Apollo: "Tax Partner") | Economic buyer (tax tech) | Tax intake → workpapers | CCH agentic 1040 launch reshapes the roadmap | gerry.stein@plantemoran.com (Apollo verified; ZB valid) | No | [Firm bio](https://www.plantemoran.com/get-to-know/people/gerry-stein) |
| **Michael Mosley** (new) | Director, Tax Operations & Innovation (since Jul 2026) | Operational owner | Tax prep operations, prior-year comparison, reconciliation | New in role; natural owner of the tax-prep agent | michael.mosley@plantemoran.com (Apollo verified; ZB valid) | No | [LinkedIn](https://www.linkedin.com/in/michael-mosley) via Deepline/Apollo |
| **Lindy Beldyga** (new) | Partner; leads the employee benefit plan audit practice | Operational owner (Atlas track) | EBP audits (1,400+ plans/yr) | Highest-volume audit workflow | Not enriched | No | [Firm bio](https://www.plantemoran.com/get-to-know/people/lindy-beldyga) |
| **Kurt Vanderwal** (new) | CISO (since 2019) | Security approver (gate) | Vendor security review, data handling | Required before any client data is processed | Not found (Apollo, Deepline) | No | [LinkedIn](https://www.linkedin.com/in/kurtisvanderwalplantemoran) via Deepline |

**Wider bench** (verified titles; not committee members yet; in [contacts CSV](../../sources/contacts/2026-12-03/contacts_normalized.csv)):
- Audrey Kanczuzewski (AI Engineering Team Lead; RAG; in Salesforce)
- Devon Babjac (AI Solution Architect; James's sequence finished Nov 6)
- Cole Weinman (Analytics CoE lead)
- Chris Moshier (Principal, Data & AI)
- Chris Woodard (Sr. Mgr, Tax Technology)
- Leanne Hile (Director, Tax Quality & Ops)
- Bryan Welsh (Director of Assurance)
- Curtis Ruppal (Group Managing Partner, Tax)
- Dennis Graham, Mark Richards, Kyle Macyda, Jason Drake
- Jessica Wood (Technology PMO, IT Finance & Procurement)
- Chris Nelson (Chief Legal & Risk Officer)
- Carole McNees (professional standards)

Unresolved: Mike Reterstorf also carries a CISO title; Alan Burman's title conflicts between providers.

**Coverage note:**
- Every committee workflow has a named owner except the **audit/tax PM roles** (open) and the **privacy officer** (none found; Chris Nelson is the closest).
- No directors under Fred were verified. The AI engineers may sit in Ben Abler's CIO organization (inference).
- **Enrichment:** Deepline was used for titles, work history and search (~1.1 credits). Apollo was used for search and email enrichment of 9 people. ZeroBounce validated 8 emails. Nooks was read-only. Clay was available but not needed. Salesforce was not connected.

### Individual contact KPIs

All rows are **inferred likely KPIs** unless marked. None is a confirmed personal metric. Baselines and targets are unknown. Company linkage cites dated statements; personal ownership is inferred.

**Fred De Letter — Head of Data, Analytics & AI.** Assumed remit: firm data/AI strategy, Agent Store, Control Tower, CoE delivery. API fit: high. Atlas fit: medium (as a sponsor for practice agents).

| KPI and desired direction | Confirmed or inferred; rationale | How to improve it | Company linkage | Reducto contribution, assumptions and limits | Validation question |
| --- | --- | --- | --- | --- | --- |
| Agents promoted from the Agent Store into production, count ↑ | Inferred, high: the profile names the Agent Store and "scaling business impact" | A reusable document tool every agent can call | 2,000 agent proposals → CoE ([op-ed](https://www.accountingtoday.com/opinion/from-ai-excitement-to-ai-value-why-the-biggest-unlock-is-human-change-not-large-budgets)) | Direct for document-reading agents: one MCP/API tool instead of per-agent parsing. No effect on agents that don't read documents | "How many Agent Store agents need to read client documents, and how do they do it today?" |
| AI cost per accepted output (or per agent run) ↓ | Inferred, high: the CIO's monthly limits and business cases | Tier models (r-1 mini → r-1 fallback), batch queue, fewer LLM tokens spent on raw PDFs | [InformationWeek](https://www.informationweek.com/machine-learning-ai/clawing-out-of-the-ai-budgeting-bog), Aug 2026 | Direct on the extraction line item; indirect on downstream tokens (cleaner, smaller inputs). Must be measured | "What does the Control Tower track per agent: tokens, dollars, outcomes?" |
| Measured business impact per use case (hours or $ realized) ↑ | Inferred, high: the profile says "efficiency, productivity and/or firm growth gains" | A small pilot with a baseline, then scale | CIO article on "AI value" (Jun 30, 2026) | Indirect: enables document use cases to clear the business case | "What evidence does a use case need to graduate from pilot?" |
| AI adoption / active users of firm AI tools ↑ | Inferred, medium: AI Readiness and Ambassadors programs | Better-grounded answers raise trust | Top-10% Copilot usage claim | Indirect: citations raise trust in agent outputs. Adoption is mostly a people issue | "Where does adoption stall: trust in outputs, or skills?" |
| Governed data products available for AI (Fabric gold tables) ↑ | Inferred, medium: "data strategy … as IP" | Turn document-locked data into governed tables | AI Data Engineer JR-03394 (Medallion, "trusted data products for AI") | Direct: Parse/Extract output lands in Bronze/Silver with provenance | "Which document-derived datasets would you want in the lakehouse first?" |
| Shadow AI and duplicate tools ↓ | Inferred, medium: the CDAO session on "shadow data capabilities" | Consolidate onto sanctioned shared services | JR-02734: "retire redundant or legacy solutions" | Direct if Reducto replaces several ad hoc parsers; a consolidation pitch | "How many different OCR/extraction paths exist across the practices today?" |

**Paul Blowers — CIO.** Assumed remit: technology investment, IT operations, vendor governance. API fit: high (as approver). Atlas fit: low.

| KPI and desired direction | Confirmed or inferred; rationale | How to improve it | Company linkage | Reducto contribution, assumptions and limits | Validation question |
| --- | --- | --- | --- | --- | --- |
| AI spend vs. monthly budget, variance ↓ | Inferred, high: Blowers publicly described monthly limits | Predictable unit pricing; usage caps | InformationWeek (Aug 2026) | Direct: per-page pricing and batch discounts are forecastable | "How are AI vendor costs allocated to practices?" |
| Realized value from the $500M+ technology program ↑ | Inferred, high | Fund use cases with measured ROI | Jun 30, 2026 article | Indirect | "Which programs must show value in FY27?" |
| Vendor/tool count (consolidation) ↓ | Inferred, medium | Shared platforms | JR-02734 | Direct if Reducto consolidates extraction tools | "Is extraction one vendor today or many?" |
| Security incidents and data-handling exceptions ↓ | Inferred, medium | Approved, ZDR, in-tenant processing | Northstar disclaimer; client confidentiality | Direct: SOC 2 Type II, HIPAA/BAA, ZDR, VPC/on-prem ([trust](https://trust.reducto.ai)). **ISO 27001 not shown** | "What's required: ISO 27001, VPC, §7216 consent?" |
| Time from approved use case to production ↓ | Inferred, medium | Reusable components | SDLC business-casing process | Indirect: fewer custom parsers to build | "Where do approved use cases stall?" |

**Ben Abler — Exec. Director, AI Digital Solutions Engineering & Enablement.** Assumed remit: the engineering teams that build firm AI solutions. API fit: high. Atlas fit: medium.

| KPI and desired direction | Confirmed or inferred; rationale | How to improve it | Company linkage | Reducto contribution, assumptions and limits | Validation question |
| --- | --- | --- | --- | --- | --- |
| Engineering time per AI solution ↓ | Inferred, high | Reuse platform components | Agentic Full Stack Dev role (JR-03454) | Direct: SDKs, MCP, pipelines remove the custom parsing build | "How much of each build is document handling?" |
| Agent output accuracy on evaluation sets ↑ | Inferred, high: the postings stress "evaluation frameworks" | Better inputs; grounded citations | JR-03454 (human oversight, auditability) | Direct for document-grounded tasks; must be shown on their evaluation set | "Do you have evaluation sets for document-reading agents?" |
| Production incidents / fallback rate ↓ | Inferred, medium: "fallback mechanisms" in the postings | Confidence scores, routing | JR-03454 | Direct: citation confidence → route to review | "What triggers human fallback today?" |
| Platform reuse (solutions on shared services) ↑ | Inferred, medium | Publish document tools to the Agent Store | Agent Store | Direct | "Is there an internal tool catalog agents can call?" |
| Run cost per solution ↓ | Inferred, medium | Cheaper models for easy pages | Cost governance | Direct on extraction cost | "Who owns the run-cost budget, you or the practice?" |

**Jeff Degroot — Director of Audit and Tax Technology.** Assumed remit: the audit/tax tool portfolio and product roadmap. API fit: high. Atlas fit: high.

| KPI and desired direction | Confirmed or inferred; rationale | How to improve it | Company linkage | Reducto contribution, assumptions and limits | Validation question |
| --- | --- | --- | --- | --- | --- |
| Engagement hours on data gathering and keying ↓ | Inferred, high | Automate intake | Audit page AI claim; tax ops roadmap | Direct on extraction and keying steps; reviewer time must be measured | "Which audit/tax steps are still keyed by hand?" |
| Products on the roadmap delivered on time ↑ | Inferred, medium: PM hiring for "operating model transformation" | Buy components, not builds | JR-03230 / JR-03229 | Indirect | "What's on the FY27 audit and tax tech roadmap?" |
| Tool adoption by engagement teams ↑ | Inferred, medium | Trustworthy outputs | Product operating model | Indirect: citations build reviewer trust | "Why do teams bypass current tools?" |
| Rework from intake errors ↓ | Inferred, medium | Classify/split/completeness checks | Peer practice (Baker Tilly pattern, internal) | Direct | "How often is a packet re-requested or re-keyed?" |
| Fit with the CCH Axcess / audit-platform strategy | Inferred, medium | Fill the gaps the platforms leave | CCH agentic 1040 (Oct 23) | Complementary for K-1s, trusts, EBP; **may lose simple 1040 intake to CCH** | "What will you rely on CCH's new agent for, and what not?" |

**Gerry Stein — Tax Technology & Innovation Practice Leader.** Assumed remit: tax technology strategy (the practice may also serve clients). API fit: medium. Atlas fit: high.

| KPI and desired direction | Confirmed or inferred; rationale | How to improve it | Company linkage | Reducto contribution, assumptions and limits | Validation question |
| --- | --- | --- | --- | --- | --- |
| Returns processed per preparer in busy season ↑ | Inferred, high | Automate source-document intake | Tax ~34% of fees | Direct on intake; review remains | "Where is busy-season capacity tightest?" |
| Return first-pass accuracy (review notes per return) ↑ | Inferred, medium | Cited extraction; prior-year comparison | Tax quality roles | Direct: tax-prep agent variance flags | "What drives review notes today?" |
| Turnaround from client documents to draft return ↓ | Inferred, medium | Straight-through intake | Tax ops roadmap | Direct for supported documents | "What's the median wait from documents to draft?" |
| Offshore/manual keying hours ↓ | Inferred, medium | Automation | Mumbai US tax compliance team | Direct; offshore capacity is redeployed, not necessarily cut | "What does the Mumbai team key today?" |
| Coverage of complex documents beyond CCH automation ↑ | Inferred, medium | A specialist layer | CCH Oct 23 launch | Direct for K-1 statements, trusts, composites (to be proven) | "Which document types does CCH Scan handle poorly?" |

**Michael Mosley — Director, Tax Operations & Innovation.** Assumed remit: tax production process and automation. API fit: medium. Atlas fit: high.

| KPI and desired direction | Confirmed or inferred; rationale | How to improve it | Company linkage | Reducto contribution, assumptions and limits | Validation question |
| --- | --- | --- | --- | --- | --- |
| Returns completed by deadline without extension ↑ | Inferred, medium | Faster intake | Tax ops intern posting: "automate, streamline, standardize" | Indirect | "What share goes on extension for missing or slow documents?" |
| Missing-document chase cycles per client ↓ | Inferred, medium | Automated completeness checks vs. prior year | Same | Direct: Classify + prior-year comparison | "How do you detect missing documents today?" |
| Prep hours per complex return ↓ | Inferred, medium | Extraction plus variance flagging | Same | Direct on keying; review stays | "Which return types are most hours-intensive?" |
| Standardization across offices ↑ | Inferred, medium | One intake process | monday.com tax workflow (Jul 2026) | Indirect | "How standardized is intake across offices?" |
| Reconciliation errors caught before review ↑ | Inferred, medium | Automated tie-outs | — | Direct: the touchless tax-prep agent reconciles to prior years | "Which reconciliations are manual today?" |

**Lindy Beldyga — EBP audit practice leader.** Assumed remit: delivery and quality of 1,400+ plan audits. API fit: low. Atlas fit: high.

| KPI and desired direction | Confirmed or inferred; rationale | How to improve it | Company linkage | Reducto contribution, assumptions and limits | Validation question |
| --- | --- | --- | --- | --- | --- |
| Plan audits completed by the 5500 deadline ↑ | Inferred, high | Faster fieldwork | 1,400+ plans/yr | Indirect via fieldwork hours | "What share of plans hit crunch at the October deadline?" |
| Fieldwork hours per plan ↓ | Inferred, high | Automate statement tie-outs | Same | Direct on extraction and tie-out; sampling judgment stays | "Where do staff hours go per plan?" |
| Review notes / rework per engagement ↓ | Inferred, medium | Cited outputs | AICPA aid (Oct 13) | Direct: click-to-source citations | "What are the common review notes?" |
| Staff capacity (plans per FTE) ↑ | Inferred, medium | Leverage | Talent constraints in the profession | Indirect | "Is hiring or capacity the limit on growth?" |
| Recordkeeper-format coverage ↑ | Inferred, medium | Handle many layouts | — | Direct: layout-agnostic Parse/Extract | "How many recordkeeper formats do you see?" |

**Kurt Vanderwal — CISO.** Assumed remit: firm information security, including vendor risk. API and Atlas fit: gatekeeper.

| KPI and desired direction | Confirmed or inferred; rationale | How to improve it | Company linkage | Reducto contribution, assumptions and limits | Validation question |
| --- | --- | --- | --- | --- | --- |
| Third-party risk findings open ↓ | Inferred, high | Vendors with strong attestations | Client confidentiality | SOC 2 Type II, HIPAA, ZDR; **no ISO 27001 shown** | "Which frameworks do you require of AI vendors?" |
| Client data leaving the firm tenant ↓ | Inferred, high | In-tenant processing | The Northstar disclaimer warns against confidential input | Hybrid VPC / full VPC / on-prem options. **INTERNAL:** Baker Tilly runs hybrid VPC on its own Azure | "Is in-tenant processing required for client documents?" |
| Data retention exposure ↓ | Inferred, high | ZDR | — | ZDR on Growth/Enterprise; DELETE /job | "What retention is acceptable?" |
| AI vendor review cycle time ↓ | Inferred, medium | Standard packages | AI governance process | Trust center documentation | "What's your AI vendor review checklist?" |
| Tax-data confidentiality compliance (IRC §7216) | Inferred, medium | Consent and contract controls | Tax practice | **Not addressed in Reducto's docs**; route to legal | "How do you handle §7216 for tax vendors?" |

---

## 9. Reducto Business Case

### Capability mapping

| Their hard problem | Reducto capability | Doc |
| --- | --- | --- |
| Mixed client packets (PBC, tax) | **Classify** (the docs example routes W-2/1099/1040) → **Split** | [Classify](https://docs.reducto.ai/classify/overview), [Split](https://docs.reducto.ai/split) |
| Page-spanning financial tables, footnotes | **Parse r-1** (layout, reading order, tables) | [r-1](https://docs.reducto.ai/parse/r-1) |
| Auditable values for agents and reviewers | **Extract with citations** (bbox, source text, confidence) | [Citations](https://docs.reducto.ai/configs/extract/citations) |
| Long, complex documents (partnership agreements, SOC 1) | **Deep Extract** | [Deep Extract](https://docs.reducto.ai/configs/extract/deep-extract) |
| Census and payroll spreadsheets | Parse spreadsheet clustering (**r-1 mini can't**) | [Spreadsheet](https://docs.reducto.ai/configs/parse/spreadsheet) |
| Cost governance | r-1 mini ($1/1k) → r-1 ($10/1k) routing; **batch queue −20%** | [Pricing](https://docs.reducto.ai/reference/credit-usage), [batch](https://docs.reducto.ai/workflows/batch-queue) |
| Agent Store integration | **MCP server**, SDKs, CLI, Studio pipelines | [MCP](https://docs.reducto.ai/mcp-server) |
| Form outputs (e.g., W-9, organizers) | **Edit** (form fill) | [Edit](https://docs.reducto.ai/editing/edit-overview) |
| Cross-document reconciliation (prior year, tie-outs) | Atlas/Workflows (API reference only; no public product page) and the internal touchless tax-prep agent | [Atlas API](https://docs.reducto.ai/api-reference/atlas/sections/vault/operations/create-credential) |
| Client data security | SOC 2 Type II, HIPAA/BAA, ZDR, SaaS → hybrid VPC → full VPC → air-gapped | [Enterprise readiness](https://docs.reducto.ai/enterprise/enterprise-readiness) |

### Customer analogues

1. **Basis** (sheet, shareable). It sells AI agents to accounting firms and CPAs, and Reducto extracts the bank statements, tax forms and financial statements those agents run on. Same end customer, same documents.
2. **Thomson Reuters** (sheet, shareable). Its end customers include the **Big 4 accounting firms**, and Reducto structures tax and legal documents for CoCounsel. Plante Moran already uses CoCounsel in audit.
3. **Laurel** (sheet, logo proof only). Its end customers include **EY and Grant Thornton**, but the use case is time capture, not tax or audit documents.
- **INTERNAL ONLY:** Baker Tilly is a top-10 firm and existing customer (Gong, Jul 13, 2026). It runs a Classify → Split → completeness → Deep Extract + citations audit intake. It was negotiating an enterprise contract on Dec 2 (Granola), on a hybrid VPC in its Azure tenant feeding Databricks. Aprio (top-20) is evaluating alongside Azure; Frazier & Deeter is discussing audit testing. **Ask CS/marketing whether Baker Tilly can be referenced** before using it. It is the best possible peer proof.

### Peer evidence: verified quotes from the tax and accounting peer search (Dec 3)

**INTERNAL.** These come from the Gong search behind the [tax-peer brief for Fred](../2026-12-03-tax-peer-brief-for-fred.md). Each quote was checked against its transcript on Dec 3, 2026. The brief's full customer-facing text is in **Appendix A**. Only LEA is public and nameable. The others may appear externally only anonymized, as in the brief, and **EY needs sign-off from its account owner even when anonymized**.

| # | Peer (internal name → anonymized label) | Stage | What it proves for Plante Moran | Verified quotes | Source |
| --- | --- | --- | --- | --- | --- |
| 1 | **EY** → "Global accounting firm, tax practice" | Evaluating; no results yet | K-1 packets at extreme length, annual form changes, citations for exception review. Tried Azure Document Intelligence first | "...the private, you know, taxes predominantly have the K ones and they can run into like 2,500 pages to be the complicated ones."<br>"If there are tax forms changing next year, that's automatically taken care of. We don't have to like, you know, work our way backwards on that."<br>"...for exception cases, if you want to really quickly look at the citations... maybe the score is low, in which case a human in the loop wants to take a look at that." | [Gong 21:54, 23:47, 20:18](https://us02-20917.app.gong.io/call?id=6864329402471215100) |
| 2 | **Baker Tilly** → "Top-10 US CPA firm" | In production, expanding (per Devin research and Salesforce; not verified in Gong) | A head-to-head win over Azure Document Intelligence and Content Understanding on 90–100-page combined returns and unstructured Excel workpapers (tested Jan 2026) | "...we'll also be having like really complicated combined tax forms, just in a single PDF itself like that might span across like, you know, 90 or 100 pages, just one single document."<br>"...we were trying to make a comparison of the two, you know, with respect to schema extraction... from all these complicated documents. And I found Reducto to be doing much better." | [Gong 10:19](https://us02-20917.app.gong.io/call?id=8032451043864611214); [Gong 03:30](https://us02-20917.app.gong.io/call?id=6274726355561273696) |
| 3 | **Instead** → "AI tax-preparation platform" | Production since October | **The closest match to Fred's setup.** They replaced frontier-model parsing (Claude Opus to Markdown) with Reducto: lower token spend, value-level tracing, higher accuracy | "...really the thing that is expensive and time consuming is parsing."<br>"We want to be able to, to really trace each value. That data doesn't exist."<br>"We got the OpenAI spend down quite massively because of this added capability."<br>"It seems the accuracy is higher, It's a more straightforward solution and the cost is lower."<br>"...we went to production today... the parsing is an improvement from what we had before." | [Gong 09:28, 11:58](https://us02-20917.app.gong.io/call?id=4215862547850288674); [Gong 00:20, 02:53](https://us02-20917.app.gong.io/call?id=8795136913928731260); [Gong 01:53](https://us02-20917.app.gong.io/call?id=1222352567107009603) |
| 4 | **Basis** → "AI accounting platform" | Primary production parser | Difficult handwriting and bounding boxes for source tracing | "...problem one is actually the OCR. Piece two is that we have to go back and draw bounding boxes around a bunch of the values to be like, this is where this number came from."<br>"You guys were better at handwritten more difficult handwritten aspects..." | [Gong 08:51](https://us02-20917.app.gong.io/call?id=9200585897813121527); [Gong 02:55](https://us02-20917.app.gong.io/call?id=5219674988104537855) |
| 5 | **LEA** (public; may be named) | Production in under a week | Mixed client packets (tax returns, trusts, brokerage statements) split and extracted without rewriting schemas. 5 hours saved per client per month, 50% less manual entry, 3x documents processed from Q1 to Q3 | "The split processing, agent-in-the-loop feature, and ongoing model improvements from Reducto expand our capabilities without forcing us to refactor our extraction schema." | [Public case study](https://reducto.ai/blog/lea-reducto-case-study) (not re-checked against the live page) |

**How to use these:**
- **Lead with Instead (#3) for Fred.** It's the same move he would make: keep his harness and replace frontier-model parsing with Reducto.
- **Use EY (#1) and Baker Tilly (#2) for his tax team.** K-1 length, form changes, combined returns.
- **Caveats deliberately left out of the brief; don't claim otherwise:**
  - In the Basis evaluation, another vendor beat Reducto on long multi-page tables. Make no multi-page-table claim.
  - Instead still has checkbox-mapping issues.
  - The "also tried OpenAI" part of Instead's story is inferred from the spend comment.

### Competitive displacement

- **Fred's incumbent (Dec 3 call):** **frontier LLMs (Anthropic, OpenAI) on Azure inside a custom harness**. The earlier custom vision-model-plus-OCR ensemble has been retired. Tax uses a domain SaaS tool (name unverified). **Don't attack it.** Fred built it and is proud of it. Win on *accuracy on hard pages measured against his ground truth*, *page-level citations that feed his lineage*, and *per-page cost versus token spend at volume*. Avoid unsupported "more accurate than frontier models" claims (see the [call review](../2026-12-03-call-review.md)).
- **CCH Axcess agentic 1040 (Wolters Kluwer):** the real competitive threat in tax. Concede simple 1040 intake. Compete on K-1 packages, trusts, composites, prior-year reconciliation, and anything not going into CCH.
- **Copilot/Azure OpenAI reading PDFs directly:** the "do nothing" path for Agent Store builders. Reducto's case: page-grounded citations, table accuracy, and lower tokens per answer.

### Quantified value model (directional)

Anchor: **EBP audit fieldwork**, the only high-volume workflow with a confirmed count. A second lens covers Fred's existing workflow.

*Inputs*

| Input | Value | Source/confidence |
| --- | --- | --- |
| Plans audited per year | 1,400 | **Confirmed** (firm page) |
| Hours per plan on document gathering, keying and tie-out | 6 / 8 / 10 | **Assumption** |
| Share of those hours Reducto-enabled automation removes | 20% / 35% / 50% | **Assumption** (review and judgment remain) |
| Loaded cost per staff hour | $90 / $90 / $100 | **Assumption** |
| Pages per plan processed | 800 | **Assumption** |
| Extract list price | $20 per 1,000 pages (batch −20% where eligible) | **Confirmed** ([pricing](https://docs.reducto.ai/reference/credit-usage)) |

*Scenarios*

| Scenario | Math | $/yr capacity value | Reducto list cost (Extract, all pages) |
| --- | --- | --- | --- |
| Conservative | 1,400 × 6h × 20% × $90 | **≈ $151K** | 1,400 × 800 × $0.02 = **≈ $22K** |
| Base | 1,400 × 8h × 35% × $90 | **≈ $353K** | ≈ $22K |
| Aggressive | 1,400 × 10h × 50% × $100 | **≈ $700K** | ≈ $22K |

These figures are **capacity**, not cash. They become cash only if they absorb growth without hiring, cut overtime, or improve fixed-fee margin. They exclude integration and review-tooling costs.

*Second lens: Fred's existing workflow (incumbent swap).* The math is `monthly pages × (incumbent $/page − Reducto $/page) + Δ reviewer minutes × loaded rate − migration cost`. At r-1 mini list ($1–2 per 1,000 pages, depending on whether citations are added), the API line is negligible. The value hinges on the incumbent's price and on review effort, both **unknown**. *Dec 3 call:* the incumbent is token-billed frontier models, so the comparison is per-page price versus input and output tokens per document (plus retries), and accepted outputs at the 88% → 99% gap. Token volumes are still unknown. Don't quote "1/10th the cost" until they are.

*Risk avoidance and speed (not monetized)*
- Fewer misstatements carried into workpapers and filings; a citation trail for the AICPA practice aid's evaluation expectations.
- Deadline protection in the EBP (October 5500) and tax busy seasons.

*Expansion (land and expand)*
1. Fred's workflow (cost)
2. Agent Store shared document tool (platform)
3. EBP and single audit (Atlas track)
4. Complex tax packets and the tax-prep agent
5. TAS and wealth
6. Consulting client builds (embedded/partner)

*Tighten in discovery*
1. ~~The incumbent's name~~ (frontier models on Azure, confirmed Dec 3). Still open: tokens or cost per document, monthly volume, and the tax SaaS tool's name.
5. Who owns tax workflow exceptions, and who on Fred's team would score a side-by-side test.
2. Hours per EBP plan (and per complex return) spent on document handling.
3. Current error/rework rate, and who scores quality.
4. The number of Agent Store agents that read documents, and how they parse today.

### Inferred late-2026 / 2027 initiatives and how Reducto helps

You asked for inferences where evidence is thin. Each row is labelled.

| # | Likely initiative | Basis | Confidence | How Reducto helps (speculative where noted) |
| --- | --- | --- | --- | --- |
| 1 | **Scale the AI Agent Store from proposals to production** through the AI CoE, under the AI Control Tower | Fred's profile; 2,000-agent campaign | **High (confirmed program)** | A shared, approved "document tool" in the Agent Store (MCP/API) so every document-reading agent gets cited, consistent extraction |
| 2 | **AI unit-cost governance** (monthly limits, chargeback, ROI gates) | CIO interview | **High** | Per-page pricing, model tiering, batch discounts; smaller, cleaner LLM inputs |
| 3 | **Fabric/Azure lakehouse "trusted data products for AI"** | JR-03394, JR-03226, JR-02734 | **High** | Document-derived data into Bronze/Silver with provenance; a hybrid VPC in their Azure tenant (the Baker Tilly pattern, INTERNAL) |
| 4 | **Audit product modernization toward agentic evidence workflows**, keeping pace with EY/Deloitte/KPMG/PwC and the AICPA aid | Audit tech PM role; peer launches | Medium-high | Classify/Split/Extract with citations for PBC and EBP; citations as audit evidence |
| 5 | **Tax operations automation** around CCH Axcess (new Tax Ops & Innovation director, Jul 2026) | Tax postings; CCH launch | Medium-high | Complement CCH on K-1s, trusts, composites; the tax-prep agent for prior-year reconciliation |
| 6 | **Tool consolidation**: retire legacy point solutions | JR-02734 | Medium | One extraction layer replacing ad hoc OCR/IDP paths |
| 7 | **Integration of acquired firms** (Tonneson, JA Del Río; Spanish-language documents in LatAm) | M&A 2025–26 | Medium (speculation on the document angle) | Multilingual parsing of acquired-firm archives and client files (verify language support before claiming) |
| 8 | **Client AI services growth** (public-sector document backlogs, agent blueprints) | Dec 2 and Nov 30 insights; JR-02182 | Medium | Reducto embedded in client builds; a possible partner motion (requires a separate agreement) |
| 9 | **Offshore delivery leverage** (Mumbai compliance and audit support) | Open Mumbai roles | Medium (speculation) | Automate keying so offshore capacity moves to review |
| 10 | **Busy-season capacity and talent constraints** (profession-wide) | Industry context | Medium (inference) | Hours back in EBP and tax seasons |

---

### Landing page (Dec 4, 2026)

- **What it is:** a visual, interactive page for Fred that *shows* Reducto is the strongest document processor on Plante Moran's own public documents and *proves* the list rate card with real, measured runs. Nothing is being asserted that can't be checked.
- **Devin hand-off:** [landing hand-off dossier](devin-landing-handoff.md) (external-safe facts, proof pages, rate card, claim rules, do-not-use list) and the [prompt to send Devin](../2026-12-04-devin-landing-page-prompt.md). The structured inputs are in [landing-inputs.json](landing-inputs.json).
- **Positioning on the page (from the Dec 3 call):**
  - Reducto is the document step inside Fred's own harness. It is not a competing agent platform.
  - Citations at page and box level feed his lineage.
  - Per-page list pricing is something the CIO's monthly limits can forecast.
  - Tax packets come first, then financial-statement and diligence pages.
- **Rate-card proof:** every number on the page comes from the [public rate card, verified Dec 4](../../sources/research/2026-12-04-reducto-public-rate-card-and-benchmarks.md). Every demo run shows its page count and the API's reported usage next to the list-price cost.
  - Deep Classify is excluded: docs.reducto.ai says $30 per 1,000 pages and the pricing page says $15.
  - Any frontier-model comparison has to be measured on the same pages and dated, or left out.
- **Not decided:**
  - Whether the page may refer to anything Fred said on the call. Default: no, use it as framing only.
  - Whether Fred can open the hosting site.
  - Whether to send it before or alongside the tax-peer brief (C-0027).
  - Nothing has been built or sent.

## 10. Sources & Coverage

**Account evidence:** [CURRENT.md](../../CURRENT.md), [Nov 23 deep dossier](../2026-11-23-deep-account-dossier.md), [meeting brief](../2026-11-24-meeting-brief.md), [Dec 3 run sheet](../2026-12-03-call-prep-fred.md), emails and Nooks notes under `sources/`.

**Research files saved with this run:**
- [Public research, Dec 3](../../sources/research/2026-12-03-public-research.md) (full source list with publication dates)
- [Reducto grounding (INTERNAL)](../../sources/research/2026-12-03-reducto-grounding-INTERNAL.md)
- [Contacts CSV](../../sources/contacts/2026-12-03/contacts_normalized.csv) plus [raw provider responses](../../sources/contacts/2026-12-03/raw/)

| Source | Scope / window | Retrieved (ET) | Result | Limits |
| --- | --- | --- | --- | --- |
| Gmail | Plante Moran / Fred threads, Nov 21 → Dec 3 | Dec 3, 3:00 p.m. | Only the known threads plus Omar's acceptance | Earlier window covered by Nov 23 runs |
| Google Calendar | Plante Moran event | Dec 3, 3:00 p.m. | Dec 3 call confirmed; Omar accepted | — |
| Slack | "plante," Dec 1 → Dec 3 | Dec 3, 3:20 p.m. | Internal prep and daily briefs only | Excerpts |
| Gong (custom archive) | Account "Plante" and participant "plantemoran," all dates | Dec 3, 3:20 p.m.; rechecked Dec 4, 12:05 a.m. | 0 calls before the meeting; **1 call** after it: the Dec 3 discovery call, [full transcript saved](../../transcripts/meetings/gong/5538403571705691608.md) | Archive text; note-taker continued after Fred asked at 16:42 for it to be turned off |
| Gong (other accounting firms) | Accounting/tax/audit keyword search | Dec 3 | 5 relevant calls summarized (INTERNAL) | Summaries, not transcripts |
| Granola | Plante Moran since Nov 1; accounting topics since Aug 1 | Dec 3, 3:40 p.m.; rechecked Dec 4 | Dec 3 call notes ([not_jkxpuja6q6qa6z](https://notes.granola.ai/d/not_jkxpuja6q6qa6z)) [saved](../../transcripts/meetings/granola/2026-12-03-plante-moran.md). Baker Tilly Dec 2 note read (INTERNAL) | Summary overstates the agreed next steps; Gong transcript governs |
| Salesforce | Opportunity and contact ownership | — | **Unavailable** (connector unauthorized); ownership seen only through Nooks | Owner field not exposed in Nooks |
| Nooks | Prospects and activity | Dec 3 | 9 prospects synced; James Gashi sequences | Read-only |
| Claude Code sessions | Search "Plante Moran" | Dec 3 | 4 sessions (setup, refresh, briefs); no new customer facts | — |
| Codex history | Repository exports in `transcripts/codex/` | Prior runs | Nov 23 conversations preserved | No new export this run |
| ChatGPT history | — | — | **Not accessible** from this session | Gap |
| Web / company news | Newsroom, insights, careers (151 postings), filings, trade press, peers; Sep 4 → Dec 3 | Dec 3 | See Section 3 | Newsroom paging incomplete; Accounting Today Top 100 PDF not read; paywalled op-ed read via excerpts |
| Earnings | Private firm: no earnings. Transparency report (FY24) and IPA ranking used | Dec 3 | — | No FY25/26 service-line split |
| Customer Analysis Sheet | All 49 rows | Dec 3 | No accounting firm; Basis, TR, Laurel chosen | — |
| Reducto docs | Overview, endpoints, pricing, security, Atlas API | Dec 3 | See Section 9 | Touchless tax-prep page requires login (not viewed) |
| Reducto rate card, pricing page, blog benchmarks, trust center | Public pages | Dec 4, 5:05 p.m. | [Verified summary](../../sources/research/2026-12-04-reducto-public-rate-card-and-benchmarks.md) | Deep Classify price conflict; benchmark competitor scores only in images; reducto.ai/benchmarks 404 |
| Deepline / Apollo / ZeroBounce | Two-track search; title verification; email enrichment | Dec 3 | 61 + 32 Deepline, 85 + 16 Apollo results; 8 emails valid | Deepline ~1.1 credits; Apollo 9 matches; no mobiles |
| Clay | — | — | Available, not used | — |

---

## Appendix A. Tax-peer brief for Fred (customer-facing text, draft, not sent)

The text below is the external version of the [tax-peer brief](../2026-12-03-tax-peer-brief-for-fred.md), copied word for word. It omits the brief's internal notes. Who each anonymized peer is, plus the Gong links and timestamps, are in Section 9, *Peer evidence*. **Before sending:** get sign-off from the EY account owner (item 1), even anonymized. Re-check the LEA case study page (item 5). Fred's request is tracked as commitment C-0027.

### Where peer tax and accounting teams found friction: 5 checks for your tax team

Draft for Fred De Letter, Plante Moran. Prepared Dec 3, 2026. Not sent.

Fred, as promised, here's what peer tax and accounting teams have told us. All quotes are verbatim customer statements from our calls. Each section ends with a yes/no question your tax team can check against what you already run. If a section gets a "yes," that's where a side-by-side test on your own ground truth would be worthwhile.

---

#### 1. Global accounting firm, tax practice: very large K-1 packets, form changes every year, and exception review

**Friction**
- Hundreds of thousands of documents a year across private-client and mobility returns.
- Complex K-1 packets run to thousands of pages, and documents arrive in French, Korean and Japanese.
- Two big worries: reliability at that volume, and having to rework extraction logic every time a tax form changes.
- Reviewers need to jump straight to the source when a value has low confidence.

**Tried first:** Azure Document Intelligence, plus an in-house ground-truth and business-rule framework.

**Where they are:** evaluating Reducto on these requirements now. There are no results to share yet.

**In their words**
- "...the private, you know, taxes predominantly have the K ones and they can run into like 2,500 pages to be the complicated ones."
- "If there are tax forms changing next year, that's automatically taken care of. We don't have to like, you know, work our way backwards on that."
- "...for exception cases, if you want to really quickly look at the citations... maybe the score is low, in which case a human in the loop wants to take a look at that."

**Question for your tax team:** On your largest K-1 packets, and after an annual form change, does extraction still hold up without someone reworking prompts, skills or templates? When a value is low-confidence, can a reviewer jump straight to its exact location on the source page?

---

#### 2. Top-10 US CPA firm: 90–100-page combined returns and messy financial workpapers

**Friction**
- Single PDFs of 90–100 pages that combine several tax forms.
- Client-supplied trial balances, general ledgers and sales-by-state sheets, many in Excel with no standard structure, merged cells and multiple column sections.

**Tried first:** Azure Document Intelligence and Microsoft Content Understanding, inside an in-house pipeline.

**What changed:** in their head-to-head schema extraction test on complex documents, Reducto came out "much better." They now run Reducto in production on their first workflows and are expanding.

**In their words**
- "...we'll also be having like really complicated combined tax forms, just in a single PDF itself like that might span across like, you know, 90 or 100 pages, just one single document."
- "...we were trying to make a comparison of the two, you know, with respect to schema extraction... from all these complicated documents. And I found Reducto to be doing much better."

**Question for your tax team:** When one PDF bundles 90+ pages of combined returns, or a client sends an unstructured Excel trial balance, do you get every field back correctly in one pass? Or does someone have to split, chunk or re-key it?

---

#### 3. AI tax-preparation platform: replaced frontier-model parsing in production

**Friction**
- They parsed tax documents with a frontier model (Claude Opus) into Markdown for an agent that fills tax workpapers. Parsing was the costly, slow step.
- The agent couldn't show which page and location each value came from.

**Tried first:** frontier LLMs (Opus and OpenAI models) for parsing.

**What changed:** they moved parsing to Reducto, including citations that tie each value to its spot on the page without a per-form schema, and went live in production in October.

**In their words**
- "...really the thing that is expensive and time consuming is parsing."
- "We want to be able to, to really trace each value. That data doesn't exist."
- "We got the OpenAI spend down quite massively because of this added capability."
- "It seems the accuracy is higher, It's a more straightforward solution and the cost is lower."
- "...we went to production today... the parsing is an improvement from what we had before."

**Question for your tax team:** What do you spend on frontier-model tokens just to parse source documents before any reasoning happens? Can a reviewer click from a workpaper value to its exact location on the page, without a schema built for that form?

---

#### 4. AI accounting platform: handwritten documents and tracing values back to the source

**Friction**
- Two bottlenecks: reading difficult handwritten client documents, and drawing accurate boxes around each value so reviewers can see where it came from.

**Tried first:** they evaluated several parsing vendors and an in-house approach that drew the source boxes itself.

**What changed:** Reducto stayed their primary production parser. In their evaluation it led on difficult handwriting.

**In their words**
- "...problem one is actually the OCR. Piece two is that we have to go back and draw bounding boxes around a bunch of the values to be like, this is where this number came from."
- "You guys were better at handwritten more difficult handwritten aspects..."

**Question for your tax team:** On handwritten or phone-photographed client documents, how often do exceptions come back? When they do, does a reviewer have to search the PDF by hand to verify the value?

---

#### 5. Wealth-management platform for RIAs: mixed client packets without rewriting schemas

This one comes from a published case study, so it can be named.

**Friction**
- Thousands of mixed client packets: tax returns, trust and estate documents, brokerage statements and private-market documents.
- A three-person engineering team was handling them.

**What changed:** in production in under a week, using splitting, extraction and agent-in-the-loop review. Results:
- 5 hours saved per client per month
- 50% less manual data entry
- 3x more documents processed from Q1 to Q3

**In their words**
- "The split processing, agent-in-the-loop feature, and ongoing model improvements from Reducto expand our capabilities without forcing us to refactor our extraction schema."

**Question for your tax team:** When client packets arrive as one mixed PDF and their formats drift, how much engineering time goes into splitting rules and maintaining extraction schemas?

---

#### If any of these is a "yes"

Take one hard sample set where you already have SME ground truth. Keep the same schema and expected answers, change only the document-processing step, and compare:
- critical-field accuracy
- whether each value is traced to its source
- reviewer effort
- total cost per accepted output

Happy to get on a call with whoever owns that workflow.

