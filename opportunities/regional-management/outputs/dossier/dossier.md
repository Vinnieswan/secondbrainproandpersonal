# Regional Management opportunity dossier

## October 30 discovery — primary call evidence

[Full available Gong transcript](../../transcripts/meetings/gong/2371253645130633764.md), 12:01 PM EDT, supersedes the pre-meeting unknowns below where noted.

- **Existing test (01:03–05:44):** Prabhash is using the sandbox classification/extraction APIs following a Harvey referral. He showed an unreadable-document response; no measured evaluation result or root cause was established.
- **Workflow and volume (06:42–09:47):** current photo/document review is manual. He stated almost 700,000 loans annually and agreed with the seller's estimate of 5–6 documents per loan. These are loan/document counts, not pages or committed Reducto volume; reconcile with the earlier 50–150k pages/month estimate before sizing or pricing.
- **Requirements (02:55–04:04, 08:18, 18:53–24:35):** correct-document and image-quality feedback at capture time, ideally immediate and otherwise within seconds; normalized JSON; contextual exception flags, expiry checks, cross-document/application comparisons, confidence and citations. The allowed list contains many document variants. He questioned the need for splitting when uploads are constrained by category (13:40–14:05). This is not an agreed packet-first architecture.
- **Scope boundary:** Regional retains underwriting decisions and its internal engine (09:09, 18:53). Fraud/authenticity and native camera requirements remain separate capability questions; Vinnie explicitly said security-based authenticity verification is outside Reducto's scope (15:42). Seller suggestions about Atlas/document agents are proposals requiring technical validation, not tested delivery commitments.
- **Timing (27:46–28:22):** requirements/vendor direction in about a month; Prabhash accepted roughly December 1 for an architecture/recommendation. Intended market launch is late Q1/early Q2, with a dependency on a changing underwriting engine (next-year timing inferred from this October call). This does not confirm budget, purchase approval or the CRM close date.
- **Agreed follow-up (28:30–29:13):** Monday November 2 at 2 PM Eastern, with Vinnie to send a hold and bring a technical resource prepared on document agents/architecture. Agreement is on the call; two October 30 calendar searches found no matching follow-up. Invitation delivery/acceptance and technical attendee remain unverified. November 2 is EST (UTC−5).

No customer samples, approved pilot, named economic buyer, numerical success thresholds or measured ROI were established. Preserve the earlier simple Source → Extract seller-preparation instruction as historical; this call does not authorize execution or a new workflow.

Generated October 29, 2026, Eastern time. Updated December 3, 2026 (daily refresh; see the December 3 section at the end). Earlier update October 30, 2026 after discovery; refresh started 1:53 p.m. EDT (17:53 UTC). Public baseline: July 31–October 29; October 30 public-web refresh failed, so no newer-news claim is made. Identity: Regional Management Corp. (NYSE: RM), regionalmanagement.com; consumer brand Regional Finance, regionalfinance.com. Internal seller research.

## 0. Deal state

**Keep this master dossier as the single account baseline.** Regional Management Corp. and its Regional Finance brand belong in this project. No parallel dossier or project is needed.

| Item | Current evidence |
| --- | --- |
| Completed discovery | October 30, noon EDT; Prabhash and Vinnie; full available Gong and Granola transcripts preserved |
| Next conversation | Monday November 2, 2 p.m. EST agreed verbally; Vinnie to send a hold and bring a prepared technical resource. Invitation/attendee not verified |
| Contact | Prabhash Verma, Lending Products, pverma@regionalmanagement.com; actively tests classification/extraction APIs and is defining architecture/vendor requirements |
| Opportunity | Regional Management, New Business, Q4 2026; Salesforce still stage 0. Meeting Set; owner Vinnie Vaswani |
| Commercial fields | $100,000 amount and December 29 close date remain unqualified CRM values |
| Customer timing | Architecture by December, requirements/vendor direction in about a month; late Q1/early Q2 launch, interpreted as 2027 from call date, dependent on an underwriting-engine change |
| Volume | Original form: 50–150k pages/month. Call: almost 700k loans/year; customer agreed to seller estimate of 5–6 documents/loan. Different units and scope; unresolved |
| Prior use | Prabhash confirms sandbox classification/extraction testing and referral by a friend at Harvey. Unreadable response shown; configuration may be incomplete, but root cause and measured quality are unknown |
| Qualification gaps | No approved pilot, received sample set, named economic buyer, budget, success thresholds or technical owner. CRM NextStep/problem/solution/use-case/notes/annual-page-volume fields remain blank |

