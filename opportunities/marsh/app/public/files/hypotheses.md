# Marsh Atlas workflow hypotheses

**22 October 2026 · Internal research hypotheses, not customer-confirmed pain**

The ordering and scores are in the [executive brief](executive_brief.md). Every proposed Atlas workflow below assumes the team can use the Atlas application with approved document upload and reviewed export. The [current product guide, edited 21 October 2026][atlas] supports classification/splitting, extraction with citations, aggregation, lookups, formulas, conditional routing and human review. Availability and behavior must be verified in the actual tenant. Business rules and acceptance thresholds below are proposed evaluation design, not existing Marsh requirements.

An input ledger or checklist must define what should exist. Atlas cannot establish completeness from the supplied documents alone. A missing fact, contradictory fact, unreadable fact and fact not evaluated must remain separate states. Extraction confidence is not a probability that a claim, policy or business decision is correct.

## H1 Claims cost-to-evidence reconciliation

**Account hypothesis — business wording, 27 October 2026:** If Marsh Risk’s claims-preparation teams can reduce the manual effort spent matching property-claim repair costs to invoices, purchase orders and time sheets, they could lower preparation costs, reduce rework and handle more client cases with existing staff. Preparers would resolve missing or conflicting evidence, while specialists retain coverage analysis, cost-treatment judgments and claims advocacy. Success would mean less total preparation and review time per completed evidence packet without more material errors.

**Rank 1. Initial unit:** one Marsh Risk Claims Solutions / claims-preparation or Forensic Accounting and Claims Services team, one jurisdiction and one recurring type of property or business-interruption evidence packet. The exact team and owner are unverified.

### Problem and evidence

**Fact:** Marsh describes gathering and presenting claims evidence as part of its service. Its March 2026 Australian weather-claims guidance names reports, drawings, photographs, estimates, quotations, purchase/work orders, invoices, time sheets and meeting records. It distinguishes the client, broker/claims advocate and insurer-appointed adjuster. This supports a documentary chain, not a global Marsh backlog. [Claims service, undated][claims]; [Australian guidance, 21 March 2026][weather].

**Hypothesis:** A particular team still spends material time relating a client cost schedule to supporting records, separating duplicated or revised amounts, and answering evidence requests after existing intake and extraction tools have run. Incomplete or mismatched support could create avoidable correction cycles. Frequency, cost and current failure rate are unknown.

### Likely process and difficult documents

**Inferred flow:** client finance/operations supplies cost schedule and evidence → Marsh preparer indexes and reconciles → forensic accountant/technical specialist validates → advocate presents → insurer/adjuster requests clarification → team revises evidence and responds. Insurer coverage and payment decisions remain outside Atlas.

**Systems:** the selected team's repository, ledger, claims tool, document processor and submission mechanism are unknown. A regional New Zealand/Pacific Marsh page describes a claims portal, so this hypothesis starts *after intake* and does not assume a portal is missing. Its regional system cannot be assigned to US/UK teams. [Regional claims guidance, undated][portal].

**Difficulty to test:** invoice and credit-note variants, scans, multi-page line-item tables, repeated purchase-order IDs, partial payments, gross/net/tax differences, mixed currencies, revisions and costs spanning locations/events. The document types are sourced; these particular failure modes and their prevalence are hypotheses. Photos/drawings remain supporting material unless a clearly bounded field can be evaluated; no damage assessment is proposed.

### Proposed Atlas workflow

1. **Inputs:** approved evidence packet plus an authoritative client/Marsh cost schedule and request checklist. Preserve file ID, version, case ID and permitted access scope.
2. **Processing:** classify/split; extract document identifiers, dates, amounts, currency, line items and references with citations. Group by approved case key. Use Lookup/Aggregate and explicit rules to relate evidence to schedule rows and compare totals. Normalize currency only using an approved rate/date rule; never invent a missing rate. Mark ambiguous joins and possible duplicates for review.
3. **Human review:** preparer verifies matches, unsupported entries, conflicting revisions, credits and missing evidence. A qualified specialist decides whether a cost is supportable or recoverable. A duplicate flag does not automatically remove a cost.
4. **Output:** reviewed line-to-evidence table, unresolved-request list, comparison totals and source references; approved CSV and retained source packet. Confirm that export carries usable provenance, or attach the evidence index separately.
5. **Downstream action:** existing owner requests missing material, corrects the schedule or prepares the insurer response in the existing process. No autonomous claim submission, coverage determination or payment decision.

