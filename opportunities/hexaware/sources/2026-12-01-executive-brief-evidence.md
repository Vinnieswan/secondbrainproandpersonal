# December 1, 2026 — Executive brief evidence and internal preparation

Retrieved during the December 1 Eastern preparation session (UTC retrieval date December 2). This record separates primary customer statements, sent seller messaging and internal product reports. No source-system writes or external sends performed.

## Corrected account framing

The earlier saved December 2 brief said there was no scored pass and proposed another scorecard as the next proof point. The full November 30 transcript contains customer-reported scores, ground-truth methodology and Santhosh’s statement that current Hexaware requirements were met. It also explicitly says findings were presented to Jith and that his feedback was pending. The revised brief uses this later verified primary evidence; it does not infer Jith’s approval, broad production readiness, a paid agreement or guaranteed accuracy.

At approximately 10:33–10:35, the customer reports ~90% extraction, ~85% rule accuracy on 91 rules and ~80% on the expanded ~300-rule setup. At 10:51–10:53, 81.3% is a displayed particular document/test example, not independently verified aggregate accuracy. SME expected outcomes are compared with Atlas outputs using an LLM judge. Checkboxes and radio buttons account for many extraction misses; customer calls these within expectations. No underlying benchmark artifacts were downloaded or audited.

At approximately 10:35–10:39 and 10:46–10:53, Hexaware describes/demonstrates its locally hosted loan-specific UI on Atlas, intended for broader DocAI. The customer’s existing evaluation and review experience matters when positioning Reducto’s roadmap.

At 11:07, in response to remaining internal requirements, Santhosh says they are fine for Hexaware’s requirement. Client connectors are an additional discussion. At 11:09, the customer says accuracy validation is done for the current program and wants differentiation beyond parsing plus a 3–6 month roadmap. At 11:10–11:11, Santhosh says Jith makes the decision, then finance/procurement discuss subscription/payment details. At 11:11–11:13, December 23 is Vinnie’s target; Santhosh calls it difficult and flags mid-January if missed. The newly booked in-person meeting brings executive access forward from the call’s then-planned next-week meeting.

## Product expectations already sent