Sources: [October 30 call](../../transcripts/meetings/gong/2371253645130633764.md) (01:03–09:47, 27:46–29:13), [current CRM/calendar evidence](../../sources/2026-10-30T175345Z-refresh-evidence.json), [original meeting form](../../sources/calendar/2026-10-30-discovery.json). CRM read October 30; no CRM writes performed.

### Engagement history

| Date | Evidence | Implication |
| --- | --- | --- |
| October 13–21 | Logged seller follow-ups about an earlier test | Prior engagement preserved; emails alone did not establish test results |
| October 29 | Accepted discovery invitation and seller agenda | Warm inbound conversation |
| October 30 | Discovery completed; customer explained manual intake, API testing, scope and timing | Move to a technical fit review with representative documents and policy examples |
| November 2 | 2 p.m. Eastern follow-up agreed on the call | Seller still needs to verify invitation and technical attendee |

**Deal in one line:** Regional is designing a borrower-upload experience that flags unacceptable documents early and delivers normalized, traceable data to its own underwriting engine; architecture is needed by December, with capture, authenticity and policy-checking boundaries still to resolve.

**Seller preparation history:** the [simple Atlas Source → Extract Devin prompt](../atlas/Devin-prompt.md) remains a preparation artifact using this master dossier. The user requested no classification, splitting or demo execution for that preparation task. Customer discovery is broader; it does not authorize building or running a new workflow here. The call records seller demonstrations, distinct from work performed in this project.

## 1. Executive summary

- Regional earns interest and fees from consumer installment lending, insurance income and bank-partnership fees. Its own lending operations are the opportunity.
- **Confirmed problem:** photos/documents are reviewed manually. Prabhash wants wrong-category or unusable uploads flagged before they reach an underwriter, ideally during capture and otherwise within seconds.
- **Confirmed architecture boundary:** deliver normalized JSON per document type into Regional's existing/changing underwriting engine. Regional retains underwriting and income-calculation decisions and vendors.
- **Technical questions:** guided camera capture, policy-based document acceptance, contextual exception flags, confidence/citations and separate fraud authenticity checks. A mailer containing an address must not automatically count as acceptable address proof.
- **Recommended path:** API-led intake and extraction evaluation. Discuss document agents for scoped policy judgment only after confirming availability and testing examples. Atlas was shown by the seller; it is not a customer-selected underwriting platform.
- **Next milestone:** technical follow-up agreed for November 2 at 2 p.m. EST; invitation and technical attendee still unverified. Obtain policies, representative samples and measurable acceptance criteria.
- **Value proposition:** turn borrower uploads into usable, cited data and actionable document exceptions before underwriting, then measure reduced rework and faster feedback.

Evidence: [October 30 call](../../transcripts/meetings/gong/2371253645130633764.md); [corroborating Granola transcript](../../transcripts/meetings/granola/12d2b2c5-4217-45b5-b179-90900fd993fb.md). Product promises and ROI remain subject to validation.

## 2. Business and revenue lines