### Ownership and value

**Business owner hypothesis:** local claims-preparation/FACS practice lead. **Users:** preparers, forensic accountants, advocates and supervising reviewers. **Technical stakeholders:** BCS/automation and Insurants/IDP owner, document-store owner, integration engineer, information security and privacy/legal. **Likely budget route, unverified:** Claims/Advisory delivery or operations budget with BCS governance; a transformation allocation may be possible but is not established. Chetna Gulati Kapoor is a public claims leadership routing point, not a verified owner of this queue.

**Potential impact:** less expert preparation/rework and more dependable evidence handoffs. **Measures:** end-to-end human minutes per accepted packet including retrieval/upload/export; correctly linked cost lines; missed unsupported costs; duplicate/credit errors; critical-error escapes after review; citation validity; follow-up loops caused by missing support; configuration and maintenance effort. Agree critical error categories and thresholds with the business owner before testing. Faster evidence preparation must not be reported as equivalent settlement acceleration or higher recovery.

### Why now, alternatives and rejection

**Corporate alignment refined 26 October 2026:** Thrive's process-efficiency and automation goals are the strongest corporate connection. Business and Client Services (BCS) supplies the operational-excellence and technology context. The Q3 2026 filing reports approximately $600 million in expected annualized Thrive savings across the company; this is not a claims-team savings target or a budget for this workflow. [Q3 2026 filing, rechecked 26 October 2026](https://www.sec.gov/Archives/edgar/data/62709/000006270926000258/mrsh-20260930.htm); [BCS announcement, 14 October 2025, rechecked 26 October 2026](https://www.marsh.com/en/corp/about/news/marshmclennan-and-its-businesses-will-brand-as-marsh.html).

**Business outcome hypothesis:** Reducing the effort required to assemble and check claims evidence could support Thrive's efficiency goals by lowering the cost of claims preparation and enabling Marsh Risk to handle additional client work with existing staff, while maintaining review quality. Potential profitability benefits depend on avoiding actual costs or using released capacity for valuable work, after software and operating costs.

**Illustrative financial scenario added at the user's request, 26 October 2026:** A realizable 10% reduction in each $1 million of eligible annual claims-preparation spend would generate $100,000 in gross annual savings, assuming service quality and revenue are maintained. Net operating-profit benefit subtracts recurring technology and operating costs, plus one-time implementation costs in the relevant period. The percentage and cost base are illustrative assumptions, not verified Marsh spend, an agreed target, or forecast savings. Confirm actual spending reduced or avoided, such as overtime, contractors or otherwise-needed hiring; saved hours alone represent capacity.

**Buyer outcome hypothesis:** A claims-preparation or operations leader could reduce preparation backlogs, repeated evidence requests and corrections, deliver reviewed packets more predictably, and give specialists more time for analysis, client advice and claims advocacy. This would provide measurable evidence of progress toward the efficiency and service-quality priorities supported by BCS.

**Buyer financial measure:** demonstrate the workflow's annual net operating-profit contribution to Thrive through realized or avoided spending, distinguishing it from released staff capacity. Compare cost and effort per accepted packet and maintain material-error and repeat-request checks. No buyer-owned target is established.

**Measures to establish with the buyer:** fully loaded preparation and review cost per accepted packet (including technology and ongoing administration); total preparation/review/rework hours per accepted packet; accepted packets per team member at comparable complexity; and preparation turnaround, with waiting for external evidence separately tracked. Maintain material-error and repeat-evidence-request measures as quality checks. These are proposed measures, not confirmed Marsh KPIs or targets. Confirm the service's pricing model and available demand: time released is capacity, not automatically cash savings or new revenue. Claims settlement timing and payout remain outside the team's sole control.

