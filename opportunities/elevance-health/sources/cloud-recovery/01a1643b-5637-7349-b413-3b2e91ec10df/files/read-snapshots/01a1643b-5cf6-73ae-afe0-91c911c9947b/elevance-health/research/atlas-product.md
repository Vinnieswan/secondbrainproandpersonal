# Atlas product context for Elevance Health

Research date: October 22, 2026. Internal working research; do not send internal Slack or product-roadmap excerpts to prospects.

## Decision relevant conclusion

**Atlas is a plausible operational document workflow product, but a live PHI trial is not currently substantiated by the evidence reviewed.** The latest engineering discussion, October 21, still identifies required subprocessor or feature changes. The latest legal/commercial decision found, October 19–20, was to issue another customer's Atlas addendum with PHI prohibited initially. This is a product-readiness gate, not a hypothetical objection. No subsequent approval was found in the full threads or a public Slack search after October 21. [P5–P7]

For Elevance, propose a business-process discovery and a synthetic or appropriately deidentified example while Reducto verifies Atlas-specific PHI eligibility, retention, deployment, and supported egress. Do not request real patient packets for Atlas before those conditions are established. An API evaluation under the appropriate approved configuration and contract could be a separate fallback, but would not demonstrate the full Atlas operating model. This recommendation follows the internal evidence; it does not establish Elevance's preferred deployment or willingness to evaluate.

## Product distinction and intended users

**Verified internal positioning:** Reducto's APIs give developers parsing, extraction, classification, splitting, and editing components to embed in applications. Atlas adds the document process around those components: validation, cross-document reconciliation, business rules, review queues, exceptions, and downstream handoff. The internal guide explicitly says Atlas uses the same underlying extraction models as the API. Therefore, do not sell Atlas as a more accurate extraction model than Reducto API. [P1, P2]

Atlas's main users are the business team performing document work: a process lead configures schemas and rules, reviewers resolve exceptions against source evidence, and engineers connect intake and outputs. An operations owner with repeated, multi-document checking and an existing sign-off step is a stronger fit than an engineering team that already owns orchestration and review. API-only may be preferable where the buyer primarily needs an ingestion component within an established application. [P1]

The public developer page corroborates the API's Parse, Extract, Classify, Split, and Edit surfaces. Its deployment and enterprise statements apply to that API offering; they do not resolve Atlas's distinct PHI and storage questions. [P9]

## Evidence based capability matrix

“Documented” means an internal product source describes it, not that this research tested it in a customer tenant. Reconfirm any deal-critical feature in the proposed configuration.

| Area | What the evidence supports | Limits or validation needed |
| --- | --- | --- |
| Intake | September guide lists upload, email, API intake, and Google Drive. | Confirm identity, case grouping, supported formats, maximum file size, sender/transport controls, and failure handling for the real intake path. No native fax, Availity, payer core, EHR, FHIR, or X12 connector was verified. |
| Reading | Classify, Split, Extract; schema-defined fields, citations and confidence; PDF scans, images, Office files and spreadsheet-style reports described. | Measure field accuracy, missing values, completeness and citation correctness separately. A confidence score is not a measured probability of business correctness. Messy or unfamiliar documents require representative evaluation. |
| Reconciliation | Aggregate groups by keys; Formula compares and calculates; Conditional routes; Lookup retrieves reference fields. | Case matching, source precedence, missing identifiers, duplicates and resubmissions need explicit design. Wrong aggregation keys can create incorrect case associations. |
| Human review | Assigned reviewer queue, source evidence, scoped fields, manual corrections and approval/denial outcomes; original model values retained beneath overrides; run/version history. | Administrative verification only for this account POV. Medical necessity, coverage interpretation, clinical urgency and final adverse determinations require the responsible qualified humans and plan processes. |
| Business configuration | Process owners can change field descriptions, enums, review rules, then rerun. | A correction to one cell does not automatically prove generalized learning. Validate future-case behavior with held-out cases after configuration changes. |
| Egress | September guide documents Google Sheets, CSV, signed webhooks with retries, and Slack notifications; Salesforce access described as gated. | A reviewed row may be delivered more than once. Consumers must preserve current state and avoid duplicate downstream actions. **PHI-safe webhook delivery is unresolved:** October 21 engineering specifically flags Svix delivery and Slack alerts. |
| Permissions | Organization roles plus workflow/folder grants; Owner, Editor, Reviewer, Viewer. | Verify SSO, SCIM, segregation, service accounts, and whether needed row/field restrictions are supported. Do not assume workflow access satisfies a multi-plan least-privilege model. |
| Auditability | Citations, run versions, correction history and internal employee access logs are described. | September guide explicitly says no self-service audit log of every read/write. These features are not a claim of regulatory audit-log completeness or immutability. |
| Retention | Atlas stores documents and run history intentionally, unlike API retention. On October 19 Abhi confirmed backend 24-hour deletion can be configured, including spreadsheet data. | This supersedes the older guide's “customer-controlled expiry upcoming” statement only to the extent of that engineering confirmation. Deletion removes review data; re-upload/re-run incurs usage. Exact UI controls, backups, caches, logs and contractual deletion must be verified. Do not call it API-equivalent ZDR. |
| Agent/context capabilities | September guide calls Agent node feature-flagged; October roadmap describes expanded agents, business context, APIs and embedded review as staged development. | Disabling Agent alone does not make Atlas PHI eligible; chat and formula generation also use outside model services. Do not treat autonomous clinical decisions or future API platform as available. |
| Deployment and scale | Guide says ask the team before committing throughput, concurrency, SLAs, on-prem or VPC. | Public API private-deployment claims do not establish Atlas private deployment. No Elevance-specific performance, capacity, availability or regional requirement is known. |

