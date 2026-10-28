# Reusable physician-order template

Created from `Physician Order parsed output.json`. The source file and existing Studio pipeline have not been changed.

## Files

- `physician-order.template.json`: primary structured template. Contains page/section layout, field labels, blank data, reusable row shapes and a separate source-hospital boilerplate snapshot.
- `physician-order.blank.json`: clean data payload for one new study/order. Every scalar is null and every repeatable list is empty.
- `physician-order.data.schema.json`: JSON Schema describing the blank payload and each repeatable item. Validate the payload against this schema, not against the older study-specific v2 extraction schema.
- `physician-order.template.md`: readable outline of the empty order.

## What is preserved

The repeated header, patient labels, date/hour/signature columns, study-header position, section headings, lab-list grouping, administration block, sequence area, adaptable timed grid and footer structure are retained. The three pages become three logical page groups so a larger study can flow onto additional pages.

## What was cleared

Study/sponsor/drug identity; cycle/day/phase/arm values; selected tests and analytes; medication recommendations; patient subgroup rules; clinical thresholds; fixed intervals and windows; dose/weight basis; monitoring periods; numbered source references; vendor/system names; procedure order; and timing-grid selections are all cleared. The original ECG/PK/vitals columns are dynamic procedure columns, and the original grid timepoints are dynamic rows.

Patient fields were already blank; they remain blank. Human completion states, results, signatures and actual timestamps have no defaults.

## Hospital boilerplate

The primary template keeps an optional `source_site_boilerplate` snapshot of the hospital’s printed safe-prescribing, automatic-stop, completion and footer text. Its medication names and numbers are printed form policy text, not orders for the next study. The blank payload's institution fields remain null. Deliberately select this snapshot for the source site or supply the receiving institution's form text. This package does not assert that the source policy is current or universal. The parse contains no usable logo image, so the logo asset is null.

## Fill a new template

1. Copy `physician-order.blank.json` for each new study/order.
2. Supply the institution shell and the new study/visit header.
3. For each required content item, copy the appropriate object from `row_templates` in the main template and append it to the corresponding payload array. Populate that object from the new study sources. Add source references and conditions as needed.
4. Build the timed-grid procedure columns and rows from that study. Never infer required cells from blank parsed table cells. A cell's `procedure_id` must match a grid column ID. A row's `drug_administration_id`, if present, must match a drug item ID. Give records unique IDs.
5. Obtain patient/visit data and completion fields through the separate authorized workflow. Leave them blank when preparing a study-only template.
6. Validate the payload's structure against `physician-order.data.schema.json`. It intentionally permits blanks and empty sections, so validation is not a completeness check. Review the populated study content separately before use.

## Limits and extensions

This is a semantic JSON template, not a pixel-perfect recreated form or a populated clinical order. Shading and cell applicability cannot be recovered from this parse. The source requests a physician signature but does not expose its precise location; the template explicitly provides a completion slot. Protocol version/date, cohort, visit date, structured evidence and review issues are separately identified metadata extensions, not newly claimed printed source fields.

No original clinical row is mandatory across all studies. An empty list means unfilled, not clinically unnecessary. The previous v2 extraction schema is locked to one study/visit and is not the validator for this reusable form.
