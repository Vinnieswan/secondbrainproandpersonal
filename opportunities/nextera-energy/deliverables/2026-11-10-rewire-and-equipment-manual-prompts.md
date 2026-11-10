# REWIRE clarification and equipment-manual demonstration prompts

Source: visible chat 01a1c373-6163-72fb-aada-f3d80964a0d8, retrieved November 10, 2026. Proposed demonstration, not a completed pipeline or verified NextEra need. Referenced screenshot unavailable; source links retained as supplied.

**Yes—equipment manuals provide a concrete way to demonstrate how Reducto could support NextEra’s field-work and maintenance applications.** The value is making the correct equipment information accessible, with the model, document version, units, and source intact.

This is a plausible connection to REWIRE and Conduit, though we haven’t confirmed a manual-processing gap in those applications.

I found an **official 92-page SMA Sunny Highpower PEAK3 operating manual** covering multiple inverter models, technical specifications, and troubleshooting tables. That makes it a useful demonstration document; we should not imply NextEra uses these particular models. [View manual](https://files.sma.de/downloads/SHPxxx-US-21-BE-en-10.pdf)

The pipeline would demonstrate:

| Capability | What we would show |
|---|---|
| **Parse** | Preserve headings, tables, footnotes, and references across a long technical manual |
| **Extract equipment information** | Associate specifications with the correct model and operating conditions |
| **Extract troubleshooting information** | Keep event codes connected to their descriptions and manufacturer guidance |
| **Source verification** | Let a reviewer inspect the original passage supporting each extracted value |

**A Studio pipeline is sufficient for this demonstration.** We don’t need to add Atlas unless a separate review or document-management need emerges.

Here’s a prompt for Devin:

```text
Create a working Reducto Studio Parse + Extract demo pipeline for equipment manuals relevant to energy infrastructure.

PURPOSE
Demonstrate how Reducto can turn long technical manuals into accurate, model-specific, source-linked information for maintenance applications and internal AI tools.

This is a proposed NextEra demonstration. Do not claim that NextEra uses the sample equipment or has a confirmed manual-processing problem.

DOCUMENTS
Start with this official SMA solar-inverter operating manual:
https://files.sma.de/downloads/SHPxxx-US-21-BE-en-10.pdf

Find one additional official manufacturer manual for comparable energy equipment to test generalization. Record each document’s URL, manufacturer, date/revision, and applicable models. Download the documents when tools permit.

PIPELINE
Documents → Parse → Extract → structured output.

Preserve the full parsed content for downstream retrieval. Reuse the Parse result in Extract where supported rather than parsing redundantly.

SCHEMA
Inspect the documents and create a schema with:

1. Document and equipment identity:
Manufacturer, product family, applicable models, document title, document ID, revision, publication date, and stated firmware applicability.

2. Technical specifications:
Model, parameter name, value, units, operating conditions, qualifications, and source citation.

3. Troubleshooting:
Event/fault code, applicable models, description, stated possible causes, manufacturer-provided guidance, prerequisites or warnings, and source citation.

4. Maintenance:
Task, interval or triggering condition if explicitly stated, applicable models, qualifications, and source citation.

Keep model variants separate. Preserve units, footnotes, conditions, and warnings. Do not invent serial numbers, maintenance intervals, diagnoses, or repair instructions. Flag ambiguity and conflicting source information.

DEMO AND TESTING
Show:
- A specification correctly associated with its model.
- A troubleshooting entry with its supporting source.
- A condition or footnote that changes how a value should be understood.
- A requested field that is absent and remains null.

Validate selected outputs against the actual pages. Report errors and limitations rather than claiming perfect accuracy.

DELIVERABLES
Return the pipeline link/ID, schemas, source documents, sample outputs, test findings, and a five-minute demo walkthrough.

Build with available authorized tools. If access is unavailable, provide build-ready configuration and explain the blocker. Do not claim completion without verifying the pipeline runs.
```

---

Paste this into Claude Design:

```text
Revise the REWIRE paragraph beneath “Why NextEra cares” so a reader unfamiliar with the initiative understands what it is and why it matters to Reducto.

Replace the existing sentence with a compact subsection titled:

“What REWIRE is—and where Reducto could fit”

Use this content, editing lightly for space:

“REWIRE is NextEra’s company-wide AI transformation initiative, supported by a partnership with Google Cloud. It has two purposes: improve NextEra’s own operations and develop AI products that can be sold to other energy companies.

Public examples include Conduit, which supports field-worker productivity, and GridComposer, which helps coordinate generation, fuel dispatch, and maintenance decisions.

Reducto’s potential role is to supply accurate, source-linked information from documents to these existing applications and workflows. Our geotechnical, bid-comparison, and permit-extraction proposals fit that broader direction, but their inclusion in REWIRE is unconfirmed.”

Design requirements:
- Keep this within the existing “Why NextEra cares” section.
- Use two short paragraphs plus a visually distinct “Potential Reducto role” line if that improves scanning.
- Preserve the two-page limit and current typography.
- Do not add a slide or a large new section.
- Do not suggest that NextEra needs a new AI platform or that Reducto is already part of REWIRE.
- Cite NextEra’s Q1 2026 earnings remarks, pages 13–14, using the brief’s existing numbered-source style.

Source:
https://www.investor.nexteraenergy.com/~/media/Files/N/NEE-IR/reports-and-fillings/quarterly-earnings/2026/Q1%202026/Q1%202026%20Earnings%20Script%20vF.pdf
```
