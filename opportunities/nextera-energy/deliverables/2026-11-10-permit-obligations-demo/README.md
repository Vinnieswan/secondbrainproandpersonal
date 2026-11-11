# NextEra permit-obligations demo

> **Current result:** Both review gates have been removed. All five project determinations complete automatically, with summaries, priority requirements, next actions and a full source-linked register. [View final determinations](final-project-determinations.md). Earlier gate-based design details below are historical.


> **Expanded November 10, 2026:** [Five-project demo guide](multi-project-demo.md). The live workflow now contains 13 documents / 340 supplied pages and five complete project packets, all completed with automatic determinations. The original Wheatridge-only setup below is historical context; see the new guide and `run-status.json` for current execution and QA status.


Built November 10, 2026. Central question: **Can we reduce the effort required to turn an approval document into an accurate, reviewable requirements register?**

[Open Atlas workflow](https://workflows.reducto.ai/workflows/nextera-wheatridge-iii-permit-obligations-review-demo). Studio pipeline name: **NextEra | Energy permit obligations | Wheatridge III** (pipeline ID `k971kewc6zamdmjz0cqy5263818hzpk5`). It is saved in Studio and is not deployed as a production API endpoint.

## Real project and evidence

Wheatridge Solar Energy Center, LLC is identified in the signed certificates as a wholly owned indirect subsidiary of NextEra Energy Resources, LLC. This is a real NextEra solar project with battery-related conditions and shared infrastructure, in Morrow County, Oregon. The [official facility page](https://www.oregon.gov/energy/facilities/Pages/WREFIII.aspx) describes the operating 50 MW WREFIII facility and the 2026 split. Do not confuse the operating WREFIII scope with the unbuilt components allocated to Wagon Trail Solar II.

This is a proposed permitting expansion demo, not evidence of a customer commitment. The account's historical customer discussions concerned boring logs and geotechnical extraction.

| Document | Issuer and date | Status | Demo role |
|---|---|---|---|
| [Site Certificate for the Wheatridge Renewable Energy Facility III](https://www.oregon.gov/energy/facilities/Facilities%20library/2020-12-10-WREFIIAMD1-WREFIII-Site-Certificate.pdf) | Oregon Energy Facility Siting Council; Issued November 19, 2020; EFSC signed December 2; holder signed December 10, 2020 | Final issued, signed certificate; historical baseline | Full 43-page baseline; conditions and amendment comparison |
| [First Amended Site Certificate for the Wheatridge Renewable Energy Facility III](https://www.oregon.gov/energy/facilities/Facilities%20library/2026-06-26-Attachment-A-WREFIII-Amended-Site-Certificate.pdf) | Oregon Energy Facility Siting Council; Cover May 20, 2026; holder signed June 23; EFSC digital signature June 26, 2026; internal May 19 references retained | Final issued, signed amended certificate | Full 41-page primary extraction document; applicability and timing checks |
| [Final Order on Request for Amendment 1 of Wheatridge Renewable Energy Facility III Site Certificate](https://www.oregon.gov/energy/facilities/Facilities%20library/2026-06-26-WREFIIIAMD1-Final-Order.pdf) | Oregon Energy Facility Siting Council; Issued/cover May 20, 2026; signed May 21, 2026; library filename June 26 | Final issued signed order; embedded attachments have their own statuses | Complete 934-page original saved; run only original PDF pages 1, 126–128 to verify approval and split; not complete order extraction |
| [Request for comments on Wheatridge Renewable Energy Facility III Amendment 1 and Wagon Trail Solar II facility](https://www.oregon.gov/energy/facilities/Facilities%20library/2026-06-26-WREFIIIAMD1-Final-Order.pdf#page=521) | Oregon Department of Fish and Wildlife, Lindsay Somers; March 24, 2026 | Agency comment letter; recommendations/requests, not an issued permit | Complete two-page letter at original final-order PDF pages 521–522; negative control for treating recommendations as binding |
| [Proposed Order on Request for Site Certificate Amendment 1 of Wheatridge Renewable Energy Facility III](https://www.oregon.gov/energy/facilities/Facilities%20library/2026-02-27-WREFIII-RFA1-Proposed-Order.pdf) | Oregon Department of Energy, Chase McVeigh-Walker; February 27, 2026 | Staff recommendation/proposed order, not final approval | Complete 407-page original saved; run only PDF pages 1–8 as status negative control |
| [Public Notice: Receipt of Preliminary Request for Amendment 1](https://www.oregon.gov/energy/facilities/Facilities%20library/2025-12-02-WREFIIIAMD1-Public-Notice-of-Receipt-of-pRFA1.pdf) | Oregon Department of Energy; December 2, 2025 | Informational procedural notice, not final approval | Four-page supporting discovery record; not included in five-file execution |

All listed complete originals are downloaded under `../../sources/public-permits/wheatridge-iii/`; hashes and provenance are in `source-registry.json`. Exact-page derived PDFs have an `excerpt-manifest.json` mapping uploaded pages to original pages. The bounded Atlas execution uses five files totaling 98 pages: 43 + 41 + 4 + 2 + 8. No claim is made that the 934-page order or the 407-page proposed-order package was fully extracted. The original certificates and the final decision signature were inspected; the amended certificate signature page was visually verified. Dates are labeled separately rather than conflated into an assumed effective date.

## Built Studio pipeline

Parse (automatically included) → Extract. Source: the full 41-page signed amended certificate. The shared schema and prompt are saved as `extract-schema.json`, `system-prompt.txt`, `atlas-fields.json`, and `studio-pipeline-config.json`.

The schema returns document identity/status/version and labeled date evidence, followed by an obligations array. Each item includes condition ID, project applicability, required action/prohibition, verbatim source wording, explicitly stated responsible party, location/activity/equipment/phase, trigger, fixed date or relative timing/offset/unit/direction, stated day basis, frequency, exceptions, evidence/recipient, referenced provisions, source locator and review questions. Amendment relationships, referenced documents and nonbinding exclusions are separate arrays.

Deep Extract is enabled because the certificates contain long, dense condition tables with repeated subclauses. Citations are enabled. Studio includes images for visual context. These settings are configured; accuracy is not established merely by selecting them. [Studio Extract documentation](https://docs.reducto.ai/studio-extract), [citations](https://docs.reducto.ai/configs/extract/citations), [Deep Extract](https://docs.reducto.ai/configs/extract/deep-extract).

No internal owner, completion state, legally satisfied state or computed deadline is extracted. Missing values remain null. A seasonal survey window is not turned into a construction blackout. A conditional agency power is not turned into an unconditional project duty. Deleted/struck-out conditions and quotations of earlier proposals are excluded from operative requirements.

## Built Atlas workflow

1. Intake five public PDFs.
2. Classify final approvals, final amendments, agency correspondence, applications/drafts/recommendations, and guidance/other.
3. Extract a common identity/status/requirements schema. All document types need common status evidence; nonbinding documents return no operative obligations and preserve their requests separately.
4. Group by primary project plus base certificate identity, retaining version, source document and per-obligation project scope. Grouping this amendment proceeding does not transfer WTSII obligations to WREFIII.
5. Agent checks ambiguous timing, missing references, possible duplicates and amendments. It identifies issues without choosing which provision controls or silently deduplicating requirements.
6. Mandatory specialist gate: confirm wording, applicability and amendment treatment, or hold/reject.
7. Prepare blank per-item owner/schedule inputs. A human supplies owner, actual trigger date, calendar rules, supplied schedule date and provenance through cell overrides. Nothing is inferred and there is no date arithmetic.
8. Second mandatory gate approves transfer or holds for missing operational information. Only afterward is `approved_export_payload` populated with source records, supplied information, unresolved questions and `compliance_status: not_assessed`.

Atlas arrays remain values on a document/packet record. They do not become independently assigned obligation tasks. The adapter `export_approved_register.py` converts an approved payload into one JSONL record per requirement, plus unresolved questions and a preserved raw payload. It refuses an unapproved input. Use an existing tracker for per-obligation assignments, scheduling and reminders. No production tracker, webhook or Google Sheet destination was invented or connected.

## Seven-minute demo

- 0:00–1:00: Show the official source catalog and signed amended certificate. Contrast the proposed order and agency letter with the final documents.
- 1:00–3:00: Open the extracted obligations and their citations. Review these source anchors (PDF page numbers, amended certificate):
  - **GEN-GS-04, p.12:** do not begin construction/clearing before construction rights, preserving initial-survey and facility-specific exceptions.
  - **GEN-PS-03, p.16:** notify ODOE and listed first responders at least 30 days before annual training; retain training records. Day basis is not stated in this clause. Do not calculate without actual training date and rules.
  - **GEN-WF-02, p.16:** notify ODOE and Morrow County Planning within 72 hours of qualifying accidents/mechanical failures that may cause public health or safety concerns. Preserve the qualification.
  - **PRE-TE-01, p.23:** survey suitable habitat within 1,000 feet of ground disturbance during March 1–May 31; preserve three-year validity and the conditional resurvey rule. No construction in suitable habitat until boundary approval; avoid Category 1 disturbance and flag exclusion areas.
  - **OPR-RF-01, pp.35–36:** monthly battery inspections; keep inspection/corrective-action records and provide them with annual reporting. Separate inspection cadence from report cadence.
  - **OPR-NC-03, p.38:** complaint plus Council decision may require noise monitoring; plan approval before implementation. A complaint alone does not automatically impose monitoring.
- 3:00–4:00: Compare original and amended versions without deleting either. Show issue/cover/signature dates separately and confirm WREFIII versus WTSII scope.
- 4:00–5:00: Open missing-reference and ambiguity questions, including the referenced final WMMP, Emergency Management Plan, historic orders and calendar rules not supplied in the demo packet.
- 5:00–6:00: Specialist edits wording/applicability, accepts or holds each issue, and approves the packet only when appropriate. Enter only genuinely supplied owner/schedule details.
- 6:00–7:00: Approve transfer and export register plus unresolved questions. Approval means reviewed for transfer, never proof of legal compliance.

## How to answer the central question

Measure manual baseline time versus extraction-plus-review time on the same document with a permitting specialist. Separately record missed operative subclauses, invented duties, dropped conditions/negation, timing errors, citation correctness and draft/letter leakage. Track correction time and unresolved references rather than hiding them. Use the anchors above as spot checks, not a complete gold set. No accuracy percentage or time-saving result has been measured in this build.

If the existing tracking system already assembles packets, reviews requirements and manages owners/schedules, a Studio/API extraction pipeline plus citations and a mapping adapter may be sufficient. Atlas earns its place where cross-document packet checks, amendment review and explicit approval gates reduce work. It is not being presented as a replacement for the system of record.

## Run status

See `run-status.json` for observed state. Graph validation returned no issues. A single Studio run was accepted for the amended certificate and one Atlas run was scheduled for five files. Do not treat configured or scheduled work as completed extraction. Specialist approvals remain outstanding; this build does not fabricate an approved register.

Native field citations remain available in Atlas/Studio source-document views. The approved payload preserves source locators and verbatim wording; downstream integrations must also retain the source registry, excerpt page map and native citation metadata from source rows if bounding-box highlights are required. The flat adapter does not invent citation coordinates.

## Recovery result

The user-authorized reasoning-only retry completed successfully and advanced to specialist review. Eleven unreviewed questions were produced. All extraction values, overrides and source job IDs were verified unchanged. See `reasoning-recovery-results.json`. The original status-lookup error remains in historical execution records; it does not indicate failure of the new run. Generated map-absence claims require correction because the complete certificate PDFs include their Attachment A maps. No actual register has been human-approved.


## November 10 Word output update

The final Edit node now generates a branded Word determination for each of five projects. [Reports, provenance and verification](word-output/README.md). Upstream extraction is preserved and no review gates were reintroduced.