Thrive/BCS makes operational capacity a relevant conversation, but no immediate claims-specific buying deadline is verified. Alternatives include existing claim-preparation workbooks and specialists, Insurants, BCS/WorkHQ automation, LenAI, and reported Claims IQ capabilities whose exact scope requires primary corroboration. Insurants already advertises claims reference checks and human quality control. Compare Atlas's citation usability and total reviewer effort directly; equivalent page-level citation behavior in Insurants was not verified. [Insurants case study, 2024 URL; exact publication day unknown][insurants-pdf].

Atlas is a poor fit if the bottleneck is obtaining new evidence, specialist judgment or insurer negotiation; if every packet needs bespoke investigation; if current tooling already reconciles adequately; if volume is too low; or if privileged/client material cannot follow an acceptable Atlas retention and access model. Time saved on hourly advisory work is not automatically improved margin: establish pricing, demand and how released capacity would be used.

**Discovery tests:** Show the last difficult completed packet and its current output. Which joins/checks still required reconstruction after existing tools? What is the authoritative cost schedule and revision rule? Which misses caused a documented additional exchange? Who approves the table, who pays for this task and what event requires a change? Can the same people use Atlas and compare total effort on held-out packets? Reject if no material residual burden or the reviewed output is unusable.

## H2 Property submission evidence reconciliation

**Rank 2. Initial unit:** one Marsh Risk US Property / Property Risk Advisory team preparing a Market Readiness Assessment or renewal submission.

### Problem and evidence

**Fact:** Marsh's Market Readiness Assessment uses statements of values (SOVs), engineering reports, recommendation progress and, for manufacturers, business-continuity plans. Its July 2026 valuation update discusses incomplete/misaligned information, differences between accounting and replacement values, and double-counted assets. The MRA page's 2022 market commentary is stale; its document/process description remains useful. [MRA, undated with older body][mra]; [valuation update, 30 July 2026][valuation].

**Hypothesis:** A team needs to reconcile the source evidence behind selected locations and values before information enters existing property analytics or a market submission. Public evidence supports a data-quality concern, not the claim that Marsh lacks a solution.

### Likely process and documents

**Inferred flow:** client risk/finance/facilities teams assemble SOV and reports → broker/service team collects revisions → engineers/appraisers/modelers validate → placement team prepares insurer presentation → underwriters query discrepancies → client and Marsh resolve. Current repositories, spreadsheet controls and system interfaces are unknown. Blue[i] Property is a verified existing capability with AI data-quality checks. [Companion capabilities, undated][companion].

**Difficulty to test:** spreadsheet locations mapped to PDF site names; merged/multi-tab schedules; reporting dates; equipment included in multiple values; currencies and units; renamed or sold sites; recommendation status hidden in narrative. A factual conflict is distinct from a legitimate change in valuation basis. Atlas cannot establish replacement cost by reading an old accounting figure.

### Proposed Atlas workflow

**Inputs:** approved SOV version, engineering/valuation reports, recommendation log and agreed location master. **Processing:** extract selected site identifiers, value/basis/date, currency, reported protection attributes and recommendation status with citations; aggregate by approved location key; compare only explicitly compatible values and dates. **Review:** property service analyst resolves identity/version conflicts; engineer/appraiser determines substantive adequacy and valuation issues. **Output:** source-linked site evidence table with unresolved differences and missing support. **Downstream:** team corrects its authoritative schedule, obtains client clarification and supplies approved data to its current analytics/placement process. Initial export is a file handoff; native Blue[i] integration is not established.

### Ownership, impact and measures

**Business owner hypothesis:** property preparation or risk-advisory operations leader. **Users:** service analysts, brokers, engineers, valuation and modeling specialists. Michael Rouse and Jeff Borre are listed on the live MRA page as US Property Practice Leader and US Property Risk Advisory leader; the page includes old content, so revalidate exact remit before outreach. **Technical stakeholders:** Blue[i]/Companion owner, Insurants and BCS teams, data governance and document owners. **Budget hypothesis:** Property/Advisory operations with central technology review, not an assumed modeling-platform budget.

