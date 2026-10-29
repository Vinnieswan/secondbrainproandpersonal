# Atlas product context for the Marsh account

Research date: 2026-10-22. Internal working material. Facts below are **documented product statements**, not independent production tests. Availability that affects a Marsh proposal must be checked with the Atlas team against the actual tenant and agreed workflow.

## Product conclusion

Atlas is the stronger proposition when a business team needs to read recurring document packets, reconcile facts, apply explicit checks, resolve exceptions with source evidence, and pass an approved output to an existing system. Reducto's underlying APIs are the stronger route when Marsh wants document understanding inside software it already owns and is prepared to build the orchestration, reconciliation, reviewer experience, and integration.

The extraction models are the same, according to the internal Atlas guide. Therefore the Atlas business case should be the work completed around extraction, including business-owned configuration and review, rather than a claim that Atlas has a superior parser to Reducto's API. [A1, A2, A3]

**Marsh implication, hypothesis:** start with one bounded operational reconciliation where a team can work in Atlas and owns the final decision. A project that requires immediate fully embedded review inside a Marsh application, a guaranteed native Microsoft 365 connection, or the API product's retention/deployment terms is materially harder and should not be presented as ready without product validation. [A1, A2, A4]

## Intended users and ownership

| Role | Documented responsibility | Likely Marsh counterpart, inference |
|---|---|---|
| Builder | Defines document classes, fields, rules, and destinations; a process lead or manager, often initially with a Reducto SE | Placement operations lead, policy checking lead, claims advocacy operations specialist, or designated business analyst |
| Reviewer | Checks flagged values against cited sources, corrects them, approves or denies | Broker technician, policy reviewer, renewal or claims support analyst |
| Engineer | Connects intake and output through APIs/webhooks | Platform or integration owner for the chosen team's systems |
| Executive sponsor | Evaluates time per case, volume, loaded cost, and error consequences in an actual trial | Business-unit operations leader; budget ownership remains unknown |

These are role mappings, not verified Marsh owners or a claim about Marsh's current process. The internal guide says the team with document context should own configuration. It advises measuring current effort and error consequences with the customer rather than quoting generic savings. [A2]

## Documented current application capabilities

| Layer | Capability supported in product guides | Constraint that matters for an account proposal |
|---|---|---|
| Intake | Manual upload, organization email attachments, Google Drive folder, file-URL ingest endpoint with bearer token and metadata | Email sender must belong to the organization. Direct client/insurer email intake is not established. Guide says API ingest file cap is 100 MB. An ingest 200 means accepted, not completed. |
| Classification and splitting | Classify into defined document classes; split packets into child documents/rows | Explicit catch-all class is needed for unknown documents. No automatic built-in expired/blurry/duplicate detection claim is justified. |
| Extraction | Typed, schema-defined fields with confidence and source citations | Accuracy depends on actual documents and field descriptions; confidence is not proof that a value or business decision is correct. |
| Reconciliation | Aggregate by a key to assemble a case; Formula for deterministic calculations/comparisons; Lookup to reference workflow tables | Normalize stable case keys. Mismatched keys can divide one case into several. Reference-table matching is different from arbitrary live API lookup. |
| Routing | Conditional branches and Review nodes | Review should be gated on failed checks/uncertainty; reviewing every row may recreate the manual work. |
| Human review | Shared queue; unassigned/assigned/approved/denied states; round-robin, conditional, or manual pickup; reviewer evidence and corrections | Human business judgment remains necessary. Complex review surfaces and embedded/custom review require separate validation. |
| Human corrections | Manual overrides retain original AI values and confidence; author/time recorded; reruns preserve overrides | Check how corrections affect downstream checks and resubmission in the proposed workflow. |
| Traceability and runs | Values link to source page/location; rule provenance; run status, duration, item count, credits, version snapshot/history | Cell/run history is not equivalent to a comprehensive customer-accessible audit log of every read/write. |
| Output | Google Sheets, CSV, webhooks; Salesforce available on request/gated; Slack notifications | Own-system updates are downstream integration work. Webhooks may emit a row more than once after review; consumer should key on row_id and use the newest state. |
| Form editing | Edit node for form fields, including text, checkbox, radio, dropdown and barcode | Validate against the required carrier form; do not equate a configured node with end-to-end submission acceptance. |
| Business-context agent | Scoped judgment across row documents and fields | Limited/feature-flagged release. Most expensive node per row in guide; do not use it to hide weak extraction. |
| Permissions | Org roles and workflow/folder roles: owner/editor/reviewer/viewer; folder grants cascade | Confirm tenant-level isolation, sensitive-client segregation, and each Marsh entity's actual requirements. |
| MCP-assisted building | Draft/modify workflow structures and schemas; run evaluations against ground truth | Review generated workflow before production. A generated demo is not proof of process correctness. |

