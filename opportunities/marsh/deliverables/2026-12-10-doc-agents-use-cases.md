# Marsh: proposed Doc Agents use cases

Prepared Dec 10, 2026 for Vinnie's 1:00 PM PT prep session on Marsh. Internal. These are hypotheses to test, not buyer-confirmed needs. Account context: [CURRENT.md](../CURRENT.md), [dossier](../MARSH-DOSSIER.md), [Clive Foley prep](2026-12-02-clive-foley-meeting-prep.md), [Dec 15 demo prep](../outputs/2026-12-15-clive-foley-demo-prep.md).

## 1. Who Marsh is

**Marsh** (NYSE: MRSH; rebranded from Marsh McLennan, and Oliver Wyman is now "Marsh Management Consulting") is a global insurance broker and risk advisor operating in 130 countries. Four businesses, FY2025 revenue about **$27.0B** (+10%, +4% underlying):

| Business | What it does | FY2025 revenue | How it gets paid |
|---|---|---|---|
| **Marsh Risk** (includes Marsh McLennan Agency, MMA, the US middle market) | Insurance broking and risk advice for companies | $14.4B | Commissions paid by insurers, plus client fees |
| **Guy Carpenter** | Reinsurance broking and advisory | $2.5B | Commissions and fees |
| **Mercer** | Benefits, health, retirement, investments | $6.2B | Client fees, health-insurance commissions, asset- and member-based fees |
| **Marsh Management Consulting** (Oliver Wyman) | Strategy consulting | $3.6B | Client fees |

Marsh Risk and Guy Carpenter together also earned about $0.4B of interest on client premium funds they hold.

### How they make money, and save it

**How they get paid.** Per the FY2025 10-K, Marsh Risk and Guy Carpenter earn **commissions and fees**. Commissions are usually a share of the premium the client pays, and fees are often negotiated in advance by risk and service. Mercer earns **client fees**, **commissions** on health-insurance placements, and **asset- and member-based fees**. Marsh Management Consulting earns **client fees**. Marsh Risk also gets **other compensation from insurers**, for example for consulting, analytics and admin services.

**What they have to do to make money** (10-K revenue drivers: premium rates, client risk retention, insured values, and new and lost business):
- **Win new clients and place more premium.** Faster, cleaner submissions get better carrier terms. → Use cases 1 and 2.
- **Keep renewals.** Show each client a clear, accurate comparison of quotes and coverage every year. → Use cases 1 and 3.
- **Cross-sell.** Coverage gaps open new lines, which is the job of Clive's MMA platform. → Use case 1.
- **Grow through acquisitions.** MMA keeps buying agencies (130+ acquisitions, per repo research), and each one brings new carrier forms to absorb. → Use cases 1 and 2.

**What they have to do to save money:**
- **Run the Thrive program.** Marsh raised Thrive's savings target to **$600M** from $400M, with about **$750M** of costs and most actions done by the end of 2028. So far the savings come from simplifying the organization, "right-shoring" work to lower-cost locations, and Business & Client Services (BCS) shared services for client onboarding and data ingestion (Q3 2026 call, Oct 15, 2026; Q3 10-Q). → Use cases 2, 4 and 6.
- **Cut manual document work for brokers and analysts.** The CEO said Marsh is harvesting attrition in the mid and back office through automation. → All use cases.
- **Lower E&O exposure.** The 10-K says claims against Marsh principally allege errors and omissions in professional services, including placing insurance. → Use cases 3, 4 and 5.