Measure preparation/review minutes per accepted site/packet, correctly matched locations, unresolved contradictions, critical wrong-value escapes, clarification loops and template maintenance. Potential value is better preparation capacity and dependable modeling inputs. Do not promise improved premiums, capacity or valuation accuracy without evidence of causation.

### Why now, objections and discovery

The July update creates a specific preparation conversation in a softer market; a client-specific renewal or valuation deadline must be discovered. Blue[i] already flags data issues, Insurants handles SOVs and extraction, and appraisers may need new measurements rather than another data tool. A business-owned Atlas workflow is plausible only for an uncovered source-reconciliation class. If structured SOV validation already works or Excel semantics cannot be preserved, Atlas adds little.

**Discovery tests:** Which exact contradictions survive current Blue[i]/Insurants checks? Show an unresolved example and its consequence. Which source wins when values differ? Are currencies, valuation dates and bases explicit? Who owns site IDs and approvals? Would an exported review table be actionable? Does the work recur with enough burden to justify another tool? Reject if the gap is physical valuation or the existing tool already resolves it at acceptable effort.

## H3 Narrow policy and endorsement discrepancy review

**Rank 3. Initial unit:** one coverage, FINPRO/cyber or policy-servicing team reviewing a defined set of terms for a single jurisdiction/product.

### Problem and evidence

**Fact:** Marsh's current AI-insurance guidance says clients ask about AI exclusions and recommends examining definitions, triggers and conditions. It also says Marsh has not observed a broad pattern of AI exclusions. AntWorks explicitly supports policy and clause comparison, so this is a competitive evaluation hypothesis. [Marsh guidance, undated][ai]; [AntWorks launch, 20 November 2023][antworks].

**Hypothesis:** A narrow review category, such as comparing selected bound terms and endorsements with approved terms, remains expensive or insufficiently reliable in the team's existing tool. AI wording is one discovery example, not evidence of a new exclusion crisis.

### Likely process and documents

**Inferred flow:** insurer supplies quote/binder/policy/endorsement → broker technician checks against agreed terms and versions → coverage specialist resolves exceptions → broker seeks correction or advises client → final approved document is recorded. Exact policy administration and checking systems are unknown.

**Difficult inputs:** manuscript wordings, base policies plus amending endorsements, schedules, multi-column scans, cross-references, defined terms and clauses whose effect depends on context. Negation and scope qualifiers are consequential. A text difference need not alter cover; identical text can have different effects in context.

### Proposed Atlas workflow

**Inputs:** approved reference terms, full relevant policy/endorsement set, explicit version order and expert-selected clause/field taxonomy. **Processing:** classify and extract selected wording verbatim with page references and agreed factual terms; group by policy/version; calculate factual differences. Route missing or ambiguous terms to review. Do not rely on the limited-release Agent or an unverified knowledge-base feature for semantic/legal decisions. **Review:** qualified reviewer inspects surrounding wording and endorsement precedence and records whether the difference matters. **Output:** reviewer-approved discrepancy matrix with full clause references, unresolved items and correction request draft fields. **Downstream:** broker/expert determines advice or insurer correction; Atlas does not certify policy adequacy or coverage.

### Ownership, impact and measures

**Business owner hypothesis:** coverage/policy-servicing leader; **users:** technicians, brokers and wording specialists. Sian French is publicly listed as Global Head of Coverage; routing and evaluation criteria are plausible, economic authority unknown. **Technical:** IDP/Insurants owner, BCS, legal/AI governance and policy-system owner. **Budget hypothesis:** servicing/coverage operations or a governed quality initiative.

Measure recall of expert-labeled critical changes, false alarms per packet, correct source/version attribution, missing-clause detection, reviewer time including contextual reading and post-review escapes. The potential impact is more consistent review and fewer corrections; no E&O reduction or coverage outcome is quantified.

### Why now, alternatives and discovery

