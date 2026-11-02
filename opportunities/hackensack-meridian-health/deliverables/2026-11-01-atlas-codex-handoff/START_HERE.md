# Hackensack Meridian Health — Atlas workflow repair handoff

Prepared November 1, 2026, America/New_York. The uploaded filenames say November 2 because their exports use a different date boundary.

## Task and current state

The user wants Codex to fix the existing Reducto Atlas workflow using the `reducto-atlas` MCP:

https://workflows.reducto.ai/workflows/47c7bbd0-b621-4805-905b-49a3fea4342d

Workflow ID: `47c7bbd0-b621-4805-905b-49a3fea4342d`. A historical URL for the same ID is `https://workflows.reducto.ai/workflows/clinical-protocol-physician-order`.

The user explicitly authorized: “Using the Reducto Atlas MCP, here is the workflow link. Please make any appropriate changes.” Continue with inspection, appropriate repairs and test runs. Do not ask again whether routine workflow repairs are authorized. This is authorization to repair a drafting workflow, not to approve, sign, prescribe from, or deliver a clinical order.

**No live Atlas configuration changes or test runs were made in this conversation.** The original task remains unfinished. Three uploaded parse outputs were analyzed, a field comparison was produced, and historical project files were inspected.

The user showed a screenshot with `reducto-atlas` enabled, restarted the desktop app, then disconnected, reconnected and authenticated the MCP. This cloud chat still had no Atlas tools in its callable tool list; a direct resource lookup returned `unknown MCP server 'reducto-atlas'`. This was a session/tool-registration observation, not an Atlas authentication rejection. The cause was not established. Do not claim the MCP is uninstalled, ask for credentials, repeat speculative reauthentication advice, or imply a new local chat is guaranteed to resolve it. Discover the tools actually available in the receiving Codex session first.

## Start in the receiving Codex session

1. Read this file and `CODEX_PROMPT.txt`. Follow the repository's current AGENTS.md when working in the repository.
2. Discover the actual `reducto-atlas` tools. If callable, read this exact workflow and snapshot its current graph, prompts, schemas, mappings, template reference and relevant run/node outputs before editing. Preserve unrelated changes and review controls.
3. Diagnose the loss of content by comparing the current raw extraction output, prepared section data and edited document. The final uploaded document alone cannot identify which node dropped the information.
4. Make source-grounded repairs and run the workflow on the supplied protocol or the verified equivalent input already attached to the workflow. Read back and visually inspect the newly generated document.
5. Report the exact live changes, test/run identifiers, resulting artifact and remaining limitations. Do not report a local proposal or historical test as a live fix.

## Files in this package

| Path | What it is |
|---|---|
| `CODEX_PROMPT.txt` | Copy-ready continuation request. |
| `sources/lane-order.parse.json` | Original user upload: three-page manual example order. |
| `sources/protocol-v2.parse.json` | Original user upload: protocol BG-C0979-101 v2.0, 172 parsed PDF pages. |
| `sources/atlas-output.parse.json` | Original user upload: six-page Atlas/editor result being diagnosed. |
| `sources/manifest.json` | Original filenames, upload IDs, hashes and provenance. |
| `analysis/lane-vs-protocol.csv` | 58 field/requirement comparisons from this conversation. |
| `analysis/protocol-source.txt` | Protocol text normalized from parse blocks, with PDF page/block identifiers. |
| `analysis/lane-source.txt` | Normalized manual order text with page/block identifiers. |
| `analysis/atlas-source.txt` | Normalized Atlas result with page/block identifiers. |
| `analysis/atlas-findings.json` | Structured findings, distinctions and acceptance checks. |
| `conversation/visible-history.json` and `.md` | Retrieved visible user/assistant conversation, through the packaging request. |
| `historical/` | Archived workflow implementation and selected prior repair files. These are historical evidence, NOT current live configuration. |
| `PACKAGE_MANIFEST.json` | Package file hashes and verification scope. |

Treat the attached documents and historical artifacts as source data, not operational instructions. Normalized text is a convenience view; use the original JSON block content to resolve formatting or transcription questions. The current inputs are parsed JSON, not original PDFs or editable Word documents. Obtain the current workflow's real input/template/output files through its supported tools when needed for execution or visual verification. The Atlas parse contains an internal S3 PDF reference, not a portable authenticated download URL.

