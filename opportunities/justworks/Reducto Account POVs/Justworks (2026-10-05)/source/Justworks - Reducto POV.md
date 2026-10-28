# Justworks | Account handoff & expansion plan

Prepared for Vinnie Vaswani • October 5, 2026

Recommendation: pursue a workflow expansion review with Malvika and Will. Lead with deferred tax notices and historical backfill; use the successful census migration test to build confidence. Expansion readiness is WARM: there is real interest, but current usage does not support a large commitment on its own.

## What you inherited

Babak closed a $50,000 annual platform-fee deal on June 30, 2026. The deal supports Hybrid VPC and monthly usage-based billing with no initial usage commitment. The original year-one plan was roughly 100,000 pages across qualifying life events (QLEs), including birth certificates, and payroll history. That was a forecast, not a purchased page allowance or contractual cap. [S1-S6]

The strongest explanation for the win is better extraction and confidence scoring than the homegrown IDP, combined with engineering support and security review. Babak credited the champion for accelerating a likely Q3 deal into Q2. Malvika was central to that process. [S2, S3, S7, S9]

## The three expansion paths

- Tax notices + historical backfill: explicitly named by Malvika as the next set of use cases. Best strategic starting point; current owner, timing and volume still need qualification. [S6]

- Census / health-insurance application spreadsheets: Cal and Christian asked to migrate an existing in-house workflow. Christian confirmed a reduction from more than six minutes to 22-28 seconds after configuration changes. Best concrete technical proof. [S12]

- International product: Mohamad Chamas proactively expressed interest and asked about GDPR. Support clarified they were not using the EU endpoint at that time. A real entry point, with workflow and deployment requirements still to establish. [S13, S14]

## The commercial constraint

Babak explicitly removed a five-million-credit barrier to entry. Malvika said usage-based billing was ideal and rejected a materially larger first-year volume assumption. Earn a new commitment through a funded workload and measured economics. Do not repackage the original minimum as the first upsell. [S6]

## The first move

Hold a 30-minute working review with Malvika, Will and Joseph: confirm production status, choose the next workflow, identify its business owner, and agree a sample-based evaluation. Vinnie was already introduced by Adit on August 11, so continue that relationship instead of sending a first-introduction email. [S11]

# How Babak won the deal

A narrow initial scope with room to expand

## April: establish the evaluation

April 1: Malvika's inbound form described payroll, benefits and HR documents. April 10 and 14: discovery and trial-planning meetings. April 15: countersigned NDA. April 30: Studio walkthrough and POC launch. Babak's May 2 recap described a roughly three-week evaluation with weekly check-ins. [S2, S7; Attio email/calendar records]

Initial success: QLE / birth-certificate validation, field extraction and confidence scoring. Initial weakness: spreadsheet-heavy payroll-history examples sometimes returned empty JSON. Jonathan led the technical evaluation; Josh and Joseph were brought into the working session. [S7]

## May-June: win on quality, clear security

Babak reported Landing AI was eliminated by May 14 and MuleSoft by May 15. By June 4, he said Reducto was outperforming the internal tool while Justworks was also considering Textract on its AWS stack. Treat these as seller-reported competitive observations, not a customer-authored benchmark. [S8, S9; saved Slack evidence]

The decision criteria in CRM were functional accuracy, deployment architecture, security/GRC approval, reliability and SLAs, support, then pricing. Review included supply-chain dependencies, tenant isolation, upstream AI providers and incident-response visibility. The recorded approval path was John → Malvika → Will → Lena → procurement (Vanessa), with Vinay and GRC involved before procurement. [S2, S9]

## June 24-30: structure the land

Malvika confirmed no historical backlog for the two initial workflows, but named tax notices as the next use case where historical processing could apply. Babak offered the $50,000 fixed platform fee, annual term, one payment due 30 days after invoice, plus usage. Malvika agreed to push leadership for month-end signature. [S6]

The June 24 statement that there would be no redlines was superseded by June 29-30 legal work. Mark approved written-consent marketing rights and written agreement for renewal; the BAA was added to the contracting package. Mark confirmed an executed contract and monthly usage billing with no commit on June 30. [S4, S5]