Current AI coverage questions create relevance, while actual review demand or a pending renewal must establish urgency. Existing Insurants comparison, trained reviewers and internal AI are strong alternatives. Atlas may be a poor fit because demonstrating absence of a clause requires comprehensive search, or because reviewers must reread everything. If Marsh wants a headless comparator inside its own UI, current Atlas roadmap limits make Reducto APIs a separate option.

**Discovery tests:** What exact review class fails or takes too long today? Which agreed terms and endorsement rules define the reference? Show current Incumbent misses and false positives. Can experts label consequential differences consistently? What is the tolerable miss rate and required evidence? Is a standalone review surface acceptable? Reject if improvement is only a faster extraction demo with no reduction in complete review effort or critical errors.

## H4 Submission and renewal exceptions before Broker WorkBench

**Rank 4. Initial unit:** Marsh Risk UK Specialty, one product line and the owner of its pre-placement document exceptions.

### Problem and evidence

**Fact:** Broker WorkBench launched on 22 September 2026 with intelligent data processing and placement workflows. Marsh had previously announced Whitespace expansion to support digital trading. Renewal Companion already supports renewal decisions. These are investment and timing signals that substantially reduce the space for a general Atlas pitch. [WorkBench][workbench]; [Whitespace, 13 February 2024][whitespace]; [Risk Companion, 28 April 2026][riskcompanion].

**Hypothesis:** A recurring submission subset still needs manual evidence normalization or comparison before the existing platform can act. This residual queue has not been verified.

### Likely process and documents

**Inferred flow:** client supplies current exposure/risk information and prior terms → broker/service team validates packet → structured submission goes to WorkBench/Whitespace and insurer markets → insurer quotations and clarification requests return → broker and client decide → authorized terms are bound. Documents to validate include exposure schedules, applications, prior policies, endorsements, loss runs and insurer quotes; exact input mix depends on the line. Structured platform data should be used directly where available.

**Possible exceptions:** unmatched insured/location identifiers, old policy periods, inconsistent limit layers, missing attachments and changed quote versions. Insurer responsiveness, market negotiation and capacity constraints may dominate turnaround instead of document work.

### Proposed Atlas workflow

**Inputs:** approved exception packet, expected submission checklist and canonical insured/program keys. **Processing:** classify and extract only the fields the existing system requires; compare version/period/limit/currency and prerequisite documents; preserve missing/conflict states. **Review:** broker technician resolves issues and confirms readiness. **Output:** approved exception table and agreed import-ready file. **Downstream:** authorized operator updates the existing placement process. No autonomous market selection, negotiation or binding; no unsupported claim of native WorkBench/Whitespace integration.

### Owners, impact and measures

**Business owner hypothesis:** UK Specialty servicing/placement-operations lead. **Users:** brokers and placement technicians. Dominic Samengo-Turner led the UK Specialty team that developed WorkBench; Andrew George is President, Specialty. They are relevant routing/sponsorship names, not confirmed backlog owners. **Technical:** WorkBench product/engineering owner, Whitespace integration owner, BCS/Insurants/WorkHQ team. **Budget hypothesis:** Specialty operations or platform improvement, with new-vendor approval unverified.

Measure residual queue size, touch time, rejected imports, missing-data requests, critical field errors and effort per broker-ready submission. Distinguish readiness time from overall placement elapsed time. Any pipeline or revenue impact requires a separate causal case.

### Why now, alternatives and rejection

The recent launch offers a concrete conversation about rollout exceptions. It also favors extending the new internal platform and existing vendors. Broader embedded Atlas API/SDK and custom review were planned in the October 16 roadmap, not established as available. If embedding, unsupported connectors or low-latency service integration is mandatory, this is a weak current Atlas entry; consider the underlying API separately without relabeling it Atlas.

**Discovery tests:** Which inputs are rejected by the live platform, by line/region? Is there a recurring queue and accountable owner? What is already on WorkBench/Insurants/WorkHQ's backlog? Can reviewed file handoff work without new risk or double entry? What deadline and business consequence justify a new vendor now? Reject if there is no residual queue or extending the internal platform is clearly preferable.