Regional lends to consumers who often have limited access to mainstream credit. Large and small installment loans produce interest and fees; optional payment/collateral insurance contributes additional income. The 2025 filing reports $382.9 million of large-loan interest and fees, $196.0 million from small loans and $45.6 million of net insurance income. These are distinct revenue lines, not a complete segment-margin analysis. The branch network remains central to origination and servicing. [2025 Form 10-K, Item 1](https://www.sec.gov/Archives/edgar/data/1519401/000119312526061549/rm-20251231.htm)

Regional Finance currently operates online and through branches in 20 states. [Company appointment release, October 28](https://thnews.marketminute.com/article/bizwire-2026-10-28-regional-management-corp-appoints-elizabeth-canini-as-chief-credit-risk-officer)

The latest quarter ended September 30, 2026: revenue was $178.8 million, receivables $2.2 billion, and large loans represented 78.8% of the portfolio. Auto-secured loans are part of that large-loan book, not an additional segment to add to it. [Q3 release, October 28](https://www.nasdaq.com/press-release/regional-management-corp-announces-third-quarter-2026-results-2026-10-28)

## 3. Recent developments and meeting relevance

**October 30 refresh:** the public-web search and direct opens failed. The following public facts retain their October 29 verification dates. The customer confirmed a changing underwriting engine and December architecture target, but did not establish that this is the same program as the publicly announced Q4 branch rollout. Validate that connection.

**October 28 earnings update.** Regional reported expansion of its Column N.A. partnership, a Q4 rollout of its new branch origination platform, and AI-enabled collections tools. It also discussed scaling the digital lending channel launched in July. These make document handoffs and integration timing useful discovery topics; they do not establish Reducto budget. [Q3 release, Strategic Highlights](https://www.nasdaq.com/press-release/regional-management-corp-announces-third-quarter-2026-results-2026-10-28)

**Fraud-control context.** On the October 28 call, management described controls introduced in June: third-party fraud scores, step-up identity verification and a central fraud operations team. The announcement is recent; the control initiative began before this research window. Ask whether Prabhash’s request extends those controls or addresses a separate workflow. [Earnings-call transcript, CEO remarks](https://www.fool.com/earnings/call-transcripts/2026/10/28/regional-management-rm-q3-2026-earnings-call-transcript/)

**Credit leadership change.** Elizabeth “Liz” Canini was appointed Chief Credit Risk Officer effective November 2, 2026. She has not yet started as of this brief. Confirm who can approve evaluation requirements during the transition. [Appointment release](https://thnews.marketminute.com/article/bizwire-2026-10-28-regional-management-corp-appoints-elizabeth-canini-as-chief-credit-risk-officer)

**Earlier context, not a new event:** July’s digital launch predates the July 31 window boundary. It remains relevant to mobile document capture, but should not be presented as an October launch.

## 4. Where Reducto can help

The strongest supported fit is embedded classification and schema-based extraction with source evidence. Existing [API documentation](https://docs.reducto.ai/overview) was verified October 29; October 30 revalidation failed. The [live Atlas guide](https://app.notion.com/p/3ab4a78a1c8780a383aaf889fd181b65) was successfully fetched again and remains last edited October 21. Customer requirements are not evidence that every requested capability is available.

| Requirement from discovery | Proposed contribution | Boundary and validation |
| --- | --- | --- |
| Reject wrong-category submissions | Test Classify against the customer's accepted-document taxonomy and negative examples | Acceptability depends on policy, not merely whether an address or ID field is present. Measure false acceptance and false rejection |
| Return usable lending inputs | Extract agreed fields into normalized JSON with source citations | Establish schemas, null behavior, confidence semantics, critical-field accuracy and integration contract |
| Immediate capture feedback | Evaluate post-upload API response time separately from the mobile capture experience | On-device/pre-shutter classification, edge alignment, auto-cropping and native camera SDK remain unverified; no latency guarantee |
| Explain suspicious or inconsistent content | Extract relevant facts and test scoped policy checks; compare DOB/application values where defined | Exact field equality is deterministic. Open-ended anomaly spotting needs a labeled test set and human escalation; an ordinary future expiry date is not itself proof of fraud |
| Reject fabricated/AI-generated documents | Supply evidence to a separately qualified authenticity provider | Vinnie explicitly said Reducto cannot provide authenticity verification; Socure was a seller suggestion, not a selected vendor or verified integration |
| Preserve current underwriting | Deliver structured evidence and exceptions to Regional's engine | Prabhash explicitly excludes Reducto from making underwriting decisions; existing income-calculation vendors stay in the architecture |

Evidence: [October 30 call](../../transcripts/meetings/gong/2371253645130633764.md) (02:55–09:47, 13:40–24:35). [Classify](https://docs.reducto.ai/classify/overview), [Extract](https://docs.reducto.ai/extract/overview) and [classification response semantics](https://docs.reducto.ai/classify/response-format) remain the prior verified API references. Classification scores are not calibrated authenticity probabilities. Validate extraction confidence separately; a displayed score is not a measured error guarantee.

### API, Atlas and document agents

**API path — leading recommendation:** category-specific upload → classification/acceptability evaluation → schema extraction with citations → Regional's application and underwriting engine. Keep capture guidance and independent authenticity checks as explicit adjacent components. Prabhash does not currently see a splitting use case because customers upload into designated categories. Do not make packet splitting a prerequisite.

**Atlas — optional process/review surface:** the current guide documents extraction, deterministic Formula/Conditional steps, grouping and Review with source evidence. It can illustrate field comparisons and review, but the customer has not selected a separate workspace or moved underwriting into Atlas. Confirm integration, retention, reviewer ownership and tenant availability before proposing production architecture.

**Document agents — technical validation required:** the seller proposed them for policy-based judgment across many document variants. The live guide says the Agent node is in **limited release**, with scoped judgments across documents/fields. This does not establish a generally available embedded API, availability in Regional's tenant, authentication capability, acceptable latency or tested performance. Have the technical resource distinguish the actual available product surface from the seller's proposal. [Guide snapshot](../../sources/product/atlas-guide-2026-10-30.json)

Atlas retains documents and run history; API deletion terms cannot be assumed for Atlas. The prior API roadmap was deleted/blank on October 29 and was not rechecked here. No named incumbent OCR, camera SDK or authentication vendor was confirmed by the customer.

## 5. Document sources ranked by volume and consequence

The call confirms identity, address, income and auto-collateral evidence. The priorities below are evaluation recommendations; per-type volumes and error rates remain unknown. Prabhash described many acceptable variants, including 15–20 possible address-proof types. Obtain the actual policy list rather than treating an approximate count as the complete taxonomy.

| Priority | Customer examples | Why evaluate | Candidate output / test |
| --- | --- | --- | --- |
| 1 | Address proof: utility bill, bank statement, lease; negative example: SoFi mailer | The clearest customer pain is accepting the right evidence rather than any page with an address | Document category, relevant address/date, policy reason and citation; mailer must not pass solely for containing an address |
| 2 | Driver's license, state ID, passport | Wrong category, image quality, expiry and mismatch flags | Visible identity fields with citations; DOB/application comparison; authenticity assessed separately |
| 3 | W-2, paystub, 1099; bank statement for downstream income calculation | Structured inputs feed Regional's engine and existing vendors | Agreed amounts, periods and identifiers; distinguish current/YTD values and missing evidence |
| 4 | Title, registration, proof of insurance, state inspection | Confirmed auto-collateral document scope | Vehicle/owner/policy fields, subject to sample and schema validation |
| 5 | Vehicle, odometer and VIN-plate photos | Customer explicitly wants image capture and potentially damage context | Validate whether visual interpretation is supported; do not equate OCR/parsing with damage assessment |

Source: [October 30 call](../../transcripts/meetings/gong/2371253645130633764.md) (01:40–05:11, 09:09–09:47, 14:05–15:29, 24:22–24:35). The [borrower FAQ](https://regionalfinance.com/support/frequently-asked-questions) remains public context, last checked October 29. Tax-return/schedule and servicing workflows remain possible later extensions, not agreed pilot scope.

### Representative test set to request

Include valid variants and near misses: mailer versus accepted address proof; unrelated image versus ID; blur/glare/cropped ID; expired versus legitimately future-dated ID; missing critical field; DOB mismatch against supplied application data; income-document column ambiguity; and an auto document/photo if prioritized. These are proposed test cases, not established failure rates. Separate deliberate authenticity attacks into a qualified fraud-provider test.

## 6. Document-dependent automation opportunities

- **Confirmed customer goal:** automate currently manual upload checks and extraction, returning an explainable result early enough for the customer to correct the submission.
- **Confirmed handoff:** normalized JSON by document type into Regional's underwriting engine. Underwriting logic and third-party income/fraud data remain Regional's responsibility.
- **Proposed document-policy evaluation:** use the supplied acceptance policy to assess variants without writing a separate if/else branch for every layout. Document-agent availability and behavior need technical validation.
- **Optional comparison expansion:** Prabhash originally expected the underwriting engine to compare fields across documents/application data; he was receptive to Reducto assisting if supported. This is exploratory, not committed scope.
- **Deferred opportunities:** mixed-packet splitting and collections assistants lack a current customer priority. Public collections investment alone does not prove a document-AI use case.

Source: [October 30 call](../../transcripts/meetings/gong/2371253645130633764.md). No production Reducto deployment, approved pilot or measured customer benchmark exists in the retrieved evidence.

## 7. Workflow business case

| Workflow | Current customer evidence | Proposed contribution | Measure before claiming value |
| --- | --- | --- | --- |
| Capture/upload | Phone photos reviewed manually; wants feedback during capture or within seconds | Clear feedback after supported checks; qualify capture provider separately | Upload-to-feedback p50/p95 latency, repeat-upload rate and unusable-image rate |
| Category and policy acceptance | Wrong documents should not reach underwriting; many acceptable variants | Classify and evaluate acceptance against a defined policy | False accept/reject rates by class; reviewer agreement; reason correctness |
| Extraction | Existing sandbox testing; normalized JSON required | Schema extraction and field/source linkage | Critical-field exact match, missingness, citation localization and correction time |
| Contextual exceptions | Expiry anomalies and DOB/application mismatches requested | Deterministic comparisons where specified; scoped judgment evaluation where needed | Flag precision/recall against reviewed labels; escalation load |
| Underwriting handoff | Customer's engine is changing; remains system for decisions | Stable data contract and evidence delivery | End-to-end latency, failed jobs/retries and integration readiness |
| Operating effort | Manual baseline confirmed, effort unmeasured | Reduce reading, keying and avoidable resubmissions | Minutes per application/document, review rate and fully loaded unit cost |

All outcome measures above are proposed. The call established neither numeric baselines nor acceptance thresholds. Greenlite/Bretton and Basis remain internal input analogues from the prior customer-sheet review, not proof of authentication or Regional outcomes.

## 8. Buying committee and contact KPI hypotheses

**Seven leading contacts; only Prabhash is a verified opportunity participant.** The others are candidates to validate with him, not a confirmed committee. All hypotheses below are private seller analysis. No personal numeric target or budget authority was found. Current-employer titles from Clay are provider assertions; role and project ownership still need customer confirmation.

### Discovery coverage and ranked shortlist

Three Clay current-employer searches returned 40 distinct profiles: initial API/product search 3, Atlas/business search 12, and a technical follow-up 25 over two pages. Each task's context was retrieved; no enrichment remained pending. The technical search reached its configured 25-person cap, so this is bounded coverage. Public sources added the incoming risk executive and independently identified the CFO. The partially named provider CFO record remains audit-only, without an unsupported identity merge. Deepline was unavailable. Apollo was available but unnecessary for this scope; no email/mobile reveal was requested or performed. Clay did not report credit consumption.

[Discovery evidence and queries](../../sources/contacts/2026-10-30T032027Z-clay.json) · [Master state](contact-master-state.json) · [Contact CSV](contacts.csv). The CSV contains 7 shortlist, 33 bench, 1 excluded and 1 identity-audit record; the only known work email is the existing CRM contact's. Full-profile keyword matching was not performed.

Ranks below are separate product relevance ranks within this shortlist, not authority rankings.

| Person, title and source | Proposed workflow and role | API relevance | Atlas relevance | Confidence and relationship | Next validation |
| --- | --- | --- | --- | --- | --- |
| [Prabhash Verma](https://reducto.my.salesforce.com/003fn00000G0TPEAA3), Lending Products; CRM and [Clay profile](https://www.linkedin.com/in/prabhashverma/) | Borrower intake; confirmed active API evaluator and requirements/architecture lead | #4 discovery-fit rank, high: active API evaluator; first deal contact | #2 prior discovery rank, conditional: separate Atlas workflow not selected | Identity high; requirements/architecture remit now supported by the call, budget authority unknown. Vinnie owns known account/contact/opportunity | Who owns capture, underwriting integration and approval of your architecture recommendation? |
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

**Updated remit:** Prabhash is actively testing the APIs and defining requirements/vendor direction and an architecture by December. This is direct customer evidence of evaluation responsibility, not budget authority. His personal numeric targets and metric ownership remain unconfirmed. Source: [October 30 call](../../transcripts/meetings/gong/2371253645130633764.md) (01:03–01:36, 27:46–28:22). The six hypotheses below prioritize the newly confirmed workflow.

| KPI and desired direction | Confirmed or inferred; role rationale and confidence | How to improve it | Company initiative / earnings linkage and evidence status | Reducto API / Atlas contribution, assumptions and limits | Validation question or test |
| --- | --- | --- | --- | --- | --- |
| Upload-to-feedback latency: p50/p95 seconds from image submission to actionable result; decrease | Inferred likely KPI, high relevance; customer requests immediate or seconds-level feedback, without a numeric SLA | Separate capture, upload, classification and extraction timing | E1 digital/origination modernization; exact program linkage unconfirmed | API integration is leading fit. Atlas/Agent timing unbenchmarked; pre-shutter on-device capability unverified | What p95 deadline applies on representative mobile networks, and can extraction finish asynchronously? |
| Wrong-document acceptance and valid-document rejection: errors / labeled submissions in each group; decrease both | Inferred likely KPI, high relevance to mailer/ID examples | Agree policy labels and test valid variants plus near misses | E1 fraud controls and modernization, inferred relationship | Classify and scoped policy checks may help. Agent availability/performance and reviewer fallback must be verified; not authenticity proof | Who labels acceptable evidence and what error limits apply by class? |
| Manual document-review rate: applications requiring manual document checks / processed applications; decrease safely | Inferred likely KPI, high workflow relevance; all-manual baseline is qualitative | Automate validated cases and explain exceptions | Inferred efficiency alignment, no personal target | API evidence/citations support customer reviewers; Atlas Review optional. Underwriting remains separate | What is current effort and review coverage, and which mistakes require mandatory review? |
| Repeat-upload rate: applications needing another upload / applications with uploads; decrease | Inferred likely KPI, high relevance to capture feedback | Explain wrong type, unreadable image and missing evidence distinctly | Inferred digital-experience alignment, no reported rate | APIs can supply document results; camera guidance/native SDK unverified | What triggers resubmission today and how often does a second upload succeed? |
| Critical-field handoff quality: correct required values / labeled required values, with missingness reported separately; increase | Inferred likely KPI, high relevance to normalized JSON | Use representative schemas, explicit nulls and cited review | E1 platform modernization; customer confirms engine dependency | Extract supplies evidence; exact comparisons may run in customer engine. Fraud judgments and lending decisions excluded | Which fields are critical, what is the JSON contract, and who owns integration testing? |
| Cost per completed application: attributable document-processing cost / completed applications; decrease | Inferred likely KPI, medium relevance; cost responsibility unknown | Measure labor, retries, capture/fraud vendor costs and integration overhead | E2 operating-expense ratio is company-level; personal ownership inferred | API/Atlas document effort is a direct cost lever; cash realization depends on avoided spend/redeployment | Who owns the baseline and what costs are actually avoidable? |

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

**October 30 sizing gate:** retain the earlier scenarios only as illustrations. Almost 700k annual loans × 5–6 documents implies roughly 3.5–4.2m documents/year if the counts share a population; it does not establish pages, applications in pilot, or Reducto volume. Do not overwrite the 50–150k monthly page estimate or rerun pricing/ROI until Prabhash reconciles channels, population, pages/document and adoption scope. Granola renders “$700K,” but the question and Gong transcript establish a loan-count discussion.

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

**Resolve in technical follow-up:** actual pages by document type and channel; pages per application and review unit; baseline manual effort/exception rate; loaded cost and displaced vendor spend. Then add verified latency, critical-field and fraud-test criteria.

### Proposed technical evaluation

1. Use the agreed November 2 conversation to confirm the capture/API/engine architecture and identify the technical owner. No pilot has been approved.
2. Start with the customer's clearest acceptability example: valid address proof versus a mailer, plus one identity and one income type if agreed. Request policy text, labeled samples and expected JSON.
3. Separate category/quality checks, extraction, explicit field comparisons, open-ended policy judgment and authenticity into individually testable requirements. Do not make splitting a default step.
4. Set error and latency thresholds before testing. Measure false acceptance/rejection, critical-field accuracy, missing values, citation quality, review effort and full unit cost. Assess agent and camera capabilities with the technical resource.
5. Confirm sample owner/date, integration and risk owners, architecture milestones and a review date. The December architecture target is a customer plan; budget, procurement and purchasing date remain unknown.

## 10. Sources and coverage

This refresh started October 30 at 1:53 p.m. EDT. It incorporates the already-synced Gong discovery record, a newly retrieved full available Granola transcript and notes, and two new automated meeting emails. These describe **one meeting**, not independent opportunities or additional calls.

| Source | Current coverage |
| --- | --- |
| Gong | Full available October 30 transcript already preserved by the archive sync at 17:06 UTC; 18 source chunks verified there. Reused from latest private GitHub state; custom archive tools not callable in this session |
| Granola | October 28–30 company/contact search exhausted; one meeting found. Full notes and 37,827-character transcript returned, truncated=false; original labels preserved |
| Gmail | October 28 onward company/domain/name search exhausted: four messages, including two previously saved and new Gong/Circleback notifications. New full text MIME bodies retained with tracking/access URLs redacted |
| Salesforce | Exact opportunity and all account Contacts refreshed: one Contact; stage 0 and $100k/December 29 fields unchanged; key qualification fields blank. Broader account/activity data reused |
| Calendar | Domain search October 30–November7 and Regional search November 2 exhausted; only original discovery found, no matching follow-up invitation verified |
| Slack | Public exact company-name overlap after October 28: zero results, exhausted. Earlier private-channel baseline retained, not rechecked |
| Public web | Search and direct IR/API-doc opens failed with empty error responses. Prior October 29 public evidence retained; no successful checkpoint advance or claim of no new news |
| Reducto product | Live Atlas guide re-fetched, unchanged October 21 edit date. Agent node limited release. Prior API docs/customer analogues reused; no tenant test |
| Contacts | Prior 40-profile, seven-person shortlist reused. Prabhash's remit/KPI hypotheses updated from direct call. No new named stakeholder or role change required re-enrichment. Deepline unavailable; Clay/Apollo available but unused this run; no paid lookup |
| Codex / ChatGPT | Current verified thread's six returned turns read, pagination exhausted; app snapshot stops before this request. Bounded recent 50-thread listing found the same account thread; repository exports retained. Current visible request saved separately; older cross-platform coverage remains partial |
| Claude | No live history connector; prior repository coverage retained. No claim of an exhaustive search |
| Drive / Pages | Earlier lookup reused; no new page or account dossier created |

Sources: [Gong transcript](../../transcripts/meetings/gong/2371253645130633764.md), [Granola transcript](../../transcripts/meetings/granola/12d2b2c5-4217-45b5-b179-90900fd993fb.md), [meeting emails](../../sources/email/2026-10-30-meeting-notifications.json), [refresh evidence](../../sources/2026-10-30T175345Z-refresh-evidence.json), [source registry](../../sources/SOURCES.md), [change report](../../updates/dossier/2026-10-30T175345Z.md).

**Running record:** CURRENT.md, TIMELINE.md and NEXT-STEPS.md carry the latest context and commitments. This master remains the single dossier. No outreach, CRM change, workflow execution or new refresh schedule is implied.

## November 3, 2026 — technical evaluation with Prabhash, Ryan and Omar

[Full available Gong transcript](../../transcripts/meetings/gong/5983182100209660226.md). All 23 exposed chunks verified; 35,928 characters. This call supersedes earlier speculation that a Document Agent is the selected first implementation.

- **Near-term scope (26:26–32:41):** Prabhash says general classification, extraction and highlighting uncertain/yellow cases for underwriters would be enough initially, with humans continuing review. Priority examples are rejecting a cat as ID and rejecting an unacceptable foreign ID. Splitting is not a major use case. Classification-score optimization is a later phase.
- **Architecture choice (22:27–25:54; 32:10):** he is weighing a standalone document agent against feeding Reducto primitives into a broader decision engine combining application, DMV and credit-bureau information. No agent/Atlas architecture is selected. Omar offers either approach; agent capabilities and self-improvement remain seller positioning to evaluate.
- **Authenticity (31:39):** Prabhash explicitly needs a different solution for AI-generated/fraudulent documents. Classification is not proof of authenticity.
- **Samples/legal gate (30:38–30:57; 33:08):** customer documents require the mutual NDA/legal process first. Prabhash asks for the Reducto signer; Vinnie offers to resend Mark's email. No signed NDA or received samples are established by this call.
- **Evaluation support (29:09–30:38; 33:08–34:40):** Omar offers access to a beta evaluation tool; Ryan/Omar request documents and expected outputs/ground truth. Vinnie proposes assisted classify/extract pipelines and one or two weeks of tests after the NDA and documents. Prabhash will work through the options and seek support. Existing Studio API access is acknowledged; beta enrollment, test kickoff and quantitative acceptance thresholds are not verified.
- **Timing (32:59; 34:40):** Prabhash reiterates architecture and vendor-list finalization by year-end 2026, with use beginning early next year. This broader latest wording does not prove acceleration from the earlier late-Q1/early-Q2 2027 launch dependency. Budget, signed order and delivery date remain unqualified.

Next: complete NDA routing, obtain representative allowed/disallowed documents plus ground truth and policy, define classification/error-review criteria, and confirm whether Regional or Reducto owns agent reasoning. No outreach, legal execution or CRM mutation was performed by this import. Prior dated evidence remains historical below.

## December 3, 2026 refresh — photo-test step and sent follow-up

[Change report](../../updates/dossier/2026-12-03T152600Z.md). Supersedes the November 3 section's open next step where noted; earlier evidence stays as history.

- **Latest customer-stated next step (seller-reported):** shortly before Thanksgiving, Prabhash told Vinnie by phone that he wants to test whether Reducto can describe photos, starting while the mutual NDA is signed. No recording exists; date unrecorded. This narrows the interim evaluation to photo description (vehicle/odometer/VIN/ID photos are already in the document scope). Reducto's handling of full-frame phone photos for this purpose is not yet verified; Ryan to confirm before a test.
- **Follow-up sent December 2, 4:14 p.m. ET:** [short email](../../sources/email/2026-12-02-sent-photo-test.md) asks for a handful of pre-NDA-safe photos with what he wants described, offers a call next week with Ryan, and names Mark as Reducto MNDA signer. A Dec 2 phone attempt went unanswered. No reply as of December 3, 10:26 a.m. ET.
- **Still open:** no NDA receipt/signature found in #deal-desk; no photos or samples received; no session booked; no Gong or calendar activity since November 3. CRM (seller-directed): $100K, Best Case, Scope, December 15 close; the buyer's stated year-end target is architecture/vendor-list finalization, not signature.
- **Contact note:** Prabhash's ZoomInfo-sourced mobile (added to Salesforce Nov 16) carries a DNC flag. Confirm with RevOps whether that limits calling an engaged evaluator; his six KPI hypotheses are unchanged.
- **Company news since November 14:** routine only (Nov 17 Stephens conference fireside chat; $0.30 dividend payable Dec 16). No new 8-K, securitization or leadership change found.

