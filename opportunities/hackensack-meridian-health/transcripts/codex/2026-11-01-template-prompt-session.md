# Template prompt session — November 1, 2026 (America/New_York)

Coverage: visible user request and prepared assistant deliverable from this task only. This is a partial session record, not a full app conversation export. No source systems or customer workflows were modified.

## User request

write me a prompt explaining the use case for Hackensack so that I can let the Reducto Editor know what to remove in the template Lane sent me

## Assistant deliverable

I’m preparing a reusable nursing/physician order template for Hackensack Meridian Health’s Phase 1 oncology research team. Nurses currently read lengthy clinical trial protocols and manually create a separate nursing guide/order draft for each study visit. Requirements are scattered across schedules of activities, footnotes and narrative sections. Protocol amendments also require updates to affected orders. The intended workflow is to populate HMH’s familiar form from the relevant protocol and visit, then have the clinical team review it and obtain the required provider sign-off.

Please turn the example Lane sent into a clean, reusable blank template. Preserve its visual design and hospital form structure while clearing the content specific to the example study, treatment and visit.

KEEP:
- HMH/Hackensack branding, logos, form title, headers, footers, table borders, column widths, fonts, spacing and signature areas.
- Patient identification labels and blank entry fields; date/hour of order, nurse and physician signature fields, and other completion fields.
- Existing section headings, including Administrative, Treatment Recommendations, Procedures/Imaging, Labs, Drug Administration, Order of Procedures and Timepoints wherever present.
- Reusable table/checklist structure and space to enter new instructions.
- Printed hospital boilerplate, including safe-prescribing, automatic-stop, signature and chart-handling instructions. These are distinct from study-specific orders; do not remove them simply because they contain medication names or numbers. If their status is unclear, flag them for confirmation.

CLEAR OR REPLACE WITH NEUTRAL BLANKS:
- Protocol number/title/version, sponsor, study drug names, phase, treatment arm/cohort, regimen, cycle and day values, and any populated patient or diagnosis information. For example, clear BG-C0979-101 and Cycle 1 Day 1 Phase 1a wherever they occur.
- Study-specific administrative tasks, assessments, eligibility conditions, adverse-event rules, treatment recommendations and procedure/imaging instructions.
- Specific lab tests/panels, analytes, research samples, collection/handling instructions, study vendors and systems.
- Drug doses, units, routes, preparation/infusion instructions, premedications, dose-modification rules, thresholds, monitoring/observation periods, timing windows and protocol section/table/page references.
- The example’s procedure sequence, timing-grid values, study-specific procedure column labels such as ECG/PK/vitals, and marks or shading that encode when a procedure is required. Retain an adaptable blank grid with neutral procedure/timepoint placeholders and blank completion fields.

Blank the content inside the existing sections rather than deleting their headings or containers. Use simple labels or blank lines; do not insert JSON, code or long instructional placeholders. Do not carry over example clinical instructions as defaults, invent replacement orders, or treat an empty field as “not required.”

Keep the document editable and visually faithful, with rows that can expand as future content is added. Preserve the page-group structure where practical, allow additional pages when needed, and use accurate page numbering. Flag any image-only content that prevents complete clearing. Return the blank template and a short summary of what was removed, retained and needs confirmation. This output is an unpopulated template for later clinical review.

## Evidence consulted

- CURRENT.md and PROJECT_CONTEXT.md: current use case and outstanding template provenance.
- sources/imports/customer-files/Hacensack Meridian Health/physician-order-template/README.md and physician-order.template.md: existing retain/remove guidance.
- deliverables/pdf-to-word-2026-10-29/README.md: example conversion and image-only header limitation.

Local evidence read November 1 Eastern; no new customer evidence retrieved.
