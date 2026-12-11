# Servus Credit Union Reducto Account Dossier

**Prepared November 2, 2026 · Updated December 11, 2026 (deal-state note in §0; lending volume and page estimates in §2) · Internal account planning · Official domain: [servus.ca](https://servus.ca/)**

Servus offers a broad expansion opportunity, but the strongest starting point is already defined: turn borrower financial statements and credit applications into cited, standardized data for Treasury and credit-risk work. Prove that foundation against Azure Document Intelligence, then expand into repeatable Atlas workflows and document agents that investigate exceptions and draft work for review.

This dossier covers Servus's customer businesses, disclosed subsidiaries, partner offerings, and institutional services. Each business line has a concrete Reducto application, an Atlas workflow, a document-agent task, a benefit, and a validation question. These are product and operating categories, not a claim that Servus reports 22 separate financial segments.

**Evidence key:** Public facts describe published offerings and financial disclosures. Customer-confirmed facts come from preserved calls and correspondence. Seller statements describe proposed designs or demonstrations. Business-line applications, document packets, owners, and benefits are hypotheses unless explicitly identified as confirmed. All public financial amounts below are Canadian dollars; the Salesforce opportunity's currency was not independently verified.

**Navigate:** [Deal state](#0-deal-state) · [Business lines](#2-business-and-revenue-lines) · [Atlas versus agents](#4-where-to-anchor-reductos-value) · [Document priorities](#5-document-sources-and-priorities) · [Buying committee](#8-buying-committee-and-workflow-owners) · [Business case](#9-reducto-business-case) · [Sources](#10-sources-and-coverage)

## 0. Deal state

> **Latest deal state, December 11, 2026.** The table below is the November 2 read and is superseded for stage, amount and close: Salesforce on Dec 4 showed 3. Technical & Business Validation, Q4 Best Case, $32,800 Net New ARR, close Dec 23 ([CURRENT.md snapshot](../../CURRENT.md)). **Security recommended full on-prem on Dec 10** (Boyan, Dec 11), not Hybrid VPC. Boyan must now check budget and internal Kubernetes resourcing, then consult Rajat; he is out until about Dec 21, so the Dec 23 close is unlikely ([evidence](../../sources/email/2026-12-11-boyan-security-recommends-on-prem.md), [refresh report](../../updates/dossier/2026-12-11T170700Z.md)). The deployment questions in this dossier now centre on a staffed on-prem path. Earlier: questionnaire returned Dec 8; Richard Parnell requested Trust Center access Dec 9 ([evidence](../../sources/email/2026-12-09-vanta-trust-center-request.md)).

### Current opportunity

| Field | Latest evidence |
| --- | --- |
| Opportunity | [Servus Credit Union Land](https://reducto.lightning.force.com/lightning/r/Opportunity/006an00000xGpyAAAS/view) |
| Stage | **3. Technical & Business Validation**, freshly read November 2; supersedes the saved “2. Scope” note |
| Amount and forecast | 80,000 in CRM currency; Best Case |
| Expected close | January 15, 2027, a CRM forecast date rather than a buyer commitment |
| Account and opportunity owner | Vinnie Vaswani |
| Relationship ownership | The existing Boyan, Rajat, Muhammad, and Robert contact records belong to Elliot Goldwater; coordinate through the active account team |
| Buying qualification | Economic-buyer and champion contact lookups remain empty. Budget authority, signer, security clearance, final scorecard, and an approved POC kickoff remain open |
| Next meeting | **November 3, 1:30–1:45 PM America/New_York**, confirmed calendar event for Vinnie/Muhammad to discuss the executive briefing and roadmap. Earlier email requests described a longer slot; the calendar currently holds 15 minutes |

Sources: [live Salesforce snapshot](../../sources/salesforce/2026-11-02-dossier-live-read.json), [calendar verification](../../sources/calendar/2026-11-02-muhammad-event.json). The calendar establishes the booked New York time; it does not resolve the conflicting Alberta timezone explanations in older correspondence.

### What is being evaluated

Customer-confirmed requirements include extracting borrower financial information and credit-application data, handling contextual financial labels, and capturing collateral value, collateral type, collateral-to-facility relationships, total lending secured by an item, and LTV. Servus owns the approval process in Databricks and the business rules for consolidated annual sales. The October 28 sample comprised 11 credit applications and 19 financial statements for 10 members. [October 28 call](../../transcripts/meetings/gong/3741759506428605608.md), [Boyan's October 30 email](../../sources/email/1a18d95358c38c0e.md).

The 50,000–75,000 documents describe a historical backfill, not monthly consumption. The current account estimate for ongoing work is 5,000–10,000 documents annually and still requires confirmation. These figures concern the existing use case, not the combined volume of every business line in this dossier. [Initial discovery](../../transcripts/meetings/gong/639533194666058916.md), [current volume qualification](../../updates/2026-11-02-medpicc-refresh.md).

| Date | First-hand evidence and implication |
| --- | --- |
| September 24 | Rajat described the regulatory-capital data problem and the historical file population. Boyan identified the need for usable financial data. [Call](../../transcripts/meetings/gong/639533194666058916.md) |
| October 20 | The group discussed accuracy, manual handling, and live-processing turnaround. The 95% accuracy and 50% time-reduction figures were proposed evaluation targets, not demonstrated results. [Call](../../transcripts/meetings/gong/9047781438166323676.md) |
| October 28 | Boyan proposed a comparison with Azure Document Intelligence using ground truth and unseen examples, subject to security and internal agreement. [Call](../../transcripts/meetings/gong/3741759506428605608.md) |
| October 30 | Boyan clarified collateral priorities and ownership of approvals. Ryan sent two configuration drafts: V2 maps during extraction; V3 extracts printed lines, then uses separate deterministic mapping intended for Databricks. [Customer email](../../sources/email/1a18d95358c38c0e.md), [freshly retrieved Ryan reply](../../sources/email/2026-10-30-ryan-configuration-reply.json) |
| November 2 | Live CRM shows Technical & Business Validation. The next discussion is on the calendar; completed ground truth, security clearance, and accepted benchmark results are not established. [CRM snapshot](../../sources/salesforce/2026-11-02-dossier-live-read.json) |

### Proof and commitments

Ryan's [extraction viewer](https://apps.reducto.ai/external/servus-extraction-viewer/) is linked in his sent email, but this research did not independently inspect its current outputs or customer access. His statement that V3 was more consistent on the reviewed examples is a seller observation on development files. There is no accepted held-out accuracy result, demonstrated production SLA, or established Azure win. The V2/V3 JSON attachments were identified but not fetched in this research. [Sent reply and attachment metadata](../../sources/email/2026-10-30-ryan-configuration-reply.json).

The next practical steps are to agree field-level scoring, obtain ground truth and the holdout set, resolve feature-specific security questions, and select the API/Databricks architecture. Boyan promised a ground-truth progress update during November 2–4; completion is not established. A broader CEO session and additional Atlas or agent workflows remain proposed expansion. Muhammad has asked for progress on the current use case before that broader conversation. [Decision fields](../../sources/salesforce/2026-11-02-dossier-live-read.json), [Muhammad correspondence](../../sources/email/1a183be91069b22e.md).

**The deal in one line:** Win confidence in borrower-data accuracy and ownership boundaries, then use the resulting evidence to earn a broader workflow discussion.

## 1. Executive summary

**Account profile:** Alberta financial-services organization led by President and CEO Ian Burns. **Buyer type and classification: INTERNAL**; the primary opportunity improves Servus's own operations. [Leadership attribution in Q3 results](https://servus.ca/newsroom/2026/record-third-quarter-results-drive-value-for-servus-credit-union-members).

- **Scale:** Servus serves more than 600,000 Albertans. Its September 24 release reported $42.3 billion in assets under management and $31.3 billion in total assets for Q3 FY2026. [Q3 results](https://servus.ca/newsroom/2026/record-third-quarter-results-drive-value-for-servus-credit-union-members).
- **Business breadth:** Retail banking, lending, commercial and agricultural finance, wealth, insurance, payments, workplace services, and the disclosed entities below create several distinct document markets. Business-line access and data ownership vary, especially for partner-delivered offerings.
- **Immediate priority:** Borrower financial statements and collateral data have confirmed customer demand, defined evaluators, and a real comparison process. This is stronger evidence than a generic enterprise-AI pitch.
- **Atlas opportunity:** Standardize intake, splitting, extraction, review, and approved outputs where the required fields and process are known.
- **Agent opportunity:** Use the cited records to investigate unusual structures, compare amendments, propose mappings, and draft memos or communications. Keep approvals with the relevant Servus or partner owner.
- **Fit: HOT for account action.** Document AI, difficult financial structures, accuracy requirements, material backfill scale, and security review are observed in the active engagement. Funding authority, an approved production design, and measured business value remain unqualified.
- **Relevant analogue:** The internal Customer Analysis sheet identifies Basis as processing financial statements, tax documents, and bank records. That is a document-type analogue, not proof of equivalent Canadian lending results. [Analogue evidence](../../sources/research/2026-11-02-customer-analogues.json).

**Value proposition:** Give Servus a traceable borrower-data foundation that supports repeatable processing today and more capable document work across its businesses over time.

## 2. Business and revenue lines

### Financial model and relative scale

For the nine months ended July 31, 2026, Servus reported $674.1 million of net interest income and $205.2 million of non-interest income. Their sum is $879.3 million; the derived mix is approximately **76.7% net interest income / 23.3% non-interest income**. This is an income-category mix, not segment revenue. Reported income before taxes and patronage was $340.1 million, versus normalized income of $299.5 million after the release's adjustments. [Q3 results](https://servus.ca/newsroom/2026/record-third-quarter-results-drive-value-for-servus-credit-union-members).

The Q3 statements show gross loans and leases of approximately $27.313 billion: $13.579 billion residential mortgages, $11.991 billion commercial, and $1.743 billion consumer. The derived shares are approximately 49.7%, 43.9%, and 6.4%. Commercial includes agriculture, leases, and commercial credit cards, so those cannot be added again as separate portfolio totals. Gross balances differ from the $27.199 billion net carrying amount. These are exposure measures, not revenues or document counts. [Q3 statements, printed pages 3 and 16](https://servus.ca/media/kh4bxlen/cons_financialstatements_2607.pdf).

The FY2025 consolidation note identifies wholly owned Servus Wealth Strategies, Servus Registries, Stride Capital, and Servus Halal; an 81% interest in Alberta Central; and a debit Mastercard joint arrangement with Everlink. Alberta Central is a separate regulated entity with restrictions on Servus's access to its assets. [FY2025 statements, printed pages 12 and 68](https://servus.ca/media/jakbelds/cons_financialstatements_final-signed_2510.pdf).

Lending generally earns financing income; deposits fund lending and support fee relationships. Wealth, insurance distribution, registry work, and institutional services have fee or other-income mechanisms, but their individual economics are not separately quantified here. Partner commissions, revenue shares, and exact segment profitability require Servus confirmation.

### Estimated yearly lending volume (added December 11, 2026)

**These counts are Reducto estimates, not Servus figures.** Servus does not publish loan origination counts. The estimates below divide the published Q3 FY2026 loan balances above by assumed average loan sizes and assumed yearly turnover. Assumed sizes could be off by a factor of 2, so confirm real application volumes and pages per file with Servus before using them in a business case.

Published context: 600,000+ members and branches in 80+ communities ([FY2025 MD&A](https://servus.ca/media/2wyfuk0r/2025_11-mda-report.pdf)). Loans and leases grew about $1.2B in FY2025, but that figure comes from a [secondary summary](https://briefglance.com/articles/servus-hits-40b-milestone-amid-albertas-economic-rebound) and is not checked against the audited statements; see also the [FY2025 results release](https://servus.ca/newsroom/2026/servus-surpasses-40-billion-in-assets-under-management-in-fiscal-2025). Net growth understates new lending because payoffs and amortization are replaced too. No current employee count was found; the last public figure (about 2,200, 2018) predates the connectFirst merger.

| Portfolio (gross balance) | Assumptions | Est. loans outstanding | Est. new loans per year | Est. renewals and annual reviews per year |
|---|---|---|---|---|
| Residential mortgages ($13.6B) | Average balance about $275K, average new loan about $350K, 12–18% of book newly originated each year, mostly 5-year terms | about 50K | 5–7K | about 10K renewals |
| Commercial, agriculture and Stride leases ($12.0B) | Mix of large agricultural and commercial loans and small equipment leases; 20–25% of book originated each year | 20–30K | 4–8K | 15–25K annual reviews that need financial statements |
| Consumer, including dealer auto ($1.7B) | Average about $25K; loans turn over in 3–5 years | about 70K | 15–30K | small |
| **Total** | | | **about 25–45K** | **60–90K credit decisions counting renewals and reviews** |

Cross-check: Boyan's stated Treasury volumes are a 50–75K document backfill and an estimated 5–10K financial statements a year ([MEDDPICC refresh](../../updates/2026-11-02-medpicc-refresh.md)). That is one slice of the commercial annual-review flow above. By pages, all lending use cases together come to roughly 40 times the current scope (see the page estimate below; an earlier version of this section said 10–20 times by document count, which understated it because loan files are much longer than single statements). Questions to confirm with Servus: yearly applications by product, renewals that need full re-underwriting, and average pages per file.

### Estimated pages per loan and yearly page volume (added December 11, 2026)

**Reducto estimates, not Servus figures.** Pages per file come from typical Canadian loan file contents. The one Servus measurement is the Phase 2 financial statements: 8 statements, 192 pages (5, 7, 7, 8, 9, 31, 36 and 89 pages; about 24 on average, median about 8.5). The current proposal assumes 10 pages per financial statement and 20 per credit application, about 90K pages a year ongoing and 300K in the backfill.

| Use case | Typical file contents | Pages per file | Files a year | Pages a year |
|---|---|---|---|---|
| New mortgage | Application, credit report, income documents (T4s, pay stubs, NOAs; T1 returns if self-employed), 90 days of bank statements, purchase agreement, appraisal, insurer documents, commitment letter, lawyer and title package | 100–200 | 5–7K | 0.5–1.4M |
| Mortgage renewal | Renewal agreement, sometimes updated income | 10–20 | about 10K | 0.1–0.2M |
| New commercial or agriculture loan | Credit application, 3 years of statements, T2 returns, guarantor net worth and T1s, appraisal, rent roll and leases, projections, security documents (GSA, collateral mortgage, guarantees); commercial real estate with an environmental report reaches 300–600 | 150–400 | 2–4K | 0.3–1.6M |
| Equipment lease (Stride) | Application, invoice, lease agreement, PPSA registration, insurance, sometimes statements | 20–50 | 2–4K | 0.04–0.2M |
| Commercial annual review | New statements, covenant certificate, review write-up, interim statements, receivables aging, borrowing base, insurance | 40–80 | 15–25K | 0.6–2.0M |
| Consumer and dealer auto | Application, credit report, bill of sale, sales contract, proof of income, ID, insurance | 15–35 | 15–30K | 0.2–1.0M |
| **Total** | | **about 55–70 per decision** | **about 50–80K** | **about 2–6M (midpoint 3.5M)** |

- **Compared with today:** the 3.5M midpoint is about 40 times the 90K pages a year in the current Treasury scope.
- **Rough commercial size, not a quote:** under the current proposal's structure ($25K base plus $20 per 1,000 pages), 2–6M pages is about $65K–$145K a year, about $95K at the midpoint. Volume discounts and parse-only pages would change this.
- **Largest sources:** commercial annual reviews and new mortgages, about 60% of the midpoint. Commercial reviews extend directly from what Boyan is testing now.
- **Least certain:** commercial real estate file sizes, how many renewals are fully re-underwritten, and which documents (for example credit reports) already arrive as structured data. Ask Servus for pages per file by product.

### Coverage map

| Business or offering | Scope in this dossier | Recommended starting point |
| --- | --- | --- |
| 1. Retail deposits and everyday banking | Chequing, savings, USD accounts, newcomer banking, member servicing | Atlas for onboarding packets; agents for servicing exceptions |
| 2. Personal lending | Vehicle, student, renovation, consolidation, investment and small loans; HELOC | Atlas income/debt intake; agents for irregular borrower files |
| 3. Residential mortgages | Origination, renewals, refinancing and closing support | Atlas mortgage packet extraction; agents for conditions and amendments |
| 4. Servus Halal | Alternative mortgage financing | Separate Atlas schema and agent instructions for the approved structure |
| 5. Credit cards | Personal and business Mastercard; servicing and supporting documents | Atlas application intake; agents for dispute evidence |
| 6. Small business and professional practices | Operating finance, growth, acquisition and specialized practice financing | Atlas financial intake; agents for credit-file preparation |
| 7. Commercial and real estate finance | Business lending, construction, acquisition, CRE and security documents | Extend the current extraction foundation |
| 8. Agriculture and agri-business | Seasonal funding, operating accounts, farm lending and AgriInvest | Atlas recurring financial packets; agents for seasonal context |
| 9. Non-profit banking | Community accounts, surplus funds and organization servicing | Atlas organization/authority packets; agents for governance changes |
| 10. Equipment leasing | Stride capital leases, sale/leaseback and flexible payment structures | Atlas funding-file intake; agents for contract changes |
| 11. Wealth and investments | Advice, registered savings, GICs, Aviso partnership and Qtrade access | Atlas statement intake; agents for advisor preparation |
| 12. Trusts and estates | Advice and Concentra Trust services | Atlas estate inventories; agents for document comparison |
| 13. Life and living-benefit insurance | Life, critical illness, disability and related wealth protection | Atlas application evidence; agents for policy comparison |
| 14. Home and auto insurance | Partner-delivered property and auto protection | Servus referral intake first; partner processing only with access |
| 15. Commercial and equipment insurance | BrokerLink business coverage and Stride-related protection | Atlas schedules/certificates; agents for renewal comparisons |
| 16. Travel insurance | CUMIS program administered by Allianz Global Assistance | Atlas certificate facts; agents for cited servicing drafts |
| 17. Creditor and debt protection | Insurance associated with loans, overdrafts and mortgages | Atlas enrollment consistency; agents for case preparation |
| 18. Payments, cash management and FX | Making/receiving payments, merchant services, wires and USD services | Atlas document exceptions; agents for investigations |
| 19. Payroll and workplace programs | CAFT, Dayforce relationship, group RRSP/TFSA and savings | Atlas enrollment/change packets; agents for employer exceptions |
| 20. Registry services | Servus Registries | Validate current scope, then standardize relevant forms |
| 21. Alberta Central institutional services | Liquidity, lending, syndication, investments, FX, risk and audit support | Separate institutional discovery and data boundary |
| 22. Debit Mastercard services for credit unions | Disclosed Everlink joint arrangement | Atlas program documents; agents for change-impact reviews |

The following applications are **proposed**, except where the active Treasury use case is cited. Example inputs reflect common documents for the offering; their use, formats, volumes, and accessibility at Servus must be validated. Atlas and agent patterns use the operating model supplied in this request, explained in Section 4.

### 2.1 Retail deposits and everyday banking

**Business:** Servus markets chequing, savings, U.S.-dollar, and newcomer banking alongside digital and branch access. [Official product navigation](https://servus.ca/).

**Documents and Reducto:** IDs, address evidence, account-opening forms, mandates, and supporting correspondence. Parse and extract identity and account facts with source locations; distinguish document reading from identity verification.

**Atlas:** Parse → Split identity/address/forms → Extract required fields → review inconsistencies → produce an onboarding table and prefilled service form. A known checklist makes repeated intake suitable for a fixed process.

**Document agent:** Investigate an unusual onboarding or account-ownership request, read the relevant evidence and policy, and draft a cited missing-information request or servicing memo.

**Benefit and test:** Less rekeying and fewer repeat document requests. Measure first-pass completeness and handling minutes per account. Confirm which identity and service decisions must remain in existing systems. **Proposed owner:** retail operations and onboarding/compliance.

### 2.2 Personal lending

**Business:** Published products include vehicle, student, renovation, consolidation, investment and small loans, plus HELOCs. [Personal loans](https://servus.ca/personal/borrow/personal-loans).

**Documents and Reducto:** Applications, pay statements, tax assessments, debt statements, vehicle purchase agreements, and relevant collateral records. Extract dates, income periods, balances, and amounts without merging unrelated borrowers or periods.

**Atlas:** Split the packet by document type → Extract income, debt, and collateral fields → check missing evidence and mismatches → review → populate the lender's intake template.

**Document agent:** Reconcile an irregular income history or conflicting debt documents, ask for the missing evidence, and draft the underwriter's exception summary with citations.

**Benefit and test:** Reduce time assembling a decision-ready file. Measure preparation time and document resubmissions, rather than assuming faster extraction automatically increases funded loans. **Proposed owner:** consumer lending operations and credit adjudication.

### 2.3 Residential mortgages

**Business:** Servus offers residential mortgage advice and financing. Its public lawyer toolbox includes security agreements, guarantees, and assignments, demonstrating document complexity across lending. [Mortgages](https://servus.ca/personal/borrow/mortgages), [lawyer toolbox](https://servus.ca/personal/borrow/mortgages/lawyer-toolbox).

**Documents and Reducto:** Income and down-payment evidence, purchase contracts, appraisals, mortgage instructions, guarantees, and closing records. Extract parties, property identifiers, amounts, dates, and conditions while preserving amendments and schedules.

**Atlas:** Parse → Split → Extract the approved mortgage schema → check file completeness and cross-document consistency → review → fill a closing checklist or instruction template.

**Document agent:** Compare a revised purchase agreement or amendment with the approved file, identify changed conditions, and draft a revised checklist or DOCX memo for the mortgage team and counsel.

**Benefit and test:** Fewer closing-file preparation errors and less repeated review. Measure checklist accuracy and exception-resolution time. Release of funds remains with the authorized process. **Proposed owner:** mortgage fulfillment and legal operations.

### 2.4 Servus Halal mortgages

**Business:** Servus announced a cost-plus-profit home-financing structure through Servus Halal, and its FY2025 results describe the subsidiary's introduction. [Product announcement, June 6, 2025](https://servus.ca/newsroom/2025/servus-credit-union-and-working-group-announce-halal-mortgage-for-albertans), [FY2025 results](https://servus.ca/newsroom/2026/servus-surpasses-40-billion-in-assets-under-management-in-fiscal-2025).

**Documents and Reducto:** Purchase agreements, approved financing contracts, payment schedules, property evidence, and closing instructions. Use a distinct schema that preserves purchase cost, profit, total consideration, and relevant obligations instead of forcing conventional interest fields onto the contract.

**Atlas:** Extract those approved terms through a fixed checklist → compare them with the selected contract template → review → prepare the financing summary.

**Document agent:** Compare an unusual amendment with the original contract and approved policy, then draft a change summary and questions for legal and Shariah reviewers.

**Benefit and test:** More consistent documentation for a specialized product. Validate agreement-field accuracy and reviewer time; the relevant specialists determine compliance. **Proposed owner:** Servus Halal product operations and specialist review.

### 2.5 Personal and business credit cards

**Business:** Servus offers personal Mastercard products and business cards. The business-card page explicitly lists incorporation/trade-name documents, tax assessments, financial statements, and personal net-worth evidence among possible application requirements. [Personal cards](https://servus.ca/personal/borrow/credit-cards), [business application requirements](https://servus.ca/personal/borrow/credit-cards/business-mastercard/business-rewards-mastercard).

**Documents and Reducto:** Application evidence plus, where the team handles them, transaction statements, receipts, and dispute correspondence. Extract entity, signer, income, and transaction facts into separate schemas.

**Atlas:** Process a known application checklist into cited fields and an exception table. A separate fixed workflow can structure dispute submissions by transaction, date, amount, and evidence.

**Document agent:** Read a variable dispute history and draft a chronology, missing-evidence request, or case response for the appropriate card-services reviewer.

**Benefit and test:** Faster application assembly and case preparation. Measure completeness and time per case. Confirm issuer/processor responsibilities and distinguish card-insurance claims from Servus servicing. **Proposed owner:** card operations and business lending.

### 2.6 Small business and professional-practice banking

**Business:** Servus markets operating/savings accounts, borrowing, business cards, and employer services. Financing includes construction, acquisition, expansion, and the Canada Small Business Financing Program. It also advertises specialized financing for professional practices. [Small business](https://servus.ca/business/small-business), [loans and mortgages](https://servus.ca/business/small-business/borrowing-solutions/loans-mortgages), [professional practices](https://servus.ca/business/small-business/borrowing-solutions/professional-practice-program).

**Documents and Reducto:** Corporate records, financial statements, tax returns, bank statements, purchase agreements, and practice-acquisition records. Preserve legal-entity relationships and financial periods.

**Atlas:** Split and extract a standard business-finance packet → produce the financial intake table → check required evidence for the selected product → review → fill the lending template.

**Document agent:** Examine an acquisition or partner buy-in, reconcile the seller's statements with the proposed transaction, and draft the relationship manager's questions and credit-memo outline.

**Benefit and test:** Reduce preparatory work per application and make missing evidence visible sooner. Measure time to a complete file and rework. **Proposed owner:** small-business lending and practice-finance leaders.

### 2.7 Commercial lending and commercial real estate

**Business:** Published financing covers business construction, acquisition and expansion, equipment, and commercial properties such as retail, hospitality, offices and industrial buildings. [Commercial](https://servus.ca/business/commercial), [financing detail](https://servus.ca/business/small-business/borrowing-solutions/loans-mortgages).

**Documents and Reducto:** Customer-confirmed current inputs are financial statements and credit applications. Expansion could include commitment letters, guarantees, appraisals, rent rolls, security agreements and amendments. The public lawyer toolbox supports the existence of several security-document categories. [Current call](../../transcripts/meetings/gong/3741759506428605608.md), [toolbox](https://servus.ca/personal/borrow/mortgages/lawyer-toolbox).

**Atlas:** Extract printed financial lines and credit/collateral facts → apply the agreed approval and mapping process → produce a cited borrower/facility/collateral table → fill approved review or memo templates. Databricks remains the planned owner of approved mappings and annual-sales rules in the current API design.

**Document agent:** Compare a commitment amendment against the original, investigate unusual covenant or collateral relationships, and draft a credit-review memo with unresolved questions.

**Benefit and test:** This has the closest connection to the active project: less spreadsheet assembly and more traceable risk inputs. Measure value accuracy, collateral relationship accuracy, review effort and mapping exceptions. **Confirmed evaluators:** Rajat and Boyan; broader credit ownership needs agreement.

### 2.8 Agriculture and agri-business

**Business:** Servus's agriculture offering includes operating accounts, AgriInvest, authorized overdrafts, Evergreen loans, cards, and related advice. [Agri-business](https://servus.ca/business/agri-business).

**Documents and Reducto:** Farm financials, tax records, production or inventory schedules, equipment records, land appraisals and seasonal cash-flow evidence. These are proposed packet contents; separate crop years, fiscal periods, entities, and asset units.

**Atlas:** Run a repeatable annual-review packet through splitting, extraction, completeness checks and review → produce the approved financial spread and collateral inventory.

**Document agent:** Investigate a seasonal cash-flow deviation or proposed farm succession, read supporting contracts and financials, and draft the relationship manager's questions and narrative.

**Benefit and test:** Reduce repetitive preparation while preserving seasonal context for the lender. Measure time per annual review and exceptions caused by period/unit confusion. **Proposed owner:** agricultural banking and agricultural credit.

### 2.9 Non-profit and community banking

**Business:** Servus advertises a community banking plan, surplus-fund advice, employee benefits, and support for non-profit organizations. [Non-profit banking](https://servus.ca/business/non-profit).

**Documents and Reducto:** Incorporation/registration documents, board resolutions, signer changes, financial statements, budgets and, where relevant to financing, funding agreements. Differentiate board authority from personal identity.

**Atlas:** Extract organizational identity and authorized signers → check the required onboarding/change checklist → review → prepare an account-maintenance or periodic-review table.

**Document agent:** Compare new board minutes and resolutions with the existing mandate, explain apparent authority changes, and draft a request for clarification or updated documentation.

**Benefit and test:** Fewer back-and-forth requests when volunteer boards change. Measure complete-at-first-submission rate and signer-change handling time. **Proposed owner:** community banking operations; legal/compliance reviews authority questions.

### 2.10 Stride equipment leasing and sale/leaseback

**Business:** Stride's current equipment page lists capital leases, vendor/private-sale/auction routes, sale/leaseback, and flexible seasonal payment structures. It serves equipment-intensive industries across Canadian regions. [Stride equipment leasing](https://stridecap.com/services/equipment-leasing/).

**Documents and Reducto:** Lease applications, vendor invoices, serial-number schedules, asset descriptions, purchase evidence, insurance certificates, guarantees and signed leases. Preserve one-to-many asset schedules and match each asset to its financing.

**Atlas:** Split the funding packet → Extract borrower, vendor, asset, amount and payment fields → check required documents and identifier consistency → review → fill the lease/funding checklist.

**Document agent:** Review a trade-up, seasonal-payment amendment, or unusual sale/leaseback file; compare the changes and draft the approval memo or revised DOCX for review.

**Benefit and test:** Less document preparation between application and funding. Measure funding-file completeness, serial-number accuracy and administration time. A separate Servus page still references Concentra leasing, so validate current routing rather than assuming every lease goes to Stride. [Servus borrowing page](https://servus.ca/business/small-business/borrowing-solutions). **Proposed owner:** Stride underwriting and lease administration.

### 2.11 Wealth, investments and financial planning

**Business:** Servus describes investment planning with Aviso Wealth, insurance planning through Servus Wealth Strategies, estate planning, and access to Qtrade Direct Investing. Its March 2026 results reported wealth AUM above $10 billion. [Wealth offering](https://servus.ca/personal/invest-plan/wealth), [Q1 release](https://servus.ca/newsroom/2026/servus-credit-union-surpasses-10-billion-in-wealth-assets-as-part-of-strong-q1-results).

**Documents and Reducto:** Custodial statements, investment schedules, tax slips, account-opening and transfer forms, risk questionnaires and planning documents. Extract holdings and account facts without mixing account owners, currencies, cost and market value.

**Atlas:** Parse statements → Extract accounts/holdings/tax fields → review → produce a planning intake table and populate approved forms for GIC/registered-account or investment servicing where supported.

**Document agent:** Prepare an advisor briefing from a changing collection of statements and goals, compare plan versions, and draft a cited annual-review memo or client letter.

**Benefit and test:** More advisor time for advice and less manual assembly. Measure preparation time and reconciled-field accuracy. Suitability, tax advice, trades and partner-system changes remain with authorized professionals. **Proposed owner:** wealth operations and advisor enablement.

### 2.12 Trusts and estates

**Business:** Servus offers trust and estate advice; its page says trust services are provided through Concentra Trust. [Trust and estate services](https://servus.ca/personal/invest-plan/trusts-estates).

**Documents and Reducto:** Wills, trust deeds, probate documents, powers of attorney, beneficiary records, asset statements and executor correspondence. Exact requirements depend on the matter and service provider.

**Atlas:** Extract parties, dates, authorities and asset references from a defined intake packet → review → produce an estate inventory and document checklist with citations.

**Document agent:** Compare a codicil, amended deed, or new executor instruction against the original file and draft a difference memo or request for counsel's review.

**Benefit and test:** Reduce document assembly and repeated reading in estate administration. Measure inventory completeness, name/date accuracy and reviewer time. Servus's referral role does not establish access to Concentra's full case file. **Proposed owner:** trust/estate advisory and partner liaison.

### 2.13 Life, disability and living-benefit insurance

**Business:** Servus Wealth Strategies offers financial planning, life insurance and investments; its insurance team describes life, critical-illness and disability coverage. Related Servus pages also describe annuities and segregated funds. [Servus Wealth](https://wealth.servus.ca/about/about-us), [life insurance](https://servus.ca/personal/protect/life-insurance), [annuities](https://servus.ca/personal/protect/life-insurance/life-annuities), [segregated funds](https://servus.ca/personal/protect/life-insurance/segregated-funds).

**Documents and Reducto:** Applications, needs analyses, existing policies, illustrations, beneficiary forms and insurer evidence requests. Sensitive medical evidence should be in scope only where Servus is entitled to process it.

**Atlas:** Extract approved application/policy fields → check missing answers and document consistency → review → prepare the insurer/advisor submission packet.

**Document agent:** Compare existing protection with proposed policy terms, identify exclusions or differing definitions, and draft a cited comparison or client-discussion document for a licensed advisor.

**Benefit and test:** Less repeated policy reading and application rework. Measure missing-field returns and advisor preparation time. Reducto assists evidence preparation; the licensed advisor and carrier retain advice and underwriting decisions. **Proposed owner:** wealth insurance operations.

### 2.14 Home and auto insurance

**Business:** The current home-insurance page identifies the Servus Insurance Services Home and Auto name as licensed to belairdirect Agency, not a Servus subsidiary, with coverage underwritten by Belair Insurance Company. [Current home-insurance disclosure](https://servus.ca/personal/protect/home-insurance).

**Documents and Reducto:** Servus-controlled referral forms and member communications are the initial scope. Policy declarations, renewal notices, property/vehicle schedules and claims evidence require partner access and agreement.

**Atlas:** Standardize referral intake and supporting documents into a cited handoff table. If the partner participates, add fixed extraction of policy, property/vehicle and renewal fields.

**Document agent:** Draft an evidence-linked referral brief or compare renewal documents for an authorized servicing team, highlighting questions for the licensed broker.

**Benefit and test:** More complete referrals and less repeated member explanation. Measure referral completeness and servicing preparation time. The insurer's claims operation is not established as a Servus-owned workflow. **Proposed owner:** insurance partnerships and partner operations.

### 2.15 Commercial and equipment insurance

**Business:** Servus's commercial insurance program is powered by BrokerLink, explicitly not a Servus subsidiary. Published coverage includes property, auto, agriculture, equipment breakdown, interruption, cyber and liability. Stride also lists equipment-related protections. [Business insurance](https://servus.ca/personal/protect/business-insurance), [Stride protections](https://stridecap.com/services/equipment-leasing/).

**Documents and Reducto:** Asset schedules, insurance certificates, policy declarations, endorsements and renewal submissions; loss histories only if available through the authorized partner workflow.

**Atlas:** Extract coverage dates, insured entities, asset identifiers, limits and relevant certificate fields → check the lender's evidence requirements → review → produce a renewal/collateral-coverage table.

**Document agent:** Compare a renewal and endorsements with the existing policy and lending requirements, then draft a gap memo for the broker and lender.

**Benefit and test:** Less manual certificate checking and clearer collateral coverage records. Measure asset-match accuracy and expired/missing-evidence exceptions. A broker determines coverage adequacy. **Proposed owner:** business-insurance partnerships, Stride administration and lending operations.

### 2.16 Travel insurance

**Business:** Servus markets CUMIS travel coverage; the current page identifies CUMIS General Insurance as underwriter and Allianz Global Assistance as administrator. [Travel insurance](https://servus.ca/personal/protect/travel-insurance).

**Documents and Reducto:** Certificates, itinerary details, plan summaries, renewal communications, and member correspondence. Claims and medical evidence belong in a separate partner-controlled scope.

**Atlas:** Extract plan, traveler, trip-date and certificate facts → check the selected servicing checklist → review → prepare the referral or service-request record.

**Document agent:** Read a member's changing circumstances alongside the certificate, locate relevant clauses, and draft a cited explanation and questions for the administrator.

**Benefit and test:** Less time locating policy facts and routing requests. Measure retrieval accuracy and servicing time. The agent should not determine medical eligibility or claim entitlement. **Proposed owner:** member service/insurance partnerships and the administrator.

### 2.17 Creditor and debt protection

**Business:** Servus offers insurance linked to loans, overdrafts and mortgages through CUMIS-related arrangements. Its debt-protection page identifies separate insurer and administration responsibilities. [Payment protection](https://servus.ca/personal/borrow/personal-loans/payment-protection), [debt-protection disclosure](https://servus.ca/personal/protect/life-insurance/debt-protection).

**Documents and Reducto:** Enrollment forms, certificates, lending documents, payment schedules, cancellations and servicing correspondence.

**Atlas:** Extract the borrower, lending account, insured amount, coverage selection and effective dates → compare enrollment and loan facts → review → produce an enrollment/servicing checklist.

**Document agent:** Reconstruct the document timeline after a refinance, cancellation or disputed enrollment and draft a case summary for the appropriate Servus and insurer reviewers.

**Benefit and test:** Fewer mismatched loan/coverage records and less case preparation. Measure reconciliation accuracy and handling time. Coverage and claims determinations remain with the responsible insurer. **Proposed owner:** lending operations and creditor-insurance liaison.

### 2.18 Payments, merchant services, cash management and foreign exchange

**Business:** Servus offers payment collection/disbursement services, CAFT, business USD accounts, wires and FX; merchant acceptance is offered through Chase Merchant Services. [Receiving payments](https://servus.ca/business/making-receiving-payments/receiving-payments), [business banking](https://servus.ca/business/small-business/banking-solutions).

**Documents and Reducto:** Merchant applications, mandates, invoices/remittances, payment-change requests, wire instructions and exception correspondence. Clean payment feeds already in structured form do not need document parsing.

**Atlas:** Extract relevant document fields → validate against authorized records → review discrepancies → produce reconciliation suggestions or a servicing table. Payment authorization and execution stay in the controlled payment system.

**Document agent:** Investigate an unmatched remittance or disputed instruction across documents and permitted read-only transaction tools, then draft an explanation and proposed resolution.

**Benefit and test:** Less exception investigation and duplicate keying. Measure match accuracy and exception-resolution time; do not equate reading an invoice with verifying payment authority. **Proposed owner:** payments operations, cash-management services and merchant partnerships.

### 2.19 Payroll, employer services and workplace savings

**Business:** Servus publishes payroll services through CAFT and a Dayforce relationship, plus employee group savings, group RRSP and group TFSA programs. [Payroll](https://servus.ca/business/payroll-benefits/payroll), [employee solutions](https://servus.ca/business/small-business/employee-solutions).

**Documents and Reducto:** Employer setup forms, employee enrollment/change documents, contribution instructions, authorizations and supporting correspondence. Parse documents at setup and exception points; preserve structured payroll files as structured data.

**Atlas:** Extract the approved enrollment/change fields → check signatures/required evidence and identifiers → human review → populate the employer-service checklist or approved upload preparation table.

**Document agent:** Investigate a contribution discrepancy or changing employer request, compare instructions with available records, and draft a reconciliation note or response for operations.

**Benefit and test:** Fewer incomplete submissions and less exception work. Measure enrollment rework and reconciliation time. Payroll runs, beneficiary changes and money movement require the existing approvals. **Proposed owner:** employer-services operations and partner liaison.

### 2.20 Servus Registries

**Business:** The FY2025 consolidation note identifies Servus Registries as providing registry services. It does not establish the current service catalog, transaction volume, or technology stack. [FY2025 statements, printed page 12](https://servus.ca/media/jakbelds/cons_financialstatements_final-signed_2510.pdf).

**Documents and Reducto:** A discovery-led candidate is registry forms and supporting authority/identity records. Do not assume specific motor-vehicle, land-title or corporate-registry services without confirming the subsidiary's present operations.

**Atlas:** Once the actual service is known, build a fixed intake/extraction/checklist process for its required forms, producing cited records ready for staff verification and approved submission.

**Document agent:** Review a returned or unusual application, compare the evidence with the service requirements, and draft a missing-information request or correction note.

**Benefit and test:** Potentially reduce returned applications and manual entry. First confirm active services, permission to process the documents and actual volume; then measure first-pass acceptance and minutes per transaction. **Proposed owner:** registry operations, name unverified.

### 2.21 Alberta Central institutional services

**Business:** Alberta Central describes liquidity management, lending advice, syndication, FX, investment products, risk tools, audit and compliance support for credit unions. [Official institutional services](https://albertacentral.com/services/).

**Documents and Reducto:** Proposed inputs include syndication agreements, counterparty financials, investment/credit papers, audit evidence and regulatory correspondence. A separate entity's mandate and access rules require separate discovery.

**Atlas:** Extract defined facility, counterparty, date and obligation fields → check requirements → review → produce institutional servicing tables or evidence checklists.

**Document agent:** Compare a syndication amendment, assemble a cited counterparty review, or draft an audit-response memo from changing evidence.

**Benefit and test:** Reduce recurring institutional-document preparation and improve the link between reviewed facts and sources. Measure preparation time and critical-field completeness. No assumption of Servus-wide purchasing or data authority follows from financial consolidation. **Proposed owner:** Alberta Central treasury/lending, risk or audit leadership.

### 2.22 Debit Mastercard services for other credit unions

**Business:** Servus discloses a joint arrangement with Everlink to provide debit Mastercard services to other credit unions. This is distinct from Servus's retail cards and merchant acceptance offering. [FY2025 statements, printed page 12](https://servus.ca/media/jakbelds/cons_financialstatements_final-signed_2510.pdf).

**Documents and Reducto:** Candidate inputs are participating-credit-union agreements, onboarding packs, attestations, program changes and operational incident records. Validate the current arrangement and document ownership.

**Atlas:** Extract program, institution, obligation, date and attestation fields → check a standard onboarding/periodic-review checklist → review → produce the program administration table.

**Document agent:** Compare a network/program change with participating institutions' documents and draft a cited impact assessment or implementation checklist.

**Benefit and test:** Less repeated agreement review and stronger obligation tracking. Measure administration time and missed-document exceptions. This does not replace card authorization, switching or network processing. **Proposed owner:** payments partnerships and joint-arrangement operations.

### Additional group interests and completeness boundaries

Alberta Central's disclosed interests include Prairie Payments Joint Venture, RemainCo (formerly Celero Solutions), 16170277 Canada Inc. HoldCo, and CU CUMIS Wealth Holdings. These are indirect interests, not four additional confirmed Servus sales opportunities. [FY2025 statements, printed page 12](https://servus.ca/media/jakbelds/cons_financialstatements_final-signed_2510.pdf).

| Interest | Potential Atlas benefit, if document scope is verified | Potential agent benefit, if access is established |
| --- | --- | --- |
| Prairie Payments JV | Standardize participant onboarding, attestations and exception records | Investigate document-based payment exceptions and draft change-impact notes |
| RemainCo | Extract obligations and dates from relevant service or transition agreements | Compare contract/transition versions and draft an obligation summary |
| HoldCo | Maintain a fixed register of governance, contract and reporting documents | Prepare a cited governance or transaction-document briefing |
| CU CUMIS Wealth Holdings | Structure relevant insurance/wealth partner reporting and attestations | Compare agreements or reports and draft questions for the partner |

The present operating remits and document workloads of these interests need verification before qualification. Financial interests do not provide permission to access partner data. The former connectFirst products are included under the corresponding businesses above; online, mobile and branch banking are delivery channels rather than separate revenue segments. Investment securities, securitization, liquidity and regulatory capital are covered as Treasury functions below.

## 3. What is new since August 4, 2026

| Date | Verified development | Account implication and validation question |
| --- | --- | --- |
| September 24 | Q3 results reported record year-to-date profitability, growth and benefits from integration. [Release](https://servus.ca/newsroom/2026/record-third-quarter-results-drive-value-for-servus-credit-union-members) | Tie the business case to operating capacity and member service. Ask which measurable processing costs and delays the business owner wants to change |
| October 2–4 | The planned banking conversion took place; the current official update says conversion is complete. [Conversion update](https://servus.ca/banking-updates/for-servus-members) | Different historical documents and identifiers may still need normalization. This is a discovery hypothesis, not evidence that conversion failed |
| September 24–October 30 | The private engagement advanced from Treasury discovery to schema, mapping and comparative-evaluation design. [Call archive](../../transcripts/meetings/gong/INDEX.md), [configuration email](../../sources/email/2026-10-30-ryan-configuration-reply.json) | Prioritize the current evaluation and its explicit data/approval boundaries before asking for enterprise scope |
| November 2 | CRM stage is Technical & Business Validation; the November 3 sponsor discussion is booked. [CRM](../../sources/salesforce/2026-11-02-dossier-live-read.json), [calendar](../../sources/calendar/2026-11-02-muhammad-event.json) | Use the discussion to identify the funded owner and agree the evidence needed for a broader workflow session |

The merger itself occurred in May 2024, Stride's acquisition in 2023, and the Halal announcement in June 2025; they are background rather than new events in this window. The accessible newsroom did not establish a newly shipped Servus document-agent product. The private record supports an evaluation, not a production launch.

## 4. Where to anchor Reducto's value

### Fit evidence

| Signal | Status in this account |
| --- | --- |
| AI/ML on documents | Observed evaluation of extraction and contextual mapping; deployment is unconfirmed |
| Complex documents | Observed statement labels, headings, financial tables and collateral relationships |
| Accuracy requirements | Observed scoring discussion and required financial-risk inputs; final acceptance criteria remain open |
| High document volume | Observed historical planning range of 50–75K files; not recurring monthly consumption |
| General AI/ML usage | Observed hands-on document-AI evaluation; broader production-AI maturity is unverified |
| Compliance and audit needs | Observed security, model/subprocessor, retention and residency questions |

Evidence: [initial discovery](../../transcripts/meetings/gong/639533194666058916.md), [October 28 evaluation/security discussion](../../transcripts/meetings/gong/3741759506428605608.md), [customer configuration questions](../../sources/email/1a18d95358c38c0e.md). The near-term timing signal is the active comparative evaluation and sponsor discussion; this does not imply a shipped document-AI feature.

### The initial proposition

The most defensible problem is not simply that Servus has PDFs. The customer needs consistent borrower and collateral data from heterogeneous records, with enough traceability to support financial-risk work. A parser can read a number correctly while still assigning it to the wrong accounting concept, period, borrower or facility. The evaluation should therefore separate reading accuracy, contextual interpretation, approved mappings and downstream business rules.

**Lead with:** “Let's prove that your statement and collateral data reaches Databricks accurately, with a source for each important field and a controlled path for new labels.”

### Atlas and document agents

The following operating model comes from the user's instructions for this dossier. Official Reducto documentation independently supports parsing, splitting, schema extraction, PDF/DOCX editing, reusable pipelines and agent tooling. The proposed Atlas tables, review steps and run traces follow the supplied model; their exact deployment and integration need agreement for Servus. [Current Reducto overview](https://docs.reducto.ai/overview).

| Dimension | Atlas Workflows | Document agents |
| --- | --- | --- |
| Control | Fixed graph built once; each document follows the configured sequence | Instructions and tools; the LLM chooses steps at runtime |
| Example | Parse → Split → Extract → review → Edit approved template | “Compare this amendment with the original, investigate discrepancies, and draft an updated memo” |
| Best fit | Defined inputs, repeatable outputs, known rules and recurring volume | Variable evidence, exceptions, comparison, investigation and drafting |
| Output | Cited tables, reviewed records, approved document templates and run trace | Cited analysis, proposed actions, comparison tables, draft DOCX or other files |
| Benefit | Repeatable processing, measurable throughput, consistent operational controls | Flexible work across documents and tools when the next step is uncertain |
| Trade-off | New scenarios need explicit workflow changes and exception handling | Path and output may vary; expect slower and more expensive tasks under the supplied model |
| Review | Staff review critical fields and exceptions before the approved output is used | A qualified reviewer approves interpretations, document changes and consequential actions |

**Deterministic means the orchestration is fixed.** AI inside a Parse or Extract step can still vary or make mistakes. Version the configuration, test repeated runs, validate outputs and retain review evidence. Agents can also be logged and audited; the difference is that their path is selected during the task rather than predefined.

Arrows in this dossier describe proposed process steps, not a promise that every validation, approval, export or connector is a native Atlas node. Reducto primitives provide document processing; business rules, integrations and approval ownership must be assigned explicitly.

### A practical combined design

1. **Process routine files:** Atlas or an API pipeline parses, splits and extracts cited borrower records.
2. **Apply approved rules:** Servus's agreed mapping and business-rule layer resolves known labels and calculates derived measures.
3. **Escalate unfamiliar cases:** An agent uses the cited evidence and approved reference material to propose a mapping, investigate a relationship or draft a memo.
4. **Approve and reuse:** Servus approves the interpretation and, where appropriate, updates its controlled mapping table or process.

This matches the direction of Ryan's V3 proposal and his separate suggestion that an agent could propose a hierarchy from extracted labels. He explicitly said Parse and Extract do not create that hierarchy themselves. Servus has asked to discuss feasibility and architecture before building the full process. [Sent October 30 explanation](../../sources/email/2026-10-30-ryan-configuration-reply.json).

## 5. Document sources and priorities

The priority order combines confirmed demand, estimated operational scale and the consequence of a wrong field. Unmeasured volumes are not assigned invented numerical scores.

| Document source | Workflow and scope | Volume evidence | Consequence of a mistake | Priority |
| --- | --- | --- | --- | --- |
| Borrower financial statements and analyst spreads | Treasury/credit financial data and approved mappings | Part of the 50–75K historical population; ongoing 5–10K/year is the account estimate for the current use case | Wrong period, sign, unit or category contaminates financial-risk inputs | Highest: confirmed demand |
| Credit applications and collateral/facility evidence | Exposure and security relationships | 11 credit applications in the initial 30-document sample | Incorrect collateral allocation or relationships distort downstream analysis | Highest: confirmed schema need |
| Commitment letters, guarantees and amendments | Lending obligations and terms | Business-line volume unmeasured; some document categories are publicly evidenced | A missed change may produce an incorrect obligation summary | High: adjacent expansion |
| Mortgage closing and income packets | Fulfillment and completion | Unmeasured; mortgage exposure indicates material business scale, not file count | Missing conditions or wrong parties can require rework or delay closing | High: validate volume |
| Stride lease funding files | Equipment financing and administration | Unmeasured | Wrong serial number, asset amount or schedule creates funding-file errors | High: document-rich operation |
| Wealth statements and transfer forms | Advisor preparation and account servicing | Unmeasured | Misstated holdings, owner or value produces an incorrect review package | Medium/high: advisor capacity |
| Organization/KYC and non-profit authority packets | Onboarding and servicing | Unmeasured | Incomplete or incorrect identity/authority records cause escalation and rework | Medium/high: cross-business reuse |
| Insurance applications, certificates and schedules | Distribution, lender evidence and partner servicing | Unmeasured; partner access varies | Incorrect coverage facts can mislead a reviewer or require resubmission | Medium: access-dependent |
| Payroll, payment and registry exception documents | Operational setup and exceptions | Unmeasured | Incorrect amounts, identities or instructions create servicing risk | Medium: qualify document share |
| Institutional, audit and vendor records | Alberta Central and shared functions | Unmeasured | Missing obligations or weak source evidence increases review work | Medium: separate qualification |

Volume and schema evidence: [initial discovery](../../transcripts/meetings/gong/639533194666058916.md), [October 28 call](../../transcripts/meetings/gong/3741759506428605608.md), [current CRM notes](../../updates/2026-11-02-medpicc-refresh.md). Product evidence is linked in Section 2.

### Packet anatomy and difficult cases

| Packet | Component and structure | Important parsing/interpretation challenge | Proposed Reducto output |
| --- | --- | --- | --- |
| Financial statement, customer-confirmed category | Statement tables, headings, notes and periods; table-heavy/semi-structured | Identical labels under current and long-term sections; signs, units, comparative periods and consolidated entities | Printed label, section, period, value, unit and citation; separate approved mapping |
| Credit application, customer-confirmed category | Facility tables, collateral schedules and narrative; semi-structured/free text | Many-to-many collateral/facility links and the difference between source values and computed ratios | Borrower, facility and collateral records with explicit links and unresolved cases |
| Mortgage/credit closing packet, proposed composition | Purchase contract, appraisal, guarantee, instruction form and amendments; mixed forms/narrative/scans | Correct parties, version precedence, attached schedules and missing conditions | Cited facts and reviewed closing checklist |
| Equipment lease packet, proposed composition | Invoice, serial schedule, lease, guarantee and insurance; tables/forms/scans | Line-item identity and asset-to-contract alignment | Reviewed asset/funding table |
| Wealth packet, proposed composition | Multiple custodial statements, tax slips and forms; tables/fixed forms | Account ownership, currency, market value versus cost and duplicate statements | Structured planning intake and exception table |
| Estate or insurance packet, proposed composition | Instruments/policies, amendments, schedules and correspondence; narrative/forms | Clause context, effective dates and superseded documents | Cited comparison evidence and draft summary |

The confirmed label and collateral difficulties are described in [Boyan's email](../../sources/email/1a18d95358c38c0e.md). Scans, handwriting and other difficult formats should be included in sampling if present; their prevalence in Servus's corpus is unmeasured.

## 6. Document agents and evidence of demand

| Candidate | Status | Document dependency | Suggested first task and measure |
| --- | --- | --- | --- |
| Financial-label/hierarchy assistant | Seller-proposed response to a customer question; not deployed | Printed statement labels, section context, approved item table and citations | Propose new labels and hierarchy positions; measure acceptance and correction rate |
| Credit-review assistant | Expansion hypothesis adjacent to the current extraction project | Financials, applications, commitments, guarantees and collateral links | Draft a cited annual-review memo; measure unsupported claims and reviewer editing time |
| Mortgage/lease amendment assistant | Expansion hypothesis | Original contract, amendments, schedules and approved templates | Compare changes and draft an updated checklist or DOCX; measure missed material changes |
| Wealth/estate preparation assistant | Expansion hypothesis; partner access may constrain it | Statements, planning records and legal instruments | Prepare the advisor's or estate team's briefing; measure factual accuracy and preparation time |
| Operational exception investigator | Expansion hypothesis across payments, insurance, payroll and registry work | Case documents, correspondence and permitted system reads | Reconstruct the case and draft a resolution proposal; measure time and reviewer acceptance |

The active record proves demand for structured data and evaluation work. It does not prove these agents are already being built by Servus. The most concrete agent discussion is Ryan's proposed label-hierarchy assistant. [October 30 sent reply](../../sources/email/2026-10-30-ryan-configuration-reply.json).

## 7. Document-processing workflows and shared functions

Section 2 maps the customer businesses. The following functions can reuse the same cited-document foundation without being presented as additional customer revenue segments.

| Function | Inputs and current evidence | Atlas benefit | Agent benefit | Ownership and measurable outcome |
| --- | --- | --- | --- | --- |
| Treasury, capital and balance-sheet risk | Borrower statements/applications; manual Excel work and Databricks destination are supported by the engagement | Repeatable extraction, review and controlled delivery of source data | Investigate new labels, relationships or exceptions and draft explanations | Rajat/Boyan; critical-field accuracy, coverage, review minutes and time to a usable dataset |
| Credit risk, annual reviews and portfolio monitoring | Existing engagement involves credit stakeholders; broader operational process requires validation | Standardized financial/collateral records and recurring evidence checks | Draft covenant/credit reviews or explain unusual changes | Credit-risk owner to confirm; completeness, rework and review time |
| Compliance, AML/KYC and internal audit | Security/data handling questions are confirmed; broader AML/audit automation is proposed | Extract defined evidence and maintain cited checklists | Prepare case chronologies, evidence requests or audit-response drafts | Relevant compliance/audit owner; evidence completeness and review effort. Extraction alone does not verify identity, detect fraud or establish compliance |
| Finance, procurement, legal and vendor management | Proposed expansion; current tools/volumes unknown | Invoice/contract field capture, fixed checklists and approved template filling | Compare contracts and draft obligation, renewal or negotiation summaries | Robert's operations remit is evidenced; exact functional owners to confirm; minutes per file and missed-obligation exceptions |
| Integration, member service and knowledge work | Completed system conversion is public; historical data differences are described privately | Normalize defined legacy-document fields and route routine requests | Investigate cross-document discrepancies and draft cited internal answers | Technology/operations owners; reconciliation accuracy and servicing preparation time |
| Community investment and grants administration | Servus's community orientation is public; document workload is a hypothesis | Standardize application and reporting fields if this team processes grant packets | Compare applications or draft reporting summaries for staff review | Community program owner to qualify; application completeness and staff handling time |

For the existing use case, the alternatives are **manual Excel/internal work and Azure Document Intelligence**. Databricks is the downstream environment, not an established competing parser. For other businesses, the parser, case system and manual-process baseline are unknown. [Current competitive and architecture notes](../../sources/salesforce/2026-11-02-dossier-live-read.json).

## 8. Buying committee and workflow owners

### Relationship map and product relevance

These six people form a focused existing-relationship and potential-sponsor map. Public seniority does not establish involvement in the current purchase. Contact details below are reused CRM data, not newly verified mailbox deliverability.

| Person and evidenced title | Relationship and workflow | API relevance / Atlas relevance | Contact and CRM ownership | Evidence |
| --- | --- | --- | --- | --- |
| **Boyan Marinov**, Director Capital and Balance Sheet Management, Treasury | Active schema/evaluation owner; champion candidate, not qualified buying champion | High / high: extraction, mappings, review and risk-data outputs | boyan.marinov@servus.ca; CRM owner Elliot Goldwater | [Signature and requirements](../../sources/email/1a18d95358c38c0e.md), [live CRM](../../sources/salesforce/2026-11-02-dossier-live-read.json) |
| **Rajat Varma**, Head of Treasury | Active business/use-case sponsor; financial risk, liquidity and capital remit | High / high: data foundation and repeatable capital-related processes | rajat.varma@servus.ca; CRM owner Elliot Goldwater | [Self-introduction at 02:23](../../transcripts/meetings/gong/639533194666058916.md), [CRM](../../sources/salesforce/2026-11-02-dossier-live-read.json) |
| **Muhammad Shalwani**, Head of Partnerships | Existing sponsor/leadership access; budget authority unverified | Sponsor relevance / high for expansion discussion | muhammad.shalwani@servus.ca; CRM owner Elliot Goldwater | [Current signature/context](../../sources/calendar/2026-11-02-muhammad-event.json), [correspondence](../../sources/email/1a183be91069b22e.md) |
| **Robert Christiansen**, Head of Operational and Corporate Services | Introduced as overseeing back-office functions; expansion involvement to reconfirm | Integration sponsor hypothesis / high operations relevance | robert.christiansen@servus.ca; CRM owner Elliot Goldwater | [Self-introduction at 03:21](../../transcripts/meetings/gong/639533194666058916.md), [CRM](../../sources/salesforce/2026-11-02-dossier-live-read.json) |
| **Atul Varde**, Chief Information and Payments Officer | Public technology/payments leader; current deal participation unverified | High platform relevance / proposed payments and technology sponsor | [Public profile](https://www.linkedin.com/in/avarde/); no matching contact in the bounded account query | [Official title](https://servus.ca/about/our-story/our-organization/executive-leadership/atul-varde), [discovery audit](../../sources/research/2026-11-02-contact-discovery.json) |
| **Randy Allarie**, Chief Risk Officer | Public risk leader; current deal participation unverified | Risk-review sponsor hypothesis / proposed risk workflow sponsor | [Public profile](https://www.linkedin.com/in/randy-allarie-5b704b6/); no matching contact in the bounded account query | [Official title](https://servus.ca/about/our-story/our-organization/executive-leadership/randy-allarie), [discovery audit](../../sources/research/2026-11-02-contact-discovery.json) |

**Other required roles:** funded economic buyer and signer; security reviewer; credit-risk approver; Databricks/integration builder; lending, mortgage, Stride, wealth and insurance operations owners; Alberta Central/joint-arrangement owners where relevant. Cuong, Yichuan and Gary appear in the active technical/security correspondence, but their exact current titles and approval authority were not verified. Use existing relationships to resolve these roles before broader outreach.

Discovery covered API/data/technology titles and Atlas-relevant risk, operations, commercial and wealth leadership. Clay returned three profiles with no further results indicated: Randy was corroborated, Atul was resolved using Servus's official page despite an outside board role in Clay's primary position, and a retired profile was excluded. It was a bounded leadership search, not an exhaustive employee hunt. Deepline was unavailable; Apollo was available but not used for new paid email/mobile enrichment. [Provider query and audit](../../sources/research/2026-11-02-contact-discovery.json).

### Individual KPI hypotheses

All KPIs below are **inferred likely KPIs**, with unknown personal baselines and targets. The role is evidenced; metric ownership is not. The common company anchors are the stated integration/scale benefits and disciplined financial performance in the [September 24 results](https://servus.ca/newsroom/2026/record-third-quarter-results-drive-value-for-servus-credit-union-members). Each proposed linkage below is an inference, not a management quote.

#### Boyan Marinov

Assumed remit: accuracy and usability of capital/balance-sheet data. Confidence in the workflow connection is high because he supplies schema and evaluation requirements.

| KPI and direction | Improvement and proposed Reducto contribution | Company linkage and validation |
| --- | --- | --- |
| Critical-field accuracy, correct required values / labeled values ↑ | API extraction plus Atlas review reduces unchecked reading errors | Reliable risk inputs; validate scoring by field and source period |
| Approved mapping coverage, mapped eligible lines / total eligible lines ↑ | Extract context; apply Servus's approved table; agent proposes unknown labels | Usable enterprise data; who owns approval and the denominator? |
| Review effort, analyst minutes / accepted document ↓ | Cited records let staff verify the relevant evidence | Capacity/expense discipline; measure a matched manual baseline |
| Relationship completeness, correct required collateral links / expected links ↑ | Extract facility/collateral entities and review ambiguous links | Risk-data quality; use labeled many-to-many examples |
| Processing timeliness, p95 time to accepted record ↓ | Fixed pipeline for routine files; bounded agent escalation | Timely Treasury analysis; separate compute time from review queue time |

#### Rajat Varma

Assumed remit: capital, liquidity and financial-risk readiness. Role confidence is high; personal performance measures remain unconfirmed.

| KPI and direction | Improvement and proposed Reducto contribution | Company linkage and validation |
| --- | --- | --- |
| Required-data coverage, complete exposures / in-scope exposures ↑ | Backfill and recurring pipelines provide cited inputs | Capital-data readiness; confirm the required population |
| Delivery readiness, agreed data milestones completed on time ↑ | Stage processing, exceptions and acceptance visibly | Execution capacity; reconfirm regulatory and internal dates |
| Data correction burden, adjustments / reporting cycle ↓ | Preserve source facts and approved mappings separately | Financial-management discipline; reconcile against current reports |
| Analysis cycle time, days from source intake to usable dataset ↓ | Atlas/API prepares standard data; agents explain exceptions | Faster analysis; measure approval delays separately |
| Capital/liquidity reporting reliability ↑ | Better source-data completeness may contribute indirectly | Financial resilience; Reducto does not determine capital ratios or liquidity outcomes |

#### Muhammad Shalwani

Assumed remit: partnership coordination and access to broader business opportunities. His personal commercial targets and budget remit are unverified.

| KPI and direction | Improvement and proposed Reducto contribution | Company linkage and validation |
| --- | --- | --- |
| Partner evaluation time, days to a documented decision ↓ | A shared scorecard and cited results reduce unresolved questions | Execution discipline; confirm his coordination responsibility |
| Pilot-to-operating-value conversion, successful pilots / completed pilots ↑ | Start with a measurable workflow before wider expansion | Realized scale benefits; define “successful” with the business owner |
| Sponsor coverage, required functions with an engaged owner / required functions ↑ | Business-line examples support relevant introductions | Cross-business value; validate which introductions he owns |
| Realized partnership value, benefit supported by accepted evidence ↑ | Separate extraction, review and agent-task costs/benefits | Member/operating value; who approves the business case? |
| Stakeholder satisfaction or repeated escalations ↓ | Clear commitments and evidence reduce coordination friction | Member-focused execution; identify the actual feedback mechanism |

#### Robert Christiansen

Assumed remit: relevant back-office functions, consistent with his introduction; individual functional ownership needs reconfirmation.

| KPI and direction | Improvement and proposed Reducto contribution | Company linkage and validation |
| --- | --- | --- |
| Cost or handling minutes / completed service case ↓ | Atlas handles repeated intake; agents prepare unusual cases | Operating capacity; establish volume and loaded cost |
| Straight-through preparation rate, files needing no rekeying / files processed ↑ | Standard schemas and completeness checks prepare usable records | Integration benefits; define review versus rekeying carefully |
| Service cycle time, p95 elapsed time / case ↓ | Clear exception routing reduces investigation work | Member experience; measure queue and approval delays |
| Rework rate, returned or corrected cases / completed cases ↓ | Cross-document checks and citations support review | Quality at scale; agree which errors are document-caused |
| Capacity, accepted cases / staff hour ↑ | Reuse fixed workflows and reserve agents for complex tasks | Scale without proportional administration; validate realized redeployment |

#### Atul Varde

Assumed remit: technology/payments platform choices; involvement in this project is a hypothesis. Confidence in title is high, in current purchase ownership low.

| KPI and direction | Improvement and proposed Reducto contribution | Company linkage and validation |
| --- | --- | --- |
| Integration lead time, days to an accepted production interface ↓ | Stable API/pipeline contract reduces custom ingestion work | Integration execution; confirm architecture and owning team |
| Document-service reliability, successful accepted jobs / submitted jobs ↑ | Track parse/extract failures, retries and reviewed completion | Operational resilience; test representative load and recovery |
| Engineering maintenance, hours / document integration ↓ | Reusable document primitives reduce format-specific code | Technology capacity; compare with the existing Azure/internal design |
| Unit cost, total processing/review cost / accepted record ↓ | Use routine pipelines and selective agent escalation | Expense discipline; include hosting, review and support costs |
| Platform-control compliance, required controls satisfied / applicable controls ↑ | Verify actual deployment, access, logging and data handling | Controlled integration; security must approve feature-specific evidence |

#### Randy Allarie

Assumed remit: enterprise/credit risk governance; current evaluation participation is unverified. Product effects on portfolio outcomes are indirect.

| KPI and direction | Improvement and proposed Reducto contribution | Company linkage and validation |
| --- | --- | --- |
| Risk-data completeness, required evidence available / required evidence ↑ | Cited extraction and review improve data preparation | Prudent financial management; agree material fields and coverage |
| Undetected critical-error rate, material errors found after acceptance / accepted files ↓ | Field-specific review, cross-checks and holdout testing | Reporting reliability; independently inspect accepted outputs |
| Evidence traceability, sampled material fields with valid source support / sampled fields ↑ | Preserve page/field citations and reviewed records | Auditability; test citation correctness and retained evidence |
| Exception closure time, days from issue to approved resolution ↓ | Agents organize evidence; owners approve resolutions | Risk governance; confirm escalation and closure authority |
| Model/change-control coverage, material processing changes tested / changes deployed ↑ | Version workflows and regress against held-out/repeated cases | Operational resilience; extraction is an input, not a credit-risk model replacement |

## 9. Reducto business case

### Capability and competitive mapping

| Servus problem | Proposed contribution | Evidence/limit |
| --- | --- | --- |
| Difficult statements, tables and mixed packets | Parse, Split and schema-based Extract | [Official capabilities](https://docs.reducto.ai/overview); accuracy must be measured on Servus documents |
| Need to verify important fields | Field/page/bounding-box citations and confidence where supported | [Extract documentation](https://reducto.ai/extract); confidence is not an accuracy guarantee |
| Repeatable preparation and template filling | Configured pipelines and Edit; Atlas review/table/trace model supplied by the user | [Official Edit/pipeline overview](https://docs.reducto.ai/overview); agree supported file features and integration |
| Unknown labels, amendments and investigations | Agent-directed use of document tools, reference material and approved system access | Agent output is a proposal requiring validation; exact tool availability is deployment-specific |
| Databricks ownership of mappings and business rules | Extract source facts first, then resolve approved rules in Servus's layer | [Customer requirements and seller V3 design](../../sources/email/2026-10-30-ryan-configuration-reply.json) |

The named comparison is Azure Document Intelligence. Compare **accepted-output quality and total effort** on the same unseen files: extracted-value accuracy, mapping accuracy, citation correctness, collateral relationships, repeatability, latency, configuration/development effort and reviewer minutes. Keep the development examples out of the final holdout. No published generic benchmark substitutes for this evaluation.

### Customer analogues

The following are internal sales-sheet references, not independently verified claims that these organizations run the same Servus workflow. No percentage improvement or Canadian-regulatory outcome is transferred to Servus.

| Analogue | Why relevant | Boundary |
| --- | --- | --- |
| Basis | Financial statements, tax documents and bank records match several proposed borrower-data inputs | Accounting workflows differ from lender adjudication and capital reporting |
| Greenlite, now Bretton | The sheet describes financial-crime agents reading KYC/AML documents; recognizable end-customer examples include Mercury and Lead Bank | U.S. banking context and a different application; not proof of Servus AML scope |
| SixFold | Insurance submissions, loss histories and asset schedules resemble partner-insurance document inputs | Carrier/underwriting workflows depend on partner access; Servus is not presumed to be the insurer |

Source: [Customer Analysis sheet](https://docs.google.com/spreadsheets/d/1bjMuf_xCi4sFBL_T1aTYECqlYCsX93arnh8-dHOVbWM/edit), [selected source rows and coverage](../../sources/research/2026-11-02-customer-analogues.json).

### Directional value model

This model illustrates **labor capacity**, not promised expense reduction, regulatory-capital benefit, or annual recurring revenue. Every operating-cost input is an assumption. Treat the historical project and ongoing processing separately.

| Input | Value | Status |
| --- | --- | --- |
| Initial population | 50,000–75,000 documents | Customer-described historical range; billable units/pages and deduplication unconfirmed |
| Ongoing population | 5,000–10,000/year | Current account estimate; needs buyer confirmation |
| Addressable share | 50% / 70% / 85% | Conservative/base/aggressive assumptions |
| Manual handling baseline | 8 / 12 / 18 minutes/document | Assumptions; includes only work the proposed process could replace |
| Net handling reduction | 30% / 50% / 60% | Assumptions after residual review, exceptions and agent work |
| Loaded labor cost | CAD 55 / 65 / 75 per hour | Assumptions |
| Product, deployment and integration cost | Not modeled | Requires quote and architecture; subtract to calculate net value |

**Formula:** documents × addressable share × baseline minutes ÷ 60 × net handling reduction × hourly cost.

| Scenario | One-time backfill calculation | Gross capacity value | Ongoing annual calculation | Gross annual capacity value |
| --- | --- | --- | --- | --- |
| Conservative | 50,000 × 50% × 8/60 × 30% × CAD 55 | CAD 55,000 | 5,000 × 50% × 8/60 × 30% × CAD 55 | CAD 5,500 |
| Base | 62,500 × 70% × 12/60 × 50% × CAD 65 | CAD 284,375 | 7,500 × 70% × 12/60 × 50% × CAD 65 | CAD 34,125 |
| Aggressive | 75,000 × 85% × 18/60 × 60% × CAD 75 | CAD 860,625 | 10,000 × 85% × 18/60 × 60% × CAD 75 | CAD 114,750 |

The lower ongoing case shows why backfill economics must not be used to justify a perpetual annual spend. Broader business-line volumes may create additional value, but they have not been sized and should not be added as if already committed. Agent tasks require their own cost/time baseline; the model's net reduction must include that extra work rather than double counting savings.

Potential additional levers are faster file preparation, clearer source traceability and fewer corrections. Credit losses, capital requirements, approval rates, revenue conversion and regulatory outcomes have multiple causes and are not assigned a monetary benefit here.

**Tighten in discovery:** obtain (1) deduplicated document/page counts by workflow and year, (2) timed manual handling and residual review, (3) accepted-output quality and exception rates, and (4) architecture/product/integration costs plus the buyer's definition of realized capacity value.

### Evaluation and expansion sequence

1. **Agree the current test:** printed-value versus mapping scoring, source of truth, signs, periods, categories, collateral relationships, exact holdout composition and repeated-run checks.
2. **Resolve the deployment:** feature-specific model/subprocessor use, retention, processing locations, Canadian requirements, logging and the API/Atlas/agent boundary. Public product statements do not constitute Servus security clearance.
3. **Prove the Treasury foundation:** demonstrate accepted records and measured review effort on unseen data; retain the API/Databricks option Servus has described.
4. **Choose two expansion owners:** recommended first candidates are commercial/annual credit reviews and Stride or mortgage fulfillment, subject to workflow volume and access.
5. **Add bounded agents:** start with mapping proposals or amendment comparisons, then evaluate reviewer corrections, unsupported statements, latency and task cost before broader use.

Rajat described historical internal readiness and regulatory milestones of July 31 and November 1, 2027. Treat these as customer-stated planning context requiring reconfirmation, not an independently verified legal deadline or a Reducto signature date. [September 24 call](../../transcripts/meetings/gong/639533194666058916.md).

### Seller building blocks

**Three short use-case lines:**

- Accurately extract borrower financials for capital-risk analysis.
- Preserve contextual debt labels and collateral-to-facility relationships.
- Turn cited records into reviewed workflows and draft credit memos.

The first addresses the confirmed data need; the second names the actual schema difficulty; the third is a proposed expansion after the foundation is accepted.

**Leader opener:** “Which borrower-data gaps still prevent a complete risk view? Asking because the current evaluation combines financial statements, collateral relationships and approved mappings.”

**Doer opener:** “How are unfamiliar labels kept out of approved mappings? Asking because extracting printed values and resolving accounting concepts need separate scoring.”

**Useful hooks:** completed banking conversion, the active comparison design, and a narrower choice between repeatable preparation and variable case work. Suggested subjects: “From borrower files to reviewed data”; “Routine workflows and the exceptions”; “A second workflow after the Treasury test”.

**Example LinkedIn note to adapt for a new relevant owner:** “How much preparation still goes into each credit review? I'm working with Servus colleagues on cited borrower-data extraction. Curious where a fixed workflow helps your team, and where an unusual case still needs investigation.”

**Example email to adapt and coordinate through the account team:**

> Subject: A second workflow after the Treasury test
>
> Hi [name],
>
> Which part of a credit review takes the most document preparation today?
>
> The current Servus discussion is focused on accurate, cited borrower data. A useful next step could be a fixed workflow for recurring financial packets, with a document agent reserved for amendments and unusual cases.
>
> Would a 20-minute working session on one representative file help identify the useful output, required review and effort to measure? The takeaway would be a concrete workflow and a testable value hypothesis.

These are unsent examples, not a recommendation to bypass the existing relationship owners.

## 10. Sources and coverage

### Research scope

Prepared from a targeted first-party web review, current connected CRM/email/calendar reads, a bounded Slack search, Clay discovery, the internal Customer Analysis sheet, and existing preserved account evidence. Retrieval snapshot: **November 2, 2026 Eastern / November 3 UTC**; exact provider-read time and query coverage are recorded in the source files. The news window is August 4–November 2. [Research registry](../../sources/research/2026-11-02-dossier-source-registry.json).

| Source | Coverage and limitation |
| --- | --- |
| Servus public sources | Official product pages, current leadership, September Q3 release, Q3 statements, FY2025 consolidation note, conversion update and newsroom reviewed. No business-line revenue allocation or recurring document volumes established |
| Subsidiaries/partners | Stride equipment page and Alberta Central services read; Servus's current disclosures used for Aviso/Qtrade, Concentra Trust, belairdirect, BrokerLink, CUMIS/Allianz, Chase and Dayforce. Exact contracts and data rights not inspected |
| Salesforce | Known opportunity and account freshly read; 8 domain contacts returned with complete query result; selected decision fields and named-contact checks read. Vinnie owns account/opportunity; the four relevant existing contacts have Elliot as owner. No CRM write |
| Gmail | Domain-scoped July 5–November 3 search exhausted two pages, 62 metadata records. Latest relevant Ryan reply read in full; prior saved customer email bodies reused. Not all 62 bodies read; attachments/inline images not fetched |
| Calendar | Primary-calendar Muhammad search for November 2–6 returned the confirmed 15-minute event. No conferencing credentials retained |
| Slack | Ten newest matches in the October 28–November 3 scope inspected; partial search with a continuation cursor. Brief hits and planner reports were not substituted for full customer evidence |
| Gong | Three existing full available text transcripts, September 24/October 20/October 28, reused with their source coverage and timestamps. No new archive-wide backfill or recording-media retrieval |
| Codex | Account INDEX/CURRENT and relevant preserved visible-session exports reviewed; new visible-request session record saved. No claim of a full live-chat export |
| ChatGPT | Existing account exports/context reused where relevant; no fresh cross-workspace live-chat search or completeness claim |
| Claude | No fresh live access; no claim that all Claude history was searched |
| Contact discovery | Clay search plus result-context read, three profiles, no more results indicated. Official leadership pages corroborated retained public contacts. Deepline unavailable; Apollo available but no paid enrichment or phone reveal performed |
| Customer Analysis sheet | Connected Drive text read; selected Basis, Greenlite/Bretton and SixFold rows preserved as internal analogue evidence. Performance and public-marketing permission not independently checked |
| Reducto product grounding | Current official overview/Extract material reviewed. User-supplied Atlas/agent operating model applied. Servus-specific availability, configuration, security and connectors still require agreement |

### Public document proof candidates

These are suggested evaluation inputs, not completed Reducto benchmark results. Page references below are the PDF's printed page numbers; no page image or output crop was produced.

| Source | Candidate page | What to test |
| --- | --- | --- |
| [Q3 financial statements](https://servus.ca/media/kh4bxlen/cons_financialstatements_2607.pdf) | Printed page 16 | Risk-category table: preserve residential/commercial/consumer columns, totals and footnotes |
| [Q3 financial statements](https://servus.ca/media/kh4bxlen/cons_financialstatements_2607.pdf) | Printed page 3 | Keep net loan balances, deposits, reporting dates and CAD-thousands units distinct |
| [FY2025 financial statements](https://servus.ca/media/jakbelds/cons_financialstatements_final-signed_2510.pdf) | Printed page 12 | Separate direct subsidiaries, the joint arrangement and indirect interests; do not flatten ownership relationships |
| [FY2025 financial statements](https://servus.ca/media/jakbelds/cons_financialstatements_final-signed_2510.pdf) | Printed page 56 | Capital table: distinguish actuals, regulatory requirements and comparison years |
| [Lawyer toolbox](https://servus.ca/personal/borrow/mortgages/lawyer-toolbox) | Form index, no PDF page assigned | Select actual guarantee/security/assignment forms; test fields, conditions and attached schedules after fetching the chosen files |

### What to confirm next

The most consequential open questions are the accepted evaluation scorecard, feature-specific security clearance, the funded buyer, actual document economics, and which two business-line owners want to validate a next workflow. Registry operating scope, current legacy leasing routing, partner access, indirect-interest remits and agent-task economics need qualification before they enter the commercial scope.