All capabilities in this table are from [A1] and [A2], except review design evolution corroborated in [A9]. The October 21 guide calls all nodes except Agent generally available; the September internal guide says organization access itself is gated and design-partner rough edges remain. That distinction should be retained.

## Atlas versus the underlying APIs

| Decision | Atlas | Studio and underlying Reducto APIs |
|---|---|---|
| Primary user | Team performing document work | Engineers embedding document understanding in their software |
| Product surface | Builder, spreadsheet, review queue, runs and versions | API and developer implementation, with Studio for configuration/testing |
| Core reading | Same underlying extraction models described in internal guide | Document parsing, extraction and other document primitives |
| Work after extraction | Configured reconciliation, fixed rules, exception review and downstream handoff | Customer builds/owns the surrounding application and process |
| Change ownership | Process expert can alter fields/rules/review settings within permitted configuration | Customer engineering generally owns application changes |
| Data retention | Documents and run history retained to enable review and audit; deletion and contract-specific retention | Guides describe API deletion within 24 hours; do not transfer this term to Atlas |
| Fully embedded review/custom headless surface | Broader API/SDK and customer-owned review surface is an October roadmap item | Customer can build its own application using primitives; exact supported API behavior should be checked separately |
| Better fit | Multiple documents, recurring checks, meaningful review/sign-off, measurable operational burden | Existing mature process application needing a document-reading component, or a simple extraction-only need |

Sources: [A1], [A2], [A3], [A4], and current legal-commercial corroboration [A7].

## Limitations and contradictions to resolve before a proposal

### Native connectors

**Confirmed overlap:** Google Drive intake, Google Sheets export, Slack notifications; Salesforce egress gated. [A1, A2]

**Do not promise:** current Guide says Box, Microsoft 365, Snowflake, Dropbox, and Attio are not live. However, a separate September 2 Snowflake integration guide explicitly documents native Snowflake Lookup and Export with screenshots, matching options, upsert behavior, and key rotation. A September 22 sales-engineering message also describes Snowflake/Salesforce Lookup sources. These sources conflict. Treat Snowflake availability as **unresolved**, not categorically unavailable or generally available. [A1, A5, A8]

This matters if a Marsh workflow depends on Microsoft applications or a data warehouse. A bespoke integration or webhook handoff is not the same thing as a native connector.

### API surface and embedded operation

The existing guides document file ingestion and egress webhooks. The October 16 **Atlas API Roadmap** describes a broader API/SDK and embedded review as planned. It states that customers will eventually be able to run workflows/agents behind their own application and keep users in their own UI. Its milestones are explicitly proposed targets:

- October 16: internal independent workflow/agent API validation, not customer access.
- October 23: internal integrated prototype target.
- Week of October 26: guided customer demo target, not general access.
- Week of November 2 or shortly after: limited early access for selected design partners, subject to readiness.
- No general-availability date set.

These are roadmap targets as recorded October 16, not delivered milestones or a Marsh timetable. As of this research there is no evidence here establishing that the planned broader surface is available to Marsh. Current supported UI workflows plus scoped ingestion/output remain the safer initial proposal. [A4]

### Security, retention, audit and deployment

