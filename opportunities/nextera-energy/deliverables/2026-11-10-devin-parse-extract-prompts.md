# Preserved NextEra prompt

Source: 01a1c373-6163-72fb-aada-f3d80964a0d8; November 10, 2026. Historical prompt; this sync does not execute its instructions.

Here are two simple prompts—one for **construction bids**, one for **permits**. These focus on building the Parse + Extract pipelines and finding suitable documents.

**1. Construction bid comparison**

```text
Create a working Reducto Studio Parse + Extract demo pipeline for comparing energy-infrastructure construction bids.

First, find and download relevant public documents. Prefer official utility or government procurement sources for solar, battery storage, substations, transformers, or transmission projects.

Find one bid request and at least two supplier proposals for the same procurement. Include pricing schedules and clarifications where available. If real proposals are unavailable, use a public bid request to create clearly labeled synthetic proposals. Never present unrelated bids as competing offers.

Inspect the documents, then create the appropriate extraction schemas for the bid request and supplier proposals.

Include:
- Project/procurement ID, supplier, document type, date, and version.
- Line items: description, quantity, unit, unit price, total, and currency.
- Included scope and exclusions.
- Delivery dates or lead times.
- Payment terms, warranties, assumptions, and qualifications.
- Changes introduced by amendments or clarifications.
- Source citations for material fields.

Build and run:
Documents → Parse → Extract → structured output.

Reuse the Parse result in Extract where supported, avoiding redundant parsing. Preserve units and currencies; use null for missing information rather than guessing.

Test the output against the documents, correct extraction issues, and show one meaningful difference between proposals, such as delivery being included in one and excluded from another.

Return:
1. Source URLs and downloaded documents.
2. Pipeline link/ID.
3. Extraction schemas.
4. Sample outputs and test findings.
5. A short demo walkthrough.

Use available authorized tools to build the pipeline. If access is unavailable, explain the blocker and provide build-ready schemas and configuration. Do not claim it is built unless verified.
```

**2. Permit-obligation extraction**

```text
Create a working Reducto Studio Parse + Extract demo pipeline for extracting obligations from energy-project permits and approval letters.

First, find and download public documents from official government, environmental-agency, planning, or utility-commission sources.

Prefer one solar, battery-storage, substation, or transmission project. Find a final issued permit or approval containing conditions, plus an amendment or related approval letter if available. Prefer NextEra documents when suitable; otherwise identify the actual developer accurately.

Inspect the documents and create an extraction schema containing:

Document information:
- Project, permit ID, issuing authority, document date, version, and approval status.

An array of obligations:
- Required action or prohibition.
- Responsible party, only if stated.
- Applicable location, activity, equipment, or project phase.
- Triggering event.
- Fixed deadline or relative timing.
- Calendar/business-day basis, if stated.
- Recurrence.
- Conditions and exceptions.
- Required submission or completion evidence.
- Referenced provisions and source citations.

Build and run:
Documents → Parse → Extract → structured obligations register.

Reuse the Parse result in Extract where supported. Preserve conditional language and negation. Do not invent owners, calculate dates without the necessary inputs, or declare legal compliance. Keep amendment relationships reviewable.

Test the output against the documents. Demonstrate a fixed deadline, an event-triggered requirement, and a conditional obligation where available.

Return:
1. Source URLs and downloaded documents.
2. Pipeline link/ID.
3. Extraction schema.
4. Sample obligations register and test findings.
5. A short demo walkthrough.

Use available authorized tools to build the pipeline. If access is unavailable, explain the blocker and provide build-ready schemas and configuration. Do not claim it is built unless verified.
```
