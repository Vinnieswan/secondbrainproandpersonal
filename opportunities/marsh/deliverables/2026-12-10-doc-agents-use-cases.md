# Marsh: Doc Agents use-case brief for Arth

Prepared Dec 10, 2026 for Vinnie's 1:00 PM PT prep session with Arth (Doc Agents) ahead of the Dec 15 Clive Foley call. Internal. The use cases are hypotheses to test, not buyer-confirmed needs. Account context: [CURRENT.md](../CURRENT.md), [dossier](../MARSH-DOSSIER.md), [Clive Foley prep](2026-12-02-clive-foley-meeting-prep.md), [Dec 15 demo prep](../outputs/2026-12-15-clive-foley-demo-prep.md).

## The short version

- **Marsh is the world's largest insurance broker** ($27.0B revenue in FY2025, 95,000+ colleagues). Most of its money is commissions, a share of the premium its clients pay insurers, plus fees.
- **Its revenue is under pressure.** Insurance prices are falling (global rates down 5% in Q3 2026, property down 10%), so the same broking work earns smaller commissions. Growth now has to come from more clients, more lines per client, acquisitions, and more work per colleague.
- **People are the cost.** Compensation and benefits are about 58% of revenue. The Thrive program targets $600M of annual savings, largely from automation, shared services and lower-cost locations.
- **Documents sit in the middle of both.** Every placement, renewal, certificate and claim is a stack of long, inconsistent PDFs that brokers and technicians read by hand.
- **Where to start:** Clive's own bottleneck, finding the declarations, forms and endorsements in long policies, is step one of policy and quote comparison (use case 1). Prove that step on his documents, then extend to quote comparison, which is next on his roadmap.

## 1. Who Marsh is

**Marsh** (NYSE: MRSH; rebranded from Marsh McLennan, and Oliver Wyman is now "Marsh Management Consulting") is a global insurance broker and risk advisor operating in 130 countries. Four businesses, FY2025 revenue about **$27.0B** (+10%, +4% underlying):

| Business | What it does | FY2025 revenue | How it gets paid |
|---|---|---|---|
| **Marsh Risk** (includes Marsh McLennan Agency, MMA, the US middle market) | Insurance broking and risk advice for companies | $14.4B | Commissions paid by insurers, plus client fees |
| **Guy Carpenter** | Reinsurance broking and advisory | $2.5B | Commissions and fees |
| **Mercer** | Benefits, health, retirement, investments | $6.2B | Client fees, health-insurance commissions, asset- and member-based fees |
| **Marsh Management Consulting** (Oliver Wyman) | Strategy consulting | $3.6B | Client fees |

Marsh Risk and Guy Carpenter together also earned about $0.4B of interest on client premium funds they hold.

**Latest quarter (Q3 2026):** revenue $6.9B, +5% underlying. Marsh Risk grew 5% underlying (4% in US/Canada, 6% international). Reinsurance adjusted operating income fell 6% as reinsurance prices dropped; consulting grew fastest.

**Clive's world:** MMA is the US middle-market agency inside Marsh Risk. It grows largely by buying agencies (130+ acquisitions, per repo research), which brings in new carriers, forms and systems with every deal.

## 2. How they make money

**Brokerage 101.** An insurance broker works for the buyer, a company that needs insurance. It packages up the client's risks, shops them to insurers (also called "carriers"), negotiates price and terms, and gets the policy issued ("placed"). The broker is mostly paid a **commission**, a percentage of the premium the client pays the insurer, and sometimes a **flat fee** from the client instead. So when premiums go up, Marsh earns more without doing more work, and when they fall it earns less for the same work. **Guy Carpenter** does the same job one level up: it brokers **reinsurance**, which is insurance that insurance companies buy for themselves. **Mercer** advises employers on employee benefits such as health plans, on retirement plans and on investments.

