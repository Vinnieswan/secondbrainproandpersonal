# Atlas product and Conduent internal account context

Research cut: 2026-10-22. Internal account planning material; not a customer-facing representation or product commitment. Source snapshots accompany this memo in `internal_sources/`.

## Conclusions

**Verified internal context:** Atlas is the business team's document-workflow application above Reducto's parsing/extraction/split/classify models. Its strongest incremental value is cross-document reconciliation, deterministic checks, source-cited human review, and controlled export. The current UI supports a focused operations pilot. The broader workflow/agent SDK and customer-built review APIs remain a planned design-partner motion in the October 16 roadmap; do not position them as generally available. [I1–I3]

**Verified account context:** Vinnie Vaswani owns the conduent.com account. A Technical Architect, recorded as Gopal V, signed up for Reducto on October 29, 2025. One visible outbound dinner invitation went from Mohammed Husein to Ranjita Bhowal on June 25, 2026. Neither event establishes an Atlas evaluation, business sponsor, purchase intention, or production deployment. No Conduent opportunity, account/company note, or exact-company meeting was returned in the searches described below. [I5–I7]

**Material account hygiene issue:** A company record labeled Conduent at stratacare.com has meetings and an evaluation, but its associated account is explicitly MedRisk. The account note says StrataCare is MedRisk's bill-review unit and carries a Closed Lost MedRisk–Land opportunity. Do not roll these relationships, evaluations, pages parsed, or pricing discussions into the Conduent account. This is direct internal evidence to reconcile with public divestiture research. [I8]

**Competing starting hypotheses already exist:** the October 15 ABM plan favors US government eligibility/enrollment document checking; the October 12 ranking favors a complementary digital-mailroom component/client pilot, rating Atlas conditional because Conduent already sells document automation. Treat both as prior hypotheses, not customer discovery. [I9–I10]

## What Atlas supports and why it differs from the APIs

The current customer guide, last edited October 21, describes:

- Builder: classify and split packets; schema-defined extraction; fixed formulas and conditional routing; aggregate by case key; lookup against another workflow table; review; export.
- Spreadsheet: cited values with confidence, editing, sorting, filtering and CSV download. Manual overrides retain the original AI value and confidence, editor and timestamp, and survive re-runs.
- Review: workflow/folder-specific reviewer roles; unassigned/assigned/approved/denied states; round-robin, conditional or manual assignment; gates based on confidence or checks.
- Runs: row-level failures, version-stamped run history, snapshots and restoring earlier workflow versions.
- Intake: upload, attachments to a workflow email address, Google Drive, or file-URL ingest endpoint with bearer authentication and metadata.
- Output: Google Sheets, signed webhooks, CSV. Slack notifications for run/review/failure status.
- Agent: limited release, scoped judgment over documents and fields with context. Do not use it to repair weak extraction. [I1]

Intended users: the team already doing the document work. A business builder defines types/fields/rules/routes; a reviewer checks exceptions and evidence; an optional engineer connects intake/results. Operations leaders can change schemas and review gates without a software deployment. [I1–I2]

The same extraction models underpin Atlas and the API. Studio/APIs are for engineers embedding document processing inside their own product. Atlas adds the application layer: orchestration, cross-document aggregation/checks, spreadsheet, reviewer queue and export. It does not independently establish better extraction accuracy than the underlying APIs. [I1–I2,I4]

Atlas does not replace a system of record, own all task automation, or remove professional judgment. Case data remains in its current system; webhooks hand off to downstream tools. Steps that do not touch documents remain elsewhere. No-code configuration still requires integration design and process ownership. [I1]

## Product boundaries that change the Conduent motion

