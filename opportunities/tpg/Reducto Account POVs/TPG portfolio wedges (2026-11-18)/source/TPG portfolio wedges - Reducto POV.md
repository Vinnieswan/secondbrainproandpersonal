# Reducto Account POV: TPG portfolio wedges
_2026-11-18 · 7 companies_

## How fit is scored

Fit combines how well the account matches Reducto's ICP (six signals: AI on documents, complex documents, accuracy stakes, document volume, general AI maturity, compliance) with timing (funding, a shipped document-AI feature, a senior AI hire, or a partnership in the last ~6 months).

- **HOT**: strong fit and a live timing signal. Reach out now.
- **WARM**: strong fit but quiet, or a moderate fit with a timing signal.
- **COOL**: moderate fit, no urgency.
- **COLD**: weak fit and quiet.
- **EXCLUDE**: a competitor or no document workflows.

Each account's "Why this fit" line states what was seen and what was missing.

---

## AvidXchange
avidxchange.com · Accounts payable software and payments · ~1,500+ (corporate fact sheet, updated February 2026) people · Buyer: PRODUCT · Fit: HOT

TPG-controlled AP automation and payment platform serving mid-market businesses and ERP partners. Acquisition closed October 15, 2025; Corpay September 2026 10-Q still reports TPG holding approximately 56% of the partnership, Corpay approximately 35%, with management holding the remainder.

**Why this fit:** HOT technical fit: all six ICP signals observed and October 2026 embedded AI invoice rollout provides timing. Sales readiness remains unqualified: proprietary extraction already exists, with no verified Reducto introduction, dissatisfaction, corpus, budget, or willingness to buy.

**Dossier**

- Documents: Supplier invoices, purchase orders, receipt data; handwritten invoices and long invoice line-item tables are explicitly addressed in current product pages.
- Edge cases: Observed: handwriting and invoices reaching approximately 100 line items. Proposed benchmark strata, inferred rather than admitted failures: unseen supplier layouts, degraded scans, multipage tables, and line-item continuation across pages.
- Volume: Current AI page states millions of invoices monthly. Corporate fact sheet reports 79.6M transactions processed in 2025, which must not be relabeled as invoices or pages. It lists 8,000+ buyers and 1,500+ employees.
- AI / ML use case: Invoice capture, history-based exception reduction, PO line matching, approval recommendations, and embedded AP as a Service.
- Current approach: Confirmed proprietary invoice-extraction algorithm plus human expert indexing and review. AI page labels extraction 99.2% in a heading and 99%+ in body text; these are vendor claims and do not disclose pre-review accuracy or labor cost. Historical 2025 filing identifies Azure public-cloud hosting; this does not establish Azure Document Intelligence or another third-party OCR supplier. No named OCR engine supplier verified.
- Consequence if wrong: Inference: incorrect header or line-item values can create downstream matching exceptions, coding errors, delayed approvals, or wrong payments; expert indexing creates operational cost. Existing controls and human review already mitigate those risks.
- Signals: ai_ml_on_documents: Current product explains AI invoice capture. (observed); complex_documents: Handwritten invoices and approximately 100 line-item invoices. (observed); accuracy_requirements: Customer approvals retain final control; extraction is expert-validated; financial controls described. (observed); high_document_volume: Millions of invoices monthly stated. (observed); ai_ml_usage_general: Approval agents and pattern-based recommendations. (observed); compliance_audit: Explicit invoice audit trails; security page names PCI DSS, NIST and COSO as guiding standards. (observed)
- Recent events: 2026-10-28: FRONTSTEPS embedded AI invoice automation announced; November 1 broad availability was planned. https://www.avidxchange.com/press-releases/frontsteps-and-avidxchange-announce-exclusive-embedded-partnership-to-simplify-accounts-payable-in-frontsteps-manager/; 2026-06-04: Wade Fairey appointed COO with an operational scaling remit. https://www.globenewswire.com/news-release/2026/06/04/3306917/37161/en/payments-and-fintech-leader-wade-fairey-joins-avidxchange-as-chief-operating-officer.html; 2026-02-05 (outside last six months): ERP updates explicitly use OCR and AI for PO/invoice-line matching. https://www.avidxchange.com/press-releases/avidxchange-modernizes-ap-workflows-with-enhanced-integrations-for-leading-financial-platforms/; 2025-04-02 (historical): AI approval, PO matching and capture enhancements launched. https://www.avidxchange.com/press-releases/avidxchange-unveils-new-ai-agents-to-elevate-accounts-payable-processes/

**Point of view**

- Biggest pain: Hypothesis: the residual invoice formats requiring expert indexing may cost more to process as embedded distribution expands.
- Where it breaks: Proposed test boundary is extraction before expert indexing for difficult invoices; actual failure rates and failure classes have not been disclosed.
- If unfixed: Hypothesis: manual correction capacity grows with volume or limits service margin; there is no verified evidence the existing service is failing.
- Why Reducto: Test Parse and Extract as an additional extraction path for hard invoices, using structured fields, table handling, confidence and citations. Leave AvidXchange matching, approvals, supplier network and payments in place. Fit is a reason to benchmark, not proof Reducto outperforms their proprietary system.
- Recommended angle: Brian Goffman to TPG account team (John Flynn/Tim Millikin named in closing release), then invoice-capture engineering and expert-indexing operations. Pair an operations sponsor with the ML owner. Lead with cost per correctly captured exception invoice.

**3 ways Reducto helps**

1. Accurately extract invoice line items for embedded AP workflows.
   Why: Embedded ERP distribution creates additional volume for the existing capture service.
2. Handle handwritten supplier invoices before expert indexing review.
   Why: Handwriting is explicitly covered today; test labor savings without promising displacement.
3. Return cited invoice fields for faster exception resolution.
   Why: Source location can make corrections faster if their reviewers find it useful.

**Messaging building blocks**

Leader opener: Which invoices still consume the most expert-indexing time? Asking because your embedded AP rollout makes cost per correctly captured invoice a useful place to test additional extraction capacity.
Doer opener: How does capture accuracy change before expert review on unseen supplier layouts? Asking because that is where an additional parsing path may reduce corrections without changing your matching agents.

Extra angles:
- Trigger event: October 28, 2026: FRONTSTEPS embedded invoice automation announced, with broad availability planned for November 1. Announcement states invoice capture, GL/PO matching and approval routing are embedded.
- Peer / proof: No directly comparable approved AP-platform proof point verified for this account. Use the difficult-table capability and a corpus evaluation; do not borrow unrelated customer percentages.
- Insight line: Customer-visible capture accuracy and the labor required to achieve it are different measures.
- Value hypothesis: Reduce expert-indexing minutes on difficult invoices while preserving accepted payment-field accuracy.
- Subject lines: expert indexing on difficult invoices; capture cost behind embedded AP; unseen supplier layouts