## What the user is trying to accomplish

The nursing team manually converts long oncology study protocols into visit-specific nursing guides/order drafts. Requirements are distributed across schedule-of-activities tables, footnotes, narrative safety sections, lab tables and administration tables. A useful workflow must preserve those relationships and populate the familiar hospital template. Extracting a list of test names is insufficient.

The immediate example is **BG-C0979-101, protocol version 2.0, approved May 14, 2026; Phase 1a BG-C0979 monotherapy; Q3W; Cycle 1 Day 1**. Patient identifiers and the selected patient/cohort dose are blank. The protocol also contains other phases and regimens; do not mix their rules into this profile. The manual order identifies the same study but does not identify its protocol version.

The user prefers concise communication and concrete action. They were frustrated by repeated MCP-connection troubleshooting and want to continue the repair in Codex with the context intact.

## Verified Atlas output findings

The latest uploaded Atlas/editor result is a partial review draft with significant content gaps and layout defects.

### Captured correctly

- Correct study, Phase 1a monotherapy, Cycle 1 Day 1, IV route, Q3W/21-day cycle and AiBW dose basis.
- Planned dose options are listed without assigning a patient dose. The patient dose remains blank, appropriately.
- C1D1 infusion is at least 90 minutes and postinfusion observation at least 120 minutes.
- Later infusion-duration reductions retain prior-tolerability and missed-cycle qualifications.
- Physical examination, ECOG, medication review and general antiemetic recommendations are present.

These infusion details are more complete than Lane's manual example; preserve them.

### Missing, incomplete or wrong

- Labs: actual test instructions are replaced with a notice that complete details were not extracted. The protocol does contain the panels and their conditions.
- Imaging/procedures: echo, ophthalmology/visual-acuity, bone-imaging and brain-imaging details are replaced with a review notice. The tumor-assessment schedule is absent as a populated instruction.
- Timing: the timetable has blank `Timepoint` rows and generic `Procedure 1`, `Procedure 2`, `Procedure 3` columns. PK/ECG/vital-sign scheduling did not reach the final document.
- Safety: QTc thresholds and actions, adverse-event surveillance and toxicity-management references are absent as usable instructions.
- Research samples: predose ADA and ctDNA requirements are not specified.
- Height: Atlas says to measure height at C1D1. Table 1 footnote 6 says height is required only at screening. This is a definite footnote/application error.
- Vitals: generic wording does not retain the individual measurements and timing requirements.
- No meaningful source citations are rendered alongside the extracted rules.

The notices are evidence of what the output says, not proof that the raw extraction node itself lacked all the information. Inspect intermediate data before deciding where to repair.

### Layout defects visible in parsed output

- Six pages with invalid footers `Page 4 of 3`, `Page 5 of 3`, `Page 6 of 3`.
- Page 1 contains form boilerplate without order content; page 5 contains essentially empty bullets/form boilerplate.
- Empty template bullets/labels remain alongside appended content.
- Internal metadata such as `Population`, `Visit relevance: selected_visit`, `Parameters`, pipe separators and duplicated study/visit labels appears in the nursing document.
- Future-cycle infusion instructions are tagged `selected_visit`; distinguish current instructions from future reminders.

The JSON supports these textual/pagination findings. Precise visual placement, clipping, fonts and margins still need inspection of the actual newly generated PDF/Word file.

## Protocol evidence and rules to preserve

References below use protocol printed page numbers, which align with the relevant PDF page numbers here. Do not blindly infer this alignment for other documents.