**How each business gets paid** (from the FY2025 10-K, in plain words; dollar examples are illustrative, not Marsh figures):
- **Marsh Risk:** mostly commissions from insurers, plus fees agreed with clients up front. *Example:* a 10% commission on a $1M property premium = $100K. Insurers also pay Marsh **"other compensation"** on top of commissions, for data, analytics and admin work Marsh does for them.
- **Guy Carpenter:** commissions and fees on the reinsurance it places. It's the same model, but the client is an insurance company.
- **Mercer:** **client fees** for advice; **commissions** from health insurers when it places an employer's health plan; **asset-based fees**, a percentage of the retirement or investment money it manages (*example:* 0.5% of a $100M pension fund = $500K a year); and **member-based fees**, a charge per employee covered.
- **Marsh Management Consulting (Oliver Wyman):** client fees for consulting projects, like any consulting firm.

**What moves revenue up or down.** The 10-K lists four drivers:
- **Premium rates:** what insurers charge. The market sets them, not Marsh.
- **How much risk clients keep:** when a client takes a bigger deductible or self-insures, it buys less insurance, so the premium and Marsh's commission shrink.
- **Insured values:** the dollar value of what's covered, such as buildings and payroll. When those rise, premiums rise.
- **New and lost business:** winning clients and keeping them at renewal.

**Why it matters:** Marsh can't control the first three. What it does control is winning clients, keeping them at renewal and serving them cheaply, and that is where Doc Agents help. Faster, cleaner submissions win business (use case 2), accurate quote and policy comparisons keep renewals (1, 3), and less manual reading lowers the cost to serve every account (4–7).

## 3. The pressure right now