Atlas deliberately stores documents and run history. Customer/API contractual terms should not be assumed to cover Atlas. October 15 Deal Desk discussion specifically states that API 24-hour ZDR does not apply to Atlas and proposes an addendum for an existing customer trial. [A1, A2, A7]

The internal guide flags these as items requiring product/legal confirmation: customer-set TTL, specific retention period, throughput/concurrency/SLA numbers, comprehensive customer-facing read/write audit log, VPAT/accessibility, incident notification/DPA terms, and VPC/on-prem deployment. Do not borrow Reducto API deployment or security claims for Atlas. [A2]

The guide describes deletion, org/workflow permissions and encrypted connector credentials, but that is not evidence of Marsh acceptance. Confirm residency, model subprocessors, retention/deletion semantics, client confidentiality obligations and production access controls against the actual selected scope.

### Knowledge and deterministic checking

A guide FAQ describes knowledge bases for reference material and suggested schema improvements, while the internal guide's status section calls knowledge bases in progress. Confirm current behavior rather than making policy-grounding a dependency. [A1, A2]

Determinism applies to configured calculations, comparisons and routing, not to an assertion that AI reading/classification or agent judgment never varies. Extract facts separately, apply explicit policy rules downstream, and retain evidence. For insurance wording, legal interpretation and coverage recommendations remain broker/expert decisions.

### Reliability and integration realism

The guides distinguish hard execution failures from soft failures such as misclassification, confidence drift or unusable output from a new document batch. A successful run does not establish a correct business result. [A1]

An October 16 product-team discussion says intake integration would be a significant lift across four current teams whose inputs had been manually curated; this supports treating realistic intake and output integration as part of evaluation, not assuming a polished demo proves readiness. It is evidence about those deployments, not about Marsh. [A10]

## Product fit gates for each Marsh hypothesis

These are proposed discovery/validation gates, not established customer requirements:

1. **Repeatable unit of work:** name the case (one submission, renewal, policy, or claim), its owner and start/end events. Separate package completeness from document availability.
2. **Checkable facts and rules:** identify facts that can be extracted with citations, deterministic checks, and irreducible judgment. Preserve not-found, ambiguous and not-evaluated outcomes.
3. **Measurable remaining work:** establish actual baseline human time, rework, delay and error categories. Existing automation may already solve the candidate step.
4. **Document difficulty:** obtain representative clean, scanned, amended, incomplete and conflicting packets, including the hardest table structures and versions.
5. **Identity and version control:** agree stable insured/case/policy identifiers, source precedence, endorsements, duplicates, late-arriving replacements and reopened cases.
6. **Human decision ownership:** identify who reviews, what evidence they need, authority to approve, and whether they can use Atlas's UI.
7. **Integration feasibility:** identify actual intake/output systems, APIs, owner, payload and retry/idempotency requirements. No unnamed “integrates with your stack” promise.
8. **Deployment acceptability:** verify retention, access, region, model/vendor handling and contract coverage for the actual client data.
9. **Incremental value:** compare Atlas to Marsh's own applications, AI/automation teams, partner products, and underlying Reducto APIs. Reject a redundant UI or a workflow whose bottleneck is elsewhere.
10. **Acceptance criteria:** agree accuracy by important field, completeness, critical discrepancy recall, false-positive rate, reviewer touch time, escaped errors, cycle time, repeatability, output delivery and cost. Targets require Marsh's baseline and risk tolerance.

**Poor-fit conditions:** low-volume simple extraction; no willing workflow owner; no representative evidence; requirement for autonomous coverage/claim decisions; mandatory hosting/retention incompatible with Atlas; unsupported integration on the critical path; mature existing orchestration/review with no demonstrated shortfall; or nearly every case requiring open-ended human investigation.

## Source ledger

All sources accessed 2026-10-22. Notion pages returned “unverified” native status; they remain primary internal documents, with source conflicts preserved.

