# Regional Management opportunity dossier

## October 30 discovery — primary call evidence

[Full available Gong transcript](../../transcripts/meetings/gong/2371253645130633764.md), 12:01 PM EDT, supersedes the pre-meeting unknowns below where noted.

- **Existing test (01:03–05:44):** Prabhash is using the sandbox classification/extraction APIs following a Harvey referral. He showed an unreadable-document response; no measured evaluation result or root cause was established.
- **Workflow and volume (06:42–09:47):** current photo/document review is manual. He stated almost 700,000 loans annually and agreed with the seller's estimate of 5–6 documents per loan. These are loan/document counts, not pages or committed Reducto volume; reconcile with the earlier 50–150k pages/month estimate before sizing or pricing.
- **Requirements (02:55–04:04, 08:18, 18:53–24:35):** correct-document and image-quality feedback at capture time, ideally immediate and otherwise within seconds; normalized JSON; contextual exception flags, expiry checks, cross-document/application comparisons, confidence and citations. The allowed list contains many document variants. He questioned the need for splitting when uploads are constrained by category (13:40–14:05). This is not an agreed packet-first architecture.
- **Scope boundary:** Regional retains underwriting decisions and its internal engine (09:09, 18:53). Fraud/authenticity and native camera requirements remain separate capability questions; Vinnie explicitly said security-based authenticity verification is outside Reducto's scope (15:42). Seller suggestions about Atlas/document agents are proposals requiring technical validation, not tested delivery commitments.
- **Timing (27:46–28:22):** requirements/vendor direction in about a month; Prabhash accepted roughly December 1 for an architecture/recommendation. Intended market launch is late Q1/early Q2, with a dependency on a changing underwriting engine (next-year timing inferred from this October call). This does not confirm budget, purchase approval or the CRM close date.
- **Agreed follow-up (28:30–29:13):** Monday November 2 at 2 PM Eastern, with Vinnie to send a hold and bring a technical resource prepared on document agents/architecture. Agreement is on the call; invitation delivery/acceptance and technical attendee remain unverified.

No customer samples, approved pilot, named economic buyer, numerical success thresholds or measured ROI were established. Preserve the earlier simple Source → Extract seller-preparation instruction as historical; this call does not authorize execution or a new workflow.

Generated October 29, 2026, Eastern time. Updated October 29, 2026 at 11:29 p.m. EDT (2026-10-30 03:29 UTC). Public research window: July 31–October 29, 2026. Identity: Regional Management Corp. (NYSE: RM), regionalmanagement.com; consumer brand Regional Finance, regionalfinance.com. Internal seller research.

## 0. Deal state

**Current seller preparation, October 29 at 11:51 p.m. EDT:** the user chose a simple Atlas Source → Extract workflow for individual borrower documents. No classification, splitting or demo execution is requested now. The [Devin prompt](../atlas/Devin-prompt.md) uses this full master dossier as background. The broader prospect asks and research below remain context; no workflow has been built or customer architecture agreed.

**Keep one dedicated Regional Management dossier in this project.** A separate account record is warranted by the live opportunity, named contact and concrete volume; another parallel dossier or project is unnecessary. Regional Finance belongs in this same account record. No existing dedicated dossier was found in the current shared repository, relevant Drive folder or returned Pages results. The similarly named `oct5_regional_research.md` covers accounting firms and was excluded.

| Item | Verified position |
| --- | --- |
| Meeting | Friday October 30, 2026, noon–12:30 p.m. EDT; both Vinnie and Prabhash accepted |
| Contact | Prabhash Verma; Salesforce title “Lending Products”; pverma@regionalmanagement.com |
| Opportunity | Regional Management, New Business, Q4 2026; stage 0. Meeting Set; owner Vinnie Vaswani |
| Commercial fields | $100,000 amount; December 29, 2026 close date. These are CRM entries, not an agreed price, budget or customer deadline |
| Prospect form | Estimated monthly volume 50–150k **pages**; classification, fraud detection, extraction and SDK-based image capture; referral source “Friend” |
| Prior use | Account usage field reports 205 lifetime pages; October seller emails reference a prior Reducto test. Test date, inputs, result and reason for returning remain unknown |
| Qualification gaps | Customer problem, current solution, use case, next step/date, notes and annual page volume fields returned blank |