- **Falling prices shrink commissions.** In Q3 2026 Marsh reported a 5% global decline in insurance rates, with property down 10% and casualty up 1%. When premiums fall, a broker does the same submission, comparison and renewal work for a smaller commission.
- **Reinsurance is softer still.** Guy Carpenter's profit fell in Q3 as reinsurance prices dropped.
- **Clients shop more in a soft market.** Lower prices make it easier for clients to move broker, so renewals have to be won, not assumed. Marsh's own market commentary says well-documented risks and loss histories still get better insurer outcomes, which puts a premium on clean submissions.
- **Marsh is automating in-house.** Its answer to the squeeze is a stack of its own tools (section 6), which is why Clive builds rather than buys. (Competitor brokers' AI programs were not researched for this brief.)

**What this means for us:** the value story is margin, not just speed. Marsh has to place, renew and service more business per colleague while each policy earns less.

## 4. How they can make more money

| Lever | What has to happen | Where documents get in the way | Use cases |
|---|---|---|---|
| **Win new clients** | Faster, better-documented submissions that earn better carrier terms | Packets of SOVs, loss runs and applications that disagree with each other | 2 |
| **Keep renewals** | Show each client a clear, accurate comparison of quotes and coverage every year | Comparing 100+ page policies from different carriers by hand | 1, 3 |
| **Cross-sell more lines** | Spot coverage gaps and pitch the missing lines (the purpose of Clive's MMA platform) | Coverage is buried in forms and endorsements far from the declarations | 1 |
| **Absorb acquisitions faster** | Get each acquired agency's book onto Marsh's systems and into renewal review | Thousands of policies in unfamiliar carrier forms | 1, 2 |
| **More placements per broker** | Producers spend time selling, not reading | Technician and analyst time on reading, retyping and checking | All |
| **Grow fee-based advice** | Sell analytics and advisory (Blue[i], Risk Companion, Mercer consulting) | Client data arrives as messy documents that must be cleaned first | 2, 6, 7 |

## 5. How they can save money

> **What is Thrive?** Thrive is Marsh's company-wide program to cut costs and run more efficiently, so more of every revenue dollar turns into profit. In October 2026 Marsh raised the savings target to $600M a year (from $400M). It expects to spend about $750M to get there, with most of the work done by the end of 2028. The savings come from three moves: simplifying the org structure, moving work to lower-cost locations, and centralizing routine back-office work (client onboarding, data entry) into shared service centers. **Why it matters for Reducto:** much of that back-office work is reading and keying documents, which is exactly what Doc Agents automates. We line up with a savings goal Marsh has already announced and funded.

- **Deliver Thrive.** Marsh raised Thrive's savings target to **$600M** from $400M, with about **$750M** of costs and most actions done by the end of 2028. Savings so far come from simplifying the organization, "right-shoring" work to lower-cost locations, and Business & Client Services (BCS) shared services for client onboarding and data ingestion (Q3 2026 call, Oct 15, 2026; Q3 10-Q). → Use cases 2, 4 and 6.
- **Cut manual document work.** Compensation and benefits were about $15.6B in FY2025, about 58% of revenue. The CEO said Marsh is harvesting attrition in the mid and back office through automation: as people leave, the work they did by hand should not need a replacement. → All use cases.
- **Lower E&O exposure.** The 10-K says claims against Marsh principally allege errors and omissions in professional services, including placing insurance. A missed endorsement or a quote that doesn't match the issued policy is exactly that kind of error. → Use cases 1, 3, 4 and 5.

## 6. What we already know (from the repo)

- **Clive Foley**, Director of AI Engineering at MMA, meets us **Dec 15, 11 AM ET** (acceptance pending as of Dec 3). His team's in-house policy analysis system finds the declarations, forms and endorsements in policies up to ~800 pages. He calls that step their largest cost and time sink, and he is testing a cheaper classification model. "Quote Comparison" is next on his roadmap. He builds and does not buy, so we come in as a component under his architecture, not a replacement for his policy logic.
- **Marsh already runs** Broker WorkBench (UK specialty placement, launched Sep 2026), Risk Companion, Blue[i] (property and claims analytics), Insurants and AntWorks (extraction and comparison), SS&C WorkHQ in BCS, and LenAI (internal GenAI). Each use case below has to beat or sit beside these. Ask what is still done by hand after they run.
- **Our dossier's view for the wider Marsh Risk account:** claims cost and evidence reconciliation (use case 5) is the strongest second route, through a Claims Solutions team plus a BCS operations partner. Paul Beswick (Chief Information and Operations Officer) runs BCS and is the enterprise build-versus-buy stakeholder.
- **No champion, economic buyer or budget yet.** Salesforce shows Meeting Set. 49 contacts are in the Marsh sequence; 56 are researched.

## 7. Use cases at a glance

| # | Use case | Money lever | Likely Marsh owner | Overlap to check | Doc Agent shape |
|---|---|---|---|---|---|
| 1 | Policy, quote and proposal comparison | Renewals, cross-sell, E&O | **Clive (MMA)** | Insurants, AntWorks | Split the policy, find forms and endorsements, extract terms, compare carriers, cite pages |
| 2 | Submission and placement intake | New business, Thrive (BCS ingestion) | Placement teams, BCS | WorkBench, Insurants, Blue[i] | Classify a mixed packet, extract SOV and loss-run rows, reconcile across documents, flag gaps |
| 3 | Binder and policy issuance checks | E&O, technician time | Placement and servicing | Insurants | Compare issued policy to quote, list differences with citations |
| 4 | Certificates of insurance | Thrive (shared services), E&O | Servicing, shared services | Unknown | Check certificate against policy and contract requirements |
| 5 | Claims advocacy packages | Client retention, specialist time | Claims Solutions, BCS | Blue[i] Claims, LenAI | Match cost schedule lines to invoices and time sheets, flag gaps |
| 6 | Reinsurance slips, treaties, bordereaux | Guy Carpenter margin | Guy Carpenter | Unknown | Extract treaty terms, normalize bordereaux layouts |
| 7 | Benefits plan documents | Mercer retention, consultant hours | Mercer | Unknown | Compare plan terms and renewals across carriers and years |

## 8. Use cases in detail (best first)

### 1. Policy, quote and proposal comparison
- **What:** Read each carrier's quote or policy, pull the limits, deductibles, exclusions and endorsements, and line carriers up side by side with page citations.
- **Why it's hard:** Policies run to hundreds of pages. Every carrier uses its own forms and wording, and endorsements change the base form on pages far from the declarations.
- **Agent steps:** (1) split the policy into declarations, forms schedule, base forms and endorsements; (2) match each listed form number and edition to where it appears; (3) extract terms into Clive's output format; (4) compare carriers or years and cite every difference. Step 1 is Clive's stated bottleneck and the Dec 15 demo.
- **Human review:** The broker confirms every material difference and judges what it means for the client. Coverage interpretation stays with experts.
- **Documents:** Quotes, proposals, policy forms and endorsements, declarations pages, binders.
- **Measure:** missed endorsements, wrong section boundaries, citation accuracy, cost per policy, time to handoff on the longest policies.
- **Fit:** Commissions follow premium, and in a falling market renewals have to be won. A faster, clearer side-by-side of carrier quotes means quicker answers for clients and more time for producers to sell and cross-sell. (Clive's Quote Comparison roadmap; Dec 15 demo. Start here.)

### 2. Submission and placement package intake
- **What:** Turn the packet a broker sends to market into clean structured data, flag what is missing or inconsistent, and cite the source page.
- **Why it's hard:** Packages arrive as mixed PDFs, scans and spreadsheets. Property schedules have thousands of rows, and addresses, values and dates disagree between documents.
- **Agent steps:** classify each file, extract SOV and loss-run tables, reconcile locations, values and dates across documents, list what is missing.
- **Human review:** A broker approves values, exposure data and the final package before it goes to underwriters.
- **Documents:** Statements of values (SOVs), loss runs from many carriers, ACORD applications, engineering and valuation reports, prior policies.
- **Fit:** Well-documented risks get better terms in a soft market, and data ingestion is one of the shared services BCS is building under Thrive.
- **Watch out:** WorkBench, Insurants and Blue[i] Property sit close to this. Ask which checks still happen by hand.

### 3. Binder and policy issuance checks
- **What:** After a placement, check the issued binder and policy against what was quoted and agreed: limits, terms, named insureds, endorsements, premium.
- **Why it's hard:** Issued policies arrive weeks later and drift from the quote in small ways that are easy to miss across 100+ pages.
- **Human review:** A technician decides which differences are errors and negotiates fixes with the carrier.
- **Documents:** Binder, quote or proposal, issued policy, endorsements, invoice.
- **Fit:** E&O claims over placing insurance are a core risk in Marsh's 10-K, and a missed difference between quote and policy is exactly that kind of error. Automating the check also frees technician time, the Thrive lever. It reuses the use case 1 engine, so it is a natural second step with Clive.

### 4. Certificates of insurance (COIs)
- **What:** Check a certificate against the policy and the contract's insurance requirements. In the other direction, read incoming vendor COIs and flag gaps.
- **Why it's hard:** There is high volume and little standardization. Contract requirements are buried in legal text, and many certificates are scans.
- **Human review:** A person approves exceptions and anything that changes coverage terms.
- **Documents:** ACORD 25 and other certificates, contracts and lease insurance clauses, policies and endorsements.
- **Fit:** COIs are high-volume, repeatable servicing work, the kind Marsh is moving to shared services and lower-cost locations under Thrive. A wrong certificate is also E&O exposure.

### 5. Claims advocacy packages
- **What:** Match the claim cost schedule to supporting evidence, line by line, and flag gaps and mismatches before it goes to the insurer.
- **Why it's hard:** The evidence is thousands of pages of invoices, work orders, time sheets and revised estimates, with credits and duplicates.
- **Human review:** A claims specialist decides what is supportable and what to present. Anything sent to the insurer is signed off.
- **Documents:** Proof of loss and cost schedules, invoices, work orders, time sheets, adjuster estimates and reports, policy.
- **Fit:** Claims advocacy is the moment a client judges its broker, so it drives renewals. Cleaner, cited packages save specialist time and lower the risk of an error reaching the insurer. Our dossier ranks this as the best route outside MMA. (FACS and claims operations teams.)

### 6. Reinsurance slips, treaties and bordereaux (Guy Carpenter)
- **What:** Extract terms from slips and treaty wordings, compare them with the placement, and normalize cedent bordereaux and statements.
- **Why it's hard:** Wordings are bespoke. Bordereaux arrive in many layouts and need cleaning before they can be analyzed.
- **Human review:** Brokers and actuaries confirm terms, and reconcile exceptions and accounting.
- **Documents:** Slips, treaty wordings and endorsements, premium and claims bordereaux, cedent submissions.
- **Fit:** Guy Carpenter's profit fell in Q3 2026 as reinsurance prices dropped, so analyst time per treaty matters more. (Ask in discovery: less research so far.)

### 7. Benefits plan documents (Mercer)
- **What:** Extract and compare plan terms across carriers and years, and check renewal rates and plan changes against the previous plan.
- **Why it's hard:** Carrier contracts and summary plan descriptions are long, formats differ, and small plan changes have big employee impact.
- **Human review:** A benefits consultant validates comparisons and advises the client. Compliance reviews anything filed or sent to employees.
- **Documents:** Carrier contracts and renewals, plan documents and summary plan descriptions, RFP responses, census files.
- **Fit:** Mercer's $6.2B includes health commissions and client fees, so faster, accurate renewal comparisons help it keep clients and lower consultant hours per renewal. (Separate buyer from Marsh Risk: a later expansion.)

## 9. Proposed path with Clive

1. **Dec 15:** confirm that finding sections and forms is still the slow step, and what his downstream logic needs from it. Show the [public specimen demo](../outputs/2026-12-15-clive-foley-demo-prep.md) (forms schedule on page 3 to the endorsement on page 89, cited).
2. **Bounded test:** an ordinary and a long approved policy, his existing output contract, and an engineer who grades both methods on the same inputs. Score with the use case 1 measures. Agree a review date before building more.
3. **Then:** extend the same engine to quote comparison (his roadmap) and issuance checks (use case 3).
4. **In parallel, outside MMA:** use Clive's result to open the claims route (use case 5) through Claims Solutions and BCS.

## 10. Questions for the call

1. After WorkBench, Insurants and LenAI run, which document step still has people retyping or cross-checking? Who owns it?
2. How long is your longest real policy, and what does the slow case cost you today?
3. For quote comparison, how long does one renewal take today, and what does a missed difference cost?
4. Which of these would you build first, and where would you rather buy a component than build?
5. Could we test one on 20 real documents (redacted or specimen), with a named reviewer who grades the output?

## Caveats

- FY2025 revenue figures come from the Q4 2025 release and FY2025 10-K, verified Dec 10, 2026. Q3 2026 growth figures come from Marsh's Q3 2026 results release. The 95,000+ colleagues figure and the $15.6B compensation figure come from secondary summaries of the FY2025 annual report and 10-K, not read in the filing itself; check before quoting to Marsh. Rate-decline figures are from Marsh's Q3 2026 market commentary, as cited in the dossier. Other Marsh facts are from the repo, as of the dates in each linked file.
- No Reducto run, benchmark or customer data backs the use cases. Arth to confirm which Doc Agents steps can be shown live before any of them is promised.

Sources: Marsh Q4 2025 news release (Jan 29, 2026); FY2025 Form 10-K, filed Feb 2026 (segment note, revenue recognition, contingencies): [10-K](https://www.sec.gov/Archives/edgar/data/62709/000006270926000022/mrsh-20251231.htm), [segment revenue](https://www.sec.gov/Archives/edgar/data/62709/000006270926000022/R106.htm); [Marsh Q3 2026 results](https://www.marsh.com/en/corp/about/news/marsh-reports-third-quarter-2026-results.html); [Q3 2026 call](https://www.fool.com/earnings/call-transcripts/2026/10/15/marsh-mclennan-mrsh-q3-2026-earnings-call-transcript/); [Q3 2026 10-Q restructuring note](https://www.sec.gov/Archives/edgar/data/62709/000006270926000258/R22.htm); [2025 annual report](https://www.corporate.marsh.com/content/dam/mmc-web/files-for-download/investors/2026/pdf-2025-marsh-investors-annual-report.pdf) (headcount, via secondary summary); [EDGAR financial data](https://app.edgar.tools/companies/MRSH) (compensation and benefits). The release reports fiduciary interest separately; the segment note folds it into the two segments.