Sources: Marsh Q4 2025 news release (Jan 29, 2026); FY2025 Form 10-K, filed Feb 2026 (segment note, revenue recognition, contingencies); [Q3 2026 call](https://www.fool.com/earnings/call-transcripts/2026/10/15/marsh-mclennan-mrsh-q3-2026-earnings-call-transcript/) and [Q3 2026 10-Q restructuring note](https://www.sec.gov/Archives/edgar/data/62709/000006270926000258/R22.htm). SEC: [segment revenue](https://www.sec.gov/Archives/edgar/data/62709/000006270926000022/R106.htm), [10-K](https://www.sec.gov/Archives/edgar/data/62709/000006270926000022/mrsh-20251231.htm). The release reports fiduciary interest separately; the segment note folds it into the two segments.

## 2. What we already know (from the repo)

- **Clive Foley**, Director of AI Engineering at MMA, meets us **Dec 15, 11 AM ET**. His team's in-house policy analysis system finds the declarations, forms and endorsements in policies up to ~800 pages. He calls that step their largest cost and time sink, and he is testing a cheaper classification model. "Quote Comparison" is next on his roadmap. He builds and does not buy, so we come in as a component under his architecture.
- **Marsh already runs** Broker WorkBench (specialty placement), Risk Companion, Blue[i], Insurants and AntWorks (extraction and comparison) and LenAI (internal GenAI). Each use case below has to beat or sit beside these. Ask what is left over after they run.
- **No Salesforce opportunity is verified** and there is no champion, economic buyer or budget yet. 49 contacts are in the Marsh sequence; 56 are researched.

## 3. Proposed use cases (best first)

### 1. Policy, quote and proposal comparison
- **What:** Read each carrier's quote or policy, pull the limits, deductibles, exclusions and endorsements, and line carriers up side by side with page citations.
- **Why it's hard:** Policies run to hundreds of pages. Every carrier uses its own forms and wording, and endorsements change the base form on pages far from the declarations.
- **Human review:** The broker confirms every material difference and judges what it means for the client. Coverage interpretation stays with experts.
- **Documents:** Quotes, proposals, policy forms and endorsements, declarations pages, binders.
- **Fit:** Commissions follow premium, so winning and keeping renewals is how Marsh grows. A faster, clearer side-by-side of carrier quotes means quicker answers for clients and more time for producers to sell and cross-sell. (Clive's Quote Comparison roadmap; Dec 15 demo. Start here.)

### 2. Submission and placement package intake
- **What:** Turn the packet a broker sends to market into clean structured data, flag what is missing or inconsistent, and cite the source page.
- **Why it's hard:** Packages arrive as mixed PDFs, scans and spreadsheets. Property schedules have thousands of rows, and addresses, values and dates disagree between documents.
- **Human review:** A broker approves values, exposure data and the final package before it goes to underwriters.
- **Documents:** Statements of values (SOVs), loss runs from many carriers, ACORD applications, engineering and valuation reports, prior policies.
- **Fit:** Better and faster submissions to carriers win better terms and more placed premium. Data ingestion is also one of the shared services that Business & Client Services (BCS) is building under Thrive.
- **Watch out:** WorkBench and Insurants sit close to this. Ask which checks still happen by hand.

### 3. Binder and policy issuance checks
- **What:** After a placement, check the issued binder and policy against what was quoted and agreed: limits, terms, named insureds, endorsements, premium.
- **Why it's hard:** Issued policies arrive weeks later and drift from the quote in small ways that are easy to miss across 100+ pages.
- **Human review:** A technician decides which differences are errors and negotiates fixes with the carrier.
- **Documents:** Binder, quote or proposal, issued policy, endorsements, invoice.
- **Fit:** E&O claims over placing insurance are a core risk in Marsh's 10-K, and a missed difference between quote and policy is exactly that kind of error. Automating the check also frees technician time, which is the Thrive lever. It reuses the use case 1 engine.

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
- **Fit:** Claims advocacy is a client service that supports renewals, and the evidence work is expert-heavy. Cleaner, cited packages save specialist time and lower the risk of an error reaching the insurer. (FACS and claims operations teams.)

### 6. Reinsurance slips, treaties and bordereaux (Guy Carpenter)
- **What:** Extract terms from slips and treaty wordings, compare them with the placement, and normalize cedent bordereaux and statements.
- **Why it's hard:** Wordings are bespoke. Bordereaux arrive in many layouts and need cleaning before they can be analyzed.
- **Human review:** Brokers and actuaries confirm terms, and reconcile exceptions and accounting.
- **Documents:** Slips, treaty wordings and endorsements, premium and claims bordereaux, cedent submissions.
- **Fit:** Guy Carpenter's $2.5B in FY2025 revenue comes from commissions and fees on reinsurance placements. Faster, cleaner treaty terms and bordereaux help it place business and cut analyst cleanup time. (Ask in discovery: less research so far.)

### 7. Benefits plan documents (Mercer)
- **What:** Extract and compare plan terms across carriers and years, and check renewal rates and plan changes against the previous plan.
- **Why it's hard:** Carrier contracts and summary plan descriptions are long, formats differ, and small plan changes have big employee impact.
- **Human review:** A benefits consultant validates comparisons and advises the client. Compliance reviews anything filed or sent to employees.
- **Documents:** Carrier contracts and renewals, plan documents and summary plan descriptions, RFP responses, census files.
- **Fit:** Mercer's $6.2B in FY2025 revenue includes health commissions and client fees, so faster, accurate renewal comparisons help it keep clients and lower consultant hours per renewal. (Separate buyer from Marsh Risk: a later expansion.)

## 4. Questions for the call

1. After WorkBench, Insurants and LenAI run, which document step still has people retyping or cross-checking? Who owns it?
2. For quote and policy comparison, how long does one renewal take today, and what does a missed difference cost?
3. Which of these would you build first, and where would you rather buy a component than build?
4. Could we test one on 20 real documents (redacted or specimen), with a named reviewer who grades the output?

## Caveats

- Revenue figures come from the Q4 2025 release and FY2025 10-K, verified Dec 10, 2026. Other Marsh facts are from the repo, as of the dates in each linked file. The revenue table uses FY2025 figures. Thrive figures are from Q3 2026.
- No Reducto run, benchmark or customer data backs the use cases. Confirm Doc Agents capabilities with the SE before promising any of them.