**Example messages** (rewrite in your own voice, swap in your real offer)

Example LinkedIn message:
Which invoice formats still take the most expert-indexing time? Your embedded AP expansion made me curious whether an additional extraction path could lower correction effort while keeping accepted-field accuracy steady.

Example email:
Subject: expert indexing on difficult invoices

Hi {first},

Which invoice formats still take the most expert-indexing time?

The FRONTSTEPS embedded rollout made me wonder whether those invoices are a useful place to measure capture economics. AvidXchange already has proprietary extraction and matching, so I would start with a small sample of difficult invoices before expert review.

Reducto can return structured invoice fields with source citations for a side-by-side test. The useful measures would be accepted-field accuracy, reviewer minutes and total cost per correct invoice.

Would the capture owner be open to defining that test?

**Paste-ready**
USE_CASE_1: - Accurately extract invoice line items for embedded AP workflows.
USE_CASE_2: - Handle handwritten supplier invoices before expert indexing review.
USE_CASE_3: - Return cited invoice fields for faster exception resolution.
OPENER (leader): Which invoices still consume the most expert-indexing time? Asking because your embedded AP rollout makes cost per correctly captured invoice a useful place to test additional extraction capacity.
OPENER (doer): How does capture accuracy change before expert review on unseen supplier layouts? Asking because that is where an additional parsing path may reduce corrections without changing your matching agents.

**Sources**

- https://www.avidxchange.com/press-releases/tpg-corpay-complete-acquisition-of-avidxchange/
- https://investor.corpay.com/node/20636/html
- https://www.avidxchange.com/ai-in-accounting-and-finance/
- https://www.avidxchange.com/solutions/invoice-automation-software/
- https://www.avidxchange.com/press-releases/frontsteps-and-avidxchange-announce-exclusive-embedded-partnership-to-simplify-accounts-payable-in-frontsteps-manager/
- https://www.avidxchange.com/press-releases/avidxchange-modernizes-ap-workflows-with-enhanced-integrations-for-leading-financial-platforms/
- https://www.globenewswire.com/news-release/2026/06/04/3306917/37161/en/payments-and-fintech-leader-wade-fairey-joins-avidxchange-as-chief-operating-officer.html
- https://www.avidxchange.com/wp-content/uploads/2026/03/Corporate-Fact-Sheet-Update_2_11_26.pdf
- https://www.avidxchange.com/security/
- https://www.avidxchange.com/about/leadership/
- https://www.avidxchange.com/press-releases/avidxchange-unveils-new-ai-agents-to-elevate-accounts-payable-processes/
- https://ir.avidxchange.com/static-files/f7b817f7-45bd-4a1c-9321-a9afa1ee0c2a

---

## Conservice
conservice.com · Utility management and billing services · ~Not reverified people · Buyer: INTERNAL · Fit: HOT

TPG Capital portfolio utility-management company. This is the strongest directly discovered document problem in the account history, but its bill-intake workstream already has an implementation partner.

**Why this fit:** HOT technical fit: Allon described OCR/BPO/manual routing and difficult utility bills, and TPG disclosed active DeployCo work in August. Commercial access is constrained: Conservice saw Reducto and chose DeployCo first; no current failure, corpus, introduction or willingness to reopen is verified.

**Dossier**

- Documents: Observed in June/July meetings: utility bills from EDI, web PDFs and physical scans; handwritten municipal bills; contracts and MSAs with missing fields. Duplicate bills were specifically raised.
- Edge cases: Observed sponsor concerns: unfamiliar municipal providers, changed layouts, handwritten contracts/bills, new buildings, incomplete MSA fields and duplicated submissions. General cross-system reconciliation was a separate desired capability, not established Reducto functionality.
- Volume: Very large volume described by Allon; no actual bill/page count provided in discovery. Public 2025 anniversary page mentions nearly 8M units, which must not be converted into pages or bill counts.
- AI / ML use case: TPG's August 4 earnings disclosure described DeployCo bill intake, exception resolution and machine-learning quality control. No later public completion/result or measured extraction gap was found in this review.
- Current approach: Confirmed as of July: route by source/historical efficacy through EDI, OCR, PDF collection, physical scanning and BPO/manual entry. DeployCo was chosen first per Allon's August email. Underlying extraction suppliers and post-DeployCo performance are undisclosed.
- Consequence if wrong: Observed sponsor concern: duplicate bills cause downstream defects. Inferred for other fields: wrong utility/account/amount data can drive payment errors, customer disputes and manual checking.
- Signals: ai_ml_on_documents: observed; DeployCo bill-intake initiative; complex_documents: observed; handwritten municipal bills and changing layouts in meetings; accuracy_requirements: observed; cost/accuracy routing and duplicate-bill defects described; high_document_volume: inferred from large utility operation; no disclosed document count; ai_ml_usage_general: observed; machine-learning quality control initiative; compliance_audit: inferred workflow auditability; no specific corpus/control requirement confirmed
- Recent events: 2026-08-04: TPG disclosed DeployCo engagement at Conservice; 2026-08-24: Allon confirmed Conservice leadership saw Reducto but chose DeployCo first; Brian offered to test interest

**Point of view**

- Biggest pain: Historically observed: difficult utility bills and novel formats generate costly manual exceptions; present-day residual pain needs requalification.
- Where it breaks: A narrowly identified remaining bill class, or contract/MSA intake outside the current bill-automation scope if the owner confirms that gap.
- If unfixed: If exceptions remain, BPO/manual review and downstream correction persist; their present size and economics are unknown.
- Why Reducto: Offer a supplier/component benchmark on the remaining difficult files under the existing program. Reducto can supply structured, cited document fields; customer systems and logic must own ledger checks, duplicate history and legal signature determinations.
- Recommended angle: Priority 5: keep warm through Allon and Brian; qualify with Conservice/DeployCo owner only if a residual gap is acknowledged. Do not challenge DeployCo's capabilities or propose blanket replacement.

**3 ways Reducto helps**

1. Parse handwritten municipal utility bills for existing intake pipelines.
   Why: Matches Allon's directly described hard-document tail.
2. Extract missing contract fields for specialist review.
   Why: Brian raised incomplete MSAs; confirm this is outside current program scope.
3. Return bill identifiers for downstream duplicate checks.
   Why: Supports checks using stored history; extraction alone cannot establish duplicates.

**Messaging building blocks**

Leader opener: Which document exceptions remain in the current intake program? Asking because a small supplier benchmark is useful only where a measurable residual cost remains.
Doer opener: Which bill formats still require manual correction after the current pipeline? Asking because those files can establish whether another extraction component adds value.