## Terms to carry into an expansion

- Confirmed by CRM and closing messages: $50,000 platform fee; annual contract; Hybrid VPC; no initial usage commitment. [S1, S2, S4, S5]

- Reported by the August 21 billing-analysis bot: $0.02 per credit customer override, effective July 1. Reconfirm with Finance before quoting; the billing-system contract label says “Annual Minimum Spend” despite the closing record saying no usage commit. [S16]

- The August report said the platform-fee invoice remained open then. That is not evidence of today's payment status. Read the executed order form for exact term dates, renewal notice and pricing before proposing an amendment. [S4, S16]

# Who matters and how to engage them

Separate the business champion, technical champion and budget owner

## Start with these three

Malvika Varma | Group Product Manager, Payroll & Tax | mvarma@justworks.com. CRM's named champion; organized the POC, coordinated paperwork and pushed signature. She named tax notices/backfill and prepared the broader tech-org announcement. Ask her to prioritize the next workflow and introduce its operational owner. [S2, S6, S7, S10]

Will Weaver | Technical champion | wweaver@justworks.com. Joseph explicitly identifies Will as developer/champion. Will participated in evaluation, rollout, SSO and international data-handling discussions. Ask what is live, what remains on internal IDP and which teams are blocked. Formal job title was not verified. [S9, S14, S18]

Jonathan / John Leslie | Original technical evaluator | jleslie@justworks.com. Led testing of QLE and payroll history; Babak met him directly during the evaluation. Ask for original acceptance criteria, observed accuracy and payroll-history residual gaps. [S7, S8]

## Expand through the people who raised their hands

Cal Rider (crider@justworks.com) and Christian Salamea (csalamea@justworks.com): census workflow migration owners in the support conversation. Ask whether the 22-28 second result reached production, their target latency, workload frequency, row accuracy and go-live date. Their budget authority is unverified. [S12]

Mohamad Chamas | International product PM | mchamas@justworks.com. Explicitly interested in Reducto; asked about GDPR and encryption. Ask which document workflow is planned, where processing must occur and who signs off. Do not equate interest with an approved EU project. [S13, S14]

## Budget and implementation stakeholders

Lena Krug: CRM's economic buyer, with a manually entered title of Head of Product QLE. The account has conflicting email records (krug@ vs lkrug@); the executive invite and Slack use lkrug@justworks.com. Confirm title/contact through Malvika before outreach. [S2; Attio contact records and June 8 invite]

Vinay Venkatesh (vvenkatesh@justworks.com): security/architecture reviewer. Gustavo Costa (gcosta@justworks.com), Anastasiia Saveleva (asaveleva@justworks.com) and Ian Muñoz: infrastructure / Hybrid VPC contributors. Vanessa appears in the procurement path; vtello@justworks.com is on the executive invite, but the identity match needs confirmation. [S2, S9, S17; account channel]

## Your internal team

Joseph Hartono: original SE and best technical handoff. Josh Nkoy: trial support. Palis and Samuel Rutka: census performance work. Sid and Erica: Hybrid VPC upload work. Mark Terwilliger: commercial terms and billing setup. Melanie and Adit: existing relationship support. [S4, S9, S11, S12, S17, S18]

Ownership needs correction: as read October 5, both the account and land opportunity still point to Babak's suspended membership. September's usage bot also excluded Justworks from Vinnie's owned-account list. This can hide the account from your coverage reports. [S1, S2, S15]

# Account health and usage

Adoption exists; production breadth and economics still need validation

## What has happened since signature

July: Hybrid VPC, S3, SSO and provisioning work. August 6: Malvika said the service was ready to announce to the tech org. August 11: Adit introduced Vinnie and Melanie to support the ramp. August 21-24: census migration testing and latency improvement. September 18: a new user needed upload guidance and confirmed the issue was resolved. [S10-S12, S17-S19]

## Keep these three usage views separate

September 24 all-endpoint report, through September 23: 5,559 pages and 6,028 credits over 30 days; 291 pages and 242 credits over seven days. The 30-day pages were 4,802 Extract, 748 Parse and nine Classify. This is a historical analytics-bot report, not a fresh October warehouse query. [S15]

