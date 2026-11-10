# ZeOmega Opportunity Memory

**Last refreshed:** September 2, 2026 (America/New_York)  
**Current phase:** Technical POC / pre-commercial validation  
**Next meeting:** Thursday, September 3, 2026, **2:00–2:30 PM ET** ([calendar event](https://www.google.com/calendar/event?eid=NGo4MXJ0NHVlOGgzdHBqYm90aDNjOGFqbXEgdmlubmllQHJlZHVjdG8uYWk))  
**Tentative customer milestone:** Internal ZeOmega demo on September 4; may slip to September 7–9  
**Opportunity health:** Technically promising and re-accelerating, but not yet commercially qualified  
**CRM reality:** Attio has the deal at **Freemium / $0 / Pipeline**, with no active trial; internal Slack shorthand has called it a **$50K** opportunity. Treat the latter as an unvalidated working estimate, not committed value.

## Executive readout

ZeOmega is testing Reducto as the document-intelligence layer for a new FHIR-native workflow in its Jiva healthcare platform. The target flow is: ingest heterogeneous clinical documents; parse and extract patient/member data; return citations with page and bounding-box coordinates; map the structured output into a FHIR bundle; store it in ZeOmega's database/FHIR repository; and make that data available to ZeOmega applications and third-party FHIR APIs. The current POC is a Streamlit application built by Nitin Shrimali and two other ZeOmega developers using Reducto's parse, extract, and citation APIs plus ZeOmega's own FHIR-bundle API ([Aug. 27 Circleback](https://circleback.ai/meetings/ZQNDsuWpmQIHPnbPbiAxl)).

The technical signal is real. Synthetic documents have produced accurate output across patient details, medications, lab results, allergies, orders, and related clinical fields; field-to-field mapping and API citation search have worked. On August 27, extraction was complete and under internal review, with citation work and the FHIR bundle next. An August 31 internal sales recap says the parse + extract + citation pipeline is now working end to end, suggesting progress after the August 27 call, but that should be confirmed in the September 3 review ([weekly recap](https://app.notion.com/p/3ad4a78a1c87807593d7d07d27893a4e?pvs=204)).

The commercial signal is much weaker. Real patient documents remain blocked because ZeOmega's process requires a successful POC before it will approve a BAA; Nitin does not have production-data access. No economic buyer, budget owner, procurement path, committed document volume, production date, or signed success criteria has been identified. A September 24 production target was floated by Reducto, not committed by ZeOmega. The opportunity should remain out of commit until those gaps close.

The September 3 meeting is the pivot point: validate the end-to-end demo, agree on a defensible synthetic test set and success criteria, identify the internal demo audience and decision path, and leave with a dated post-demo plan. The most urgent Reducto work before the call is reviewing Nitin's 9–10 documents and the extraction/citation requirements he promised to send. Slack's September 2 plan still lists that review as open ([Slack](https://reductoai.slack.com/archives/C0BDD08CXJS/p1788350527723369)).

## Why this matters to ZeOmega

ZeOmega's Jiva platform is built around integrating clinical, claims, lab, PBM, EMR, and other healthcare data into a normalized member data layer and then using that data to drive care-management workflows. Reducto's proposed role—turning faxed, scanned, handwritten, and uploaded clinical documents into cited, FHIR-compatible data—is strategically adjacent to that core platform rather than a generic OCR purchase. ZeOmega says it was founded in 2001, is privately held in Plano, has 600+ employees, and serves health plans and other risk-bearing healthcare organizations ([ZeOmega company profile](https://www.zeomega.com/company/about), [Jiva platform](https://www.zeomega.com/solutions/jiva-healthcare-enterprise-management-platform)).

The original inbound form named the pain clearly: reduce manual data entry, preserve document structure, extract clinical/member data accurately, provide source citations for auditability, integrate with existing workflows, and meet HIPAA/private-cloud requirements. It reported **15–50K pages** of volume. The July 8 discovery notes instead estimated **10–20K documents per month**, with potential growth into the millions. These units do not reconcile and must be re-baselined before pricing or ROI modeling.

## Use cases and priority

### 1. Clinical-document extraction into FHIR — active POC

Inputs include PDFs, Word files, JPEGs, faxes, scans, handwritten provider notes, and multi-document files from one to more than 100 pages. Documents arrive through faxes or user uploads and are not reliably pre-classified.

The desired workflow is:

1. Parse the document while preserving layout and structure.
2. Extract clinically relevant fields despite position and format variation.
3. Return cited values with page numbers and bounding boxes.
4. Let a user search a keyword such as “diabetes” and jump to highlighted evidence in a viewer.
5. Map extracted fields to a FHIR bundle in ZeOmega's custom API.
6. Persist results to ZeOmega's SQL/FHIR repository for Jiva and third-party API access.

ZeOmega originally explored a broad fixed FHIR schema. By July 27, Nitin preferred schemaless extraction because incoming documents contain unpredictable combinations of medications, allergies, labs, diagnoses, and other fields. The two viable patterns are schemaless extraction or classify-then-route to document-specific schemas ([July 27 Circleback](https://circleback.ai/meetings/5GYAqNQ1gt5dOT1WUf6AT)).

### 2. Letter/template digitization — parked

ZeOmega also wants to upload an existing approval/denial or member letter, detect member-specific values, replace those values with placeholders, and create a reusable template or HTML artifact for Jiva. This is the inverse of filling an existing template. Reducto did not confirm support and described it as a future capability with no timeline. The POC has narrowed to the FHIR use case. Decide explicitly whether this second use case is dead, deferred, or part of a later expansion; it should not inflate the current opportunity footprint ([July 13 Circleback](https://circleback.ai/meetings/AVNePMaHVjaVb8ypzeHkR)).

## Evidence and success criteria

### Proven so far

- Synthetic medical records have parsed and extracted accurately across patient demographics, insurance, medications, labs, allergies, physician orders, and advance directives.
- Nitin confirmed clean PDFs, images, field-to-field mapping, and keyword/citation API behavior were working.
- ZeOmega's internal team considered the synthetic documents representative enough for initial testing.
- Citations provide page numbers and bounding boxes, which are sufficient for ZeOmega to build its own bookmark/highlight UI.
- No throughput or reliability objection has surfaced. The latest internal recap describes a 15-minute synchronization cadence.

### Not yet proven

- Performance on authentic, low-contrast faxes and difficult provider handwriting.
- Accuracy against real UAT/production documents containing PHI.
- A customer-owned accuracy threshold and fallback workflow. About **90%** versus the manual baseline is only a working target; Pavan has not signed off.
- The human-review rule. A 75–80% confidence threshold was discussed as an example, not agreed policy.
- A sufficiently broad test set. Nitin has roughly 9–10 synthetic documents; Joseph suggested collaborating on approximately 20 hard, representative documents.
- End-to-end status. The August 27 call had extraction complete with citations next; the August 31 recap says the whole pipeline is complete. Confirm which functions are production-like versus demo-only.

One known defect was an extra `@` inserted into an email address. Granola says enabling agentic text fixed it during the call; Circleback emphasizes higher DPI plus post-extraction reconciliation against member data. Treat both as useful mitigations and retest the exact document in the agreed configuration ([Aug. 3 Circleback](https://circleback.ai/meetings/LCF7BKoizO9rLynzUDudj)).

## Stakeholder map

| Person | Role in the opportunity | Evidence / posture | Next move |
|---|---|---|---|
| **Nitin Shrimali** | Primary technical owner and day-to-day coach | Building the Streamlit POC; responsive when release work permits; has no apparent spending authority. Attio's contact name is incorrectly stored as “Nit Sh.” | Arm him for the internal demo, but test whether he can secure Pavan/Deepak, volumes, and a dated decision path. |
| **Pavan Sagar** | Technology leader and intended technical sign-off | Asked about deployment architecture, utilization visibility, confidence/accuracy; repeatedly declined or missed later check-ins. Internal notes call him VP Technology, while CRM enrichment is less definitive. | Get him into the post-demo review and have him own the written accuracy bar. |
| **Deepak Gangadhar** | Nitin's manager / technical-business stakeholder | Asked about HITRUST/FedRAMP because it helps internal selling; active in early calls, absent later. | Re-engage with concrete compliance answers and the decision requested from management. |
| **Roopesh/Rupesh** | Initial evaluator | Focused on schema flexibility and heterogeneous documents; not visible in later meetings. | Confirm whether still part of the evaluation committee. |
| **Bhavan/Bavan** | Developer or technical lead mentioned in notes | Name and role are inconsistently transcribed; not fully mapped. | Resolve identity and role on September 3. |
| **Senior management** | Final go/no-go authority | Unnamed. Jeffrey Rush was floated, but Nitin could not confirm him as decision-maker. ZeOmega publicly lists Rush as Chief AI Officer, which does not establish deal ownership. | Ask whose budget funds this and who approves the POC-to-production move. |
| **Vinnie Vaswani** | Primary Reducto commercial relationship | Attio marks him as strongest company connection; he owns the active communication and September 3 meeting. | Run qualification and ensure commercial follow-through. |
| **Joseph Hartono** | Reducto technical lead for the POC | Configured pipelines, debugged extraction, advised on citations and schema choices. | Review the test pack and own technical acceptance criteria. |
| **Nikhil Kumar / Sid Pagariya** | Reducto solution and infrastructure support | Covered schema, deployment, on-prem requirements, and infrastructure questions. | Close the old templatization, compliance, and hybrid-VPC visibility loops. |
| **Adit Abraham** | Attio deal owner | CRM owner differs from the working relationship owner. | Decide whether ownership is intentional; clean up the record after the review. |

## Deployment, compliance, and data constraints

Reducto positioned three models:

- **SaaS:** simplest, but likely inconsistent with ZeOmega's PHI/security posture.
- **Hybrid VPC:** Reducto-managed control plane and inference, with documents/results in customer storage. The email specification called for an S3 bucket or GCS, optional KMS, and a scoped cross-account IAM role, with setup measured in days.
- **Full VPC/on-prem:** Kubernetes-based deployment with customer-managed CPU/GPU pools, Postgres, storage, KMS/IAM/networking, and optional A100/H100-class GPUs.

ZeOmega later clarified it runs a private cloud rather than AWS or Azure, so the S3/GCS and “bring your own providers” description may not fit its actual environment. Architecture must be revalidated before recommending hybrid VPC as the default.

Confirmed in meetings: SOC 2, HIPAA, zero data retention, BAA, and DPA support. Still unclosed in the opportunity record: HITRUST and FedRAMP status, plus what infrastructure/GPU utilization visibility a hybrid customer receives. Deepak said these certifications were not POC blockers, but they matter for internal confidence and procurement.

The BAA path changed over time. Reducto offered a temporary testing BAA in July, but by August 27 Nitin said ZeOmega will not issue/approve a BAA until the synthetic-data POC succeeds. Real-data testing also appears to require client consent. Therefore, the real blocker is not “send a BAA”; it is “pass the POC, identify the BAA owner and consenting client, then run the real-data validation.”

## Commercial and CRM reality

The commercial history is internally inconsistent and should not be repeated externally until corrected:

- July emails described hybrid VPC as a **$50K annual platform fee** plus a **~$90K minimum annual usage commitment**, with parse at 1 credit/page, extract at 2 credits/page, and roughly **$1.75 per credit**.
- A worked example then stated that 900K credits would be about **$15K/month**. That arithmetic does not match $1.75 per credit, so at least one unit or rate is wrong.
- Joseph said the $90K figure “doesn't sound right,” which is recorded in both Granola and Circleback notes.
- Later Slack summaries label ZeOmega a **$50K** opportunity.
- Attio remains **Freemium / $0 / Pipeline**, shows no active trial, and lists only the Extract Access contract flag.
- The July POC plan still has trial start, paperwork, test set, success criteria, Slack support, procurement, and signature milestones largely unset ([POC plan](https://docs.google.com/document/d/1ZMjerYJKBxe_N0a9tL5-seHwHMIG0QgTRE7CQl74IKk/edit?usp=drivesdk)).

Before a proposal, Reducto needs one canonical pricing explanation, an actual page-volume estimate, and the correct deployment assumption. Do not size from the earlier “100K documents × three pages” example; it was illustrative, not customer-confirmed.

## Timeline

| Date | What changed |
|---|---|
| **Jul. 3** | Inbound request: healthcare IDP, cited clinical extraction, HIPAA/private cloud, 15–50K pages. |
| **Jul. 8** | Discovery: three related use cases; 10–20K documents/month discussed; initial demo landed; sample docs requested ([Circleback](https://circleback.ai/meetings/DwZdH6qVqOX7fFwRcsgL6), [email](https://mail.google.com/mail/#all/19f4747e1bc26f86)). |
| **Jul. 11–13** | Nitin sent a ZIP; Reducto built pipelines; Pavan/Deepak joined the deeper FHIR, deployment, and compliance session. Use case 1 selected for POC. |
| **Jul. 16** | POC scoped for 2–3 weeks, ~90% working accuracy bar, weekly check-ins, synthetic data, Studio/API access, hybrid-VPC pricing discussion ([Circleback](https://circleback.ai/meetings/dERvlKVGshi6s45KvgOKM)). |
| **Jul. 23** | Nitin postponed because pipeline details/credentials had not arrived; first avoidable execution slip. |
| **Jul. 27** | Live test on AI-generated medical docs was largely accurate; schemaless extraction emerged as likely approach; BAA and pricing questions remained open. |
| **Aug. 3** | Technical progress but commercial regression: real docs still blocked, one edge-case error, no urgency or production ETA, Pavan/Deepak absent. A phased clean-docs-first idea was introduced. The internal deal review correctly warned that there was still no buyer, business case, or timeline ([deal review](https://docs.google.com/document/d/1DVtd_aQEjBnm3D0bZeO1mpFmZD1g6Vvm4_Ei4YTF2H4/edit?usp=drivesdk)). |
| **Aug. 16** | Nitin re-engaged after release work and confirmed approval to continue on test documents only. He disclosed a separate end-to-end POC for citation search and FHIR integration ([email](https://mail.google.com/mail/#all/1a00cf43c81dfbb7)). |
| **Aug. 20** | A 15-minute call was recorded but has no transcript. Slack says the POC path reopened, while the email thread says Nitin was on PTO and proposed another date. Treat the substance of this touch as unverified. |
| **Aug. 27** | POC re-accelerated: extraction complete, citation and FHIR bundle next; 9–10 synthetic docs promised; Sep. 4 internal demo targeted; Sep. 3 review agreed ([Circleback](https://circleback.ai/meetings/ZQNDsuWpmQIHPnbPbiAxl), [Slack](https://reductoai.slack.com/archives/C0BDD08CXJS/p1787869802093069)). |
| **Aug. 31–Sep. 2** | Internal recap says the full pipeline is working end to end; calendar hold is booked; reviewing Nitin's test documents remains today's key action. |

## Contradictions and stale-system warnings

- **Meeting time:** meeting notes say September 3 at 1:30 PM “CST”; the live calendar says **2:00 PM ET / 1:00 PM CT**. The calendar should be treated as authoritative, but confirm with Nitin.
- **POC completion:** August 27 notes say citations are next; August 31 Notion says parse + extract + citation is complete. Confirm exact scope on September 3.
- **Aug. 20 touch:** Slack says a call ran with Nitin and Joseph; Gmail says Nitin was on PTO, and Attio's recording has no transcript. Do not rely on this touch for decisions.
- **Pricing:** $50K platform, $90K commitment, $1.75/credit, $15K/month example, Slack's $50K deal estimate, and Attio's $0 value cannot all be simultaneously correct.
- **Volume:** 15–50K pages on the inbound form, 10–20K documents/month in discovery, and a 100K-doc pricing example need to be separated and verified.
- **Tasks:** Circleback still marks completed items such as the invite, POC plan, and pipeline setup as pending. Treat its task statuses as stale unless corroborated.
- **Ownership:** Attio says Adit owns the deal; the operational owner/strongest connection is Vinnie.

## September 3 meeting: desired outcomes

1. **Demo readiness:** confirm whether parse, extract, citation, viewer highlighting, FHIR mapping, database persistence, and downloads each work end to end.
2. **Test evidence:** review the 9–10 documents; define what is extracted and cited; choose which failures matter; agree whether to expand to ~20 hard synthetic documents.
3. **Success criteria:** have Nitin document the proposed bar, then name Pavan or another technical approver who will sign it off. Include accuracy by field/document class, citation correctness, latency, and human-review behavior.
4. **Internal decision:** identify the September 4 audience, the decision being requested, the objections expected, and the date Reducto will receive the result.
5. **Post-POC gate:** name the BAA owner, the client-consent path, and one client/data set for real-world validation.
6. **Commercial qualification:** identify the budget owner/economic buyer, actual page volume and document mix, deployment environment, procurement/security steps, and target production date.
7. **Next meeting:** schedule a broader review with Pavan and Deepak immediately after the internal demo; do not end with “Nitin will circle back.”

## Recommended deal posture

- Treat ZeOmega as a **strong technical evaluation with a credible product wedge**, not yet as a forecastable opportunity.
- Build the internal story around **FHIR interoperability and a reusable clinical data layer**, not generic labor reduction. Much of the manual work sits with ZeOmega's clients, so a pure headcount-savings ROI may accrue outside ZeOmega's own P&L.
- Make the synthetic POC decisive. Since it is the gate to a BAA, agree in advance what pass/fail means and who approves the result.
- Use the successful demo to multi-thread immediately. Nitin is a useful technical owner but has repeatedly said senior management decides; a champion test is whether he can bring Pavan/Deepak, produce volumes, and expose the buyer.
- Resolve pricing and deployment internally before sending another recap. A second inconsistent number will damage trust with ZeOmega's operations team.
- Keep the phased clean-docs-first option as a fallback, but only after quantifying what share of volume it covers and confirming whether a paid non-PHI deployment truly bypasses the same legal/security path.
- After the September 3 review, clean Attio: stage, value, trial status, owner, contact name, next step, and dated close hypothesis.

## Source index

### Meeting intelligence

- [Circleback — Aug. 27 quick sync](https://circleback.ai/meetings/ZQNDsuWpmQIHPnbPbiAxl)
- [Circleback — Aug. 3 check-in](https://circleback.ai/meetings/LCF7BKoizO9rLynzUDudj)
- [Circleback — Jul. 27 trial check-in](https://circleback.ai/meetings/5GYAqNQ1gt5dOT1WUf6AT)
- [Circleback — Jul. 16 deployment and POC](https://circleback.ai/meetings/dERvlKVGshi6s45KvgOKM)
- [Circleback — Jul. 13 reconnect](https://circleback.ai/meetings/AVNePMaHVjaVb8ypzeHkR)
- [Circleback — Jul. 8 discovery](https://circleback.ai/meetings/DwZdH6qVqOX7fFwRcsgL6)
- Granola meeting notes for Jul. 8, Jul. 13, Jul. 16, Aug. 3, and Aug. 27 were independently checked. Granola's open-ended query endpoint timed out twice, so the source was accessed through its date-range list and meeting-detail records instead.

### Email, calendar, and internal context

- [Gmail — initial use-case recap](https://mail.google.com/mail/#all/19f4747e1bc26f86)
- [Gmail — deployment/pricing recap](https://mail.google.com/mail/#all/19f7c1b337a25911)
- [Gmail — path-forward thread](https://mail.google.com/mail/#all/19fd28a257c6233e)
- [Calendar — Sep. 3 review](https://www.google.com/calendar/event?eid=NGo4MXJ0NHVlOGgzdHBqYm90aDNjOGFqbXEgdmlubmllQHJlZHVjdG8uYWk)
- [Slack — original solutions request](https://reductoai.slack.com/archives/C0ANVJKFVF0/p1783950214467979)
- [Slack — Aug. 27 status](https://reductoai.slack.com/archives/C0BDD08CXJS/p1787869802093069)
- [Slack — Sep. 2 preparation plan](https://reductoai.slack.com/archives/C0BDD08CXJS/p1788350527723369)
- [Notion — Aug. 31 weekly sales recap](https://app.notion.com/p/3ad4a78a1c87807593d7d07d27893a4e?pvs=204)
- [Drive — ZeOmega POC plan](https://docs.google.com/document/d/1ZMjerYJKBxe_N0a9tL5-seHwHMIG0QgTRE7CQl74IKk/edit?usp=drivesdk)
- [Drive — Aug. 3 deal review](https://docs.google.com/document/d/1DVtd_aQEjBnm3D0bZeO1mpFmZD1g6Vvm4_Ei4YTF2H4/edit?usp=drivesdk)

### Systems checked without a direct share link

- **Attio company:** `0882c7e6-27e7-5709-9968-3f9a3b771931`
- **Attio deal:** `f892c900-c437-4390-8eb0-8ad21b596634`
- **Attio:** seven past meetings, one upcoming meeting, 53 domain-related email records, company/contact/deal records, latest meeting notes, and the original inbound form.
- **Local project mirror:** no synced source files were present beyond its read-only instructions.