## H5 Third-party portfolio and onboarding packet completeness

**Rank 5. Hold. Initial unit if validated:** one PEMA portfolio-insurance onboarding team, or a separately qualified regional Marsh Agency team. These are alternative entry routes, not one shared process.

### Problem and evidence

**Fact:** Blue[i] PEMA Insights consolidates portfolio-company insurance information, including programs placed through other brokers. Marsh's Japan operations page identifies Client Onboarding and Placement & Policy Servicing functions. These sources establish activities, not a North American document backlog or a uniform global process. [PEMA product page, undated][pema]; [Japan operations, undated][japan].

**Hypothesis:** A specific team receives inconsistent outside-broker/client packets and has recurring manual work to reconcile entities, policy periods and required fields before existing onboarding. Exact documents and systems remain unverified; do not assume every client requires a generic KYC packet.

### Proposed process and Atlas design

**Inferred flow:** client/portfolio company or outgoing broker supplies authorized program information → relationship/service team checks identity and completeness → appropriate compliance/legal/finance teams perform their own approvals → approved data enters the servicing/portfolio view.

**Proposed inputs to validate:** policy schedules, coverage summaries, renewal-date lists, entity/location schedules and applicable authority records. Potential difficulties include parent/subsidiary aliases, conflicting periods, non-standard summaries and missing source support. **Processing:** classify agreed documents, extract permitted administrative fields with citations, look up an approved entity master and check against a business-owned checklist. **Human review:** service analyst resolves identities and missing/conflicting facts; compliance/legal retains its judgments. **Outputs:** reviewed checklist and normalized program table. **Downstream:** existing platform/operations owner accepts the data. No sanctions, AML, client-acceptance or legal decision is delegated to Atlas.

### Owners, business value and measures

**Business owner hypothesis:** PEMA client-service/operations lead, or a regional Agency commercial-lines service leader. **Users:** onboarding/service analysts and account executives. **Technical:** Blue[i] PEMA or agency-management-system owner, BCS/Agency digital team, compliance/privacy and data owners. **Budget hypothesis:** relevant operations unit; Carrie Lonze and Luke Solomou are Agency digital/operations leaders, not established sponsors of this workflow.

Potential impact is less repeat collection and faster completion of an approved onboarding record. Measure administrative touch time, correctly mapped entities/policies, missing-field loops, duplicates, accepted exports and critical errors. Do not infer acquisition fragmentation, delays, or demand from corporate scale alone.

### Timing, alternatives and discovery

No workflow-specific buying trigger is verified. A real portfolio onboarding wave, regional process change or acquisition integration could supply one, but must come from the account. Existing PEMA ingestion, Agency systems, forms and operations automation may already suffice. Atlas is a poor fit for primarily structured/API-driven enrollment or low-volume administrative work with stringent identity controls.

**Discovery tests:** Which team, client segment and legal entity? Which specific packet and failed handoff? What does current ingestion already normalize? Which information can be shared and which master governs identities? Who owns acceptance and pays? Is an impending event materially affected? Hold until the team supplies a concrete current example and meaningful recurring burden.

## Document work and human review across the client lifecycle

**Added 26 October 2026.** Explanatory synthesis of the existing sources reviewed on 22 October; no new customer discovery or full source refresh. This map does not change the hypothesis rankings. The exact tasks, responsibilities, systems and remaining manual burden in a selected team still require validation.