October 5 Attio snapshot: 5,366 last-30-day credits, four last-30-day pages parsed, 1,912 lifetime pages parsed, 26 users and $50,524.82 invoiced lifetime. These are CRM fields with potentially different definitions and refresh times. Four “pages parsed” is not four total pages processed. [S1]

August burst: the initial report of 16,242 credits was later revised to 19,481/19,504 depending on the as-of time. The bots disagreed about whether the difference was late-arriving data or additional jobs, and a September 1 response reused old August figures. Do not use that thread as a clean growth series or annualize the burst. [S16]

## Commercial implication

At the August-reported $0.02/credit rate, September's 6,028 credits would represent about $121 in variable charges for that 30-day window. Multiplying by 12 gives approximately $1,447 per year solely as a scale illustration, not a forecast. A $10,000 incremental annual usage commitment would require 500,000 additional annual credits at that unchanged rate. Current run rate alone does not establish this demand. [S15, S16; calculations]

## Issue status, with appropriate confidence

- Census latency: customer-confirmed improvement to 22-28 seconds. Support recommended keeping accurate clustering because faster segmentation could mis-group company and employee sections. Production acceptance is still unverified. [S12]

- Hybrid VPC: September 15 support summary says /upload gained a hybrid_vpc_environment parameter and results reached the designated bucket; production prefix changes were still pending in that summary. Validate prod/nonprod behavior today. [S17]

- International deployment: support explicitly said the EU endpoint was not in use on August 11. Obtain the actual current deployment and approval status from the security owner. [S14]

- SSO/SCIM: July discussion exposed uncertainty over expectations and charges; Joseph said SCIM was not discussed in presales. Treat this as a handoff question, not a confirmed unresolved outage or an immediate upsell. [S18]

# Where the upsell can come from

Rank by evidence, then qualify volume and ownership

## 1. Tax notices and historical backfill

Evidence: Malvika explicitly identified this next-phase use case. Pain hypothesis: inconsistent notices and a historical backlog create manual classification, extraction and routing work. The backlog's existence, size and owner today are not yet confirmed. [S6]

Proposed evaluation: 30-50 representative notices, including poor scans and multi-page examples if present. Agree required fields, document classes, deadline routing and source checks with the workflow owner. Measure field accuracy, exception rate, reviewer time and credits per completed notice. These are proposed criteria, not customer commitments.

Commercial path: separate one-time backfill from ongoing monthly arrivals. Price the backlog as a bounded processing scope and consider a recurring usage commitment only for the steady workload. Use the existing platform deployment wherever it fits.

## 2. Complete the census migration

Evidence: a customer-requested move off internal document processing, with a measured latency improvement. The workbook included hidden lookup sheets with more than 110,000 rows; scoping to the relevant sheet reduced unnecessary work. [S12]

Proposed evaluation: Cal and Christian confirm row completeness, dependent ordering, leading-zero ZIP handling, premium normalization and acceptable latency on real file sizes. Establish current production share, monthly applications and ongoing in-house maintenance. Document a repeatable migration pattern for adjacent teams.

Commercial path: incremental recurring Extract volume if this workflow is new to Reducto. Faster processing may also lower credits per file; model both effects. Avoid counting migration intent as booked expansion.

## 3. International product workflows

Evidence: Mohamad's unsolicited interest and concrete security questions. Public context: Justworks announced international expense reimbursements and payroll/accounting sync on August 18, and an MCP integration on July 16. These indicate product investment, not proof that Reducto powers those features. [S13, S14, S21]

Proposed discovery: choose one actual document flow with Mohamad, determine languages and document types, then validate geography, retention, access and deployment with Vinay. Receipts or international onboarding documents are hypotheses to test, not verified Reducto scope.

Commercial path: additional regional workload and, only if required and contractually distinct, an approved deployment or support amendment. Do not assume EU residency automatically carries an extra fee.

## Support the core before forecasting the upside

QLE and payroll history were already in the land plan. Improving their adoption is valuable, but call it expansion only if it adds revenue beyond the baseline. Justworks' own onboarding guidance connects payroll-history reports to correct year-end filings and requests them 6-15 business days before first payroll. This supports the importance of accuracy and speed; it does not quantify Reducto's ROI. [S6, S7, S20]

