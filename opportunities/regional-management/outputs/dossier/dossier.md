# Regional Management opportunity dossier
Updated October 29, 2026, Eastern time. Public research window: July 31–October 29, 2026. Identity: Regional Management Corp. (NYSE: RM), regionalmanagement.com; consumer brand Regional Finance, regionalfinance.com. Internal seller research.

## 0. Deal state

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
- Prioritize an embedded API evaluation if the workflow must sit inside their lending application. An analyst workspace is a secondary option only if discovery establishes that need.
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

## 8. Buying committee and contact evidence

| Person or role | Established facts | Proposed relevance | Relationship status |
| --- | --- | --- | --- |
| Prabhash Verma | CRM title “Lending Products”; submitted requirements and accepted meeting | Discovery contact; potential evaluator, authority unconfirmed | Account/contact/opportunity owned by Vinnie |
| Elizabeth Canini | Incoming Chief Credit Risk Officer, effective November 2 | Potential risk stakeholder if this project touches credit/fraud controls | No record among the returned account Contacts; no relationship established |
| Lending engineering or architecture owner | Name unknown | Integration, latency, production ownership | Ask Prabhash to identify |
| Central fraud operations owner | Function publicly described; name unknown | Fraud definitions, labeled samples and escalation | Ask Prabhash to identify |
| Branch/digital operations owner | Project-specific owner unknown | Review workload, adoption and workflow metrics | Ask Prabhash to identify |
| Security, procurement and budget owner | Project-specific owners unknown | Deployment requirements and purchase process | Ask for the actual approval path |

Sources: [CRM contact](https://reducto.my.salesforce.com/003fn00000G0TPEAA3), [calendar form](https://www.google.com/calendar/event?eid=bXYwZ281b2ZrcDIzbXVkdTU1MThjazl1dnMgdmlubmllQHJlZHVjdG8uYWk), [appointment](https://thnews.marketminute.com/article/bizwire-2026-10-28-regional-management-corp-appoints-elizabeth-canini-as-chief-credit-risk-officer), [earnings call](https://www.fool.com/earnings/call-transcripts/2026/10/28/regional-management-rm-q3-2026-earnings-call-transcript/). Public executive roles do not establish deal sponsorship.

### Individual KPI evidence

**Prabhash: 0 verified personal KPIs.** The page-volume estimate is workload context, not a performance target. His four functional requirements do not state baseline accuracy, fraud loss, conversion, cost or latency targets. Discovery question: “Which measurable outcome are you personally accountable for here, what is its baseline, and who agrees that an evaluation has succeeded?”

**Canini: 0 verified personal KPIs for this opportunity.** Her appointment establishes a remit in credit risk, not a Reducto-specific objective or numeric target. No person-specific improvement lever or business-outcome link is established. Ask which risk leader will define acceptance criteria; do not presume access to the incoming executive.

Company context is separate: the CEO’s October 28 remarks discuss a 10.9% net credit loss rate, 7.5% 30-plus-day delinquency and a 12.6% operating expense ratio. These are company portfolio/expense measures, not Prabhash’s KPIs and not addressable Reducto outcomes without a causal test. [Earnings call](https://www.fool.com/earnings/call-transcripts/2026/10/28/regional-management-rm-q3-2026-earnings-call-transcript/)

Identity coverage: Salesforce and first-party engagement verify Prabhash’s work contact. Deepline tools were unavailable. Clay was available but unnecessary for that established identity. Apollo enrichment was not run; no new paid contact data was needed. Exact seniority, reporting line and budget authority remain open.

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
| Reducto | Current overview, classification/response and extraction docs; live customer sheet |
| Contact enrichment | Verified CRM contact reused; Deepline unavailable; Clay/Apollo not used |

No full customer meeting transcript was found or imported. The current chat has a [visible-session record](../../transcripts/codex/2026-10-29-dossier-session.md), not a claimed full app export.

**Running record:** update CURRENT.md, append TIMELINE.md, track owners/dates in NEXT-STEPS.md, and preserve new customer evidence under sources/ or transcripts/. Keep this dossier as the single account baseline. No new refresh schedule is created by this request.