Sources: [meeting and submitted form](https://www.google.com/calendar/event?eid=bXYwZ281b2ZrcDIzbXVkdTU1MThjazl1dnMgdmlubmllQHJlZHVjdG8uYWk), [opportunity](https://reducto.my.salesforce.com/006an00000zI5PVAA0), [account](https://reducto.my.salesforce.com/001fn00000ee6wLAAQ), [contact](https://reducto.my.salesforce.com/003fn00000G0TPEAA3); retrieved October 29 Eastern.

### Engagement history

| Date | Evidence | Implication |
| --- | --- | --- |
| October 13–21 | Chibuzo Nwokocha sent logged follow-ups asking about Prabhash’s Reducto test and offering help resuming | Recognize prior engagement; ask what was tested. Seller outreach does not prove success or failure |
| October 29 | Prabhash accepted the discovery invitation; Vinnie sent the agenda | Warm inbound discovery, with customer requirements already supplied |
| October 30 | Confirmed first-meeting date in the opportunity and calendar | Leave with a scoped evaluation and named owners, if the customer agrees |

The [preserved CRM email history](../../sources/email/2026-10-29-salesforce-email-history.json) contains six logged emails. [Vinnie’s agenda](https://mail.google.com/mail/u/?authuser=vinnie%40reducto.ai#all/1a18962523d79b49) covers motivation, relevant examples and Reducto capabilities. There is no verified promised benchmark or technical deliverable outstanding. Vinnie owns the account, opportunity and contact; Chibuzo’s prior activity is a coordination point, not a current ownership conflict.

**Deal in one line:** A previously testing lender has requested a discovery meeting around a 50–150k-page monthly workflow; extraction and classification fit is strong, while fraud scope, capture requirements and economics still need qualification.

## 1. Executive summary

- Regional is a consumer installment lender. Its own operations are the buyer context.
- Start with the earlier Reducto test, then establish which of the four submitted requirements drives the project.
- The leading hypothesis is borrower-document intake: classify uploads, extract decision-relevant fields and preserve evidence for exceptions.
- Prioritize API integration if the workflow must sit inside their lending application. Evaluate Atlas alongside it if the operating team needs configurable cross-document checks and a cited review queue; confirm who owns that work and whether a separate workspace fits.
- Greenlite/Bretton is the strongest internal analogue for heterogeneous identity and financial-crime documents; Basis adds financial/tax-document similarity. Neither establishes fraud-detection performance at Regional.
- **Value proposition:** “Turn borrower documents into classified, traceable data for your lending workflow, and test whether that reduces review effort without weakening your fraud controls.”

## 2. Business and revenue lines

Regional lends to consumers who often have limited access to mainstream credit. Large and small installment loans produce interest and fees; optional payment/collateral insurance contributes additional income. The 2025 filing reports $382.9 million of large-loan interest and fees, $196.0 million from small loans and $45.6 million of net insurance income. These are distinct revenue lines, not a complete segment-margin analysis. The branch network remains central to origination and servicing. [2025 Form 10-K, Item 1](https://www.sec.gov/Archives/edgar/data/1519401/000119312526061549/rm-20251231.htm)

Regional Finance currently operates online and through branches in 20 states. [Company appointment release, October 28](https://thnews.marketminute.com/article/bizwire-2026-10-28-regional-management-corp-appoints-elizabeth-canini-as-chief-credit-risk-officer)

The latest quarter ended September 30, 2026: revenue was $178.8 million, receivables $2.2 billion, and large loans represented 78.8% of the portfolio. Auto-secured loans are part of that large-loan book, not an additional segment to add to it. [Q3 release, October 28](https://www.nasdaq.com/press-release/regional-management-corp-announces-third-quarter-2026-results-2026-10-28)

## 3. Recent developments and meeting relevance

**October 28 earnings update.** Regional reported expansion of its Column N.A. partnership, a Q4 rollout of its new branch origination platform, and AI-enabled collections tools. It also discussed scaling the digital lending channel launched in July. These make document handoffs and integration timing useful discovery topics; they do not establish Reducto budget. [Q3 release, Strategic Highlights](https://www.nasdaq.com/press-release/regional-management-corp-announces-third-quarter-2026-results-2026-10-28)

**Fraud-control context.** On the October 28 call, management described controls introduced in June: third-party fraud scores, step-up identity verification and a central fraud operations team. The announcement is recent; the control initiative began before this research window. Ask whether Prabhash’s request extends those controls or addresses a separate workflow. [Earnings-call transcript, CEO remarks](https://www.fool.com/earnings/call-transcripts/2026/10/28/regional-management-rm-q3-2026-earnings-call-transcript/)

**Credit leadership change.** Elizabeth “Liz” Canini was appointed Chief Credit Risk Officer effective November 2, 2026. She has not yet started as of this brief. Confirm who can approve evaluation requirements during the transition. [Appointment release](https://thnews.marketminute.com/article/bizwire-2026-10-28-regional-management-corp-appoints-elizabeth-canini-as-chief-credit-risk-officer)

**Earlier context, not a new event:** July’s digital launch predates the July 31 window boundary. It remains relevant to mobile document capture, but should not be presented as an October launch.

## 4. Where Reducto can help

Lead with classification and extraction on their actual borrower documents, with a path back to the supporting source. Reducto documents Classify, Split, Parse and schema-based Extract, and supports PDFs and images. API SDKs exist for backend integration. [Platform overview](https://docs.reducto.ai/overview)

| Prospect requirement | Proposed response | What must be validated |
| --- | --- | --- |
| Document classification | Route document types to the right extraction schema; split mixed packets where needed | Taxonomy, mixed-document behavior, unknown classes and misrouting cost |
| Data extraction | Extract their chosen fields into structured JSON | Critical-field accuracy, missing values, source quality, latency and integration contract |
| Fraud detection | Supply structured evidence to their fraud process; evaluate defined document-consistency checks with their rules and reviewers | Whether they mean tampering, synthetic documents, identity matching, liveness, duplicates or cross-document inconsistencies |
| SDK-based image capture | Integrate captured images into the document pipeline | Mobile/web platforms, camera UX, blur/glare checks, cropping, offline needs and capture vendor |

[Classify documentation](https://docs.reducto.ai/classify/overview) and [Extract documentation](https://docs.reducto.ai/extract/overview) establish the first two capabilities. **The reviewed documentation does not establish a native camera-capture SDK or a complete fraud/identity-authentication product.** Do not equate a Python/Node SDK with guided mobile capture, or extracted ID fields with identity verification. Bring an SE into those requirements before committing scope.

Classification scores describe the fraction of matching criteria; they are not a calibrated probability that a document is authentic or a field is correct. Establish review thresholds empirically. [Response format](https://docs.reducto.ai/classify/response-format)

No named incumbent parser or fraud/capture vendor is verified. Ask for the current architecture and failure examples before positioning a replacement.

### API and Atlas: choose the operating model

**API path:** classify/split borrower uploads and extract schema-defined fields into Regional's application. Their engineers own the surrounding application, policy checks and reviewer experience. The capture requirement makes this the leading discovery path, not a committed architecture.

**Atlas path:** a process team configures document classes, extracted facts, deterministic comparisons, case grouping and exception review, then hands reviewed outputs to its system. The live internal [Guide to Atlas](https://app.notion.com/p/3ab4a78a1c8780a383aaf889fd181b65), last edited October 21 and retrieved October 29 Eastern, documents Formula, Conditional, Aggregate and Review nodes, citations, recorded overrides, versioned runs and CSV/Google Sheets/webhook output. Its lender example is product guidance, not evidence of a Regional deployment or an achieved review-time reduction. [Preserved guide](../../sources/product/atlas-guide-2026-10-29.json)

**Proposed Atlas test:** group income, identity and residence evidence by an authoritative application ID; compare customer-specified fields; route disagreement or missing required evidence to a reviewer; export the reviewed result. This assumes the customer provides an expected-document list, rules, labels and owners. It is not a credit-decision or fraud-authentication system.

Atlas retains documents and run history for review. API deletion terms must not be transferred to Atlas. Confirm retention, access, throughput, integration and tenant availability for the selected workflow. The October 21 guide supports current UI workflows and scoped file ingest/webhooks. The former [Atlas API Roadmap](https://app.notion.com/p/3fa4a78a1c87806a8e74d174570203c1) now returns a deleted, blank page, last edited October 28; archived rollout dates are not current availability evidence. Fully embedded review and any broader API surface remain unverified. [Live roadmap status](../../sources/product/atlas-roadmap-status-2026-10-29.json)

## 5. Document sources ranked by volume and consequence

Regional’s current FAQ requires government photo ID, residence evidence such as a utility bill or signed lease, and income evidence such as paystubs or tax returns. Additional documents depend on the loan. [Regional Finance FAQ](https://regionalfinance.com/support/frequently-asked-questions)

The ranking below is a discovery hypothesis. The 50–150k-page monthly estimate is **aggregate**; per-type volume, page overlap and review rates are unknown. Do not multiply that volume by every row.

| Priority | Document source | Why investigate it | Candidate output | Volume confidence |
| --- | --- | --- | --- | --- |
| 1 | Income evidence | Amount/period errors could affect the income inputs used in lending review | Applicant, employer, pay period, gross/net/YTD amounts with source references | Required documents confirmed; share unknown |
| 2 | Identity and residence evidence | Misread identity/address fields could misroute verification or require resubmission | Names, dates, address and document identifiers, limited to needed fields | Required documents confirmed; share unknown |
| 3 | Mixed application uploads | Wrong document boundaries or labels can apply the wrong schema | Component type, page span, completeness status | Classification request confirmed; actual packet composition unknown |
| 4 | Auto-collateral support | Candidate lien/vehicle/insurance-document handoffs merit validation | Vehicle identifiers, owner and policy fields | Document composition and volume unverified |
| 5 | Servicing or exception correspondence | Potential later expansion into document-heavy exceptions | Case type, relevant dates and cited evidence | Workflow hypothesis; not part of a validated scope |

### Input anatomy for the first evaluation

| Component | Structure | Hard cases to request, not observed failures | Reducto evaluation |
| --- | --- | --- | --- |
| Paystub | Semi-structured with tabular earnings | Employer variation, current vs YTD columns, photo quality | Schema extraction with exact period and amount labels |
| Tax return | Fixed forms plus schedules | Multi-page packages, tax-year differences, missing schedules | Splitting and selected-field extraction |
| Photo ID | Fixed-layout image | Glare, rotation, obscured fields | Extract visible fields; assess authentication separately |
| Utility bill | Semi-structured | Service vs mailing address, stale dates | Address/date extraction and customer-owned checks |
| Signed lease | Free text plus structured fields | Multiple parties/addresses, amendments | Extract the relevant party/address/term with evidence |

These five document types are company-confirmed examples. The challenges and proposed outputs are evaluation design, not customer-reported defects. Auto-collateral packet components remain industry hypotheses until samples establish them.

## 6. Document-dependent automation hypotheses

- **Intake routing:** supported by Prabhash’s classification request. A proposed workflow labels incoming files, identifies packet components and routes them to extraction.
- **Verification review:** proposed comparison of extracted income/identity/residence fields against application data; mismatch handling remains a customer policy and fraud-control decision.
- **Fraud investigation assistant:** plausible given the explicit fraud request and company fraud program. Its document dependency is reliable evidence and source traceability. A production document-fraud agent is not verified.
- **Collections document assistant:** possible future extension. Public AI-enabled collections investment does not prove that those tools read documents or use Reducto.

No company-specific document agent, internal AI platform name or live document-AI vacancy was verified. Do not label these proposals as deployed systems.

## 7. Workflow business case

| Workflow | Current evidence | Proposed Reducto contribution | Failure or cost to measure |
| --- | --- | --- | --- |
| Customer capture and upload | SDK capture explicitly requested; current approach unknown | Ingest images after capture | Resubmission rate; unusable-image rate; capture completion |
| Intake and classification | Explicit request; taxonomy unknown | Classify and route; split when needed | Misroute rate by type; manual triage minutes |
| Borrower field extraction | Explicit request plus required document examples | Structured fields and source-grounded review | Exact-match accuracy on critical fields; correction minutes |
| Fraud/verification handoff | Explicit request; company controls described publicly | Supply extracted evidence and test agreed checks | False positives/negatives on a separately labeled test set |
| Lending-system handoff | Integration requirement inferred from product/capture scope | API output into their application or review system | End-to-end latency, failed jobs and retry behavior |
| Collateral, servicing and audit review | Expansion hypotheses | Reuse parsing/extraction if new documents justify it | New volume and economics, established independently |

Greenlite/Bretton is the closer analogue for verification-document inputs; Basis is relevant to financial and tax-document variety. Other rows lack a verified close customer analogue in the reviewed sheet. [Internal Customer Analysis](https://docs.google.com/spreadsheets/d/1bjMuf_xCi4sFBL_T1aTYECqlYCsX93arnh8-dHOVbWM/edit)

## 8. Buying committee and contact KPI hypotheses

**Seven leading contacts; only Prabhash is a verified opportunity participant.** The others are candidates to validate with him, not a confirmed committee. All hypotheses below are private seller analysis. No personal numeric target or budget authority was found. Current-employer titles from Clay are provider assertions; role and project ownership still need customer confirmation.

### Discovery coverage and ranked shortlist

Three Clay current-employer searches returned 40 distinct profiles: initial API/product search 3, Atlas/business search 12, and a technical follow-up 25 over two pages. Each task's context was retrieved; no enrichment remained pending. The technical search reached its configured 25-person cap, so this is bounded coverage. Public sources added the incoming risk executive and independently identified the CFO. The partially named provider CFO record remains audit-only, without an unsupported identity merge. Deepline was unavailable. Apollo was available but unnecessary for this scope; no email/mobile reveal was requested or performed. Clay did not report credit consumption.

[Discovery evidence and queries](../../sources/contacts/2026-10-30T032027Z-clay.json) · [Master state](contact-master-state.json) · [Contact CSV](contacts.csv). The CSV contains 7 shortlist, 33 bench, 1 excluded and 1 identity-audit record; the only known work email is the existing CRM contact's. Full-profile keyword matching was not performed.

Ranks below are separate product relevance ranks within this shortlist, not authority rankings.

| Person, title and source | Proposed workflow and role | API relevance | Atlas relevance | Confidence and relationship | Next validation |
| --- | --- | --- | --- | --- | --- |
| [Prabhash Verma](https://reducto.my.salesforce.com/003fn00000G0TPEAA3), Lending Products; CRM and [Clay profile](https://www.linkedin.com/in/prabhashverma/) | Borrower intake; potential champion/product evaluator | #4, high: classification/extraction directly requested | #2, medium-high: file checks and reviewer work if his team owns them | Identity high, remit medium-low. Vinnie owns known account/contact/opportunity | Which outcome and part of the journey do you own? |
| [Dave Cinti](https://www.linkedin.com/in/davidacinti/), Principal Product Manager, Digital Originations & Lending Platform; Clay | Digital intake and lending handoff; product evaluator | #2, high: embedded document pipeline | #3, medium: back-office exception flow if a separate UI is acceptable | Provider identity/title medium; no account Contact or relationship found | Does your platform own capture through decision, and where is review performed? |
| [Sundhar Venkataraman](https://www.linkedin.com/in/sundhar-venkataraman-3b6a964/), Director of Software Engineering; Clay | Production integration; potential builder manager | #1, high: Classify/Extract integration, retries and latency | #7, low-medium: integration evaluator, not established process owner | Provider identity/title medium; no account Contact or relationship found | Who owns the lending integration and its latency/error budget? |
| [Prasanna Vasudevan](https://www.linkedin.com/in/nageshvasudevan/), Director, Data Engineering; Clay | Data contracts, case keys and lineage; data evaluator | #3, high: structured extraction into governed pipelines | #6, medium: intake/output and reviewed-data handoff | Provider identity/title medium; profile slug differs from displayed name, preserve provider ID 917593393 and verify introduction | What ID and data contract link documents, reviewed values and systems? |
| [Eric Bowers](https://www.linkedin.com/in/eric-bowers-7a140282/), Senior Vice President Operations; Clay | Document review and rework; possible process owner/sponsor | #5, medium: acceptance criteria and operating requirements | #1, high: rules, exception queues and cited review | Provider identity/title medium; exact operating remit and relationship unknown | Which team owns review capacity, and would it work in Atlas? |
| [Elizabeth Canini](https://thnews.marketminute.com/article/bizwire-2026-10-28-regional-management-corp-appoints-elizabeth-canini-as-chief-credit-risk-officer), incoming Chief Credit Risk Officer, effective November 2 | Risk policy and evidence; possible future risk sponsor | #6, medium: acceptance of source-data quality | #4, medium-high: risk exceptions and documented review | Appointment/date high; not yet in role on October 29; no relationship established | Who approves risk criteria during the transition? |
| [Harpreet (Harp) Rana](https://www.fool.com/earnings/call-transcripts/2026/10/28/regional-management-rm-q3-2026-earnings-call-transcript/), Chief Financial and Administrative Officer; CEO introduction, October 28 call | Investment economics; possible economic stakeholder | #7, low-medium: business case, no builder remit | #5, medium: operating economics; separate finance workflow unconfirmed | Public identity/title high; no account Contact or deal authority established | Which finance hurdle and realizable benefit would justify the investment? |

The account Contact read returned only Prabhash; this does not rule out relationships stored elsewhere in CRM. Vinnie remains account owner, not the presumed relationship owner for every discovered person. Do not infer reporting lines between these contacts.

**Transition conflict:** Clay still lists Manish Parmar as Chief Credit Risk Officer and returns a conflicting domain. The October 28 issuer announcement names Canini as successor effective November 2 and thanks Parmar. Keep his provider record for audit, exclude him from the proposed future committee, and ask who owns near-term decisions rather than claiming an exact departure date.

### Evidence key for the KPI tables

- **E1 — Related stated initiatives:** [October 28 Q3 release, Strategic Highlights](https://www.nasdaq.com/press-release/regional-management-corp-announces-third-quarter-2026-results-2026-10-28): origination-platform rollout, bank-partnership expansion, credit scorecard and enhanced fraud controls. Connections to individual responsibilities below are inferred.
- **E2 — Explicit company metrics:** [October 28 earnings call, CEO opening and CFO financial review](https://www.fool.com/earnings/call-transcripts/2026/10/28/regional-management-rm-q3-2026-earnings-call-transcript/), Q3 ended September 30. CEO Lakhbir Lamba discusses 10.9% annualized net credit loss, 7.5% 30-plus-day delinquency and 12.6% operating expense ratio. CFO Harpreet Rana discusses expenses and funding costs; these are company results, not personal targets.
- **E3 — Role evidence:** [Canini appointment, October 28](https://thnews.marketminute.com/article/bizwire-2026-10-28-regional-management-corp-appoints-elizabeth-canini-as-chief-credit-risk-officer) establishes incoming credit-policy, analytics and portfolio-management relevance.
- **P1 — Verified API capabilities:** [Reducto overview](https://docs.reducto.ai/overview), [Classify](https://docs.reducto.ai/classify/overview), [Extract](https://docs.reducto.ai/extract/overview).
- **P2 — Documented Atlas capabilities:** [Guide to Atlas](https://app.notion.com/p/3ab4a78a1c8780a383aaf889fd181b65), last edited October 21, fetched October 29 Eastern: Extract, Formula, Conditional, Aggregate, Review, citations/overrides and output handoffs. These establish product functionality, not Regional readiness.

**Reading the tables:** every row is an **Inferred likely KPI** unless explicitly marked otherwise. Personal baselines, numeric targets and reporting ownership are unknown for all 42 rows. Company observations in E2 remain separate. “High/medium/low” describes plausibility for the assumed role, not certainty that the person owns the metric. Improvements are proposed tests; no uplift is promised. “Direct” means a document-process measure; enterprise revenue, loss and expense outcomes are indirect and depend on other systems and decisions.

### Prabhash Verma — six likely KPIs

Assumed remit: lending-product intake and application outcomes. The vague CRM title lowers ownership confidence. His four submitted requirements support relevance but do not confirm any metric.

| KPI and desired direction | Confirmed or inferred; role rationale and confidence | How to improve it | Company initiative / earnings linkage and evidence status | Reducto API / Atlas contribution, assumptions and limits | Validation question or test |
| --- | --- | --- | --- | --- | --- |
| Application completion: submitted complete applications / started applications; increase | Inferred likely KPI; product journey owner, medium | Find abandonment at document steps; simplify required-document guidance | Related initiative E1: origination modernization; completion metric not found | P1 classification/extraction can make evidence available sooner; P2 can expose exceptions. Conversion effect indirect; capture UI/customer follow-up remain elsewhere | What event defines a start and completion? Compare document-step cohorts without changing credit policy |
| Decision turnaround: median and p95 hours from complete file to decision; decrease | Inferred likely KPI; lending workflow speed, medium | Remove document queue delay and repeated keying | Related initiative E1: platform rollout; SLA not stated | P1 produces structured fields; P2 applies checks and routes exceptions. Direct document time, indirect total decision time; lending decision engine remains separate | Which stages dominate elapsed time? Time-stamp each before and during pilot |
| Manual review rate: applications needing document review / processed applications; reduce subject to error guardrails | Inferred likely KPI; scale of product operations, medium | Route agreed low-risk cases and concentrate review on exceptions | Inferred alignment with efficiency; E1 related technology initiative, no personal metric | P1 supports customer-built gates; P2 Conditional/Review implements configured gates. Needs labeled holdout and calibrated thresholds | What is the current review rate and acceptable false-clear rate? |
| Document resubmission: applications requiring another upload / applications with uploads; decrease | Inferred likely KPI; friction in requested capture flow, medium | Separate missing/wrong documents from extraction and image-quality failures | Inferred company-goal alignment; no explicit resubmission metric in reviewed earnings | P1 class/type/field checks and P2 rules may reduce avoidable rework. Native camera quality checks not established | Why are files resubmitted today? Measure reasons and repeat contacts per case |
| Cost per completed application: attributable processing cost / completed applications; decrease | Inferred likely KPI; product unit economics, medium-low | Reduce handling and rework; include vendor and integration costs | E2 explicit company expense ratio; personal cost/application ownership inferred | P1/P2 can reduce document effort directly. Cash savings need redeployment or avoided spend; this is not company-wide cost coverage | Which costs are avoidable and who owns the ledger baseline? |
| Approved-to-funded conversion: funded loans / approved applications; increase within risk policy | Inferred likely KPI; lending-product commercial outcome, medium | Identify post-approval document delays and remove unnecessary handoffs | Inferred alignment with growth; E1 partnership expansion is related, no conversion target found | API/Atlas only influence document-related delay; pricing, demand and credit decisions dominate. Revenue mechanism indirect | How much fallout is caused by documents rather than price or borrower choice? |

### Dave Cinti — six likely KPIs

Assumed remit: the digital origination and lending-platform product backlog. Clay's title is specific; responsibility for this Reducto initiative is still unconfirmed.

| KPI and desired direction | Confirmed or inferred; role rationale and confidence | How to improve it | Company initiative / earnings linkage and evidence status | Reducto API / Atlas contribution, assumptions and limits | Validation question or test |
| --- | --- | --- | --- | --- | --- |
| Digital document-step completion: completed upload steps / initiated upload steps; increase | Inferred likely KPI; digital journey title, high plausibility | Instrument capture/upload failures by device and document class | Related E1 origination technology; no personal funnel target | P1 handles uploaded images and classifies them; P2 can handle resulting exceptions. Capture UI remains external; completion lift indirect | Which devices and upload errors drive abandonment? |
| Document-ready rate: applications with usable required evidence at first handoff / applications handed off; increase | Inferred likely KPI; platform intake quality, high | Define an expected-document list and correct field/type checks | Related E1 platform rollout; readiness definition inferred | P1 returns facts; P2 Aggregate/Formula can check them against requirements. Requires reliable case ID and expected list; cannot find unseen files | What constitutes a complete file, and how often is a falsely ready file passed? |
| Document automation coverage: eligible document workflows processed without manual data entry / eligible workflows; increase safely | Inferred likely KPI; platform product adoption, medium | Prioritize frequent document classes and unknown-class fallback | Related E1 modernization; automation coverage not reported | P1 embedded pipeline; P2 configured review workflow. Eligibility denominator and critical-error guardrails must be fixed | Which volume is actually in scope for the 50–150k-page estimate? |
| Workflow change lead time: days from approved document requirement to validated release; decrease | Inferred likely KPI; backlog delivery, medium | Version schemas/rules and regression-test representative packets | Inferred company-goal alignment; no release-velocity statement found | API schemas support controlled changes; Atlas builder/versioned runs may reduce configuration effort. Customer testing and deployment remain | Who can change requirements, and what is today's release path? |
| Document-related support contacts: relevant tickets / 1,000 applications; decrease | Inferred likely KPI; digital customer experience, medium | Remove repeat requests caused by wrong type, field ambiguity or case mismatch | Inferred alignment, no support-contact metric found in E1/E2 | Cited outputs and clear exceptions may reduce mistaken requests. Specific trust mechanism: fewer requests to resend already supplied evidence; indirect, unmeasured | Which complaints are caused by document handling, and can we track those separately? |
| Successful platform handoff: complete acknowledged document-result deliveries / attempted deliveries; increase | Inferred likely KPI; end-to-end platform experience, medium | Define output contract, retries, idempotency and freshness | Related E1 platform rollout; handoff KPI inferred | API JSON or Atlas completed-row webhook supplies output; consuming system must deduplicate and reconcile revisions. Not proof of LOS integration | What is the receiving system and how is acceptance acknowledged? |

### Sundhar Venkataraman — six likely KPIs

Assumed remit: production engineering delivery and reliability. His ownership of lending software must be validated before treating him as a technical evaluator.

| KPI and desired direction | Confirmed or inferred; role rationale and confidence | How to improve it | Company initiative / earnings linkage and evidence status | Reducto API / Atlas contribution, assumptions and limits | Validation question or test |
| --- | --- | --- | --- | --- | --- |
| Processing latency: p95 seconds from accepted file to usable output; decrease | Inferred likely KPI; engineering service performance, high | Profile stage latency, concurrency and retries on peak batches | Related E1 platform rollout; no latency target reported | P1 asynchronous processing/pipelines can be tested; P2 workflow runs include more steps. No Regional latency or SLA established | What latency budget and peak workload does the app require? |
| Successful job delivery: usable completed outputs / accepted jobs; increase | Inferred likely KPI; production reliability, high | Separate hard errors from syntactically successful but unusable output | Related E1 modernization; service-level metric not found | API/Atlas provides outputs, but customer integration must detect soft failures and retry safely. Measure usable output, not HTTP success | Which failure categories count against the service objective? |
| Change failure rate: document-pipeline deployments causing rollback or incident / deployments; decrease | Inferred likely KPI; safe delivery, high | Pin versions and run a document regression set before rollout | Inferred company-goal alignment; no engineering delivery metric reported | API version/schema controls or Atlas versioned runs support repeatability; customer deployment controls remain necessary | Can the pilot reproduce prior outputs and roll back a bad change? |
| Integration lead time: engineer-days from agreed contract to validated connection; decrease | Inferred likely KPI; delivery capacity, medium | Start with one schema and clear ingest/output contracts | Related E1 origination rollout; implementation timing unconfirmed | P1 backend SDKs reduce plumbing; P2 ingestion/webhook paths may reduce workflow UI work. Broader embedded Atlas surface unverified | Which platform components must your team build even with Reducto? |
| Mean time to restore: hours to recover document-processing service after incident; decrease | Inferred likely KPI; operational resilience, high | Preserve failed-job identifiers, replay safely and document incident paths | Inferred alignment; no resilience KPI found | API job status/errors and Atlas run records aid diagnosis; not a promised recovery time or managed incident process | Can we simulate timeout/retry/duplicate events and recover without loss? |
| Processing infrastructure cost: combined compute/vendor cost / 1,000 usable pages; decrease at required quality | Inferred likely KPI; efficient platform operation, medium | Measure all passes, retries and human fallbacks; avoid unnecessary processing | E2 expense metric is company-level; linkage to engineering cost is inferred | Direct API/Atlas usage economics can be benchmarked. No price, credit/page rate or cost advantage established | What is the current full cost at normal and peak load? |

### Prasanna Vasudevan — six likely KPIs

Assumed remit: data quality, delivery and lineage. The provider record links displayed name Prasanna Vasudevan to a differently named profile slug; keep the provider ID and verify identity through Prabhash before outreach.

| KPI and desired direction | Confirmed or inferred; role rationale and confidence | How to improve it | Company initiative / earnings linkage and evidence status | Reducto API / Atlas contribution, assumptions and limits | Validation question or test |
| --- | --- | --- | --- | --- | --- |
| Critical-field correctness: correct labeled values / evaluated required field instances; increase | Inferred likely KPI; data quality, high | Define field semantics, not-found handling and stratified holdout labels | Related E1 scorecard/platform initiatives; no extraction benchmark reported | P1 schema Extract and P2 cited extraction can be measured directly; not proof of lending-model quality | Which fields can change a downstream decision and how are labels adjudicated? |
| Required-field completeness: valid present values / fields expected from available evidence; increase without fabrication | Inferred likely KPI; usable datasets, high | Separate absent source evidence, unreadable values and true extraction misses | Related E1 platform inputs; completeness metric inferred | API/Atlas extracts visible facts and preserves missing values. Expected-fields contract must not force guessed answers | What must be null, unknown or escalated when source evidence is absent? |
| Lineage coverage: critical outputs with resolvable source/version provenance / critical outputs; increase | Inferred likely KPI; governed data, high | Store citation, source ID, schema/run version and correction history | Inferred company-goal alignment; no lineage target in E1/E2 | P1 citations and P2 versions/overrides support lineage. Customer downstream stores must retain links and respect retention | Can an analyst reproduce a sampled value after a reviewer changes it? |
| Cross-case contamination: results assigned to wrong application / processed applications; decrease | Inferred likely KPI; reliable identity joins, high | Use authoritative case IDs; quarantine mismatched keys | Related E1 origination handoffs; no contamination metric reported | P1 metadata/output and P2 Aggregate by stable key can support joins. Never group only on borrower name | Test repeated names, resubmissions and mixed-case packets; can any value cross cases? |
| Data freshness: p95 minutes from source receipt to available validated record; decrease | Inferred likely KPI; timely downstream data, medium | Measure ingestion lag, review delay and export acknowledgement separately | Related E1 platform modernization; freshness target not stated | API asynchronous outputs or Atlas webhooks can feed pipelines; human review and consumer lag remain | Which consumers need real-time versus batch data and what latency is acceptable? |
| Schema drift escape rate: changed-layout batches causing undetected critical errors / evaluated batches; decrease | Inferred likely KPI; reliable data operations, high | Monitor document cohorts and run new layouts through regression review | Inferred alignment; no drift KPI in reviewed earnings | P1 schema extraction and P2 run versions aid evaluation; neither establishes automatic drift detection for Regional | How will new employers/forms and model changes trigger a labeled recheck? |

### Eric Bowers — six likely KPIs

Assumed remit: branch or central operations. Geographic scope, central fraud-team ownership and the actual reviewer team are unknown. Atlas relevance depends on his team owning a recurring document process.

| KPI and desired direction | Confirmed or inferred; role rationale and confidence | How to improve it | Company initiative / earnings linkage and evidence status | Reducto API / Atlas contribution, assumptions and limits | Validation question or test |
| --- | --- | --- | --- | --- | --- |
| Handling effort: active reviewer minutes / completed application file; decrease at fixed quality | Inferred likely KPI; operating productivity, high | Remove repeated reading/keying and surface only decision-relevant exceptions | E2 company expense ratio; individual workload link inferred | API reduces keying in a built application; Atlas Review/citations may reduce navigation directly. Time saved is capacity, not automatic cash savings | Time a representative sample, including corrections and context switching |
| Backlog age: p95 business hours of open document-review cases; decrease | Inferred likely KPI; queue delivery, high | Separate blocked/missing cases from actionable work and route by rule | Related E1 platform/efficiency initiatives; no queue SLA stated | P2 Conditional/Review supports routing; P1 requires a customer queue. Staffing and customer response remain dependencies | What proportion is waiting on reviewers versus borrowers or another team? |
| First-pass quality: files passing QA without rework / completed files; increase | Inferred likely KPI; operational quality, high | Standardize checks and retain evidence for each critical value | Related E1 credit/fraud controls; QA metric inferred | API source references or Atlas cited review can reduce avoidable rework directly; test false approvals separately | Which QA defects matter most, and how are reviewers calibrated? |
| Productive throughput: completed acceptable files / paid reviewer hour; increase | Inferred likely KPI; staffing efficiency, high | Combine classification, extraction and exception-only review | E2 expense discipline; throughput ownership inferred | API/Atlas can reduce document work. Include training, exception burden and peak mix; avoid double-counting handling-time savings | Does higher throughput persist on difficult files and peak days? |
| Repeat borrower contacts: additional document requests / applications; decrease | Inferred likely KPI; service consistency, medium | Show existing evidence and precise reasons for an additional request | Inferred company-goal alignment; no contact-rate target found | Atlas citations/overrides or API-backed case view may prevent requesting the same valid evidence twice. Customer messaging remains external; trust benefit is a hypothesis | How often do borrowers complain about repeated or contradictory document requests? |
| Policy-check exception rate: completed files with missed required document checks / audited files; decrease | Inferred likely KPI; execution consistency, high | Encode agreed checks and audit both automatic and reviewed paths | Related E1 fraud controls; process metric not explicitly reported | P2 Formula/Conditional/Review implements configured checks; API supplies facts to customer rules. Not a compliance guarantee or fraud authenticator | Test missing, conflicting and unreadable files; which must never pass automatically? |

### Elizabeth Canini — six likely KPIs

Assumed remit after November 2: credit policy, analytics and portfolio management (E3). No contact or current project responsibility is established. Portfolio KPIs matter even where Reducto's causal influence is weak.

| KPI and desired direction | Confirmed or inferred; role rationale and confidence | How to improve it | Company initiative / earnings linkage and evidence status | Reducto API / Atlas contribution, assumptions and limits | Validation question or test |
| --- | --- | --- | --- | --- | --- |
| Net credit loss rate: annualized net charge-offs / average net finance receivables; decrease at agreed risk/return | Inferred likely KPI; incoming credit-risk remit, high | Diagnose vintage/channel drivers and adjust underwriting using validated evidence | E2 explicit company metric, CEO opening, 10.9% Q3; personal target unknown | API/Atlas may improve document-derived inputs. Weak indirect link: macroeconomics, selection, pricing and servicing dominate; no loss-reduction promise | What share of losses is attributable to incorrect/missing document evidence? |
| 30-plus-day delinquency: 30+ delinquent receivables / ending receivables; decrease | Inferred likely KPI; portfolio monitoring remit, high | Monitor early stress by cohort and review policy/servicing interventions | E2 explicit company metric, CEO opening, 7.5%; personal ownership inferred | Document tools have weak indirect influence through origination evidence or a separately proven servicing workflow | Is there evidence document errors predict delinquency after controlling for cohort risk? |
| Confirmed document-fraud loss: net loss attributed to document fraud / relevant originations; decrease | Inferred likely KPI; credit/fraud exposure, medium | Define fraud taxonomy and combine fraud tools with evidence-led investigation | Related E1 enhanced fraud controls; no document-fraud loss rate reported | API supplies extracted evidence; Atlas can compare fields and route review. Neither is verified as authentication, tamper detection or liveness | Which fraud categories are in scope and is a labeled, adjudicated set available? |
| Legitimate-case escalation rate: legitimate files flagged by document checks / legitimate files; decrease at fixed detection sensitivity | Inferred likely KPI; risk/friction balance, medium | Calibrate check thresholds and compare reviewer outcomes | Related E1 step-up verification; no false-positive target found | API/Atlas enables explicit checks and source review, not a fraud score. Needs independent fraud labels and policy-controlled thresholds | What tradeoff between missed fraud and false escalation is acceptable? |
| Credit-input defect rate: audited decisions with materially wrong document-derived inputs / audited decisions; decrease | Inferred likely KPI; credit-policy evidence quality, high | Validate income/period/entity fields and retain the basis for exceptions | Related E1 scorecard and E3 credit-policy remit; input defect metric inferred | Direct document correctness via P1/P2; indirect decision impact. Customer owns affordability logic and policy | Which extraction errors materially change affordability or loan terms? |
| Risk-policy adherence: reviewed cases following required check/exception rules / sampled cases; increase | Inferred likely KPI; risk governance remit, high | Version approved rules and sample bypasses/overrides | Related E3 remit and E1 controls; personal scorecard not available | Atlas rule/review history or API plus customer audit store supports evidence. Complete audit coverage and retention require validation | Who approves rules and overrides, and can the pilot reconstruct a decision's evidence? |

### Harpreet (Harp) Rana — six likely KPIs

The CEO identifies him as Chief Financial and Administrative Officer in the October 28 call. Assume enterprise economics and investment discipline; this does not establish opportunity budget authority. The partial Clay name “Harp R.” is not needed to establish this identity.

| KPI and desired direction | Confirmed or inferred; role rationale and confidence | How to improve it | Company initiative / earnings linkage and evidence status | Reducto API / Atlas contribution, assumptions and limits | Validation question or test |
| --- | --- | --- | --- | --- | --- |
| Operating expense ratio: annualized G&A / average net finance receivables; decrease sustainably | Inferred likely KPI; finance remit, high | Separate structural expense, growth costs and avoidable document-handling spend | E2 explicit company metric, CFO financial review, 12.6% Q3; no personal target | API/Atlas may reduce one cost component. Indirect; denominator growth and accounting timing can move ratio without process savings | What expense pool is addressable, and which savings would appear in the P&L? |
| Fully loaded document unit cost: vendor, labor and integration run cost / acceptable completed files; decrease | Inferred likely KPI; investment economics, medium | Establish activity-based baseline and measure all recurring/rework costs | Inferred alignment with E2 expense discipline; unit cost not reported | Direct pilot cost accounting for either product; unknown volumes and exception mix constrain extrapolation | Can finance approve the cost allocation and distinguish pages from files? |
| Automation payback: implementation plus ongoing investment / realized periodic net benefit; shorten | Inferred likely KPI; capital allocation, medium | Scope a narrow pilot, track adoption and realized avoided spend | Inferred company-goal alignment; no project hurdle found | API/Atlas benefits require demonstrated handling reduction, adoption and integration cost. No price or payback committed | What hurdle, time horizon and evidence would finance accept? |
| Net income: quarterly net earnings in dollars; increase within risk appetite | Inferred likely KPI; CFO remit, high | Balance operating efficiency with funding and credit costs | E2 explicit company earnings discussion; personal target unconfirmed | Very indirect cost/revenue mechanism; document tooling is a small potential contributor, not an earnings forecast | Would benefits be cost avoidance, capacity for growth, or measurable funded-volume change? |
| Return on equity: annualized net income / average equity; increase sustainably | Inferred likely KPI; enterprise financial returns, high | Compare investments on risk-adjusted returns and capital use | E2 CEO discussion of returns; individual accountability inferred | Weak indirect fit via realized profits. Neither API nor Atlas sets leverage, capital allocation or credit policy | Is this initiative evaluated at project ROI, unit economics or enterprise return level? |
| Cost of funds: annualized interest expense / average debt; reduce subject to tenor and risk | Inferred likely KPI; finance remit, high | Optimize financing mix, maturity and liquidity | E2 CFO funding discussion; personal target unconfirmed | No defensible direct Reducto fit. A finance-document workflow would need separate evidence; do not invent a funding-cost benefit | Is financing-document review a real bottleneck? If not, exclude this from the Reducto case |

### Unfilled committee roles

The central fraud-operations owner, actual reviewer lead, capture/mobile owner, security evaluator, procurement owner and budget approver remain unnamed. Do not replace those gaps with a convenient executive name. Role-level hypotheses: fraud operations needs independently labeled false-positive/false-negative tests; security needs an agreed retention/access/deployment scope; the reviewer lead needs measured effort and defect rates. Ask Prabhash to identify these owners and confirm which shortlisted people are relevant before any outreach.



## 9. Reducto business case and evaluation plan

### Relevant customer examples

The live internal Customer Analysis sheet describes:
- **Greenlite, now Bretton:** varied KYC and financial-crime documents including passports, utility bills and bank statements. Use as a document-input analogue, not proof that Reducto provides its fraud decisions.
- **Basis:** financial statements, tax documents, bank records and receipts across varied formats. Use for extraction complexity, without inventing a consumer-lending outcome.

These are internal reference points. The sheet supplies no comparable Regional accuracy, cost or fraud-loss result. [Customer Analysis](https://docs.google.com/spreadsheets/d/1bjMuf_xCi4sFBL_T1aTYECqlYCsX93arnh8-dHOVbWM/edit)

### Directional economics

The form’s 50–150k monthly pages imply **600k–1.8m annual pages only if volume persists for twelve months**. Model gross review capacity as:

Annual pages × addressable share × reduction in handling time × minutes per addressable page ÷ 60 × loaded hourly cost.

| Input | Status |
| --- | --- |
| Monthly volume | Prospect estimate, 50–150k pages; verify scope and seasonality |
| Addressable share | Assumption: 25% / 50% / 75% |
| Handling-time reduction | Assumption: 20% / 35% / 50%; requires a benchmark |
| Baseline effort | Assumption: 0.5 minutes per addressable page |
| Loaded labor cost | Assumption: $45/hour |

| Scenario | Annual pages | Calculation | Gross annual capacity value |
| --- | --- | --- | --- |
| Conservative | 600,000 | 600,000 × 25% × 20% × 0.5 ÷ 60 × $45 | $11,250 |
| Base | 1,200,000 | 1,200,000 × 50% × 35% × 0.5 ÷ 60 × $45 | $78,750 |
| Higher adoption | 1,800,000 | 1,800,000 × 75% × 50% × 0.5 ÷ 60 × $45 | $253,125 |

This is illustrative capacity, not forecast cash savings or a price justification. It excludes software, implementation, capture/fraud vendors and ongoing review costs. The base case alone does not support a $100k annual purchase; the CRM amount must be qualified. Do not count avoided fraud losses, increased approvals or conversion uplift without customer evidence and controlled measurement.

**Tighten in discovery:** actual pages by document type and channel; pages per application and review unit; baseline manual effort/exception rate; loaded cost and displaced vendor spend. Then add verified latency, critical-field and fraud-test criteria.

### Proposed pilot

1. Choose one workflow and two or three document classes with Prabhash. Suggested starting point: income/residence intake, subject to his priority.
2. Request a representative, appropriately handled sample set including difficult images, missing pages and unknown classes. Obtain labeled expected values.
3. Separate classification/extraction acceptance from capture and fraud acceptance. Benchmark against the current workflow.
4. Measure critical-field exact match, classification errors, exception/review rate, processing time and unit cost. Set thresholds jointly before testing.
5. End discovery with a named technical owner, agreed sample delivery date and evaluation review date. These are proposed next steps, not commitments already made.

## 10. Sources and coverage

Public sources were reviewed on October 29, 2026 Eastern; machine retrieval timestamp is recorded in the [source registry](../../sources/SOURCES.md). The company IR Q3 URL was unavailable to the web reader, so the issuer’s Business Wire release carried by Nasdaq was used. The call transcript is a third-party reproduction of management remarks. No public financial statement was used as proof of borrower-document extraction quality.

| Source | Coverage and result |
| --- | --- |
| Salesforce | Account, one linked opportunity, one account Contact, six completed logged emails |
| Gmail | Company-name and domain searches; two messages in the accepted-meeting/agenda thread |
| Calendar | Full event readback, accepted attendees and submitted form |
| Slack | Exact company-name search across accessible channels; daily recap references and an empty older inbound result |
| Granola | July 1 onward, company/contact keyword search; no matching metadata/notes results; not a full transcript search |
| Gong | Account summary query July 1–October 29; zero calls/emails searched. Custom archive tools unavailable in this session; historical transcript discovery remains pending |
| Claude history | Available repository exports searched; no dedicated account match. No live Claude-history connector |
| Codex and ChatGPT history | Available exports and bounded recent app listing checked; no dedicated prior dossier. Full historical coverage unverified |
| Google Drive and Pages | Relevant Drive folder contained only .git; no relevant dossier in returned Pages matches. Search coverage is bounded |
| Public web | Latest earnings release and call, 2025 filing, appointment release, current borrower FAQ |
| Reducto | API documentation rechecked; live Atlas guide fetched. Former roadmap is deleted/blank. Customer-sheet rows reused from same-day baseline |
| Contact discovery | Three Clay title searches, four pages, 40 distinct profiles; seven-person shortlist including two public identities. Technical query capped at 25. Deepline unavailable; Apollo available but unused; no paid contact reveal |

No full customer meeting transcript was found or imported. The current chat has a [visible-message export](../../transcripts/codex/01a18abe-c674-74c8-a994-880adfd250f4.md): completed first turn plus returned messages from this ongoing rerun. Older cross-platform history remains partial; hidden reasoning and tool content are excluded.

**Refresh coverage:** opportunity/contact records are unchanged; Gmail returned the same two message IDs. Updated Granola notes search and the Gong summary window returned no activity. A public-only Slack overlap search returned no results and does not supersede the earlier broader-channel evidence. Calendar, earlier email bodies and customer analogues were reused. Public research remains targeted rather than exhaustive. See the [dated change report](../../updates/dossier/2026-10-30T032027Z.md) for windows and gaps.

**Running record:** update CURRENT.md, append TIMELINE.md, track owners/dates in NEXT-STEPS.md, and preserve new customer evidence under sources/ or transcripts/. Keep this dossier as the single account baseline. No new refresh schedule is created by this request.
