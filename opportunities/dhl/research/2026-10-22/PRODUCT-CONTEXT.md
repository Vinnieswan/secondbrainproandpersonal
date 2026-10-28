# Atlas product context and boundaries

As of 22 October 2026. Internal working interpretation from [sources](SOURCES.md), not a supported-feature contract. No standalone authoritative Atlas product specification was recovered from the Drive search. Human engineering updates and concrete internal workflow examples are stronger evidence than generated sales answers.

## What Atlas adds

Reducto's APIs supply composable document capabilities, including parsing structure, splitting and schema-based extraction with citations. An application team can integrate them into its own intake, business rules, review and systems. Public accuracy/speed language is marketing, not a DHL result. [A09]

Atlas assembles document processing, record grouping, reference lookups, deterministic calculations/conditions, document-agent work, human review and downstream delivery into an operated workflow. An internal September implementation combines those steps; it includes fixture reference data rather than proving every production integration. [A01] Vinnie's Oct 21 DHL email describes intake/tracking, source-linked workflow records and export, while explicitly reserving Atlas for a separate assessment. [N03]

**Intended users — inference:** process/automation builders and operations teams that want to configure document workflows without building every component themselves. Business reviewers consume evidence and exceptions; technical teams still own integrations, access, deployment and support. Atlas is not established here as something every frontline employee can safely configure unaided. In DHL, Alexandre is the proposed builder and configurability evaluator; the receiving/document team would be the reviewer audience, once named. [N08]

| Need | API route | Potential Atlas addition | What must be checked for DHL |
|---|---|---|---|
| Read hard scans and tables | Parse/extract/split in DHL's application | Same document capabilities embedded in workflow | Quality on permissioned DHL samples; schema/endpoint/model version |
| Match related files and reference data | DHL builds grouping/lookup logic | Workflow grouping, lookups and rule steps | Identity keys, duplicate handling, authoritative WMS/rate data access |
| Exceptions and review | DHL uses existing UI/workflow | Configured review and approval with source context | Reviewer roles, blocking semantics, correction audit and data retention |
| Deliver outputs | DHL integrates API responses | Webhook/output steps and connector functions | Exact destination, authentication, acknowledgement, retries and ownership |
| Per-customer configuration | DHL manages schemas/config | Reusable workflow configuration | Alexandre's independent configuration test and regression controls |
| Storage/reporting | Customer retains system of record | Workflow records and operational visibility | Retention/export/deletion, search scope, audit needs; enterprise archive and BI stay explicitly scoped |

## Capabilities we can discuss, with appropriate evidence

- **Demonstrated internally:** classification, extraction, transformation, grouped cases/reference lookups, exception explanation, review and webhooks in a concrete workflow. [A01]
- **Conditional review:** a conditional step gates whether review runs; reviewer-assignment conditions are distinct. Configure and test the branch explicitly. [A04]
- **Programmatic workflow authoring:** Oct 16 MVP supports a substantial subset. Oct 20 engineering examples add agent nodes and connector functions. These later examples supersede an absolute statement that those functions do not exist, but do not establish general supported release or readiness for DHL. [A05–A07]
- **Operational records:** seller describes source files, split/grouped cases, metadata and processing/manual-change traceability. These need a product demonstration and precise retention contract before commitment. Neither “no storage at all” nor “complete enterprise DMS” is a defensible blanket claim. [N03, A02]

## Material limitations and validation gates

1. **Current test is API-only.** N03 says so explicitly. Adding Atlas interfaces, agent behavior or retention changes is separate discovery/scope agreement. An API pass proves neither Atlas usability nor orchestration ROI.
2. **Data lives on Reducto during Atlas execution/UI use under the dated product stance.** Do not transfer an API zero-retention description into an Atlas promise. Configurable TTL and stored-run export/import were described; validate current region, all data categories, deletion, subprocessors and logs with product/security for DHL. Hybrid VPC with all data staying customer-side was not supported; full VPC was exceptional consideration. [A02]
3. **Connector readiness varies by path.** Oct 20 connector rework says continuous watch and user-scoped connectors were still being restored in the new system. Do not promise continuous intake for a particular source without testing it. The Taiwan XML/ZIP/SFTP design requires an adapter/readiness check; native SFTP is not established. [A07, N02]
4. **Email body is a specific intake edge case.** Sep 24 team discussion distinguishes forwarded attachments from `.eml` body handling. Reconfirm current behavior rather than promising that forwarding an email automatically preserves all body/attachment relationships. [A03]
5. **Confidence and completeness must be measured.** Citation availability does not prove every source line was extracted. A confidence score does not by itself prove the error detector catches bad splits. Agree review rules from empirical results. [N08]
6. **SDK/headless maturity is moving.** Oct 15 discussion frames SDK handoff as unfinished/staging/design partnership; Oct 20 examples show progress. Product must confirm the supported version, authoring API, review interaction and maintenance boundary. No fixed release promise is made here. [A05–A07]
7. **Spreadsheet citation parity is unresolved in evidence reviewed.** Sam reports differing Studio/Atlas quality Oct 21. The proposed feature-flag cause comes from a bot and was not job-verified. Retest for RFQ work. [A08]
8. **Editing and generated decks are separate bets.** Sep 29 product replies describe broader editing as forthcoming. The account's immediate scope is extraction. Do not promise polished PowerPoint production, a general search platform, BI dashboards, native WMS/CW1 integration or autonomous customs decisions. Existing tools can own those responsibilities. [A10]

## Competitive test

The comparison is **DHL's existing automation plus Reducto APIs** versus **DHL's existing systems plus Atlas**, not merely Atlas versus manual work. Measure remaining build/configuration effort, exception workload, controls, integration reliability and cost. If the existing CoE stack already does those well, Atlas may be unnecessary even when the APIs win.

Product questions for Ryan/Atlas team: supported customer surface today; exact connector/intake status; tenant/customer separation; regional hosting/TTL across documents, records and logs; role-based review and correction history; grouping idempotency; webhook retry/export guarantees; supported authoring SDK/API; pricing including agents/review and operational support. These are proposed internal questions, not messages sent.