| Requirement | Current source evidence | Account implication |
| --- | --- | --- |
| Access | September 6 internal guide says organization access is gated and design-partner phase; October 21 guide says most nodes generally available, Agent limited release. | Confirm enabled account access and exact feature flags; node availability does not prove unrestricted product access. |
| Embedded workflow/agent API and SDK | October 16 roadmap says first API partner release is planned; internal prototype targeted October 23, demos week October 26, limited early access week November 2 or shortly after, subject to readiness; no GA date. | Scope as design partnership if Conduent insists users remain in its application. These dates are roadmap targets, not achieved milestones. |
| Existing ingest API | Current guide explicitly supports submitting file URLs and metadata; 200 means accepted, not completed. API ingest caps at 100 MB. | Avoid false claim that Atlas has no API today; distinguish current ingest/webhooks from proposed full embedded APIs. |
| Connectors | Drive intake, Sheets export, Slack notifications live. Salesforce egress available on request. Box, Microsoft 365, Snowflake, Dropbox and Attio appear but are not live. | Do not promise native SharePoint/M365 or Snowflake integration. Custom handoff needs engineering and scoped endpoints. |
| Email | Attachments required; sender must belong to the organization. | Direct citizen/provider/client email intake cannot be assumed; use Conduent-controlled upstream ingestion or validate approved access design. |
| Review in Conduent UI | Planned API review coverage must be validated before partner use. | Current UI pilot is more concrete; embedded review is a readiness gate. |
| Retention | Atlas stores documents/history for audit/review. Guide contrasts API deletion within 24 hours. Customer can delete records/workflows and negotiate retention; September guide says customer-set expiry upcoming. | Qualify client contractual retention, deletion, agency approval and storage permissions specifically for Atlas. API privacy terms cannot be copied over. |
| Permissions | Organization Owner/Admin/Member; workflow/folder Owner/Editor/Reviewer/Viewer; folder grants cascade. | Useful roles are documented; client-by-client tenancy/isolation and administration still need technical validation. |
| Audit | Cited extraction, overrides and run-version history documented. September internal guide says no self-service audit log of every read/write; employee access is logged. | Do not conflate provenance/change history with a complete client-access audit. |
| Hosting | Internal guide says on-prem/in-VPC is a separate conversation from API deployment. September 23 Slack says no hybrid VPC and steer away from full VPC; October 20 customer-call note still questions hybrid availability. | Cloud approval can reject a pilot; do not borrow underlying API's hybrid/on-prem options. Current exceptions/readiness require product/security confirmation. |
| Accessibility | September internal guide says VPAT/accessibility conformance not published. | Government-facing/user-facing review may impose requirements not yet verified. |
| Throughput/SLA | Internal guide explicitly says obtain current throughput, concurrency and SLA limits before committing. | No volume, latency, availability or peak-load promise is supported here. Benchmark representative volume and tail latency. |
| Delivery semantics | Signed webhooks retry; a row may arrive twice, e.g. warning then corrected result. Guide says key on row_id and newest payload. | Define idempotency, update/version ordering and safe downstream writes before processing irreversible transactions. |
| Document checks | Automatic blurry/expired/duplicate-document flagging not built in per September internal guide; expiry comparison can be configured. | Do not sell fraud detection, duplicate detection or automated eligibility judgment as prebuilt functions. |
| Security certifications | These sources do not establish Atlas-specific FedRAMP, StateRAMP, BAA/PHI approval, agency authorization, residency, SSO or tenant-isolation coverage. | Ask for authoritative Atlas security/deployment evidence; absence in this memo does not establish absence in product. |

Sources: [I1–I3,I11]. The newer guide calls knowledge bases usable for schema suggestions while the older internal guide calls them in progress. Validate the exact supported knowledge-base use before a demonstration. It is not evidence for unrestricted policy agents.

## Existing relationship and opportunity evidence

| Person or record | Verified observation | Meaning and limit |
| --- | --- | --- |
| Vinnie Vaswani | Main account's owner membership resolves to Vinnie. July 31 Slack conversation agrees to transfer Conduent and TransUnion from Mohammed to Vinnie. | Internal account owner; no inference of a buyer relationship. |
| Gopal V | CRM person says Technical Architect; email gopal.venkateshmurthy@conduent.com; signup role Product & Platform Engineers; user signup October 29, 2025. | A real prior Reducto registration to investigate. Current title/employment, actual product used, document type and results are unverified. Do not expand the displayed name beyond source. |
| Ranjita Bhowal | Visible June 25, 2026 email addressed to ranjita.bhowal@conduent.com invited her to an executive dinner at Per Se; requested RSVP by July 6. | Prior outbound only. No reply/attendance/meeting or role verified. Use internal contact for context, not as proven champion. |
| Main Conduent account | Domain conduent.com; HOT tier, one user; no opportunity attribute returned. | CRM segmentation is not buying intent or qualified stage. Missing plan/contract fields are not proof of noncustomer status. |
| Company record | 51 linked people; strongest connection labeled Very weak; last interaction June 25. | Enriched contact count is not relationship depth. |
| StrataCare company record | Misleading company name Conduent; domain stratacare.com; associated MedRisk account, Closed Lost MedRisk–Land, March pricing/evaluation emails with MedRisk people. | Exclude from Conduent history. Preserve as account-hygiene issue rather than mutating CRM in this research task. |