Extra angles:
- Trigger event: DeployCo's August program validates investment in the problem while raising the bar for an additional supplier.
- Peer / proof: Use corpus results here; unrelated industry benchmarks cannot establish Conservice unit economics.
- Insight line: The opportunity is a measured residual exception class that the existing program owner wants improved.
- Value hypothesis: Reduce cost per correctly processed exception bill within the existing program.
- Subject lines: Remaining utility intake exceptions; A component benchmark alongside DeployCo

**Example messages** (rewrite in your own voice, swap in your real offer)

Example LinkedIn message:
Which utility-bill exceptions remain in the current intake program? I would only suggest a component test on files with a measured residual review cost. Open to comparing notes with the workstream owner?

Example email:
Subject: Remaining utility intake exceptions

Hi Brian and Allon,

Has the Conservice team identified any remaining document classes where manual correction still drives cost? The municipal bills and changing formats you described in July would be useful only if they remain a gap today.

If the workstream owner sees a reason, we could compare one bounded set of exceptions with Reducto alongside the existing program. We would return accuracy, false-acceptance, review-time and total-cost results for that set.

Would that be useful, or is another portfolio company the better starting point?

Vinnie

**Paste-ready**
USE_CASE_1: - Parse handwritten municipal utility bills for existing intake pipelines.
USE_CASE_2: - Extract missing contract fields for specialist review.
USE_CASE_3: - Return bill identifiers for downstream duplicate checks.
OPENER (leader): Which document exceptions remain in the current intake program? Asking because a small supplier benchmark is useful only where a measurable residual cost remains.
OPENER (doer): Which bill formats still require manual correction after the current pipeline? Asking because those files can establish whether another extraction component adds value.

**Sources**

- https://us02-20917.app.gong.io/call?id=2899789971690689287
- https://circleback.ai/meetings/iz3dKJTQ5Ft4cJVppBENt
- https://shareholders.tpg.com/static-files/5cc31a2b-eb9e-4f44-ab20-e8a4362bd2b2
- https://mail.google.com/mail/#all/1a03568942489343
- https://www.conservice.com/blog/25-lessons-weve-learned/

---

## Creative Planning
creativeplanning.com · Wealth management and professional services · ~Not reverified people · Buyer: INTERNAL · Fit: HOT

TPG-backed wealth manager with affiliated tax, legal, trust and family-office services. TPG is a minority investor; portfolio access does not establish authority to buy on Creative Planning's behalf.

**Why this fit:** HOT technical fit: actual financial-document handling and vendor-published Accrual tax automation are observed, with a November acquisition adding integration context. The wealth-onboarding pain remains Allon's hypothesis, and no direct introduction, corpus, budget or current parser failure is established.

**Dossier**

- Documents: Own tax guidance confirms 1099s, gain/loss reports, alternative-investment K-1s and tax organizers. Wealth-onboarding pilot candidates include brokerage statements, insurance policies and trust agreements; the existing Reducto packet was synthetic, not client evidence.
- Edge cases: Hypotheses: multipage statements, scanned trust schedules, inconsistent account ownership/beneficiary names and corrected forms. Confirm actual exception types with the wealth operations owner.
- Volume: No verified document/page count. Rockbridge acquisition added about $2.2B AUM and 23 employees; these are scale/context figures, not document volume.
- AI / ML use case: Accrual's launch page publishes a Creative Planning tax-leader testimonial describing automated organization and faster return preparation. This supports tax AI adoption; it does not prove coverage of wealth-onboarding or all client documents.
- Current approach: Observed vendor-published Accrual use in tax; Creative Planning's own guidance also describes custodian document gathering and operations-produced reports. Wealth-onboarding parser and integration stack are unknown. Allon's June build-first description should not be generalized into a blanket refusal to buy technology.
- Consequence if wrong: Inferred: incomplete financial pictures or wrong values require advisor rework and can compromise planning inputs. No customer-specific incident or measured backlog is established.
- Signals: ai_ml_on_documents: observed vendor evidence; Accrual testimonial from Creative Planning tax leadership; complex_documents: observed document classes include alternative-investment K-1s; hard wealth-packet incidence inferred; accuracy_requirements: inferred for extraction; financial planning and tax consequences; high_document_volume: inferred institutional scale; no page count; ai_ml_usage_general: observed vendor evidence of tax AI adoption; compliance_audit: observed registered investment adviser context; workflow-specific controls unverified
- Recent events: 2026-11-04: Rockbridge acquisition announced, closed November 2; added about $2.2B AUM and 23 employees; 2026-09-15: RVK acquisition announced; do not assume closing without separate evidence; 2026-11-17: firm released research on gaps in coordinated financial advice; market positioning, not proof of internal document defects

**Point of view**

- Biggest pain: Hypothesis: converting mixed financial packets into reviewable wealth-planning inputs remains costly outside the tax automation already in use.
- Where it breaks: A wealth-advisor onboarding or acquired-client document workflow that Accrual and custodian feeds do not already cover.
- If unfixed: If uncovered manual work exists, advisors spend time assembling the client picture rather than preparing advice.
- Why Reducto: Use Split plus schema-based Extract with citations as an API inside Creative Planning's own onboarding tools. Qualify overlap with Accrual first; external logic must own reconciliation with records and business judgments.
- Recommended angle: Priority 4: ask Allon for the wealth-onboarding systems owner, with a specific question about work outside Accrual. Reuse the July demo only after retesting citations and label its inputs as synthetic.

**3 ways Reducto helps**

1. Parse brokerage statements and trust documents for advisor onboarding.
   Why: Targets Allon's actual wealth-onboarding hypothesis without replacing tax preparation.
2. Split mixed client packets into document-specific extraction routes.
   Why: Mixed packets were central to the July demo and need real-corpus validation.
3. Return cited fields for advisor review and completeness checks.
   Why: Keeps advisors responsible for planning and record reconciliation.

**Messaging building blocks**

Leader opener: Which wealth-onboarding documents still need manual assembly outside your tax workflow? Asking because Accrual appears to cover tax intake, while acquired-client planning packets may have different needs.
Doer opener: Which client-packet formats are least reliable in your current pipeline? Asking because cited extraction can be tested inside your existing onboarding tools without rebuilding the advisor experience.

Extra angles:
- Trigger event: The November Rockbridge acquisition creates a possible client-document integration discussion; actual workload is unverified.
- Peer / proof: Reducto's published LEA story is a relevant RIA document-operations reference; do not apply its savings directly to Creative Planning.
- Insight line: A firm can buy tax automation while building its own advisor experience; those choices are compatible.
- Value hypothesis: Reduce preparation work on wealth packets outside existing tax automation.
- Subject lines: Wealth onboarding after Rockbridge; Client packets outside tax intake

**Example messages** (rewrite in your own voice, swap in your real offer)

