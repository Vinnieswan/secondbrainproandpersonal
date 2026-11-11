# Branded Word determination reports

November 10, 2026 (America/New_York). User requested Word output instead of the proposed Excel workbook, with the NextEra logo in the top header and a visually appealing layout.

## Build

Added the final Atlas Edit node **Write branded Word determination**, directly after **Final project determination**. It uses an uploaded shared DOCX template with deepEdit enabled and reads only the completed project determination. No review gates were added and upstream extraction/reasoning was not rerun.

The report contains the project determination and next action, document/candidate/question counts, all selected priority requirements with timing and qualifications, all open questions, and a dated source index with official links and excerpt coverage. The complete candidate register remains in Atlas and is linked from the report. It is not silently represented as fully reproduced in Word.

The official NextEra website logo is embedded unmodified in the repeating header. Black Arial headings, a blue metrics table, ample spacing and page numbers provide consistent formatting. Sunstone and Boardman to Hemingway are explicitly identified as comparable public projects with their actual holder context. The report does not claim human approval or compliance.

## Provenance and verification

- Logo provenance: `assets/logo-provenance.json`.
- Source catalog: `source-catalog-for-edit.json`; only filenames supplied for the current project are used.
- Template: `NextEra_Permit_Determination_Template.docx`.
- Build script: `build_word_template.py`.
- Atlas configuration: `atlas-edit-config.json`.
- Current generation run: `01a1c859-2255-735e-960c-cbdd05d354a0`.
- Template and a six-page populated Wheatridge preview were rendered with the bundled DOCX renderer and inspected. Corrected an inherited title border and tab alignment before upload. The source catalog distinguishes the ODFW letter dated March 24, 2026 from the parent final order; both can share an original PDF URL without sharing issuer/status/date.

All five native Atlas Edit steps completed and returned DOCX storage objects. [Native result manifest](atlas-edit-results.json) records each row, step and provider job. Workflow validation returned zero issues. All previously populated aggregate values/overrides/sources/confidences are unchanged, and all 13 source rows were separately compared with the preserved baseline: zero differences.

The MCP download tool supports original inputs only, so it cannot retrieve these aggregate-row Edit attachments. Browser automation was unavailable because of a host sandbox symlink error; temporary CLI handoff redemption was rejected as invalid_request. No document processing was resubmitted for retrieval, no security setting changed, and no credential profile was written. Native attachment content/layout remains unverified.

To provide usable downloads, `build_report_copies.py` produces local copies from the exact saved determination inputs and the shared template. These copies are explicitly distinct from native Atlas files; [local manifest](local-report-manifest.json) records their provenance and hashes. Formatting adds source hyperlinks, normalizes null display values, and improves pagination without changing extracted data. The complete register remains linked in Atlas.

All five local Word copies passed structural checks and all 26 rendered pages were visually inspected. Wheatridge has six pages; each other project has five. See [structural check](qa/structural-review.json) and [rendered check](qa/rendered-review.json). QA PNGs/PDFs remain temporary and are not deliverables.

### Downloadable Word copies

- [Wheatridge III](reports/Wheatridge_III_Permit_Determination.docx)
- [Wagon Trail Solar](reports/Wagon_Trail_Solar_Permit_Determination.docx)
- [Wagon Trail Solar II](reports/Wagon_Trail_Solar_II_Permit_Determination.docx)
- [Sunstone Solar](reports/Sunstone_Solar_Permit_Determination.docx)
- [Boardman to Hemingway](reports/Boardman_Hemingway_Permit_Determination.docx)

Temporary signed upload/download URLs and authentication handoffs are not archived.

## Session coverage

The active user request was: “lets make it a word document. Can you also add the nextera logo on the top header and make it visually appealing”. Completed earlier visible chat turns were merged into the canonical transcript; this active turn remains covered by this dated task record until its final export. No messages, CRM updates or external publication were performed.