| Stage | Representative documents and factual work to investigate | Human review and decision | Potential consequence to test |
|---|---|---|---|
| Client intake / onboarding | Existing policies, entity/location lists and applicable authority records; check identity, period, version and required items | Service team resolves ambiguity; designated client/legal/compliance roles retain acceptance and authority decisions | Repeated requests or delayed readiness; team-level evidence is weak |
| Risk assessment / submission preparation | Property schedules, engineering reports, loss histories and supporting evidence; match sites, dates, values and recommendation status | Client confirms facts; analyst resolves matches; engineer/appraiser determines adequacy; broker approves market presentation | Preparation/rework and insurer clarification loops |
| Insurer quotes / placement | Requested coverage, quotes, conditions, limits and deductibles; align entities, periods and versions | Broker/coverage specialist explains differences; client chooses; authorized parties approve placement | Review effort and recommendation quality; negotiation may dominate elapsed time |
| Issued policy / amendments | Agreed terms, binder (initial confirmation), policy and endorsements (amendments); identify omissions and differences | Technical reviewer checks facts; specialist interprets precedence and meaning; broker seeks correction or advises client | Correction cycles and consequential missed differences |
| Renewals / ongoing servicing | Prior/current exposure schedules, claims history, policies and business changes; identify changes and missing current evidence | Client validates facts; broker assesses whether protection still fits and negotiates | Recurring service effort and timely readiness; renewal repeats earlier stages and must not be double-counted |
| Claims preparation / insurer responses | Cost schedule, invoices, purchase/work orders, time sheets, estimates and correspondence; link costs to evidence and unresolved requests | Preparer verifies references; specialist assesses attribution and supportability; advocate presents case; insurer determines coverage/payment | Preparation/rework, false matches and repeat evidence requests; no automatic settlement or recovery improvement |

Property work is supported by [Market Readiness Assessment][mra] and the [30 July 2026 valuation update][valuation]. Claims evidence and party roles are supported by [claims services][claims] and the [21 March 2026 Australian guidance][weather], retaining the regional scope. [Japan operations][japan] establishes regional onboarding, policy-servicing and invoicing functions, not a global operating model. Existing comparison and placement capabilities appear in [Insurants][antworks], [WorkBench][workbench] and [Risk Companion][riskcompanion].

Invoicing/commission/payment reconciliation is an adjacent research direction, not an additional ranked Atlas hypothesis. Exact documents, burden and finance-system controls have not been sufficiently investigated. Structured transaction reconciliation may be better addressed by existing finance systems.

### Four reasons for human review

1. **Reading uncertainty:** Was the date, amount or clause read correctly? Show the source page/table and context with a correction route. Missing or unreadable content stays explicit.
2. **Factual conflict:** Are differently named sites the same location? Does a revised invoice replace an earlier one? Show both sources, identity/version evidence and the approved precedence rule. Latest upload does not automatically mean authoritative record.
3. **Professional judgment:** Does an exclusion affect the client's protection? Is a claimed cost attributable to the event? A specialist needs dependable facts and context; extraction confidence does not answer these questions.
4. **Authority and action:** Is the packet ready to send, should correction be requested, and who may accept terms? Marsh, client and insurer roles retain their respective approvals. A generated table does not confer authority to bind insurance or make claims/payment decisions.

### Illustrative cases, not observed Marsh failures

- **Property:** A site schedule includes a warehouse with no matching engineering report in the supplied packet. A configured comparison can flag the gap. A person determines whether a report is required, exists under another name, or must be obtained.
- **Policy:** An issued policy names a different insured entity from the agreed reference. Software can show the entries and sources. A reviewer determines whether this is a naming variation or consequential difference, accounts for amendments, and approves the correction request.
- **Claims:** Two invoices have the same reference but different amounts. A configured rule flags possible revision or duplication. A person establishes whether they replace each other or represent valid separate costs; a flag must not automatically remove a claimed cost.

### Review design and hypothesis construction

An authoritative cost schedule, site/entity master, agreed terms or required-document checklist must define what should exist. Supplied documents alone cannot prove completeness. Checks are configured with the process owner; universal built-in duplicate/expiry detection is not assumed.

Proposed sequence: approved packet plus reference → facts with source links → explicit comparisons → factual-exception resolution → specialist review → authorized handoff. Keep unsupported, conflicting, unreadable and not-evaluated states distinct. Review policy follows consequence as well as uncertainty: some critical fields may require checking even when extraction is confident. Test false negatives on cases with no alerts; a short exception list alone is not proof of quality.

The reviewer needs the issue, sources, reason for the flag, controlling reference/version and action required. Measure whether this avoids reconstructing the entire packet. Include configuration, document movement, review, corrections and output handling in total effort. If every output still requires a full reread, the proposed review benefit may disappear.

