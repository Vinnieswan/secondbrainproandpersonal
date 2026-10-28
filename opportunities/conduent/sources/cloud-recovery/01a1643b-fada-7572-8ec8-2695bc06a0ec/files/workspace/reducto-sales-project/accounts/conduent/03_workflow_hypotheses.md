# Conduent Atlas workflow hypotheses

Research baseline: 2026-10-22; application hypotheses H6–H8 added 2026-10-27 UTC. All eight are **unvalidated hypotheses**. Current offerings, strategy and past case studies establish plausibility; no source establishes today's residual queue, budget or achievable savings. Proposed documents, handoffs and buyer roles are marked as inferences. Product prerequisites are in [Atlas context](02_atlas_context.md).

**Product-fit reassessment, October 26, 2026:** the earlier ranking conflated document-intelligence relevance with Atlas application fit. H1 is now an API-component candidate; Atlas adoption is unproven. H2/H3 have similar incumbent-application questions and are not promoted automatically. H4/H5 remain low-evidence directions. The prior order below is retained for traceability, not as a current Atlas ranking. All proposed Atlas workflows below are conditional design sketches, not validated recommendations.

## Current Atlas discovery priorities — H6–H8

**Decision, 2026-10-27 UTC:** investigate recurring contract-related work owned by Conduent's finance and delivery teams. These are proposed uses of Atlas's application, with an identifiable reviewer, review artifact and downstream handoff. They do not assume replacement of ADS, BenePath or EMS. No team has yet confirmed the problem or agreed to adopt Atlas. Rank means research priority, not qualified opportunity priority.

| Discovery rank | Hypothesis | Business importance, if gap exists | Evidence strength | Atlas application fit | Practical entry |
| --- | --- | --- | --- | --- | --- |
| 1 | H6 Client contract-to-billing reconciliation | High: correct invoicing and contract economics | Strong evidence for pricing complexity; low for current manual gap | Plausible recurring analyst workflow: cited terms, configured checks and reviewed exceptions | One retained Commercial contract family and commercial-finance owner; actual system and access unknown |
| 2 | H7 Signed contract/change-to-delivery readiness | High: delivering the agreed scope economically | Strong evidence for transition risk; low for missing obligation tracking | Plausible document reconciliation workspace for transition managers | One new implementation or material scope change; scope/interpretation must be bounded |
| 3 | H8 Client service-commitment evidence review | High where documentary proof affects acceptance or disputes | Strong evidence for contractual/audit obligations; low for preparation bottleneck | Plausible recurring evidence matrix, conditional on reviewable source documents | One contract, reporting period and obligation family; existing reporting/GRC may suffice |

Business importance is not an estimated loss. Application fit is a product-pattern judgment. Practical entry is a proposed scope, not an existing introduction, permission or project. P07's targeted reread and its limits are recorded in [sources](06_sources.md); Atlas design uses I1, the [October 21 guide](https://app.notion.com/p/3ab4a78a1c8780a383aaf889fd181b65?pvs=204). H6 concerns money Conduent charges its clients; H5 concerns money Conduent pays suppliers.

## H6 Client contract-to-billing reconciliation