[November 23 SENT email, Gmail 1a209b855dce5a11](https://mail.google.com/mail/u/0/#all/1a209b855dce5a11), read directly on December 1/2, supersedes earlier “draft only / no send verified” context for that exact reply. Vinnie told Hexaware:
- Atlas is production-ready and used by customers; GA targeted mid-January 2027.
- Python SDK will be maintained for future Atlas API releases.
- Slack and Microsoft Teams support; API uptime SLA 99.9%; no separate Workflow uptime/processing-time SLA yet; Workflow-specific SLA definition planned with January launch, with contract terms governing in the interim.
- Broader regional availability including Europe targeted with January 2027 release, specific regions/storage/processing to be confirmed; SOC 2 examination and penetration testing stated.

These are verified customer-facing seller statements. This retrieval does not independently validate engineering approval, contractual entitlement, regional capability, GA date or Atlas-specific compliance scope. Do not silently erase expectations already created. Adit should confirm or refine them with current product knowledge.

## Current engineering reports

[Abhi, December 1 13:16 ET, Atlas v2 update](https://reductoai.slack.com/archives/C0B49U3NQD6/p1796148969088389): v2 paths live in production and ready for full beta testing; TypeScript SDK/CI 2.0 published, v1 supported on previous SDKs; performance/concurrency/durable restart improvements; customer-facing allowlisted docs. Stress testing, telemetry, alerting and **v2 Python SDK support** listed next. This does not establish public GA or Hexaware migration. Existing v1 Python access and future v2 Python support are different claims.

[Abhi, November 30 12:16 ET](https://reductoai.slack.com/archives/C0CB56AC0D7/p1796058993895269): reports roughly 25% speed improvement for the mortgage workflow in internal v2 testing; further tests and tentative Wednesday/Thursday customer setup proposed. Not a customer-validated performance guarantee or completed migration. The December 1 v2 post’s separate 2.68x Cashfeed result is not a Hexaware result.

[Abhi internal customer recap, November 30](https://reductoai.slack.com/archives/C0BHV7N3A1L/p1796056039337669) and [FDE update](https://reductoai.slack.com/archives/C0CE4CB1H4L/p1796058280873919) corroborate the commercial transition, locally hosted prototype, cost-visibility/BYOK questions and need for differentiated roadmap. They remain secondary to the customer transcript.

## Questions Adit should be ready to address

- Actual capacity for the proposed workload: customer expects Jith to ask maximum pages/hour and volume/annual-commit economics. “No hourly cap” in the customer call is not a demonstrated throughput guarantee. Monthly pages, peak pages/hour, workload shape and concurrency still need agreement.
- Per-workflow cost visibility and FinOps API: under development on November 30; workaround is job IDs and individual job costs.
- Anthropic BYOK for agent/decision steps: requested because of Hexaware’s partner pricing; support scope, timeline and savings unconfirmed. It is not permission to assume customer models replace proprietary parsing/extraction.
- Google Drive described as supported; S3/custom integrations described as buildable. Verify event triggers, monitoring and destination scope for the chosen workload.
- Regional availability, data storage/processing/retention and Atlas-specific support terms: tie them to the first deployment rather than treating every expansion request as an initial gate.
- What Hexaware wants to build itself versus receive from Reducto, especially evaluation/UI and future client delivery.

## Meeting logistics

[Cherrica December 1 confirmation](https://mail.google.com/mail/u/0/#all/1a233d4f8ff0a248): Adit can meet at 3:30 p.m. Palazzo; exact location to be confirmed day of.
[Calendar invitation email](https://mail.google.com/mail/u/0/#all/1a233e5c28716b72): December 2, 6:30–7:15 p.m. Eastern, equivalent to 3:30–4:15 p.m. Las Vegas; Vinnie optional. Invitation issuance does not independently verify Jith’s RSVP. Prior shared workspace note reports Adit accepted.

## Identity and reference

[Hexaware’s official press release](https://cdn.hexaware.com/wp-content/uploads/2025/02/Press-Release-August-19-2025-1.pdf) identifies Satyajith Mundakkal as CTO; the 2025 annual report published April 2026 also lists Satyajith M as CTO. Gmail connects Jith M to satyajithm@hexaware.com. Canonical account context supplies the relationship and team roles; surname variants for Santhosh remain unresolved, so use his first name and canonical email.

[User-supplied guide](https://docs.google.com/document/d/1OW-RV8qFGVQvknGEmaf1KWiaw8aiz5Eod1i49K-79MY/edit) is “Copy of How to work with Adit,” not a Hexaware brief. It contains an unrelated account example. User explicitly requests selective use, says pipelines are unnecessary at this stage and that Jith already has team findings. Applied: concise async context, who/relationship, business use case, status, explicit areas for Adit to help. Did not carry example people, economics or workflows into Hexaware.

## Source coverage

- Full November 30 Granola available transcript: 43,528 characters over two pages, offsets 0 and 34,187; exhausted. Provider channel labels preserved, including possible transcription/crosstalk artifacts. Group System audio can contain multiple speakers; use conversational context for attribution.
- Gmail targeted account-domain search after November 18: 14 results, no next token. Five specific messages read as full MIME responses; relevant plain-text message bodies retained with signed/access/action links redacted. Quoted earlier email history excluded from this dated extract because it is separately archived.
- Slack searches of Hexaware since November 18 and Atlas v2 since November 23 were targeted; not an exhaustive account-wide archive. Relevant original messages retained separately.
- Current Salesforce fields, contracts, product implementation, live billing/trial balance and underlying test artifacts were not reverified in this task.

## December 1, 2026 — CEO brief audience, roles and internal-platform scope corrected

Vinnie corrected the prior executive brief: Adit needs stakeholder context; peripheral participants should be omitted; DocAI is Hexaware’s internal platform. Rewrote the [brief](outputs/2026-12-02-adit-jith-brief.md) with Jith’s verified CTO title and commercial role, Santhosh’s deal role as technical evaluation lead, and Harshit’s role as hands-on evaluator/integration developer. These deal-role descriptions do not claim independently verified corporate job titles for Santhosh or Harshit. Removed Deepika from the executive brief as requested.

Moved **Desired outcome** directly below **Objective**, at Vinnie’s explicit request. The initial agreement discussion now focuses on internal DocAI and no longer treats client deployments as an established scope or asks the CEO to select a customer-deployment model.

Primary evidence rechecked in the full November 30 transcript: 10:36:14 describes DocAI as the platform for business services/internal applications; 10:39:10–10:39:31 describes the locally hosted loan-specific prototype and future integration with the actual platform. Separately, 10:45:09 identifies the banking email-to-ticket ask as coming from a customer; 10:58:59 discusses SaaS capacity when proposing solutions to customers; 11:07:16 discusses connectors for future customer work. These establish customer-use discussions, **not a confirmed plan to deploy DocAI in external customer environments**. Previous “deploy across customer environments” phrasing was an unsupported inference and is withdrawn. No external messages or source-system changes.

## December 1, 2026 — Public company overview and Carlyle ownership

Reviewed 2026-12-02T04:15:24.827Z (December 1 Eastern). The sources establish the business description, public listing and controlling shareholder used in the executive brief.

- Hexaware Technologies’ 2025 annual report, filed with NSE in April 2026, describes IT consulting, software development, cloud and IT operations, business process services, and data and AI across industries including banking, insurance and healthcare. It names customer support, finance and accounting among its business process services. [Company overview](https://nsearchives.nseindia.com/corporate/HEXAWARETECH_10042026211959_HTL_Annual_Report_2025.pdf#page=137) · [Service lines](https://nsearchives.nseindia.com/annual_reports/AR_29245_HEXT_2025_2025_A_9481938_10042026211322.pdf#page=7)
- Carlyle’s February 19, 2025 announcement identifies its 2021 acquisition and Hexaware’s listing on BSE and NSE. Carlyle still lists Hexaware as a current portfolio company. The February 21, 2025 IPO adviser announcement identifies the selling shareholder, CA Magnum Holdings, as an affiliate of Carlyle. [Listing announcement](https://www.carlyle.com/media-room/news-release-archive/carlyle-announces-listing-hexaware-technologies-largest-technology) · [Carlyle portfolio](https://www.carlyle.com/our-business/portfolio-of-investments/hexaware) · [IPO adviser announcement](https://www.amsshardul.com/shardul-amarchand-mangaldas-co-advised-hexaware-technologies-limited-and-the-carlyle-group-on-hexawares-initial-public-offering-aggregating-to-usd-1-billion/)
- Hexaware’s 2025 annual report identifies CA Magnum Holdings as the holder of 453,988,884 shares at year end. Hexaware’s October 9, 2026 NSE voting-results filing reports the same number of shares in its promoter group, supporting continued majority control together with the company and Carlyle disclosures. [Annual report share capital note](https://nsearchives.nseindia.com/annual_reports/AR_29245_HEXT_2025_2025_A_9481938_10042026211322.pdf#page=151) · [October voting results](https://nsearchives.nseindia.com/corporate/HEXAWARETECH_09102026204816_Intimation_of_result.pdf#page=2)

## December 1, 2026 — Systems integration example

Reviewed 2026-12-02T04:47:47.403Z. Hexaware’s published case study describes cloud migration to AWS across hundreds of applications for an unnamed secondary mortgage services client and consolidation of data across the organization. Hexaware’s integration practice also describes consulting, connecting existing applications, migrations and ongoing support. The cited project is a separate client example used to explain Hexaware’s business. [Case study](https://hexaware.com/case-study/enabling-cloud-and-digital-transformation-for-a-secondary-mortgage-services-provider/) · [Hexaware integration practice](https://hexaware.com/wp-content/uploads/2022/07/apification-road-to-digital-transformation.pdf#page=7)