Example LinkedIn message:
Which wealth-onboarding documents still need manual assembly outside tax intake? I am looking at brokerage statements and trust packets as a possible narrow test inside existing advisor tools. Open to comparing notes?

Example email:
Subject: Client packets outside tax intake

Hi Allon,

I saw the Rockbridge announcement and Accrual's Creative Planning tax testimonial. That suggests the useful question is where wealth-onboarding documents still require manual preparation outside the tax workflow.

The July example could become a focused test on brokerage statements and trust packets, using real files selected by the team. We would compare extraction, source links and advisor review time within their existing process.

Would a short conversation with the owner of wealth onboarding help establish whether that gap exists?

Vinnie

**Paste-ready**
USE_CASE_1: - Parse brokerage statements and trust documents for advisor onboarding.
USE_CASE_2: - Split mixed client packets into document-specific extraction routes.
USE_CASE_3: - Return cited fields for advisor review and completeness checks.
OPENER (leader): Which wealth-onboarding documents still need manual assembly outside your tax workflow? Asking because Accrual appears to cover tax intake, while acquired-client planning packets may have different needs.
OPENER (doer): Which client-packet formats are least reliable in your current pipeline? Asking because cited extraction can be tested inside your existing onboarding tools without rebuilding the advisor experience.

**Sources**

- https://shareholders.tpg.com/node/8741/pdf
- https://creativeplanning.com/insights/taxes/2025-tax-filing-important-documents-and-deadlines/
- https://accrual.com/launch
- https://creativeplanning.com/uncategorized/creative-planning-acquires-rockbridge-investment-management-expanding-financial-planning-and-wealth-management-for-syracuse-area-families/
- https://circleback.ai/meetings/iz3dKJTQ5Ft4cJVppBENt
- https://us02-20917.app.gong.io/call?id=2899789971690689287

---

## Smith + Howard
smith-howard.com · Accounting, assurance, tax and advisory · ~Nearly 900 professionals across 16 offices, company statement Nov 10, 2026 people · Buyer: INTERNAL · Fit: HOT

TPG Growth-backed national assurance, tax and advisory platform. Existing TPG contact Brian Goffman identified it in July, but then said an introduction was premature. It is now a more timely warm-route candidate.

**Why this fit:** HOT on fit and timing: its live assurance quality-control posting explicitly evaluates AI audit workflows, the firm uses Claude Enterprise, and TPG-backed expansion continued with November acquisitions. No current parser failure, document volume, agreed introduction, buyer budget or evaluation is verified. This is a research priority, not a qualified buying project.

**Dossier**