A thorough hypothesis specifies **team → recurring packet → factual check remaining after existing tools → reviewer and decision → accepted output → measurable consequence → advantage over the incumbent**. Human review alone does not establish an Atlas buying reason.

## Evaluation design across hypotheses

1. **Qualify before building:** name the unit of work, owner, users, incumbent boundary, allowed document route, decision trigger and purchase path. A senior introduction alone does not meet this gate.
2. **Build the baseline:** observe a representative completed case from receipt through approved handoff. Record human touch time separately from waiting; include retrieving documents, review, corrections, output movement and rework. Obtain actual case frequency, distribution and cost inputs from the owner.
3. **Create ground truth:** use authorized historical cases spanning normal and difficult inputs. Experts label identities, versions, fields, evidence matches and critical exceptions. Keep a held-out set so tuning examples are not the only proof. Sample size and acceptance thresholds must be agreed based on case variety and risk; no arbitrary pilot size or timetable is imposed.
4. **Compare fairly:** same inputs, same acceptance rules, current tool plus humans versus Atlas plus humans. Include configuration/integration effort, credits, review time, governance and ongoing maintenance. Compare to an incumbent extension if feasible, not only a manual straw man.
5. **Test failure behavior:** unknown documents, unreadable pages, wrong/absent case IDs, duplicated and revised files, late arrivals, reopened cases, missing reference records and conflicting amounts. Confirm blocked outputs remain blocked and reviewers can see source context. Test webhook duplication/idempotency only if that delivery path is actually selected.
6. **Decide on total value:** advance only if business-accepted quality and total task economics improve and required controls are deliverable. Stop if experts still reconstruct the packet, output cannot be consumed, or adoption/maintenance erases the gain.

**Sizing formula, no assumed inputs:** potential annual hours released = actual eligible cases × (baseline human minutes − Atlas human minutes) ÷ 60. Net economic benefit requires realizable use of that capacity, minus software, integration, governance and maintenance costs. Do not equate released hours with headcount reduction, premium savings, claims recovery or revenue.

**Commercial test:** a plausible use case becomes a buying reason when the owner says what breaks, demonstrates how often and how seriously, explains why current options will not address it in the required window, and commits to a decision process. None of the five has met that test yet.

[atlas]: https://app.notion.com/p/3ab4a78a1c8780a383aaf889fd181b65
[claims]: https://www.marsh.com/en/services/claims-management.html
[weather]: https://www.marsh.com/en-gb/risks/weather-natural-catastrophes/insights/what-to-do-if-you-have-a-claim-from-extreme-weather-events.html
[portal]: https://www.marsh.com/en-gb/contact-us/how-to-make-a-claim.html
[insurants-pdf]: https://www.ant.works/wp-content/uploads/2024/02/Insurants-Booklet-Digital.pdf
[mra]: https://www.marsh.com/en/services/property-risk-management/expertise/market-readiness-assessment.html
[valuation]: https://www.marsh.com/en/services/risk-consulting/insights/property-valuation-market-update.html
[companion]: https://www.marsh.com/en/services/client-and-market-technologies/expertise/companion-solutions.html
[ai]: https://www.marsh.com/en/services/cyber-risk/insights/ai-enabled-cybersecurity-governance-and-considerations.html
[antworks]: https://www.ant.works/news-and-events/antworks-ushers-in-a-new-era-of-efficiency-for-commercial-insurance/
[workbench]: https://www.marsh.com/en/corp/about/news/marsh-launches-broker-workbench.html
[whitespace]: https://www.marsh.com/en/about/media/marsh-advances-data-first-digital-trading-transformation.html
[riskcompanion]: https://www.marsh.com/en/about/media/marsh-risk-unveils-ai-powered-risk-companion.html
[pema]: https://www.marsh.com/en/services/private-equity-mergers-acquisitions/expertise/blue-i-pema-insights.html
[japan]: https://www.marsh.com/jp/ja/about/careers/job-offer-fukuoka-graduater/meet-the-team.html