**Additional incumbent gate, October 27 contact audit:** Conduent markets FastCap contract/spend capabilities for supplier-side client workflows. That is adjacent to this proposed internal customer-billing comparison, not proof of exact coverage. Before an Atlas pitch, the billing/Client Partner owner must explain current FastCap, billing and contract-tool coverage and a specific remaining application need. H6 remains a discovery candidate, with stronger competitive uncertainty. [FastCap release, 2025-10-29](https://www.news.conduent.com/news/conduent-s-fastcap-r-integrates-genai-powered-contract-and-spend-analytics-to-boost-financial-performance)

**Hypothesis.** A commercial-finance team could use Atlas to compare approved contract terms with billing support and invoice drafts, so it spends less time finding inconsistencies and corrects them before invoicing. This is the first workflow to investigate, not a claim that Conduent currently underbills or overbills.

**Evidence and proposed gap.** P07 supports contract-pricing complexity, not leakage or an inadequate billing system. The inferred gap is repeated manual reconciliation of executed terms, amendments and invoice support. Current CLM (contract management), ERP, billing tools and the actual review process are unknown; searches did not establish an installed vendor or the absence of automation.

**Likely process — inference.** Contract/commercial staff approve terms and changes; billing staff configure the applicable rates and obtain service/usage information; analysts check invoice drafts and resolve discrepancies before billing or subsequent dispute handling. The hypothesis applies only to the document-reading and comparison portion of this work.

**Documents and difficulty — proposed sample.** Executed agreement, statement of work, pricing schedule, signed changes, invoice draft and approved service/usage summaries. Difficulty may include multiple versions, effective periods, tier tables, inconsistent service names and conditions that apply only to particular charges. Trusted contract, service and period identifiers are prerequisites. Missing approvals and uncertain legal precedence go to people.

**Proposed Atlas workflow.**

1. Upload an authorized document set for one contract family and billing period; preserve source identifiers and versions.
2. Classify documents and extract candidate rates, dates, quantities, credits and relevant clauses with citations. Finance/legal approve the governing terms and any precedence decision before comparisons rely on them.
3. Group related documents; use an approved reference table and configured calculations to compare invoice values with the applicable terms and supplied usage. Flag uncertainty, unmatched lines and conflicting sources.
4. Billing analysts review the cited differences and approve an exception register. An illustrative finding is an invoice using an old rate after a signed amendment; this is not a reported Conduent incident.
5. Export the approved register through CSV/Sheets or an engineered webhook handoff. Existing billing controls govern corrections and invoice issuance. Atlas does not autonomously interpret contracts or post financial entries.

**Why a team would use Atlas — hypothesis.** Its table and review queue become the place where analysts perform a recurring contract/bill comparison and inspect the source behind a flagged value. Business staff can maintain the agreed checks. This requires demonstrating less total work than their current application; adding a second queue would weaken the case. APIs remain an alternative if the current billing interface already supports the work well.

**People and engagement model — proposed.** Owner: Commercial finance/billing process lead plus account contract owner. Users: billing analysts, contract managers and account-finance reviewers. Technical/control participants: billing/ERP and CLM owners, finance controls, legal, security and integration staff. Giles Goodburn and George Wehbe are executive referral routes, not confirmed sponsors. Likely funding: Finance or Commercial operations/transformation; actual budget owner unknown. **Internal Conduent deployment**, supporting its own client billing; no embedded technology partnership is assumed.

**Impact and measurement.** Conduent could retain verified avoided rework and corrected underbilling; clients benefit from accurate invoices and corrections to overbilling. Do not count every discrepancy as recovered revenue. Measure minutes per contract/invoice set, reviewer-confirmed mismatches, missed critical errors, false positives, billing corrections and disputes attributable to this process. Finance must validate collectability and realized economic value; released time alone is capacity. Contract restrictions may limit retrospective adjustments.

**Why now / alternatives / rejection tests.** ASCEND supplies strategic relevance, but no billing initiative or buying event is verified. Compare with native billing controls, CLM/ERP reconciliation and an API enhancement. Reject if pricing/usage are already reliably structured and integrated, exceptions are mainly negotiations or approvals, document matching is unreliable, or analysts would not adopt Atlas.

**Discovery that decides it.** Show a recent amended contract, its billing support and resulting invoice, including how a reviewer determines the correct terms. Which comparisons require reopening documents? What does the existing system already catch? Are errors or effort material and recurring? Who owns the correction, financial benefit and application choice?

## H7 Signed contract/change-to-delivery readiness

**Hypothesis.** A transition or implementation team could use Atlas to turn a signed contract package into a reviewed obligation matrix, then compare it with implementation and acceptance evidence before launch or a material scope change.

**Evidence and proposed gap.** P07 establishes transition economics as a relevant risk. It does not establish missed obligations, spreadsheet use or a deficient handoff. The testable gap is a manager repeatedly reconciling documents to understand what was agreed, what changed and what has evidence of readiness.

**Likely process — inference.** Commercial/legal hand a signed package to delivery; delivery translates it into requirements, work plans and acceptance criteria; subject-matter owners confirm readiness. Changes require another comparison. The current handoff, contract repository and project-management tools are unverified.

**Documents and difficulty — proposed sample.** Signed statement of work and schedules, amendments, an incorporated/accepted proposal where applicable, implementation requirements, test summaries and acceptance records. Potential difficulties include obligations spread across attachments, revised dates, inconsistent names and evidence that addresses an earlier scope. Reviewers determine which documents are authoritative; Atlas must not treat every proposal promise as a contractual obligation.

**Proposed Atlas workflow.** Extract cited candidate obligations and their service, owner, due condition and acceptance requirement. Authorized staff approve scope and interpretations. Group by trusted contract/requirement identifiers; compare approved obligations with supplied readiness evidence. Flag missing, mismatched or superseded items for the transition manager and SMEs. Export the reviewed requirement/evidence register to the existing project process. Atlas does not manage tasks, chase approvals or authorize go-live.

**Illustration, not a known incident.** A signed change adds a reporting deliverable; the supplied acceptance pack still covers the original scope. Atlas helps a reviewer see the mismatch and its two sources. Whether the project actually omitted the deliverable remains a human investigation.

**Why Atlas / people / model — proposed.** The application gives implementation managers a repeatable working table for document reconciliation, with direct source review and approved outputs. Owner: transition/implementation lead; users: project managers, delivery SMEs and contract reviewers. Technical participants: PM/CLM application owners, integration, security and relevant delivery-platform staff. George's or Anna's organizations are referral routes; a service-line or transformation budget is plausible but unverified. **Conduent-operated application supporting client-delivery governance**, not a replacement for the service platform or an embedded offer.

**Impact and economics.** Measure time preparing the obligation matrix, omitted/misattributed critical requirements, review rounds and scope gaps discovered late. Conduent benefits if avoided rework is a retained cost; client-funded implementation, hourly terms or pass-through provisions change who captures the benefit. Do not equate faster document preparation with earlier go-live without evidence.

**Why now / alternatives / rejection tests.** New contracts and amendments are possible triggers, not verified active buying events. CLM obligation tracking, project templates, current AI tools or process discipline may solve the problem. Reject if the real constraint is staffing, coding, negotiation or approvals; if current structured requirements are complete; or if mapping evidence requires mostly open-ended legal/technical judgment.

**Discovery that decides it.** Walk through the latest signed-change handoff and readiness review. Where does a person reread documents? What cannot the current requirements tracker do? What counts as sufficient evidence? Would that owner choose Atlas to prepare and review the matrix? Can we evaluate one bounded requirement family against an adjudicated example?

## H8 Client service-commitment evidence review

**Hypothesis.** A delivery-quality or contract-compliance team could use Atlas to assemble and review a recurring evidence matrix showing which supplied records support each client commitment, with gaps resolved before submission.

**Evidence and proposed gap.** P07 substantiates the importance of contract performance and government audit exposure. It does not prove a documentation backlog or weak compliance. The hypothesized work is repeated comparison of requirements against a fragmented evidence pack, rather than measurement of operational performance itself.

**Likely process — inference.** A delivery team gathers reports and supporting records for a client review or audit; QA/compliance checks scope, period and completeness; accountable staff approve the submission. The actual reporting/GRC systems, frequency, reviewers and service-level terms remain unknown.

**Documents and difficulty — proposed sample.** Contract/SLA schedules, approved monthly service reports, QA summaries, client requests, corrective-action records and acceptance evidence. Difficulty may arise from wrong reporting periods, differently named measures, missing attachments and changed requirements. Evidence that is missing from the supplied pack is not proof the work did not occur.

**Proposed Atlas workflow.** Staff approve a bounded requirement checklist and source hierarchy. Atlas extracts cited facts, links records using trusted contract/period/requirement keys, and applies configured completeness and numerical checks against approved report values. Reviewers inspect missing, conflicting or stale evidence. Export the approved evidence register and unresolved items to the current reporting/GRC process. Atlas does not independently establish the truth of underlying service telemetry, issue an audit opinion or guarantee compliance.

**Illustration, not a known incident.** A report supports the right service metric but covers a different reporting period. The application flags that mismatch so a reviewer can supply or request the appropriate evidence through existing processes.

**Why Atlas / people / model — proposed.** The repeated deliverable is an evidence table that staff prepare, review and reuse each period. Owner: delivery governance, quality or contract-compliance lead; users: QA analysts and audit-response coordinators. Technical stakeholders: reporting/GRC and delivery-system owners, security/privacy and integration; legal or the client may define evidence standards. Budget is potentially service-line operations or compliance, unverified. **Conduent-operated client-delivery support**; no client-facing Atlas deployment or embedded partnership is assumed.

**Impact and economics.** Measure preparation/review time, evidence omissions, wrong-period links, reviewer-confirmed issue precision and correction rounds. Conduent may retain lower internal preparation cost; contract cost-reimbursement can change that. Avoided credits or renewals are not counted without a documented causal link. Clients benefit from clearer, more reliable evidence.

**Why now / alternatives / rejection tests.** A scheduled review, audit or changed obligation could trigger discovery; none is verified for this account. Existing GRC/reporting tools and structured dashboards may already satisfy the need. Reject if data is already structured and linked, documents cannot prove the requirement, the bottleneck is waiting for evidence, or most conclusions demand expert judgment that the application cannot materially reduce. Government use adds client/control gates; it is not automatically the first pilot.

**Discovery that decides it.** Show the last submitted pack and reviewer corrections. Which requirements required manual cross-document checking? Can reliable source reports and identifiers be supplied? What already proves performance in the current system? Would the team own the evidence-preparation workflow in Atlas, and how would its output be accepted?

## Prior workflow ranking, superseded for Atlas selection

Ratings are qualitative judgments, not customer scores or probabilities. Evidence measures support for the particular opportunity, not the credibility of its source. High importance does not make a workflow deployable. Overall rank balances importance, evidence, fit and entry difficulty without a fabricated ROI model.

| Rank | Hypothesis | Business importance | Evidence strength | Atlas fit | Practical entry | Recommendation |
| --- | --- | --- | --- | --- | --- | --- |
| 1 (prior) | H1 ADS difficult claims/document packets | High | Medium: actual historical process; current residual gap unknown | Unproven application need; API component is the more direct fit | Identifiable GM for product-fit discovery | API qualification; do not lead with Atlas absent a demonstrated application need |
| 2 | H2 Government eligibility evidence preparation | High: service access, accuracy, changing requirements | Medium: timely triggers and real service scope; specific gap unknown | Conditional on program controls and existing platforms | Harder: client permission, deployment, audit, accessibility | Parallel strategic qualification; existing ABM focus |
| 3 | H3 Lockbox remittance exception preparation | High: correct cash application and delivery cost | Medium: explicit keying and exception tools | Conditional on cutoffs, control and UI fit | Harder: banking controls and mature EMS | Reserve option under same commercial sponsor |
| 4 | H4 Benefits dependent/life-event evidence | Medium | Low: retained service confirmed, workload/pain unverified | Plausible multi-document review pattern | Unproven owner and queue | Park until a named operator validates need |
| 5 | H5 Internal supplier contract/invoice exceptions | Medium for corporate efficiency; weaker account differentiation | Low: shared-services strategy, no specific internal pain | Plausible document reconciliation | Potentially simpler client rights, but no sponsor | Internal fallback; do not lead outreach |

H1 excludes bank remittances, government eligibility and employer-benefit packets so the hypotheses can be evaluated on distinct work. Healthcare claims intake is not casualty bill adjudication: Strataware/bill review moved to MedRisk; retained mailroom is the relevant Conduent perimeter.

## H1 ADS difficult claims and document packets

**Current status:** API-led component hypothesis, with Atlas application fit unqualified. Existing extraction, configurable validation and human exceptions can remain in Conduent's platform while Reducto endpoints improve a component. The original Atlas design below assumes adoption of an additional workspace; neither that need nor willingness is verified. Discovery must establish what Atlas would enable operationally that better APIs/current-platform changes would not deliver as effectively.

**Problem and evidence.** Conduent's document services already automate intake and extraction. A dental-claims case describes ADA form libraries, no-code schema/validation changes, human exception teams and SLA monitoring. Marco Mejía's 2026 article discusses validation and exception friction as industry challenges. **Hypothesis:** a particular retained client queue still requires costly reading or configuration changes that Atlas can reduce. This is not evidence that Conduent's overall processing is ineffective. [Dental case, copyright 2023](https://insights.conduent.com/case-study/igniting-dental-claims-processing-with-advanced-data-extraction-and-workflow-orchestration); [Mejía, 2026-02-12](https://insights.conduent.com/conduent-blog/from-intake-to-intelligence-the-next-frontier-in-document-automation)

**Likely current process — inference except where evidenced.** Client mail/fax/digital files enter Conduent capture; scanning and indexing produce images; existing OCR/ICR/classification extract into client schemas; validation sends exceptions to operations; corrected records enter the client's claims/enrollment system. Historical cases substantiate this architecture. Current product versions, endpoint, error mix and handoffs must be mapped. A missed identifier can create the wrong case link; omitted or incorrect data can cause rework and delayed processing. These are process risks, not reported current incidents.

**Documents and difficulty — proposed sample.** Choose one form family plus its attachments, such as dental claims or enrollment packets: handwriting, degraded scans, changing layouts, continuation pages, ambiguous identifiers and multi-page tables. Exclude clean electronic transactions. Do not pool all healthcare documents into one accuracy result.

**Proposed Atlas workflow.**

1. Conduent's approved intake system supplies digital copies and immutable source/client/case identifiers to a segregated workflow.
2. Split mixed packets, classify with an unknown class, extract required facts and citations; normalize identifiers; aggregate related pages; apply configured completeness/type/cross-document checks.
3. Hold low-confidence, conflicting and unmatched cases for an authorized operator. Initially review all evaluated outputs against adjudicated truth, including a sample that would otherwise pass automatically.
4. Export approved field values, provenance and status by CSV or webhook to an engineered adapter. The adapter reconciles the record in the existing workflow/system and logs success/failure.
5. Existing claims/enrollment processes perform business decisions, notices and downstream actions. Atlas does not adjudicate claims.

**People and buying model — hypotheses.** Marco Mejía is the publicly identified ADS/Bank and Lending GM; George Wehbe is the Commercial president. Seek an actual client delivery manager/P&L owner as sponsor; processors, exception reviewers and QA are users. WAS/document-platform owners, integration engineers, CITO organization, security and the client's data owner are technical/control stakeholders. Likely budget is the service-line/program P&L or approved transformation spend; client-funded change order is possible. This is a **client delivery enhancement using Conduent-operated Atlas**, not corporate internal deployment.

**Impact and evidence to measure.** Compare all-in cost and total operator minutes per correctly accepted packet, critical-field false acceptance, completeness, rework, queue age and client SLA attainment. Separately measure effort to onboard a new form variant. Benefit could accrue to Conduent under output/fixed fees and to clients through timely, correct processing. Establish real contract terms and removable/redeployable effort before assigning financial value.

**Why now, alternatives and poor fit.** ASCEND makes measurable delivery cost relevant, but vendor consolidation raises the bar. Conduent's existing no-code stack, Microsoft document AI, platform tuning, staffing/process redesign and Reducto APIs are credible alternatives. Atlas is a poor fit if native UI is mandatory, reviewer duplication offsets gains, physical handling is the bottleneck, or deployment requirements cannot be met. No new change requirement has yet been confirmed for a specific client.

**Confirm or reject.** Which exact document class still needs reading after current automation? How many accepted items, exceptions and rework events occur in a measured period? Which critical fields cause economic consequences? What does the installed platform achieve today? Who can approve a second workspace and client data processing? Can it return output without rekeying? Who retains the benefit under the SOW? Reject if no material residual gap or no net improvement against incumbent-plus-human processing.

## H2 Government eligibility evidence preparation

**Problem and evidence.** Conduent offers application intake/eligibility operations, BenePath and VeriSight. Its October SNAP article highlights incomplete documentation and data reconciliation. CMS identifies January 1, 2027 community-engagement requirements for applicable Medicaid individuals; exclusions/exemptions and state implementation matter. Virginia's August renewal includes incoming/outgoing Medicaid mail, but does not prove Conduent owns that state's eligibility determination. **Hypothesis:** a named program has residual document verification work beyond electronic checks and current tooling. [Adaway, 2026-10-09](https://insights.conduent.com/conduent-blog/improving-snap-payment-accuracy); [CMS, accessed 2026-10-22](https://www.medicaid.gov/resources-for-states/working-families-tax-cut-legislation/community-engagement); [Virginia, 2026-08-06](https://investor.conduent.com/news-releases/news-release-details/virginia-awards-conduent-contract-manage-and-modernize-medicaid)

**Likely current process — inference.** Portal/mail/contact-center intake links to an application or renewal; authoritative electronic matches run first; missing or conflicting evidence prompts documentation; staff inspect it, reconcile case data, request missing information and support authorized determinations/notices. BenePath/agency systems retain case status. An unnamed historical Medicaid case establishes intake, clearinghouse processing, staffing/QA and SLA management, not current underperformance. Exact state system, duties and deadlines require the contract. [Case study, copyright 2025](https://insights.conduent.com/eligibility-and-enrollment/helping-a-state-medicaid-agency-streamline-eligibility-and-improve-outcomes)

**Documents and difficulty — proposed sample.** Income/pay evidence, household/application forms, renewal materials, supporting letters or evidence of qualifying activities/exemptions where relevant. Photographed scans, dates/periods, inconsistent names, missing pages and documents arriving separately can complicate reconciliation. Confirm permitted evidence rules; extraction does not establish authenticity or eligibility.

**Proposed Atlas workflow.** Approved Conduent intake forwards minimal digital evidence with program/case identifiers after electronic verification has identified a document need. Atlas classifies/splits, extracts cited facts, groups by a trusted key and applies explicit completeness/date/conflict checks. A caseworker or evidence specialist reviews unresolved facts. Approved evidence summaries and missing/conflicting-field flags return through an authorized case-system adapter. Agency/authorized staff retain determinations, adverse actions and notices. Do not place an unvalidated Agent in charge of eligibility, fraud finding or benefit denial.

**People and buying model — hypotheses.** Anna Sever is the Government executive sponsor route; the actual state-program director/P&L owner and eligibility operations lead are missing. Denise Adaway is a verified Payments Portfolio Leader and possible referral, not a verified eligibility owner. Users are intake/evidence specialists, caseworkers and QA. BenePath/VeriSight/CMdS owners as applicable, agency IT, security/privacy/accessibility, procurement and the CITO organization must assess fit. Likely funding is a program P&L, authorized client change order or Government transformation budget. This is a **client delivery enhancement**; embedding into Conduent's suite is a later separate proposal.

**Impact and economics.** Measure staff minutes per complete evidence packet, correct case matching, critical extraction errors, avoidable missing-information follow-ups, rework, queue age and applicable service commitments. Residents/agencies benefit from accurate timely processing. Conduent benefit depends on fixed/per-member versus labor pricing and savings provisions. Published CMS vendor pledges include discounted Conduent professional services/integration and an at-cost fraud offer; they do not establish funding for Atlas. [CMS pledges, roster 2026-07-22](https://www.medicaid.gov/resources-for-states/working-families-tax-cut-legislation/community-engagement/pledges-from-medicaid-tech-companies)

**Why now, alternatives and poor fit.** Regulatory change and modernization create discovery relevance, not a promised deployment date. BenePath, VeriSight, Conduent's Work Requirements Suite, electronic data verification, existing staffing and other state vendors may already solve the need. Atlas can fail on retention/deletion, full audit access, accessibility, hosting approval, case integration or procurement timing. A coming deadline can favor the incumbent rather than a new tool.

**Confirm or reject.** Which state and contractual duty? Which checks already use authoritative electronic sources? What fraction of the remaining work is document reading versus missing evidence or policy judgment? Is the implementation design already fixed? Who may authorize a subprocessor and staff workspace? What are the actual service metrics and escalation rules? Reject if structured verification suffices, there is no authority to process data, required controls are unavailable, or the intended role is autonomous determinations.

## H3 Lockbox remittance exception preparation

**Problem and evidence.** Conduent documents imaging/OCR, check/invoice keying, quality controls, an Exception Management System (EMS), Treasury Access Professional (TAP) archives and A/R delivery. **Hypothesis:** an identifiable remittance exception class requires avoidable manual interpretation. The existence of EMS is proof of an incumbent alternative, not proof it performs badly. [Lockbox brochure, copyright 2025](https://insights.conduent.com/brochures/lockbox-and-remittance-processing-services)

**Likely current process — partly documented, queue details inferred.** Physical receipt and imaging → OCR/keying → payer/invoice identification and amount checks → EMS/client decisions → approved remittance output to A/R and payment processing; images remain in TAP. Unmatched or wrongly applied payments may increase reconciliation work or delay cash application. No current loss, cutoff violation or exact SLA is established.

**Documents and difficulty — proposed sample.** Wholesale remittance advice, invoices and multi-invoice schedules, with handwritten notes, deductions, partial payments, mismatched totals or missing account references. Exclude already structured feeds and check-clearing tasks.

**Proposed Atlas workflow.** Approved copies of images plus known transaction identifiers enter Atlas; extract payer/reference/invoice/amount data; aggregate and compare totals using supplied authorized reference data; flag uncertainty. A trained operator approves candidate allocations. An adapter returns approved data and evidence to EMS/A/R; downstream systems enforce accounting controls. Atlas never deposits checks, changes bank instructions or moves funds.

**People and model — hypotheses.** Marco Mejía provides the business route; actual lockbox delivery/bank-client owner sponsors. Keying specialists, exception analysts and QA use it. EMS/TAP owners, bank integration/security, treasury controls and client approvers participate. Budget likely sits with Bank and Lending/service-contract P&L; price/approval terms are unknown. **Client delivery enhancement**, with a possible API component alternative if native EMS review is required.

**Impact and benefit.** Measure keying plus review minutes per accepted remittance, correct allocation, unresolved-item age, rework, end-to-end cutoff attainment and fully loaded cost. Bank/corporate clients receive cash-application benefits. Conduent margin depends on whether costs can be removed/redeployed and on per-item/fixed/capacity fee terms. Do not convert faster processing into interest-income savings without verified amounts and timing.

**Why now, alternatives and poor fit.** Financial operations is an ASCEND focus; a particular renewal, migration or queue-growth trigger remains unknown. EMS tuning, OCR improvements, structured remittance adoption and a Reducto API embedded in the existing UI compete. Reject on latency/cutoff, payment-data controls, mandatory existing UI, or no reduction in net operator work.

**Confirm or reject.** Which exception reason dominates time? Is the source problem physical mail, missing payer context, reading or business decisions? Which task does EMS already solve? What is the permitted cutoff/failure fallback? Can Atlas preserve source transaction identity and accept corrected outputs safely? Who owns losses and receives the savings?

## H4 Benefits dependent and life-event evidence

**Problem and evidence.** Conduent retains benefits outsourcing and markets dependent eligibility audits, QMCSO and enrollment administration. **Hypothesis:** a particular employer program has recurring document-heavy verification exceptions. Public evidence confirms the service, not an inefficient queue. [Health and wellness administration, undated, accessed 2026-10-22](https://www.conduent.com/human-capital-solutions/total-benefits-solutions/health-wellness-solutions/)

**Likely current process and documents — inference.** Employees supply event/dependent evidence through existing channels; staff associate it with a participant, compare employer-specific requirements, request corrections and update the benefits platform. Possible documents include birth/marriage or coverage evidence and legal orders; the allowed set must come from the client. Name changes, different dates, mixed households and unreadable scans complicate matching. Do not infer that all documents are presently processed manually.

**Proposed Atlas workflow.** Approved intake supplies copies and participant IDs; classify/extract dates/relationships/reference fields, aggregate evidence, apply a versioned client checklist, and route ambiguity to benefits specialists. Export approved facts/completeness status to the existing benefits process. Life@Work/client systems and authorized specialists retain coverage and legal decisions.

**People and model — hypotheses.** Human Capital Solutions benefits operations director and named client account P&L owner are business/budget candidates, names unknown. Benefits analysts/QA are users; Life@Work product owner, employer benefits team, privacy/security and integration staff are stakeholders. **Client delivery enhancement**; employer funding/change approval may be required.

**Impact and economics.** Measure complete-case handling time, correct participant linking, rework, erroneous document acceptance, missed client deadlines and cost per completed verification. Conduent may retain lower servicing costs on per-member/employee fees; employer/participants gain timeliness and correctness. Savings in underlying benefit costs are not attributable to extraction without a separate causal case.

**Why now, alternatives and poor fit.** No verified account-specific trigger. A client's change in plan rules, acquisition or documented seasonal backlog could create one; none is assumed. Existing benefits automation, specialist verification services, process redesign and native-platform enhancements may suffice. Low frequency, narrow checklist requirements, third-party identity tools or unavailable legal/privacy controls can defeat fit.

**Confirm or reject.** Which client has a measurable recurring queue? Which proof types and rule changes matter? What is already automated in Life@Work or a partner tool? Who makes final decisions and handles appeals? Reject unless an operator shows sufficient repeated work, safe participant matching and an economic case.

## H5 Internal supplier contract and invoice exceptions

**Problem and evidence.** ASCEND emphasizes standardization/shared services and cost discipline; Mani Mangalathumadam leads Global Shared Services with procurement oversight. **Hypothesis:** Conduent's own finance/procurement teams reconcile difficult supplier documents manually. No internal invoice bottleneck, system or volume is verified. This is deliberately lower confidence. [Investor Day, 2026-09-30](https://www.sec.gov/Archives/edgar/data/1677703/000167770326000118/ex991consolidatedinvesto.htm); [leadership bio, accessed 2026-10-22](https://www.conduent.com/leadership/mani-mangalathumadam/)

**Likely current process and documents — inference.** Internal invoice/contract/SOW or amendment intake → capture → comparison with purchase/contract data → exception investigation → approval and ERP posting. Rate tables, amended terms, bundled charges and inconsistent identifiers may be hard to reconcile. The ERP, procurement suite and manual work are unknown; do not name SAP/Oracle as installed facts.

**Proposed Atlas workflow.** Finance selects an approved invoice/contract family; Atlas extracts cited commercial facts, aggregates related documents and compares against authorized reference tables. Analysts review differences; structured approved exception summaries go to the procurement/AP workflow through an engineered export. Existing systems and approvers retain supplier-master changes, accounting and payment release.

**People and model — hypotheses.** Shared Services leader Mani is a referral/sponsor route; actual AP/procurement process owner and controller own business requirements. Analysts/QA are users; ERP/finance IT, security and internal controls are technical stakeholders. Funding would be corporate shared services/finance/transformation, with CFO involvement depending on scope. This is the only **internal corporate deployment** among these five.

**Impact and economics.** Measure total exception-resolution time, correct contract linkage, rework, cost per resolved case and control adherence. Conduent directly captures any verified avoided cost, but released hours are capacity unless finance validates cash or redeployment value.

**Why now, alternatives and poor fit.** ASCEND is the general trigger; no concrete queue or budget. Native ERP matching, procurement/contract tools, vendor standardization and current automation may be adequate. Atlas is poor fit for structured invoices, missing master data, negotiation work or exceptions requiring actions rather than document reading.

**Confirm or reject.** What repeated problem remains after current AP automation? Can the business supply correct paired contract/invoice examples and explain the decision? Who owns the process and budget? Is a document workbench welcome? Reject if no material manual evidence comparison or existing tools already handle it.

## Shared evaluation and success criteria

Set numerical thresholds jointly after collecting the baseline; none are invented here.

1. **Define the unit.** One named client or corporate workflow, one document family, one contract owner, explicit fields/checks and permitted downstream action.
2. **Establish truth.** Adjudicated representative documents, with clean and difficult cases, missing pages, wrong identifiers and novel layouts. Keep tuning and holdout sets separate; measure the whole queue separately from the exception subset.
3. **Compare realistic alternatives.** Incumbent plus human process versus Atlas plus human process; include API-in-native-UI if practical. Account for intake, reading, correction, double entry, export reconciliation, support and workflow-change effort.
4. **Measure quality and service.** Critical-field false acceptance and false rejection, case-link errors, completeness, accepted-case accuracy, review rate, rework and actual client SLA/cutoff. Confidence scores require calibration against truth; citation availability is not correctness.
5. **Prove total economics.** Net contribution change = retained avoided delivery/rework cost + evidenced incremental contribution or avoided credits − software/model/integration/operating cost − lost billable revenue − passed-through savings. Use one consistent measurement period and do not count the same labor benefit twice.
6. **Verify readiness.** Atlas-specific client consent, security, hosting, retention, accessibility, audit, isolation, service limits and failure recovery; demonstrate idempotent/version-aware output handling.
7. **Stop or change product.** Stop if material errors rise, net work increases, requirements cannot be met, benefit accrues without a willing payer, or the incumbent is sufficient. Choose an API evaluation if the review application is the obstacle.

Expansion to another client, document type or program requires a new scope and economics check. No blanket multi-client rollout, ROI, implementation duration or production date is asserted.