Suggested internal sequence: Vinnie asks Mohammed for invitation context and any off-system response; Vinnie/SE inspect Gopal's original signup and establish which current business/platform team he represents; reconcile any missing notes before asserting the account is cold. No outreach was sent.

## Existing ABM plans and stakeholder candidates

**October 15 account-plan workbook:** Conduent tab titled “Conduent — US government operations — ATLAS ABM ACCOUNT PLAN,” Vinnie owner. Proposed documents: applications, identity/income proofs, renewals and case records; human review before agency decision. It mentions AI Experience Center and Microsoft payment-fraud examples. Most hypothesis, prioritized-use-case, contact and messaging fields are blank. Its broad Medicaid description must be reconciled with current portfolio/divestiture evidence; the workbook is not authoritative evidence of current business ownership. [I9]

**October 12 account-fit ranking:** Conduent rank 51, lead “Partner,” API fit 4/5, Atlas fit 3/5, relationship “Prospect.” Proposed workflow: improve difficult-document extraction inside existing digital-mailroom delivery. Buyer to validate: automated-document-solutions/technology partnerships. Main caveat: incumbent scanning/indexing/routing and automation; prove an accuracy or unit-cost gap. These are qualitative internal judgments, not customer statements or a win probability. [I10]

**October 20 enriched contacts:** Apollo-derived rows list Chase Ransburgh, Director – Government Services, Austin; and Kelley Carson, Vice President, Government Health Services, Austin. Listed LinkedIn URLs are http://www.linkedin.com/in/chase-ransburgh and http://www.linkedin.com/in/kelley-carson-b759ba9. The sheet labels emails verified, but this verifies neither current role nor suitability. In particular re-check Government Health Services after divestitures before adding Kelley as a current Conduent target. [I12]

## Search coverage and limits

All searches were read-only on October 22, 2026.

- Google Drive: “Atlas” (30 results) and “Conduent” (6 results). Fetched ABM account plan, fit-ranking workbook, enriched contact sheet and Conduent folder. Folder contained only a .git folder at that time. Selected Atlas guides from Notion were primary product evidence.
- Notion: “Atlas” (30 results), “Conduent” (20 results, mostly broad/non-account-specific), “Atlas security” (10). Fetched customer/internal guides, API roadmap, Agent Platform index and Atlas Current Deals. No dedicated Conduent evaluation was identified; this is not an exhaustive workspace search.
- Slack: “Conduent” returned 9 results, principally ownership and enrichment plus signup bot metadata; Gopal email token returned signup event. “Atlas VPC” returned deployment discussions. Several bot results omitted message body, so only independently corroborated identity data is used.
- Gmail: “conduent” returned no emails in the connected user's mailbox. Attio revealed a colleague's outbound invitation; Gmail absence is not company-wide absence.
- Attio: exact company search found conduent.com plus mislabeled stratacare.com; fetched associated accounts, main signup contact/user and account-owner membership. Search of opportunities for “Conduent” returned none. Main account and main company note searches returned none. Meeting search for exact main company, January 1, 2025–October 23, 2026, returned no past or future meetings. Metadata email search conduent.com returned one email; full invitation read. StrataCare domain search returned six MedRisk-related emails, excluded.
- Gong entity search failed with “This feature is not enabled for your account.” No Gong content was reviewed.
- No production usage log, contract, support queue, full sales engagement history or account billing was available in the retrieved evidence. Searches do not establish absence of off-platform conversations or unindexed content.

## Next evidence to acquire

1. Revalidate Gopal's current team, original trial purpose and outcome; ask Vinnie/Mohammed about missing conversations and dinner response.
2. Confirm current API/SDK/review roadmap readiness with product before proposing an embedded partnership.
3. Obtain Atlas-specific deployment/retention/accessibility/security evidence against the selected Conduent client program's requirements.
4. Identify one process where Conduent operators can use Atlas review and control a written checklist; quantify current exception burden before selecting it over an API component.
5. Establish whether the budget is Conduent internal technology, a service-line P&L, a named client contract/change order, or product partnership. Validate contract economics, client approval and who retains efficiency gains.
6. Publicly reverify names and post-divestiture business ownership before personalized outreach or gifting.

## Source register