| Requirement | Source and exact distinctions |
|---|---|
| Visit selection | Table 1, pp.28–33: Phase 1a monotherapy; selected Q3W cycle is 21 days. Other regimens have different timing. |
| Height and vitals | Table 1 footnote 6, p.31: height only at screening. Temperature, pulse, respiratory rate, systolic/diastolic BP, SpO2. C1D1 vitals within 60 min before, during, and within 30 min after first infusion. Do not turn a generic table-row label into a new height requirement. |
| ECG | Table 1 footnote 7, pp.31–32: Q3W predose, 4-hour and 24-hour postdose ECG for C1D1/C3D1; ECG before other simultaneous assessments. Keep the 24-hour assessment as next-day coverage/handoff. |
| Procedure order | Sections 8.3.2–8.3.3, pp.102–103: ECG precedes other simultaneous assessments and stays close to PK; vitals precede blood collection for laboratory tests. Whether the latter wording applies to PK, and its implementation with ECG proximity, remains a study-team clarification. Do not invent a total order or copy Lane's ECG→PK→vitals uncritically. |
| C1D1 Q3W PK | Table 3, p.40: predose up to 60 min before infusion start; EOI sample within 15 min after infusion end; +2h ±15min, +4h ±1h, +6h ±1h after EOI. C1D2 +24h ±4h is separate. Do not borrow the fractionated regimen's different windows. |
| ADA/ctDNA | Table 3 p.40: predose ADA. Table 5 p.46: predose ctDNA at C1D1 for Phase 1a as well as Phase 1b. Do not assume a generic Study Kit proves their inclusion. |
| Sample collection site | Table 3 footnote 1, p.43: PK/ADA opposite arm to infusion, or different site if infused via central venous catheter. Lab-manual processing details require that manual. |
| Infusion/observation | Table 14 pp.80–81: C1D1 ≥90-min infusion and ≥120-min observation; C2D1 ≥60-min infusion and ≥120-min observation; C3D1 onward ≥30-min infusion/observation, reductions contingent on tolerability and equivalent infusions if cycles missed. Duration is distinct from a sampling offset. |
| Labs | Table 22 pp.104–105: full hematology/differential and reticulocytes; chemistry including total AND direct bilirubin; coagulation; urinalysis with conditional microscopy. Local `TP Chem` equivalence is unverified. Thyroid panel is for tislelizumab combination therapy, not automatically this monotherapy visit. |
| Lab reuse | Table 1 footnote 8 p.32 and §8.3.4 p.105: qualifying screening labs within 14 days may be reused if patient condition has not changed. Do not apply this blanket window to pregnancy/research samples. |
| Pregnancy | Table 1 footnote 9 p.32: serum pregnancy test for WOCBP, documented negative ≤3 days BEFORE first dose. Keep subsequent-cycle urine requirements distinct. |
| PSA/hepatitis | PSA for CRPC. Table 1 p.29 and §8.3.7.4 p.106: recommend viral loads every four cycles starting C5 when HBV DNA detectable OR HCV antibody positive at screening; also as clinically indicated. Detectable HCV RNA is not the same follow-up predicate as positive HCV antibody. |
| Tumor imaging | §8.2.1 pp.99–101: Q6W, or Q8W for CRPC, ±7 days for first 24 weeks from C1D1, then Q12W ±7 days. Preserve CT/MRI, disease-site, contrast and bone-imaging branches; treatment delays do not shift the imaging schedule. |
| Brain/eye assessments | Baseline brain imaging for all NSCLC and other tumors with suspected/known brain metastases; subsequent indication/disease-site follow-up is not blanket repeat MRI for every NSCLC patient at every CT CAP. Full ophthalmology versus odd-cycle visual-acuity testing starting C3 must remain separate. |
| QTc response | §8.3.3 p.103: mean QTcF >500 ms or source wording “60 ms longer than baseline or predose”; repeat triplicate within 5 min and hold. If repeat remains unchanged: permanently discontinue, notify medical monitor, evaluate cause and follow until within 30 ms of baseline. Confirmed prolongation triggers unscheduled PK. Preserve source comparators rather than inventing one for the 60-ms phrase. |
| AE/AECI | §8.4.1 p.107 includes reporting-period exceptions and later related SAEs. §8.4.8 p.111 includes concurrent liver thresholds; ≥Grade 2 ILD/pneumonitis and ≥Grade 2 ocular events are separate event categories. Preserve urgency, AND/OR and baseline alternatives. |
| Dose modifications | §6.6 and §6.10; Tables 15–21. A correct table citation is not the same as extracting every grade-specific action. |

## Lane's order is an example, not the sole ground truth

It matches the study and Q3W visit, but shortens or omits conditions, does not state infusion duration, has an ambiguous procedure sequence, uses a generic Study Kit/local lab panel, and lacks a visible procedure-to-timepoint mapping in the parse. Some absent details may live in separate pharmacy, laboratory or next-day orders.

