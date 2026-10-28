# Atlas product context for Conduent

As of 2026-10-22. **Verified product facts** below are documented capabilities, not a Conduent validation. **Open gates** require current confirmation from the Atlas team. Use this distinction in demos, proposals and security responses.

## Where Atlas fits

Atlas is the application for the team doing document work: a builder configures steps, reviewers inspect flagged evidence, and an engineer connects intake/output when needed. Studio and Reducto APIs serve engineers embedding document intelligence in their own applications. An API account, signup, or Reducto parsing result does not establish Atlas usage. [Guide to Atlas, updated 2026-10-21](https://app.notion.com/p/3ab4a78a1c8780a383aaf889fd181b65?pvs=204)

| Area | Documented Atlas behavior | Conduent implication |
| --- | --- | --- |
| Document processing | Classify, Split and schema-based Extract; citations and confidence; Edit can fill form fields. | Candidate for heterogeneous packets and auditable field review. Extraction quality remains to be measured on the selected queue. |
| Fixed workflow logic | Formula, Conditional, Aggregate and Lookup nodes; related documents grouped by key. | Normalize identifiers and compare facts using configured rules. Lookup is against another workflow table; do not imply arbitrary live access to CMdS or an ERP. |
| Human review | Holds rows for assigned/manual reviewers; corrections, approve/deny, evidence view; original value and correction history retained. | Staff can approve document data. A review outcome is not automatically a legally authorized benefits, claims or payment decision. |
| Intake | Upload, Google Drive, file-URL ingest endpoint with metadata; attachment email from organization senders. | Use an approved intake adapter for external submissions. Do not promise an unrestricted public email inbox, native fax or native Microsoft 365 connector. |
| Output | CSV, Google Sheets, signed/retried per-row webhooks; Salesforce access on request; Slack notifications. | An engineer must map, authenticate and reconcile writes to the incumbent system. Webhook events can recur after correction: deduplicate/version by row ID. |
| Permissions and provenance | Organization and workflow/folder roles; run version and cell correction history. | Useful evidence traceability. This does not establish a complete regulatory audit log or multi-client isolation design. |
| Agent | Limited release. | Proposed evaluations can use extraction, fixed rules and review without depending on an Agent. |
| Product boundary | Document layer; external systems retain case records, task automation and downstream actions. | Atlas does not replace WAS, BenePath, CMdS, HSP, Life@Work, banking ledgers or Conduent's service operating model. |

Source for this table: [Guide to Atlas, 2026-10-21](https://app.notion.com/p/3ab4a78a1c8780a383aaf889fd181b65?pvs=204). Detailed source snapshots are in `research/internal_sources/`.

## Readiness gates that can reject an Atlas opportunity

The September internal guide describes gated/design-partner access. The October external guide calls standard nodes generally available and Agent limited. **Node availability does not settle account access, production readiness or deployment terms.** Confirm the current commercial release for Conduent.

- **Embedding:** existing file-URL ingestion is documented, but full workflow/Agent SDK and embedded-review interfaces are roadmap work. October 16 roadmap milestones are plans, not shipping commitments. Do not sell a generally available white-label or embedded Atlas service.
- **Hosting:** API on-premises/VPC claims do not establish Atlas hosting options. Internal discussion leaves hybrid/full-VPC suitability unresolved; architecture approval is a gate.
- **Records:** Atlas retains documents/results/history for its application; API deletion assumptions do not carry over. Customer TTL was upcoming in the September guide. Confirm actual retention, deletion, legal-hold and export behavior.
- **Audit and access:** correction provenance is documented; a full customer-visible log of every read/write was not available in the September guide. Confirm SSO, role enforcement, client segregation, audit exports and delegated access against the intended contract.
- **Accessibility:** VPAT was not published in the reviewed internal guide. Government or employee-facing use may be unsuitable until requirements are met; even operator-only use requires checking.
- **Scale and service:** ingest file limit is documented as 100 MB. Throughput, concurrency, latency, support and contractual SLA need explicit confirmation. No Conduent production benchmark exists in the evidence reviewed.
- **Connectors:** Box, Microsoft 365, Snowflake, Dropbox and Attio are listed as not live in the October guide. A connector marketplace entry is not functionality.
- **Data authorization:** identify each client data owner and the required subprocessor/model/hosting approvals. An enterprise-level agreement does not prove permission for every client program.

Sources: Atlas internal guide updated 2026-09-06 and API roadmap updated 2026-10-16, linked in [internal context](research/internal_context.md); external [Guide to Atlas, 2026-10-21](https://app.notion.com/p/3ab4a78a1c8780a383aaf889fd181b65?pvs=204). Earlier limitations are unresolved gates, not claims that later releases could not have addressed them.

## Atlas versus APIs decision

Choose Atlas when operations wants to configure and work the document review process in its own workspace and the extra review surface reduces total effort. Prefer an API evaluation when Conduent requires extraction entirely within its native review UI, embedded client experience, mature platform governance or deployment architecture that Atlas cannot support. Both may be useful to Conduent, but an API win is not an Atlas win.

**October 26 correction:** no Atlas-led entry is established. The ADS hypothesis is more directly an API-component candidate inside Conduent's existing service platform. Atlas requires evidence of a distinct application need and a named team willing to configure, review and run the work in Atlas. Reduced manual review alone is not discriminating evidence: better API extraction can produce that benefit too. A future embedded partnership is a separate decision involving platform engineering, readiness, client rights, support and commercial terms.