# A practical two-week account plan

Proposed actions for Vinnie; no outreach or CRM changes have been sent

## Days 1-2: prepare the account review

- Work with Joseph and Mark to confirm the original acceptance criteria, current contract/rate, invoice status, renewal mechanics and open commitments. Retrieve the executed PDF from the June 30 deal-desk thread. [S4]

- Correct account ownership through the normal CRM process. Request a reconciled 30/60/90-day report across both mapped organizations and all endpoints, split by workflow, environment, successful/failed jobs, credits and actual billed dollars. Validate data definitions before calculating growth.

## Days 3-5: align with Malvika and Will

Suggested 30-minute agenda: five minutes on what is live; ten on QLE/payroll/census outcomes; ten on tax notices and the next team's workload; five to assign an owner, samples and a decision date.

Ask: Which workflows are in production? What explains September's lighter final week? Did the census flow migrate? Are tax notices still next, and who owns their backlog? What is manual today? Which accuracy/latency thresholds determine launch? Is the international team waiting on deployment approval?

Ask the commercial question directly: Would a named new workload and predictable unit cost make a usage commitment useful, or is usage billing still the right model? Retain the original low-risk entry rationale while testing willingness to expand.

## Days 6-10: turn one workflow into a decision

Agree an evaluation set and baseline, run the chosen workflow with Joseph, and return results with error examples and cost per completed document. Obtain the workflow owner's volume forecast and go-live date. Then present a bounded commercial option; do not start with an arbitrary dollar target.

Forecast gate: named business owner + validated samples + production plan + credible incremental credits + confirmed purchasing route. Keep this as an expansion hypothesis until those conditions are met.

## Suggested email to adapt

Subject: Justworks: next workflow after the rollout

Hi Malvika and Will,

Following up on the broader rollout Adit connected us on. I reviewed the original QLE/payroll-history plan and the census work with Cal and Christian. Christian's update showed processing down to 22-28 seconds.

You'd also flagged tax notices and historical backfill as a next step. Could we spend 30 minutes with Joseph reviewing what's live, what's still manual, and whether that is now the right workflow to tackle?

I'd like to leave with one prioritized use case, an owner, and a small sample set so we can put real volume and cost estimates behind it.

## Short LinkedIn alternative

Hi Malvika, following up on the broader Reducto rollout. Are tax notices and historical backfill still next after QLEs and payroll history? I'd like to compare priorities with you and Will and scope one concrete next workflow.

# Evidence guide

Primary records to reopen before a customer conversation

Source labels throughout the brief distinguish customer statements, seller notes, CRM fields, historical analytics reports and recommendations. The local source folder contains the June 24 transcript, May 2 email and the retrieved account evidence.