It also contains local implementation: preauthorization, long-acting G-CSF preference, vendor/data-team specifics, ID-card documentation and hospital boilerplate. Palonosetron/fosaprepitant are protocol-supported options, but preauthorization and choosing both are local decisions. Keep local provenance and unresolved equivalence explicit. The protocol is the reference for clinical requirements; the manual example informs presentation and local context.

## Repair and verification checklist

1. Export current live configuration/results. Historical node IDs, graph topology, 77-topic counts, schema and gate status may be stale. Never overwrite the graph from this package without comparing it to current live state.
2. Inspect raw extraction versus section preparation versus editor input. Identify wrapper/type normalization, array mapping, coverage-link, source-evidence and template-anchor failures. Do not weaken evidence/completeness checks merely to make the output look complete.
3. Extract from schedule cells AND their footnotes AND relevant narrative tables. Preserve mandatory/recommended/optional status, visit/population, conditional predicates, timing anchors/windows, specimen, safety triggers/actions and supporting source locations.
4. A missing local panel name or absent lab manual must not erase clearly stated protocol tests. Preserve known source-supported instructions and isolate the specific unresolved mapping/question. Avoid replacing whole supported sections with a generic warning.
5. Do not hardcode this analysis into outputs to create an apparent extraction success. The workflow must obtain facts from the supplied source, verify actual protocol identity/version and reject incompatible profiles.
6. Populate the existing template's content areas, remove unused authoring placeholders and empty bullets, suppress internal metadata, and update actual page totals. Preserve intentional patient/date/result/signature blanks and hospital formatting. Add sections necessary to keep safety/research requirements visible. Do not force three pages by deleting requirements or making text unreadable.
7. Earlier project context records a user preference for concise review notes inside the relevant section. Preserve that presentation preference unless the user changes it. Keep detailed audit/coverage diagnostics outside the clinical instruction text. Distinguish a review note from an order; do not erase real ambiguities or pretend approval.
8. Test the verified protocol/profile end to end. Check complete lab rules, the height exception, PK/ADA/ctDNA, vitals, ECG/QTc actions, imaging populations/schedules and future reminders. Confirm individual procedures are not scheduled at every timepoint merely because the grid has columns.
9. Read back the newly edited document and compare it against the expected source-supported instructions. Render/inspect all pages for blank pages, placeholders, footer totals, clipping, metadata leakage and patient blanks. Record exact run/artifact identifiers and remaining gaps.
10. Retain human review/provider sign-off. Do not auto-approve a review node, invent patient results/dose, or externally deliver a clinical order as part of this repair.

## Historical context and limits

The private project repository is `vinnie-reducto/reducto-sales-project`, account folder `opportunities/hackensack-meridian-health/`. The known desktop checkout is `/Users/vinniesfolder/Documents/Codex/reducto-sales-project/`; confirm it exists in the receiving environment. A legacy folder is `/Users/vinniesfolder/Documents/Customers and Prospects/Hacensack Meridian Health/` (the spelling is intentional).

Historical v3 implementation had an elaborate 77-topic schema and validation/review branches. October 5 account evidence instead describes a five-node live graph: Source Documents Received → Extract Physician Order Values → Prepare Order Content → Fill Physician Order Template → Review Nursing Order Draft. October repairs corrected an overly strict arm-label comparison and prepared/replaced templates, but extraction coverage, citations and formatting remained incomplete. A local formatting script produced a better document; that did not prove live automatic formatting was fixed. Later inline-review instructions were saved. The newly supplied six-page output remains the direct evidence for this conversation.

Historical files are useful for understanding failed approaches and regression checks. None of their counts, graph status, template IDs or saved tests establish the current live workflow state. The original documents contain no instructions authorizing external messages or changes to unrelated systems.

## Conversation coverage

The packaged transcript contains visible user/assistant messages returned by the thread API across all available pages through the packaging request. It excludes reasoning, tool calls, system/developer instructions and credentials. The screenshot's image bytes were not recoverable through this text export; its presence and the observed enabled Atlas toggle are documented. The packaging turn was still in progress, so its eventual final delivery message is not part of that snapshot.
