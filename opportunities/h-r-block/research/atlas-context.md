# Atlas product context for H&R Block

As of 2026-10-22. Internal account research. Product capability statements below reflect documentation, not a production acceptance test for this account.

## Positioning and users

**Verified internal positioning:** Reducto APIs provide document understanding inside a developer's application. Atlas adds the configured business process: classification, extraction, cross-document checks, deterministic rules, exception routing, human review, and export. It uses the same underlying extraction models; a claim that Atlas inherently reads a W-2 more accurately than the Reducto API would be wrong. Builders are process leads, reviewers check exceptions against source evidence, and engineers connect intake/output to existing systems. [A1, A2, A5]

Atlas is most differentiated when a team needs recurring multi-document checks and reviewer sign-off, and would otherwise build and maintain that surrounding workflow. A narrow extraction benchmark, existing polished review UI, or a customer insistence on full control may favor the underlying API. Atlas is not a tax engine, tax-advice service, filing system, system of record, or general customer-chasing tool. The H&R Block hypotheses must stop at a reviewed factual handoff. [A1, A2]

## Documented current capabilities

| Capability | Documented status | H&R Block implication |
| --- | --- | --- |
| Visual builder, spreadsheet, review queue, run/version history | Supported current UI | Could support a bounded operations team; do not assume thousands of tax professionals will adopt a second UI |
| Classify, Split, Extract | Current guide says generally available | Identify types, separate packets, extract facts with citations/confidence; measure each on representative tax documents |
| Formula, Conditional, Aggregate | Generally available in current guide | Explicit period/entity/amount checks; group by an authoritative case ID rather than a guessed name |
| Lookup | Matches another workflow's table | Reference-data matching is supported; arbitrary live tax-software/database lookup is not implied |
| Review and overrides | Current; approvals/denials, assignments, cited evidence, preserved edits | Evidence for human decisions, with original model output retained beneath corrections |
| Upload/email/Google Drive/API intake | Documented | Existing API intake is distinct from the new broader workflow API/SDK; confirm exact contract and enabled access |
| Google Sheets, CSV, signed row-completed webhooks | Documented | H&R Block adapter must own downstream ingestion and deduplication; events can repeat after corrections |
| Salesforce | Available on request, gated | Not relevant unless the actual downstream account system is confirmed |
| Agent node | Limited release in Oct 21 guide | Not a dependency for the initial proposal; do not delegate tax judgments to it |
| Knowledge bases | Oct 21 guide describes references suggesting schema improvements | Older Sep 6 guide calls them in progress. Current availability should be validated in the intended tenant; this is not proof of production tax-policy reasoning |
| Broader Atlas API/SDK and embedded review | Roadmap/design-partner scope | Essential distinction for this account's preference to stay in its own application |

Sources: [A1, last edited 2026-09-06]; [A2, last edited 2026-10-21]; [A3, last edited 2026-10-16]. The newer guide supports the current UI description; it does not establish availability of every API roadmap item.

## Limitations that matter to the sale

- **Access and maturity:** the internal guide describes gated organizations and a design-partner phase. Validate access and a concrete workflow before promising a trial. [A1]
- **Integrations:** Sep 6 guidance says Box, Microsoft 365, Snowflake, Dropbox and Attio marketplace entries were not scoped. Oct 20 engineering messages show a new connector system under development, with watch/continuous intake and user-scoped connectors still being restored. Neither is proof that a native H&R Block/MyBlock/tax-software integration exists. Plan a scoped API/webhook adapter. [A1, A7]
- **Retention is different:** Atlas deliberately stores documents and run history. Do not inherit the API's 24-hour deletion language, zero-retention claims, or on-prem/VPC terms. A negotiated retention period and tested deletion behavior are account-specific work. [A1, A2]
- **Audit detail:** cell overrides and workflow versions are documented. Sep 6 guide explicitly says a complete self-service log of every read/write is not available; current comprehensive audit coverage remains to be confirmed. [A1, A2]
- **Automatic quality checks:** blurry-image, expired-document and duplicate flags are not packaged features in the internal guide. Date or duplicate rules may be configured, but must be specified and tested. Missing-document detection needs an external expected-document list; it cannot prove that an unseen document does not exist. [A1; latter sentence is analytical boundary]
- **Scale and service commitments:** no H&R Block throughput, peak concurrency, latency, SLA, retention TTL, or accessibility commitment has been verified. The guide directs sellers to confirm these rather than quote numbers. [A1]
- **Model confidence is not business correctness:** score thresholds need empirical calibration. Holdouts, critical-field errors, false-ready cases, and reviewer workload matter more than a demo's average accuracy. [Recommended evaluation practice]
- **Tax boundaries:** extracting a notice's printed date or a W-2 box value is document processing. Deciding legal response deadlines, deductions, tax treatment, reconciliation policy, or filing readiness requires H&R Block's approved rules and authorized people. [Proposed scope boundary]