Source for current UI baseline and limits: [P1]. The October 16 roadmap [P3] and October 19–21 engineering/legal threads [P5–P7] qualify and update it.

## Current PHI evidence and why it matters

The October 19 engineering reply says Atlas does not have the API's HIPAA mode and that turning Agent nodes off is insufficient: other Atlas surfaces use OpenAI and Anthropic for chat and formula generation. Parsing/extraction within Atlas go through the customer's API organization, but that does not cover all Atlas data paths. The reply recommends keeping PHI out of Atlas pending legal/operations confirmation. [P5]

Mark Terwilliger confirmed BAAs/HIPAA addendums for AWS, GCP, OpenAI, Anthropic and Modal in the context of HIPAA-compliant **hosted API** usage, while requesting explicit engineering sign-off for Atlas. On October 21, Jingsong Wang identified Cloudflare plus four other items requiring feature disablement or agreements: Svix webhook delivery, Slack alerts, Microsoft Office Online viewer, and OpenRouter calls. The thread ends there. [P6]

The companion deal-desk thread records a concrete consequence: on October 19 at 11:42 p.m. Eastern, Mark directed an addendum that initially disallows PHI in Atlas; on October 20 legal supplied the revised addendum for sending. The attachment was not opened here, so the exact executed contract language and whether it was signed are unknown. The thread establishes the internal decision, not a signed customer outcome. [P7]

**Required next internal validation:** get a current written answer from engineering plus legal/security covering the full Atlas surface, subprocessor route, customer-specific contract, retention/deletion, reviewer UI, and supported PHI egress. An executed BAA alone would not demonstrate that all intended features are configured appropriately.

## Roadmap and source conflicts

### API platform is not equivalent to existing API intake

The October 16 Atlas API Roadmap distinguishes supported current UI workflows from a planned API/SDK, agents and review embedded in the customer's application. Targets are internal prototype by October 23, guided demos during the week of October 26, and selected design-partner early access during the week of November 2 or later, subject to readiness. No broader GA date is set. These are internal targets, not commitments and not a reason Elevance must buy now. [P3]

The September guide's “API intake” therefore must not be paraphrased as general availability of the new workflow/agent/review APIs.

### Connector documentation conflicts

The September 6 internal guide says Snowflake, Box, Microsoft 365, Dropbox and Attio marketplace entries were unscoped. A detailed September 2 Snowflake integration guide nevertheless documents both lookup and export, including key-pair service-account authentication, match rules and upsert behavior. This contradiction remains unresolved by authoritative release evidence. Do not assert either universal unavailability or universal availability from the old guide. Confirm actual tenant enablement and supported version with the team. [P1, P4]

A later AI-generated Slack answer lists many connectors as available, but it is not release verification and conflicts with other wording in the same thread; it was not used to settle status.

### Evaluation capabilities are not guarantees

The discovery guide emphasizes separate judgments of correct values, supporting evidence, completeness and repeatability. It advises grounding evaluation in a real task, exception, acceptance criterion and correction, and determining who can maintain the workflow independently. This is the right discipline for Elevance. [P8]

## Fit and poor fit for Elevance

**Strongest potential pattern:** multiple documents per administrative case, known required fields, explicit cross-document consistency rules, a business team already reviewing exceptions, and an accepted structured handoff. Atlas could reduce repetitive preparation and enable evidence-backed administrative review. This is a hypothesis until the account shows its process and baseline.