[S1 | Attio account: contracted ARR, platform fee, owner, usage fields](https://app.attio.com/reducto/custom/accounts/record/48b31489-e47b-5d9e-9b14-9279e86bb927)

[S2 | Attio opportunity: original pain, buying process and Closed Won](https://app.attio.com/reducto/custom/opportunities/record/54b84815-94ad-44c1-a00b-da8af53d07fe)

[S3 | June 30: win announcement and Babak's champion attribution](https://reductoai.slack.com/archives/C0AJ44S7YP5/p1782856694862269)

[S4 | June 30: executed contract attachment and no usage commitment](https://reductoai.slack.com/archives/C0B8QJ7796D/p1782864113336379)

[S5 | June 29-30: renewal, marketing consent and BAA edits](https://reductoai.slack.com/archives/C0B8QJ7796D/p1782768917273329)

[S6 | June 24 Circleback call, Malvika and Babak: original scope and deferred tax notices](/Users/vinniesfolder/Documents/ChatGPT/Justworks/Reducto Account POVs/Justworks (2026-10-05)/source/june-24-transcript.txt)

[S7 | May 2 email: QLE results, payroll problems and evaluation plan](/Users/vinniesfolder/Documents/ChatGPT/Justworks/Reducto Account POVs/Justworks (2026-10-05)/source/may-2-email.txt)

[S8 | May 14: Jonathan evaluated Reducto; competitive context](https://reductoai.slack.com/archives/C0B2A12EJUR/p1778806208067859)

[S9 | June 4: accuracy advantage, Textract and security concerns](https://reductoai.slack.com/archives/C09UM59D9DY/p1780598954867499)

[S10 | August 6: Malvika preparing broad tech-org rollout](https://reductoai.slack.com/archives/C0BFHDXBFHP/p1786050634116249)

[S11 | August 11: Adit introduces Vinnie and Melanie](https://reductoai.slack.com/archives/C0BFHDXBFHP/p1786469318284749)

## Research coverage

Slack customer, sales, deal-desk, support and analytics threads; Attio account, opportunity, contacts, 45 visible email metadata results and one substantive full email chain; 16 associated calendar records (including unrelated matches excluded from conclusions); June 24 Circleback notes and transcript; official Justworks pages.

Direct Gmail name/domain searches and the primary Google Calendar search returned no matches. Granola reported no matching accessible notes. Two Circleback connections returned the same meeting; a third required reauthentication. Circleback email was not connected. Gong did not resolve the account. Three relevant Attio call recordings had failed transcription. These limits do not establish that other account activity does not exist.

The linked Google trial plan returned 404; the shared deal-enablement page could not be fetched. The executed contract attachment was located, but its download returned 403, so the brief uses Finance's closing confirmation and approved terms rather than claiming a clause-by-clause contract review.

# Evidence guide, continued

Post-sale usage, support and expansion evidence

[S12 | August 21-24: census migration and customer-confirmed latency improvement](https://reductoai.slack.com/archives/C0BFHDXBFHP/p1787339082009059)

[S13 | August 11: international PM expresses interest](https://reductoai.slack.com/archives/C0BFHDXBFHP/p1786461344221129)

[S14 | August 11: EU endpoint was not in use](https://reductoai.slack.com/archives/C0BFHDXBFHP/p1786462556049709)

[S15 | September 24: dated all-endpoint usage report](https://reductoai.slack.com/archives/C0ACZKZMPUH/p1790273967917119)

[S16 | August 21 onward: rate, usage burst and conflicting bot reports](https://reductoai.slack.com/archives/C0ACZKZMPUH/p1787339037730419)

[S17 | Hybrid VPC support case, summarized in Attio September 15](https://app.usepylon.com/issues?issueNumber=10820)

[S18 | July 20: SCIM expectations and Joseph's handoff context](https://reductoai.slack.com/archives/C09LT9X1NLB/p1784577382190609)

[S19 | September 18: upload guidance resolved for Jo Pyram](https://reductoai.slack.com/archives/C0BFHDXBFHP/p1789738482898709)

[S20 | Justworks payroll-history requirements and onboarding timing](https://help.justworks.com/hc/en-us/articles/25284463361691-Justworks-Payroll-Payroll-History-Reports)

[S21 | Justworks product updates: July MCP and August international releases](https://www.justworks.com/product-updates)

## Three use-case building blocks

- Accurately extract payroll-history reports for customer onboarding.

- Extract tax notices and backfill historical records for review.

- Extract census spreadsheets while preserving employee and dependent row order.

## Openers to adapt

Leader: Which workflow should be next after QLEs and payroll history? Asking because you identified tax notices and backfill, and I'd like to tie the next phase to measurable operating value.

Doer: Has the census flow reached production since the 22-28 second result? Asking because row accuracy and predictable latency will determine whether the next internal workflow can move over.

## Fit and point of view

Buyer type: PRODUCT, with internal operations implementing workflows that affect payroll/benefits customers. Strong observed signals include document AI, complex spreadsheet extraction, field-validation requirements, an existing IDP and security review. Higher future volume is inferred from the original 100K-page estimate and expansion scope, not observed at current scale.

WARM expansion fit: the need is established and new teams have shown interest, but current production scope, tax-notice volume and budget are unqualified. The most defensible value hypothesis is less manual review and less internal IDP maintenance across another named workflow. Prove that locally instead of relying on generic benchmark claims.