## API roadmap and what not to promise

The Oct 16 roadmap targeted an internal combined prototype by Oct 23, guided customer demos in the week of Oct 26, and limited selected-partner access in the week of Nov 2 or later, subject to readiness. It explicitly gives no general-availability date. These are internal targets, not delivery commitments. [A3]

Oct 16 human engineering updates describe an internal Workflows-as-Code/Atlas API MVP with review but missing lookup/export connectors and the agent node. Oct 20 updates describe connector development; those updates show progress without proving general customer readiness. [A6, A7]

For H&R Block, validate three possible routes: (1) current Atlas UI for a willing, small operations cohort; (2) a configured Atlas workflow using documented API intake and webhook output, with all human review remaining in H&R Block's application; or (3) a specifically approved design partnership if they need the broader SDK, programmatic configuration or Atlas-managed review embedded in their UI. Route 2 is a question to confirm with product, not a claim that existing review state synchronizes automatically. If they only need better extraction, use the direct APIs. An Atlas-branded demo is not evidence that the required production deployment exists.

**Case completion is an integration requirement:** row-completed events, including corrected/repeated events, are not automatically proof a full packet is ready. Establish an expected manifest or explicit submission-complete signal, hold missing/failed inputs, use case and version identifiers, and specify idempotency and late-correction behavior. If H&R Block reviews outside Atlas, its application owns approval status; do not label an Atlas extraction event as professional approval.

The marketing launch/rebrand tracker has a January 2027 target window, but its body calls timing inferred/exact-date TBD despite a 'Confirmed' property. Do not use that entry as a product launch promise or a customer reason to buy. [A8]

## Source register

- **A1:** [Internal Guide to Atlas](https://app.notion.com/p/3ab4a78a1c87810db1a5ec9e98ad71a9), last edited 2026-09-06; full local snapshot retained.
- **A2:** [Guide to Atlas](https://app.notion.com/p/3ab4a78a1c8780a383aaf889fd181b65), last edited 2026-10-21; full local snapshot retained.
- **A3:** [Atlas API Roadmap](https://app.notion.com/p/3fa4a78a1c87806a8e74d174570203c1), last edited 2026-10-16; full local snapshot retained.
- **A4:** [Guiding Atlas Product Discovery](https://app.notion.com/p/3e24a78a1c87804185d8e5e2cacedfaf), last edited 2026-09-23. Concrete task, acceptance criteria, exceptions and reviewer decisions should drive discovery.
- **A5:** [How we talk about Reducto](https://app.notion.com/p/4a84bd3314eb4634a8429207ac9d0b41), v3 dated 2026-10-12; last edited 2026-10-21. Current positioning supersedes generic API-only assumptions from the POV skill's reference file.
- **A6:** [Atlas engineering roadmap update](https://reductoai.slack.com/archives/C0A70783Y1X/p1792170048793259), 2026-10-16, Alex Zhu. Internal MVP and remaining work, not a customer release.
- **A7:** [Connector engineering update](https://reductoai.slack.com/archives/C0B49U3NQD6/p1792477840898219), 2026-10-20, Abhi Arya. Research notes deliberately omit credentials contained in the source.
- **A8:** [Atlas launch and rebrand tracker](https://app.notion.com/p/3fe4a78a1c8781749be1ccbd273fe968), last edited 2026-10-21. Inconsistent timing confidence, not a release authority.

All sources retrieved 2026-10-22. No customer data was uploaded and no Atlas workflow was run for this research.