- Documents: Observed: client-provided audit engagement documents, financial statements, workpapers and purchase agreements. Proposed pilot classes, inferred from assurance work rather than a disclosed corpus: invoice support, bank statements and lease/debt schedules with tables.
- Edge cases: Hypothesis to test: inconsistent support-file formats across acquired offices, scans and multi-page financial tables, revised support files and wrong-period/entity evidence. No public claim that Smith + Howard has a measured OCR defect.
- Volume: No page/document count found. Nearly 900 professionals/16 offices establishes operating scale, not a volume estimate. Ask monthly support-file volume, engagements, long-tail share and reviewer minutes.
- AI / ML use case: Observed current evaluation: AI Steering Committee assessing automated testing and workpaper-review assistants. In a November 1 direct interview, COO Sean Spitzer described Claude Enterprise use, approved Copilot, and faster audit-planning standards research. No evidence that S+H deployed the other firms' ledger agents or mandatory AI workpaper review described in the same article.
- Current approach: Confirmed historical Suralink client collaboration; own 2022 article and supplier case study. Claude Enterprise confirmed in November 2026 direct executive interview. Current low-level OCR/parser unknown. Job ad names CaseWare, Thomson Reuters and CCH as examples of candidate platform experience, not a verified installed-product list. No verified DataSnipper use found. Suralink offers competing extraction/source-linking modules; whether S+H licensed them is unknown.
- Consequence if wrong: Hypothesis: incorrect amount, period or entity data reaches a workpaper or AI analysis, adding rework and weakening the evidence chain. The firm explicitly emphasizes methodology consistency, documentation, data integrity and professional skepticism in its live quality-control role.
- Signals: ai_ml_on_documents: observed evaluation, not proven rollout; live QC role assesses workpaper-review assistants and automated testing (https://smithhoward.applytojob.com/apply/bkHZloTLeq/Director-Of-Quality-Control-Assurance-Services); complex_documents: inferred; financial statements and audit evidence are observed, but difficult scans/tables and their incidence are not disclosed; accuracy_requirements: observed; role requires documentation quality, data integrity and methodology consistency across platforms; high_document_volume: inferred from nearly 900 professionals and multi-office assurance/tax work; no page count; ai_ml_usage_general: observed; COO confirms Claude Enterprise and approved Copilot in November interview; compliance_audit: observed; live role names AICPA, GAAS and SQMS 1/2
- Recent events: 2026-06-09: TPG Growth investment announced with explicit technology/AI workflow-capacity thesis; later closing confirmed in Aug4 earnings; 2026-11-02 event / 2026-11-10 announcement: Hagler & Brocato and Byrne|Zizzi acquisitions closed; fourth and fifth 2026 additions, now nearly 900 professionals and 16 offices; 2026-11-01 publication: COO direct interview confirms enterprise AI adoption; actual rollout date not supplied

**Point of view**

- Biggest pain: Likely friction is turning inconsistent client support into reusable, reviewable data as the firm adds offices and AI tools. The actual remaining extraction gap needs qualification.
- Where it breaks: Between client-file collection and firm-specific automation or workpaper preparation, especially support that existing tools cannot normalize reliably.
- If unfixed: Reviewers keep re-keying and verifying heterogeneous support, limiting capacity gains from AI and office integration.
- Why Reducto: Parse and Extract can supply schema-controlled data, per-field confidence and source citations to the existing automation team. The differentiation must be demonstrated on difficult files against their present workflow, including Suralink extraction if licensed. Do not sell generic citations as unique, or a replacement audit platform.
- Recommended angle: Ask Brian for an introduction to Amanda Popolare, Chief Innovation Officer, plus an assurance sponsor such as David Lee (official title: Partner in Assurance). Scott Goodwin, CIO, is the enterprise-technology stakeholder; Sean Spitzer, President/COO, is an executive sponsor candidate. Lead with November acquisitions and a narrow capacity/accuracy test rather than another broad AI demo.

**3 ways Reducto helps**

1. Accurately extract financial statement tables for reviewed audit workpaper preparation.
   Why: Tests a narrow data preparation task without claiming to automate an audit opinion.
2. Normalize inconsistent client support across acquired offices for internal automation.
   Why: The public quality-control role specifically seeks cross-office and cross-platform consistency.
3. Route uncertain extracted fields to reviewers with source citations.
   Why: Their explicit data-integrity and documentation requirements favor reviewable structured outputs.

**Messaging building blocks**

Leader opener: Where do client support files still slow engagement capacity? Asking because your recent acquisitions and AI program make the remaining preparation work a useful place to measure results.
Doer opener: Which client support files still need manual reshaping before your automations can use them? Asking because that hard-document tail is a concrete place to compare extraction tools.

Extra angles:
- Trigger event: November acquisitions create a timely reason to revisit Brian's July suggestion and ask which integration workflow now has an owner.
- Peer / proof: No directly comparable named accounting-firm Reducto outcome verified in the skill knowledge; omit a quantified peer promise. Financial-services references can be offered only with clear workflow relevance.
- Insight line: Buying an enterprise LLM and collecting documents in a portal leaves a separate question: which hard files still require human preparation?
- Value hypothesis: Reduce support-file preparation time inside the firm's existing automation stack while preserving reviewer evidence.
- Subject lines: client support after the acquisitions; the files your automations still cannot use; one support-file comparison

**Example messages** (rewrite in your own voice, swap in your real offer)

Example LinkedIn message:
Which client support files still need manual preparation before your automations can use them? Your recent acquisitions made me wonder whether inconsistent formats are adding work across offices. Open to comparing that specific step?

Example email:
Subject: client support after the acquisitions

Hi Amanda,

Which client support files still need manual preparation before your automations can use them? I saw the November acquisitions and your role leading the firm's automation developers.

Reducto provides structured extraction with field confidence and source citations. I'd be interested in comparing a difficult file class against the tools you already use, including Suralink's extraction if that is in place.

Would a short discussion with you and an assurance lead help identify one useful test? The goal would be fewer reviewer minutes with the same required accuracy.

Vinnie

**Paste-ready**
USE_CASE_1: - Accurately extract financial statement tables for reviewed audit workpaper preparation.
USE_CASE_2: - Normalize inconsistent client support across acquired offices for internal automation.
USE_CASE_3: - Route uncertain extracted fields to reviewers with source citations.
OPENER (leader): Where do client support files still slow engagement capacity? Asking because your recent acquisitions and AI program make the remaining preparation work a useful place to measure results.
OPENER (doer): Which client support files still need manual reshaping before your automations can use them? Asking because that hard-document tail is a concrete place to compare extraction tools.

**Sources**

- https://www.tpg.com/news-and-insights/smith-howard-announces-significant-investment-from-tpg
- https://shareholders.tpg.com/static-files/5cc31a2b-eb9e-4f44-ab20-e8a4362bd2b2
- https://www.smith-howard.com/smith-howard-expands-southeastern-footprint-with-strategic-acquisitions-in-alabama-and-mississippi/
- https://smithhoward.applytojob.com/apply/bkHZloTLeq/Director-Of-Quality-Control-Assurance-Services
- https://www.smith-howard.com/team/amanda-popolare/
- https://www.smith-howard.com/company/leadership/
- https://www.smith-howard.com/team/david-lee/
- https://www.journalofaccountancy.com/issues/2026/nov/how-cpas-are-putting-ai-to-work-in-audits/
- https://www.smith-howard.com/working-with-a-remote-accounting-firm/
- https://go.suralink.com/hubfs/Sales%20Collateral/Case%20studies/BuildingATruePartnership-SmithHoward-CaseStudy.pdf
- https://www.suralink.com/news-room/pr-suralink-debuts-workpaper-suite-intelligence?hs_amp=true
- https://www.suralink.com/technology/workpaper-suite
- https://www.smith-howard.com/service/assurance-services/assurance-services-audit/
- https://www.smith-howard.com/service/transaction-advisory-services/financial-due-diligence/

---

## WellSky
wellsky.com · Healthcare software, post-acute care coordination and EHRs · ~Current total not verified; enterprise scale people · Buyer: PRODUCT · Fit: HOT

Healthcare software and services company whose products support care transitions, post-acute referrals, home health, hospice and other clinical workflows. TPG’s August 2026 healthcare newsletter identifies WellSky as one of its current investments; current ownership percentages are not public in the sources reviewed.

**Why this fit:** HOT technical fit: document AI, handwritten inputs, clinician-reviewed accuracy, institutional scale, broader AI workflows and HIPAA requirements are observed; CareBrief shipped August 2026. Commercial demand, corpus access, budget and a TPG introduction are unqualified, and an existing Google/Gemini implementation raises the proof threshold.

**Dossier**

- Documents: Referral packets and referral documents; medical records; handwritten medication lists; photographs of medication bottle labels; clinical summaries; OASIS medication information; Continuity of Care Documents (CCDs).
- Edge cases: Observed: fragmented and inconsistent referral packets with missing information; handwritten medication lists; bottle-label photographs; multiple clinical records for one referral. Hypotheses to test: poor fax/scan quality, repeated or conflicting medication lists, table extraction and lengthy mixed packets. No public evidence that WellSky’s current system fails these cases.
- Volume: A Nov12 2026 company press release reports nearly 55 million post-acute referrals sent through the WellSky network in 2025. This is referral volume, not a document or page count. A 2024 engineering post reported more than 100 million annual forms across home-based and specialty care; historical and not necessarily the addressable extraction corpus.
- AI / ML use case: WellSky Extract performs medication extraction for clinician review; CarePort Summarize supports referral assessment; Enterprise Referral Manager uses AI quality scores and extraction; August 2026 CareBrief summarizes fragmented patient information inside transition workflows; September 2026 Navigator/RevenueQueue prioritize operational and reimbursement work.
- Current approach: CONFIRMED AS OF AUG28 2025: WellSky Extract in Home Health uses Google Vertex AI and Gemini for medication information from referral documents, handwriting and label photographs, followed by clinician approval. CONFIRMED MAY1 2026: CarePort Summarize is an internal cross-functional product with a clinician-scored golden dataset. Public sources do not name the current parser or model for every CarePort/Enterprise Referral Manager component. Do not equate the known medication-extraction stack with all referral systems or assume Google Document AI is used.
- Consequence if wrong: Observed stakes include slow referral assessment and delayed care transitions. Inference: an omitted medication or wrong field can impair clinical assessment or create rework, so any extraction improvement must be clinically validated. No evidence of an actual harmful WellSky incident was found.
- Signals: ai_ml_on_documents: observed, production WellSky Extract medication extraction and CarePort summarization [incumbent; referral_golden_set]; complex_documents: observed, handwritten lists and bottle-label photographs [incumbent]; accuracy_requirements: observed, clinician approval and clinically scored golden dataset [incumbent; referral_golden_set]; high_document_volume: observed institutional scale, nearly55M network referrals in2025; not a page count [volume_trust]; ai_ml_usage_general: observed, Navigator/RevenueQueue AI prioritization [navigator_launch]; compliance_audit: observed, HIPAA PHI and business-associate provisions in license agreement [compliance]
- Recent events: 2026-08-20: CareBrief and Patient Visibility Pro launched [carebrief_launch]; 2026-09-22: Navigator and RevenueQueue launched [navigator_launch]; 2026-11-12: Evolution of Care report released, including2025 network referral volume and AI trust priorities [volume_trust]

**Point of view**

- Biggest pain: Possible residual review burden on the most difficult clinical document inputs as existing AI intake and summarization products scale.
- Where it breaks: Hypothesis: the source-document extraction layer before medication reconciliation and referral summarization, especially incomplete packets, handwriting and poor images. Failures are not publicly admitted and must be demonstrated on their test set.
- If unfixed: If material input errors remain, WellSky’s customers spend clinical time checking or re-entering referral information and may respond more slowly to placements; this is a value hypothesis, not an observed WellSky failure.
- Why Reducto: Benchmark Reducto Parse/Extract/Split as a modular document-input layer against the current Google/Gemini or other existing route, measuring difficult-document field completeness, source citations, review effort and total cost. The relevant supported proof is Reducto’s healthcare work with Anterior; use its vendor-published results as context, not a promised WellSky outcome. Preserve WellSky’s clinical prompts, products, human review and routing.
- Recommended angle: Ask Brian Goffman for the WellSky product/AI owner responsible for CarePort intake or WellSky Extract. Lead with a technical comparison on an already-clinician-scored corpus, anchored to CareBrief expansion. Do not pitch a replacement EHR, a new referral UI or generic AI adoption.

**3 ways Reducto helps**

1. Accurately parse and extract referral-packet data for CarePort intake.
   Why: CarePort already summarizes fragmented referral packets, making input quality directly relevant to its clinical workflow.
2. Extract handwritten medication lists with source citations for clinician review.
   Why: Handwritten lists and label photographs are documented WellSky inputs; source evidence helps reviewers verify fields.
3. Compare difficult-document review effort against the existing Google/Gemini route.
   Why: The company has already invested in production extraction; incremental accuracy or economics must justify adding a supplier.

**Messaging building blocks**

Leader opener: How much clinical review remains on your hardest referral packets? Asking because CareBrief’s expansion makes reliable source data as important as the summary itself.
Doer opener: Have you benchmarked handwriting and poor scans separately from clean referrals? Asking because aggregate scores can hide where extraction still creates clinician review.

Extra angles:
- Trigger event: August 20, 2026: launched CareBrief and Patient Visibility Pro; September 22: launched Navigator and RevenueQueue. November12 Evolution of Care report adds a current conversation hook around scale and trust.
- Peer / proof: Reducto’s published Anterior healthcare example is relevant evidence to discuss; it is not validation on WellSky documents.
- Insight line: A clinical summary can only include the medication or detail that survives the source-document layer.
- Value hypothesis: Reduce review on difficult referral inputs while WellSky retains its clinical workflow and AI products.
- Subject lines: CarePort’s hardest referral packets; clinical review on handwritten inputs; a corpus comparison beneath CareBrief

**Example messages** (rewrite in your own voice, swap in your real offer)

Example LinkedIn message:
How are you measuring extraction quality on CarePort’s hardest referral packets? CareBrief’s expansion made me curious whether handwriting and poor scans have separate evals. Open to comparing approaches?

Example email:
Subject: CarePort’s hardest referral packets

Hi {first},

How much clinical review remains on the hardest referral packets? I read about CareBrief’s August launch and your team’s clinician-scored evaluation approach.

Handwritten medication lists and fragmented records make source accuracy a separate question from summary quality. Your existing Google/Gemini work gives a useful baseline.

Would a 20-minute technical discussion about comparing extraction on an existing labeled corpus be useful? The takeaway would be where a specialist document layer improves review effort or economics, and where your current route already does enough.

**Paste-ready**
USE_CASE_1: - Accurately parse and extract referral-packet data for CarePort intake.
USE_CASE_2: - Extract handwritten medication lists with source citations for clinician review.
USE_CASE_3: - Compare difficult-document review effort against the existing Google/Gemini route.
OPENER (leader): How much clinical review remains on your hardest referral packets? Asking because CareBrief’s expansion makes reliable source data as important as the summary itself.
OPENER (doer): Have you benchmarked handwriting and poor scans separately from clean referrals? Asking because aggregate scores can hide where extraction still creates clinician review.

**Sources**

- https://www.tpg.com/news-and-insights/investing-perspectives-shaping-the-future-of-healthcare-technology
- https://engineering.wellsky.com/post/wellsky-extract-powering-home-health-with-ai
- https://engineering.wellsky.com/post/from-prototype-to-production-deploying-clinical-ai-summaries-without-a-playbook
- https://www.businesswire.com/news/home/20261112777499/en/Healthcare-Professionals-Are-Ready-for-More-AI-69-Want-Expanded-Use-as-Care-Grows-More-Complex
- https://www.businesswire.com/news/home/20260820917603/en/WellSky-Introduces-New-Capabilities-That-Combine-AI-Powered-Patient-Summarization-With-Visibility-Beyond-Discharge
- https://www.businesswire.com/news/home/20260127232204/en/WellSky-Launches-New-AI-Capabilities-to-Automate-and-Scale-Referral-Intake
- https://www.businesswire.com/news/home/20260922162212/en/WellSky-Unveils-Agentic-AI-Workflows-to-Help-Skilled-Nursing-Providers-Turn-Data-Into-Action-Faster
- https://engineering.wellsky.com/author/joel-dolisy
- https://store.wellsky.com/index.php?dispatch=pages.view&page_id=46
- https://engineering.wellsky.com/post/wellsky-showcased-at-google-cloud-next-24-conference
- https://software.tpg.com/portfolio/wellsky/

---

## G&A Partners
gnapartners.com · PEO, HR outsourcing and payroll services · ~850+ corporate employees per July 1, 2026 company release people · Buyer: INTERNAL · Fit: WARM

TPG Capital invested in G&A Partners in January 2024. Its July2026 CEO transition release reports more than6000 clients and130000 worksite employees. The Reducto relationship is a TPG referral hypothesis; no G&A evaluation is known.

**Why this fit:** WARM: large payroll/HR service scale, a named AI/data leader, and document-bearing operating processes are observed. Complex-file incidence and active document AI are inferred, and no measured extraction gap, document-AI deployment event, buyer conversation or budget is established. Brian explicitly named G&A in July, giving this a warmer access route than an unrelated portfolio target.

**Dossier**

- Documents: Observed: I9/W4 onboarding packets and garnishment/IRS-lien notices under company terms; company guidance also discusses court/agency orders, statutory responses and payment records. Digitally generated HRIS records do not by themselves require parsing.
- Edge cases: Proposed hard cases, not observed failures: scanned court/agency notices, multi-page orders with schedules, amended or release notices, unclear employee identifiers and inconsistent issuer formats. Only pursue after confirming files arrive outside structured system feeds.
- Volume: Observed service scale: more than6000 clients and130000 worksite employees in July2026 company release. Actual document count, scans, exception share and garnishment volume unknown; do not convert worksite employees into page estimates.
- AI / ML use case: Nick Seewer leads enterprise AI/data strategy. Current contractual language permits AI support, including document drafting, with security controls and required human review; permission is not proof of implementation. Live Project Compass job establishes a broader transformation office and business-case discipline, not a parser project.
- Current approach: Confirmed current WorkSight portal plus PrismHR/Teamworks login paths. Official recruiting/onboarding page already offers electronic paperwork, configurable forms, automated onboarding and benefits-vendor transfer. Underlying OCR/vendor for inbound unstructured exceptions unknown. Do not conflate their WorkSight with unrelated worksight.ai/worksight.biz products.
- Consequence if wrong: Hypothesis: misreading an order's employee, case ID, amount or effective date adds payroll correction/review work and could misroute an action. Customer counsel/payroll rules remain the authority; Reducto should extract and flag, not calculate legal withholding or decide validity.
- Signals: ai_ml_on_documents: inferred; AI strategy and contractual AI permissions observed, no deployed document parser confirmed; complex_documents: inferred; incoming notices and packet obligations observed, actual scan/layout complexity unmeasured; accuracy_requirements: inferred for extraction; payroll consequences make field correctness consequential but no parser accuracy SLA found; high_document_volume: observed institutional scale, more6000 clients/130000 worksite employees; no page count; ai_ml_usage_general: observed named VP of AI, Data & Analytics and enterprise AI strategy; compliance_audit: observed employer/payroll compliance services and security obligations
- Recent events: 2026-07-13: Jeff Williams becomes CEO; company announcement July1. Corporate-change hook, not evidence of a document project.; 2026, month not disclosed in primary bio: Nick Seewer joined to lead AI/data strategy. Do not count as a verified last-six-month appointment.; 2026-11-18 retrieval: live Project Compass transformation program job; deadline Dec2. Posting date not shown, so not a verified launch event.

**Point of view**

- Biggest pain: Likely remaining opportunity is third-party documents that still require a specialist to interpret and re-enter information before an otherwise digital payroll/HR workflow can proceed.
- Where it breaks: Candidate: inbound payroll exception intake, especially court or agency garnishment notices and amendments that arrive as PDFs/scans instead of structured feed records.
- If unfixed: Specialists remain the bridge from externally formatted notices into structured workflow queues, limiting throughput despite a digital HR platform.
- Why Reducto: Parse/Extract can produce a defined schema with confidence scores and source locations for review. Compare against current handling on the actual hard-file tail. The value is preparation for their existing payroll workflow, rather than replacing WorkSight or re-digitizing native forms.
- Recommended angle: Ask Brian whether the July G&A suggestion is still live, and seek Nick Seewer (VP AI/Data/Analytics) plus Erin L. Rafferty (VP Payroll Operations & New Client Onboarding). Pascal Gibert, CTO, is the technical executive sponsor candidate. Qualify Project Compass ownership and one inbound-file backlog before offering a demo.

**3 ways Reducto helps**

1. Accurately extract garnishment notice fields into reviewed payroll exception queues.
   Why: Company terms establish receipt of payroll-related legal notices; test one document-driven exception workflow.
2. Classify amended agency notices before specialists update payroll records.
   Why: An amendment or release changes handling, so association and reviewer traceability matter.
3. Extract externally supplied onboarding packets when structured intake is unavailable.
   Why: Secondary angle only: native electronic onboarding already exists and should remain structured.

**Messaging building blocks**

Leader opener: Which external documents still require manual preparation in payroll operations? Asking because your digital HR platform leaves a narrower question about the exception work outside structured intake.
Doer opener: Do court or agency notices still need re-keying before payroll review? Asking because those inconsistent files may be a useful extraction test beside WorkSight.

Extra angles:
- Trigger event: Use the active transformation office and 2026 AI leadership as context, then ask whether incoming-document work is actually prioritized.
- Peer / proof: No directly comparable named PEO Reducto customer verified; do not invent one.
- Insight line: An electronic onboarding platform can work well while externally issued notices still create manual work.
- Value hypothesis: Prepare incoming payroll exceptions for specialist review without changing the payroll system.
- Subject lines: the notices outside WorkSight; payroll exception intake; one document workflow in Project Compass

**Example messages** (rewrite in your own voice, swap in your real offer)

Example LinkedIn message:
Do externally issued payroll notices still require manual preparation before specialist review? Your work on enterprise AI made me wonder whether that exception queue is a useful place to test structured extraction beside WorkSight.

Example email:
Subject: the notices outside WorkSight

Hi Nick,

Do court or agency payroll notices still need manual preparation before your specialists can act on them? I saw your enterprise AI role and G&A's transformation program.

Reducto extracts structured fields with confidence scores and source citations. A narrow test could compare incoming notices against the team's current process, keeping specialist approval in place before anything changes in payroll.

Would a brief discussion with you and payroll operations help establish whether this is an actual backlog? If intake is already structured, there may be a better workflow to test.

Vinnie

**Paste-ready**
USE_CASE_1: - Accurately extract garnishment notice fields into reviewed payroll exception queues.
USE_CASE_2: - Classify amended agency notices before specialists update payroll records.
USE_CASE_3: - Extract externally supplied onboarding packets when structured intake is unavailable.
OPENER (leader): Which external documents still require manual preparation in payroll operations? Asking because your digital HR platform leaves a narrower question about the exception work outside structured intake.
OPENER (doer): Do court or agency notices still need re-keying before payroll review? Asking because those inconsistent files may be a useful extraction test beside WorkSight.

**Sources**

- https://www.tpg.com/news-and-insights/tpg-to-invest-in-ga-partners
- https://www.gnapartners.com/resources/press-releases/g-a-partners-announces-leadership-transition-ceo-appointment
- https://www.linkedin.com/in/jeffreylwilliams
- https://www.gnapartners.com/leadership/nick-seewer
- https://www.gnapartners.com/leadership/pascal-gibert
- https://www.gnapartners.com/about-us/our-leadership
- https://www.gnapartners.com/hr-technology/recruiting-and-onboarding
- https://www.gnapartners.com/login
- https://www.gnapartners.com/terms-conditions/additional
- https://www.gnapartners.com/resources/articles/wage-garnishment-compliance
- https://internal-gnapartners.icims.com/jobs/3940/business-optimization-program-manager/job?mobile=true&needsRedirect=false

---

## TPG internal operations
tpg.com · Private markets investment operations · ~Not reverified people · Buyer: INTERNAL · Fit: WARM

TPG operates private equity, credit and real estate investment businesses. Its Lab 39 team built Samantha, an AI orchestration platform, and a purpose-built investment committee assistant. The public description does not establish whether those are the same application or share one parser.

**Why this fit:** WARM: document ingestion and internal AI are explicitly observed; complex layouts, extraction pain and document counts are inferred or unknown. The named AI tools were described in December 2025; November 2026 earnings reaffirm internal AI productivity initiatives without identifying a new ingestion launch. No active Reducto evaluation is established.

**Dossier**

- Documents: Observed: investment memos and documents/data ingested weekly for investment committee reporting. Proposed evaluation classes: CIMs, financial statements, financial tables, charts and scanned diligence exhibits; their current frequency inside Lab 39 is unverified.
- Edge cases: Hypothesis to test: merged financial tables, footnotes, chart values, scanned exhibits and historical memo formatting. No TPG source admits these currently fail.
- Volume: Weekly ingestion is observed; page count and document count are unknown. TPG's November 2026 earnings reports hundreds of lending opportunities screened, which indicates operating scale rather than a page estimate.
- AI / ML use case: Samantha supports research, queries and document comparisons using external AI tools. Lab 39's IC assistant produces risks, opportunities and takeaways using new inputs plus historical investment memos and portfolio performance.
- Current approach: Confirmed in TPG's December 2025 description: internally built Lab 39 tools plus external Grok, OpenAI and Copilot. OCR/parser, connectors, permission model and current component suppliers are not disclosed. Do not assume Unstructured, Azure Document Intelligence or Snowflake is the incumbent parser.
- Consequence if wrong: Inferred: an incorrectly extracted financial value or missing qualification can contaminate a cited IC analysis and create analyst rechecking. No such incident was found.
- Signals: ai_ml_on_documents: observed; Lab 39 assistant ingests documents weekly (TPG December 2025 AI newsletter); complex_documents: inferred; investment documents are observed, hard layouts not disclosed; accuracy_requirements: inferred; investment committee decisions and source traceability make correctness consequential; high_document_volume: inferred from institutional investment operations; weekly ingestion observed but no page count; ai_ml_usage_general: observed; Samantha and external model integrations; compliance_audit: inferred for this workflow; permissions and source controls require discovery
- Recent events: 2026-11-03: CFO cited formal AI initiatives improving data- and workflow-intensive operations; current strategic corroboration, not a new parser launch; 2026-09-04: Colin Ward replied to Vinnie's dinner invitation; declined due to travel, offered possible future occasion; acquaintance only

**Point of view**

- Biggest pain: Hypothesis: analysts must repair or verify difficult financial inputs before internal AI can use them reliably.
- Where it breaks: The document ingestion boundary before Lab 39's internal research and IC reporting tools; actual failure classes remain to be established.
- If unfixed: If the hypothesis is confirmed, more analyst checking and unreliable source figures constrain internal AI productivity.
- Why Reducto: Evaluate Parse and Extract for difficult tables/charts and source-linked fields while TPG keeps its models, orchestration and investment judgments. This is a component-quality hypothesis; no superiority over TPG's undisclosed implementation is established.
- Recommended angle: Priority 2: ask Brian or Robert Roley to route a short technical discovery to the Lab 39 ingestion owner. Colin Ward is an existing email acquaintance and possible navigation route; Ayanna Clunis is the publicly identified operations sponsor.

**3 ways Reducto helps**

1. Parse investment memos and financial tables for internal diligence tools.
   Why: Fits the existing weekly document ingestion described by TPG.
2. Extract cited financial fields from difficult diligence exhibits.
   Why: Tests whether source-quality improvements reduce analyst rechecking.
3. Benchmark ingestion errors before investment committee reports are generated.
   Why: Measures incremental value while leaving investment decisions with TPG.

**Messaging building blocks**

Leader opener: Where does Lab 39 still need analysts to repair document inputs? Asking because your internal AI investment is already substantial, and ingestion quality may be a focused productivity opportunity.
Doer opener: Which financial layouts cause the most ingestion corrections? Asking because a small comparison on those files would establish whether a specialist parser adds value to your existing tools.

Extra angles:
- Trigger event: November 3 earnings again connected formal internal AI work to operating productivity.
- Peer / proof: Reducto's investment-workflow references include Benchmark and Rogo; use their current published stories as context, not as a forecast of TPG results.
- Insight line: The first useful question is who owns document ingestion inside Lab 39 and which corrections analysts still make.
- Value hypothesis: Reduce analyst correction time on difficult inputs to internal investment tools.
- Subject lines: Lab 39 document inputs; Financial tables before IC review

**Example messages** (rewrite in your own voice, swap in your real offer)

Example LinkedIn message:
Which document inputs still need analyst repair inside Lab 39? I am looking at difficult financial tables and scanned exhibits as a possible component-level test. Open to comparing notes with the ingestion owner?

Example email:
Subject: Lab 39 document inputs

Hi Brian,

TPG's description of Lab 39's weekly investment committee inputs made me think there may be a focused internal use case. Which document classes still need analyst correction before the assistant can use them?

I would start with difficult financial tables or scanned exhibits and compare the existing ingestion route with Reducto on the same files. Your team would keep its models and reporting workflow, with a comparison of source-field accuracy and analyst correction time.

Would a short conversation with the Lab 39 ingestion owner be useful?

Vinnie

**Paste-ready**
USE_CASE_1: - Parse investment memos and financial tables for internal diligence tools.
USE_CASE_2: - Extract cited financial fields from difficult diligence exhibits.
USE_CASE_3: - Benchmark ingestion errors before investment committee reports are generated.
OPENER (leader): Where does Lab 39 still need analysts to repair document inputs? Asking because your internal AI investment is already substantial, and ingestion quality may be a focused productivity opportunity.
OPENER (doer): Which financial layouts cause the most ingestion corrections? Asking because a small comparison on those files would establish whether a specialist parser adds value to your existing tools.

**Sources**

- https://www.tpg.com/news-and-insights/flywheel-in-focus-from-data-to-diligence-building-ai-enabled-edge-across-private-markets
- https://shareholders.tpg.com/static-files/91453468-050b-4674-8108-bd7a7572d553
- https://www.tpg.com/news-and-insights/ayanna-clunis-joins-tpg-partner
- https://mail.google.com/mail/#all/1a06cafbd545b38a
- https://mail.google.com/mail/#all/1a06c622df142cf1

---
