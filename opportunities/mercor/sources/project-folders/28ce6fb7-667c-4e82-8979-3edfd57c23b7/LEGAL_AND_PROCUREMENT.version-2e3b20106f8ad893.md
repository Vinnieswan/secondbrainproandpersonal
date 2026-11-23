# Mercor legal and procurement

**Position November 22, 2026, including the latest DM.** Chris and Kuai want a **$1.5M commitment**, and Chris asks for an order form so contracting can finish quickly. This advances the main renewal beyond the November 20 no-response status. Rate, overage, rollover, platform-fee treatment, remaining redlines and signature path still need agreement. No executed 2026 agreement was located. [Customer request](https://reductoai.slack.com/archives/C0CHFH2399S/p1795389221102709)

## Customer requirements

Kuai's November 18 message requested the following. It is the most direct customer-authored checklist. [Original request](https://reductoai.slack.com/archives/C0936UZS21M/p1795032436353099)

| Area | Customer request | Evidence of response |
| --- | --- | --- |
| Order form | Fixed dates or start on signature, annual billing, Net 30, ap@mercor.com, overage and billing explanation | Platform-only draft prepared; Henry reported responding to questions/redline |
| Governing documents | VPC-appropriate MSA, DPA, current subprocessors | November 12 redline response; existing agreement plus VPC exhibit used as interim structure |
| Pricing | Proposal | October v2 and November 19 sent proposal; consumption form not established as complete |
| Training | No use of Mercor data to train or improve models | Accepted in substance in November 12 redline response, with narrow troubleshooting clarification |
| Publicity | No name/logo use without prior written approval | November 19 VPC redline implemented this change in a converted DOCX |
| Renewal | No auto-renewal | Platform draft explicitly expires after 12 months absent written renewal |
| SOC 2 | Current Type II report plus bridge letter if needed | Requested internally; delivery and customer acceptance not verified |
| Pen test | Latest summary and remediation of open findings | Requested internally; delivery and acceptance not verified |
| Identity | SSO and SCIM confirmation for VPC | Requested; deployment-specific confirmation not verified |
| Architecture | What runs in Mercor's environment, external model calls, telemetry/license checks, support access | VPC exhibit describes usage telemetry; complete architecture acceptance not verified |
| Metering | How usage is reported for billing | Detailed automated/offline reporting in draft exhibit |

Adit replied that the team would work on it, then said he was sending the materials in a DM. That shows a reported send action, not proof every requested document was complete, accurate, or approved by procurement.

## Separate pieces of paper

**November 22 update:** the consumption amount below is the prior seller offer. Chris's latest counter is $1.5M. His message does not resolve whether the separate platform fee remains additional, nor the usage rate on the new form.

The **consumption agreement** is the broader renewal: proposed $2M annual commitment and discounted usage rates. Grace's existing customer thread handles the MSA and renewal. The **VPC platform order form** is $250K/year, with no new consumption minimum or discounted rate specified on that form; Henry coordinates it to unblock Kuai's faster approval path. A later signed consumption form supersedes the platform form's inherited usage pricing while leaving the platform fee intact. [Internal coordination](https://reductoai.slack.com/archives/C0C6FRF1G4B/p1795032790118849)

On November 19 Henry asked for the $2M/$3.50 form. Grace said it had not been converted from proposal to an order form and the terms had not been agreed. On November 20 Henry said his form was pure platform, so usage would inherit existing rates until the new commit was signed. This is the central execution dependency. [Latest status thread](https://reductoai.slack.com/archives/C0C6FRF1G4B/p1795223117679309)

## Platform order form history

The November 18–19 [deal-desk thread](https://reductoai.slack.com/archives/C0B8QJ7796D/p1795041730940419) records a significant document-version problem. Early builder forms contained endpoint pricing, a $0.01 credit definition, batch discount, and Deep Extract terms that did not match Mercor's existing $0.0085/credit form. Those terms were to be removed. Ibrahim uploaded a platform-only version with VPC terms, and the deal was filed as **Q-261119-JVY8**, requiring level-2 approval. A builder preview was then mistakenly posted instead of the uploaded file; Ibrahim explicitly objected. The thread clarified that the actual uploaded document, with its exhibit, was the version intended for customer review.

Ambar then preferred updated VPC language. A draft exhibit still had placeholders for legal entity, cloud account/region, usage estimation, support retention, and access. Ibrahim reviewed and said the version he had DMed with the exhibit was good for review. Henry posted the PDF to triple-check. The customer later asked to change the case-study/name/logo section, and Ambar directed Wordsmith to apply that change. Wordsmith produced a tracked DOCX conversion November 19; Ambar said it was all set and Henry thanked her. Henry subsequently reported sending everything back that day.

The collected files include the November 18 review PDF and November 19 revised DOCX. Neither contains executed signatures. The DOCX is a PDF conversion, so Wordsmith explicitly recommended comparing formatting to Ibrahim's source before putting it into the deal-desk envelope. Full legal entity, notice address/email, final signer, the exact signature envelope, and approval-round state still need confirmation. [Deal desk](https://dealdesk.reducto.ai/q/Q-261119-JVY8)

## Terms visible in the revised platform draft

The following summarizes the **proposed draft text with tracked deletions excluded**, not an executed agreement. Full files and extracted text are in `sources/attachments/`.

| Term | Draft provision |
| --- | --- |
| Deployment | Virtual Private Cloud; customer installs/configures/integrates software; Studio remains hosted SaaS |
| Term | 12 months from last signature; no automatic renewal |
| Platform fee | $250K/year, invoiced annually in advance |
| Usage | No minimum on this form; invoiced monthly in arrears; invoices Net 30 |
| Existing price | $0.0085/credit under December 4, 2025 order form until later signed commitment/rates supersede it |
| Deployment assistance | Reasonable initial implementation help for 30 days without extra fee |
| Downstream customers | Mercor can incorporate services in its own offerings; Mercor owns integration work |
| Case study | Reasonable cooperation during initial term, potentially one interview/reference call and a quote; draft review and approval before publication |
| Name and logo | Prior written approval for any use, including website customer identification |
| Governing MSA | Existing December 4, 2025 MSA/DPA; later executed MSA/amendment applies from its effective date |
| Retention | Hosted data no longer than 24 hours; VPC data not retained by Reducto; Hybrid VPC inference ephemeral; Studio data has a separate retention rule |

The proposed exhibit extends software to models/weights, containers, configuration, and updates. It restricts copies to operation/failover and one archival backup, limits use to permitted purposes during the term, and protects license/metering functions. Usage Data excludes customer content/output but includes counts and information needed to verify license, capacity, and fees.

Automated reporting sends counts and Usage Data to Reducto's license server. An offline environment can self-report with advance notice, monthly usage files, and an officer-certified page-by-product report within ten days after month end. The draft permits limited-validity offline licenses and a specified estimate if reporting remains overdue: 125% of the highest reported month in the prior 12 months, with adjustment conditions. It requires 24-month usage records, audits on at least 15 days' notice generally once per 12 months, payment of underreported fees/interest, audit-cost reimbursement above a 5% underreporting threshold, timely updates, support retirement for versions at least six months old, and deletion within 15 days after expiry/termination. These are proposal mechanics to reconcile with Mercor's architecture and security review.

The retention language for Studio differs materially from API/VPC treatment. Any customer requirement that no documents leave the VPC must be checked against actual Studio use, external OCR/model calls, support, and telemetry; the draft alone does not establish deployment behavior.

## Main MSA and DPA redlines

Ambar's November 12 message says Reducto accepted most Mercor changes, including no-training, marketing consent, 48-hour incident notice, a longer subprocessor objection window, and moving renewal terms into order forms. Reducto's edits preserved billing/troubleshooting, platform-focused IP indemnity, and full-VPC terms. [Legal response](https://reductoai.slack.com/archives/C0C2F372R98/p1794525242963639)

The redlined DOCX and comments provide additional context: license coverage for delivered model weights and images; workable VPC provisioning; automated/offline metering and annual verification; limits on tampering and copying; account-level Usage Data for invoicing, license checks, and troubleshooting; narrow error correction without unrestricted training rights; MSA continuity between forms; an order-form-level renewal mechanism with notice/cap language; a cure period for warranty issues; hosted SLA distinguished from customer-infrastructure-dependent VPC performance; IP indemnity exclusions for supplied customer content; and subprocessor objection rights with a narrow security/outage exception. A comment made one DPA acceptance conditional on Mercor accepting MSA Section 4.2. The full tracked document must govern any clause-level review.

## Rights and data purchase separation

The October marketing contract tracker says the 2025 agreement granted logo rights, had no case-study clause, and had no publication approval condition in its imported summary. A parallel reference database says granted rights with conditions. Neither record contains the exact executed clause. The proposed November VPC draft adds prior written approval and case-study cooperation. Preserve historical versus proposed rights; do not assume a past logo grant overrides a new signed restriction or that interest in a case study approves publication. [Contract evidence](https://app.notion.com/p/3f44a78a1c878183847fc64bb904442e) · [Customer reference](https://app.notion.com/p/c0a4a78a1c878362bde1816bb8757cd0)

No-training on Mercor's customer workload is also separate from Reducto purchasing a dataset explicitly licensed for training. Keya offered the 500 pages as raw, unlabelled, and licensable for training, but the actual sample contents, provenance, permitted uses, and purchase paperwork have not been validated. Raunak owns the data-purchase decision. A $375 arithmetic value at $0.75/page is not proof of an executed purchase or a $2M reciprocal obligation.

## Execution questions

1. Which document versions are now with Chris/Melissa and Kuai, and which remain in draft or review?
2. What exact redlines remain on the MSA/DPA and each form, with named owners and dates?
3. Does the final packet consistently separate platform annual advance from usage monthly arrears, and inherit/supersede pricing correctly?
4. Is the November 19 name/logo change applied to the original DOCX and actual envelope?
5. Has Mercor supplied legal entity, notices, authorized signer, cloud/region details, and deployment/security approval?
6. Have SOC 2/bridge, pen-test, SSO/SCIM, architecture/egress, support access, and billing-metering answers been delivered and accepted?
7. Is there an agreed path to signatures before December 4? Keya's reassurance is useful but Chris/Melissa must confirm the actual process.
