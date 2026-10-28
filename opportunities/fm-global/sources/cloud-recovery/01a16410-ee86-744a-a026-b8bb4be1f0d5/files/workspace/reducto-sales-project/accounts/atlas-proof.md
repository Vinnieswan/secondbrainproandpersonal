# Atlas product and customer-proof checks

Checked 2026-10-26 for the six-account ABM workbook. These are source-backed boundaries for drafting account hypotheses, not product commitments or account-specific performance forecasts.

## Current product

The [customer Guide to Atlas](https://app.notion.com/p/3ab4a78a1c8780a383aaf889fd181b65), edited 2026-10-21 and re-read for this update, describes Atlas as the application used by document-work teams: builder, spreadsheet, and review queue. Studio and the API serve engineers embedding document processing in their own applications.

Supported patterns include classification, packet splitting, schema extraction with citations and confidence, grouping, fixed rules, workflow-table lookup, exception review, correction, and export. Human overrides retain the original extracted value, author, and timestamp; reruns preserve overrides. Runs retain workflow versions. Confidence thresholds need calibration against real documents rather than being treated as guarantees.

- Intake: upload, Google Drive, organization-sender workflow email with attachments, or file-URL ingest with bearer token. The guide states a 100 MB API ingest cap. External client/broker emails need an FM/customer-controlled intake handoff; do not promise unrestricted direct email intake.
- Outputs: CSV, Google Sheets, signed webhooks; Slack notifications. Webhook consumers must handle repeat row events and approval state before downstream action.
- Salesforce access is gated on request. Box, Microsoft 365, Snowflake, Dropbox, and Attio appear in the marketplace but are explicitly not live in this guide.
- Agent node is limited release. Do not require it for the proposed first workflow when fixed extraction/rules/review suffice.
- Atlas stores documents and run history for review. Specific retention periods may be contractual. API deletion/ZDR claims do not establish Atlas retention behavior.
- Atlas is not the system of record, a general task automation system, or a replacement for expert judgment. Webhooks hand off downstream actions.

The [internal guide](https://app.notion.com/p/3ab4a78a1c87810db1a5ec9e98ad71a9), last-edited metadata 2026-09-06, was also re-read. Where older context suggested Microsoft 365/Snowflake availability, use the explicit current customer-guide limitation above.

The [Atlas API Roadmap](https://app.notion.com/p/3fa4a78a1c87806a8e74d174570203c1), edited 2026-10-16, makes broad API/SDK access, review embedded in a customer's app, live reference APIs, and interruption-safe workflow behavior planned partner capabilities. Guided demos targeted week of October 26 and limited design-partner access week of November 2 or later are targets, not delivered features. No general-availability date is set. Basic file-URL ingest in the current app must not be conflated with this planned platform API.

Open product gates: confirm Atlas-specific PHI/BAA scope, tax-data consent obligations, deployment/residency, retention/deletion controls, security review, pricing, and integration coverage required by each account. Public API/private deployment proof does not resolve these automatically.

## Customer proof suitable for workbook notes

| Evidence | Accurate use in an account plan | Boundary |
| --- | --- | --- |
| [Elysian case study](https://reducto.ai/blog/reducto-elysian-case-study), 2025-09-04 | Elysian builds commercial claims handling and intelligence on Reducto document processing and source grounding. Its claims audit approach reports up to 16x faster audits than traditional methods. Relevant to FM and Marsh complex claims evidence. | The outcome belongs to Elysian's broader system. It is not an Atlas deployment, an FM/Marsh baseline, or promised savings. |
| [Anterior case study](https://reducto.ai/blog/anterior-case-study), 2025-06-05 | Anterior uses Reducto for clinical-document ingestion, layout preservation, and sentence-level source citations in clinician-facing workflows. Relevant to Elevance and healthcare work at Conduent. | The 99.24% side-by-side accuracy figure belongs to Anterior's patient/payer workflow test. Do not relabel it standalone extraction accuracy or Atlas accuracy. No proof of Atlas authorization for PHI. |
| [Scale AI case study](https://reducto.ai/blog/scale-ai-reducto-case-study), 2025-12-15 | Scale's Donovan Public Sector team primarily uses the Parse endpoint to turn complex government documents into structured chunks, replacing one-off homemade parsing work. | Its described air-gapped/on-prem deployment is API/Parse proof, not evidence of Atlas air-gap, FedRAMP, or an agency contract authorization. |
| [Reducto customer page](https://reducto.ai/customers), undated, checked 2026-10-26 | Pedestal AI describes handwritten purchase orders, scanned faxes, and long files; useful adjacent proof of difficult document reading for logistics. | Quote reports 70% to 95–96% accuracy in its context. It is not a DHL POD/invoice benchmark or Atlas result. Prefer the actual DHL POC as evidence if available. |
| [LEA case study](https://reducto.ai/blog/lea-reducto-case-study), 2025-11-11 (verified by H&R Block research agent) | Adjacent financial-document parsing/extraction customer example for H&R Block. | Not a tax-preparation or Atlas result. The H&R Block packet evaluation is the stronger proposed proof. |

Search did not establish a detailed public Dono case study or an Atlas-specific tax preparation case. A Basis logo on the customer page is insufficient evidence of a particular workflow or outcome. Do not invent either.

## Recommended common proof wording

“Reducto's document-processing customers show relevant input-reading and citation capabilities. Atlas adds configured checks and human review. Validate the complete workflow on the account's own messy documents and measure total handling effort, correction effort, critical misses, and downstream readiness.”

The strongest account evidence is often the account's own technical evaluation. Keep API evaluation, Atlas evaluation, production use, and a qualified opportunity separate in status fields.