**Poor-fit signals:** existing internal document orchestration/review meets requirements; the bottleneck is provider response or clinical judgment rather than document preparation; fully structured transactions dominate; all records must stay within a deployment Atlas cannot support; required PHI paths remain unapproved; unsupported embedded review is mandatory; the process lacks stable case identifiers; or exceptions are so frequent that every case still needs equivalent manual work.

**Measure before asserting value:** packet completeness; case-link accuracy; field-level precision/recall by document class; wrong-patient/claim association rate; citation correctness; missing-page detection; reviewer touch time; exception rate; rework; receipt-to-review-ready elapsed time; delivery/replay integrity; and fully loaded cost per accepted case. Use customer baselines and agreed thresholds. Do not transfer other customers' accuracy, volumes or savings to Elevance.

**Do not promise:** automatic detection of blurry/duplicate/expired documents as a built-in feature; fully autonomous policy decisions; API-like ephemeral retention; Atlas on-prem or VPC; native Availity/FHIR/X12 integration; full read/write compliance audit logs; or a certified healthcare product.

## Public healthcare proof and its boundary

Reducto's June 5, 2025 Anterior case study describes document ingestion for Anterior's prior-authorization technology, including complex layouts and sentence-level citations. It is relevant evidence that Reducto components have been used on healthcare document problems. It is **not** an Atlas deployment reference, an Elevance relationship, or evidence that Atlas currently accepts PHI. Any performance metric belongs to the stated Anterior evaluation, not to Elevance or to all Reducto extraction. [P10]

## Source register

All accessed October 22, 2026. Notion “last edited” is metadata, not proof of feature release.

| ID | Source and date | Scope |
| --- | --- | --- |
| P1 | [Internal Guide to Atlas](https://app.notion.com/p/3ab4a78a1c87810db1a5ec9e98ad71a9), last edited September 6, 2026 | Product surfaces, intended users, baseline features, limits, retention distinction. |
| P2 | [How we talk about Reducto](https://app.notion.com/p/4a84bd3314eb4634a8429207ac9d0b41), internal v3 dated October 12; metadata October 21, 2026 | Company positioning and API versus Atlas distinction. |
| P3 | [Atlas API Roadmap](https://app.notion.com/p/3fa4a78a1c87806a8e74d174570203c1), last edited October 16, 2026 | Staged development, target dates, explicit no-GA date, design-partner scope. |
| P4 | [Atlas Snowflake Integration Guide](https://app.notion.com/p/3c64a78a1c878045bd12d4c042d6cc45), last edited September 2, 2026 | Detailed connector setup; conflicts with P1, so tenant release status requires confirmation. |
| P5 | [Rishi on Atlas PHI](https://reductoai.slack.com/archives/C09UM59D9DY/p1792447100624539), October 19, 2026 | Atlas-specific warning, API distinction, no committed date. |
| P6 | [Engineering PHI requirements](https://reductoai.slack.com/archives/C09UM59D9DY/p1792605190792549), October 21, 2026; [full discussion](https://reductoai.slack.com/archives/C09UM59D9DY/p1792443685181049) | Cloudflare and additional feature/subprocessor changes; 24-hour deletion confirmation in October 19 reply. |
| P7 | [Decision to prohibit PHI initially](https://reductoai.slack.com/archives/C0B8QJ7796D/p1792467760637589), October 19, 2026; [legal follow-through](https://reductoai.slack.com/archives/C0B8QJ7796D/p1792527448425569), October 20 | Concrete internal restriction for another customer's Atlas addendum. Exact attachment/execution not verified. |
| P8 | [Guiding Atlas Product Discovery](https://app.notion.com/p/3e24a78a1c87804185d8e5e2cacedfaf), last edited September 23, 2026 | Concrete work, quality dimensions and evaluation method. |
| P9 | [Reducto Developers](https://reducto.ai/developers), undated live page | Public API features; not Atlas deployment assurance. |
| P10 | [Anterior case study](https://reducto.ai/blog/anterior-case-study), June 5, 2025 | Healthcare API/component reference; not Atlas readiness or Elevance proof. |

## Research coverage and skill availability

Searched connected Notion, Google Drive, public Slack and official web sources. Fetched core Notion pages and full PHI threads. No POV skill appeared in the installed cloud/executor catalogs. Drive search found a stored [Reducto Meeting Prep SKILL.md](https://drive.google.com/file/d/1I3cEkEVPr4f98xySJcqSCqRcJEQm5lO5/view), modified October 9, 2026, which uses a company-priority → owner KPI → document bottleneck → workflow → outcome → discovery structure; it is not a separately installed POV skill. No customer messages or external writes were sent.