- **I1** [Guide to Atlas](https://app.notion.com/p/3ab4a78a1c8780a383aaf889fd181b65?pvs=204), last edited 2026-10-21 23:44 UTC. Current customer guide; supports product surfaces, controls and current connector scope. Snapshot: `internal_sources/atlas_guide_2026-10-21.md`.
- **I2** [[Internal] Guide to Atlas](https://app.notion.com/p/3ab4a78a1c87810db1a5ec9e98ad71a9?pvs=204), last edited 2026-09-06. Internal sales/SE boundaries and escalation topics. Snapshot: `internal_sources/atlas_internal_guide_2026-09-06.md`.
- **I3** [Atlas API Roadmap](https://app.notion.com/p/3fa4a78a1c87806a8e74d174570203c1?pvs=204), last edited 2026-10-16. Targets explicitly marked planned/not available today. Snapshot: `internal_sources/atlas_api_roadmap_2026-10-16.md`.
- **I4** [Atlas Current Deals](https://app.notion.com/p/3db4a78a1c8780e3b2c0dca280a6d4f4?pvs=204), last edited 2026-09-14. Secondary internal synthesis; product layering and conditional API-vs-Atlas motion. Not Conduent deal evidence.
- **I5** [Conduent account in Attio](https://app.attio.com/reducto/custom/accounts/record/82957f8d-6d38-4ca5-a2bd-98a1cc492266), retrieved 2026-10-22; account ID ac_cLsgDBpcKR7. Associated company ID 747bb2ec-3ab3-40d0-86c2-d726fe2a57de. Contact ID d84ee721-7541-4698-84b1-0a732f8807fd; signup user ID 5b8ca65b-b73a-4e40-bdf9-3690decffccb. Account URL also appears in ranking workbook.
- **I6** [July 31 ownership transfer Slack thread](https://reductoai.slack.com/archives/C0BMCE3FRDF/p1785543683205659), 2026-07-31; Mohammed proposes transfer, Vinnie agrees and David accepts.
- **I7** Attio email “private executive dinner per se,” sent 2026-06-25 22:44 UTC; email ID 054d2fed-7aa2-4d06-a309-901b1fb522ba, mailbox ID 953df586-7d42-438b-9235-9472c58f3f65. Source accessed through Attio email tools linked to [account](https://app.attio.com/reducto/custom/accounts/record/82957f8d-6d38-4ca5-a2bd-98a1cc492266); tool did not supply a direct email URL. Invitation event URL https://luma.com/reductoai-4bnn is context, not evidence of attendance.
- **I8** MedRisk account record a4e84978-f40a-4ef0-a7e9-f27eeb40a654 and associated company 8e103592-9f2d-4b17-bf37-ebdbbf2be58d, domain stratacare.com, retrieved 2026-10-22. Original-source-detail note dated 2026-10-07 explicitly corrects entity and identifies Closed Lost MedRisk–Land. Source text saved in `internal_sources/account_evidence_2026-10-22.txt`.
- **I9** [Vinnie Vaswani Atlas ABM Account Plans](https://docs.google.com/spreadsheets/d/1vfH1p4CEfycSURfXM9ISRRX7W1B-a5tAcdfC0oqKqgA/edit), modified 2026-10-15, Conduent tab. Hypothesis and prior account-plan intent only.
- **I10** [Vinnie Vaswani Account Fit Ranking API and Atlas October 2026](https://docs.google.com/spreadsheets/d/1ikB5s_bp8m9LDO_mqwQ8gH8h0QZU930JH8s7soqu36Y/edit), modified 2026-10-12. Conduent row rank 51; public offering basis, partner motion and competitive-overlap caution.
- **I11** [September 23 Atlas deployment reply](https://reductoai.slack.com/archives/C0B4UNJ96KG/p1790177450322729?thread_ts=1790177365.950709&cid=C0B4UNJ96KG), 2026-09-23; tentative “no to hybrid” and steer away full VPC. [October 20 LeaderBank call note](https://reductoai.slack.com/archives/C0BHV7N3A1L/p1792525410969199), 2026-10-20; still asks whether Atlas supports hybrid VPC and needs review API. These are limitations/readiness signals, not a definitive security architecture spec.
- **I12** [reducto_atlas_contacts_enriched](https://docs.google.com/spreadsheets/d/1kxE_SScxysSaOSME7SpVv2rqdRHYbKSbdj4z4HczpeE/edit), modified 2026-10-20. Apollo-derived candidate contacts, not primary verified employment.