| ID | Source and date | What it supports |
|---|---|---|
| A1 | [Guide to Atlas](https://app.notion.com/p/3ab4a78a1c8780a383aaf889fd181b65), last edited 2026-10-21 23:44 UTC | Product walkthrough, roles, nodes, integrations, limitations, review, output semantics, retention. Key quote: “Studio and the API are for engineers building document processing into their own product. Atlas is the application your team uses directly.” |
| A2 | [Internal Guide to Atlas](https://app.notion.com/p/3ab4a78a1c87810db1a5ec9e98ad71a9), last edited 2026-09-06 | Sales positioning, gated access/design-partner status, current-vs-flagged features, contract/deployment limitations. Key quote: “the extraction underneath it runs on the same models they would get from the API.” |
| A3 | [How we talk about Reducto](https://app.notion.com/p/4a84bd3314eb4634a8429207ac9d0b41), body last updated 2026-10-12; page edited 2026-10-21 | Canonical positioning. “Our APIs give developers document understanding capabilities to build into their applications. Atlas brings that intelligence into enterprise document workflows.” |
| A4 | [Atlas API Roadmap](https://app.notion.com/p/3fa4a78a1c87806a8e74d174570203c1), last edited 2026-10-16 | Planned API/SDK, embedded review, agent/business API connections, conditional rollout targets. “These are planned capabilities, not a list of features available today.” |
| A5 | [Reducto Atlas Snowflake Integration Guide](https://app.notion.com/p/3c64a78a1c878045bd12d4c042d6cc45), last edited 2026-09-02 | Native Snowflake Lookup/Export instructions; conflicts with broad guide's connector status. |
| A6 | [Guiding Atlas Product Discovery](https://app.notion.com/p/3e24a78a1c87804185d8e5e2cacedfaf), last edited 2026-09-23 | Research methodology centered on real inputs, checks, output, review and customer acceptance. “Show an acceptable and unacceptable result. What rule distinguishes them, and who decides?” |
| A7 | [Deal Desk retention discussion](https://reductoai.slack.com/archives/C0B8QJ7796D/p1792102293385169), 2026-10-15 | Current corroboration that API ZDR terms do not apply to Atlas; do not generalize proposed customer-specific commercial action. |
| A8 | [Carma workflow design review request](https://reductoai.slack.com/archives/C0B4UNJ96KG/p1790123787183599), 2026-09-22 | Actual sales-engineering description of Lookup sources and unresolved headless/interface requirements; connector counterevidence. |
| A9 | [Review UI product discussion](https://reductoai.slack.com/archives/C0ACHDF616J/p1792616099716119), 2026-10-21 | Ongoing work on review typology and non-extract review interfaces. Does not invalidate documented basic Review nodes. |
| A10 | [Product discussion of intake integration](https://reductoai.slack.com/archives/C0ACHDF616J/p1792196751906439), 2026-10-16 | Intake integration must be tested beyond manually curated demos. |
| A11 | [Atlas Demo Certification](https://docs.google.com/presentation/d/1dgxz5vmRKxF2wR8y0bL4xrLIdR6_WhBoaM5D7IBlFmY/edit), modified 2026-10-08 | Internal enablement requires repeating documents, decision above extraction, named owner and allowable review; rejects unsupported native integration/accuracy/pricing claims. |

## Research coverage and methodology

Searched Drive, Notion and Slack for Atlas, product guidance, roadmap, retention and connector status. Retrieved product guides, positioning, roadmap, discovery guidance, demo certification and Snowflake instructions; investigated conflicting connector evidence. No live Atlas tenant was inspected or workflow executed.

The requested POV skill was absent from installed skill catalogs, but an accessible Drive copy was found and read: [Reducto Account POV SKILL.md](https://drive.google.com/file/d/1kuhyjDRx7NfDl_NTt_K9YnEexNeKrIaB/view), modified 2026-06-10. Its full references and renderer are saved in [methodology](methodology/SKILL.md). Its June Reducto product knowledge is API-centric and older than the Atlas sources above. Its generic ZDR, deployment, price and accuracy claims must not be represented as current Atlas capability or Marsh-specific proof.

Two existing Drive folders named Marsh Atlas and Marsh Atlas _ were inspected; both contained only a .git folder and no account research documents.

