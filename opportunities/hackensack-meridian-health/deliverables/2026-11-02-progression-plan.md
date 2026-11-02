# HMH progression plan — November 2, 2026

This is a recommended action plan, not customer-approved scope or a CRM update. Current state is Scope / Pipeline, $50,000, January 15, 2027, verified in Salesforce and Attio today. Ryan is the user's solutions engineer.

## Objective for the November 2 reconnect

Secure agreement on what makes the output ready for Mike, a dated Mike evaluation, owners/dates for missing materials, and the budget/governance discovery needed to scope a small evaluation. Avoid another open-ended product demonstration.

Suggested 30 minutes: 5 minutes revalidate priority and target decision; 10 review the actual order/Office editing experience; 10 agree Mike's evaluation, amendment case and input owners; 5 confirm budget route and next dates. This agenda is proposed; the invitation has no agenda text.

## Work in parallel

| Workstream | Recommended owner | Concrete deliverable / evidence needed |
| --- | --- | --- |
| Output usability | Ryan with Lane and Mike | Visual review of the actual latest Word draft; preserve mandatory content, decide what belongs in the visit guide versus source/reference material, and make density/page breaks usable. Eighteen pages versus the three-page example is an explicit adoption issue. |
| Clinical/source interpretation | HMH nurse and authorized study/provider reviewer; Ryan coordinates | Resolve ECG timing anchors, PK/vitals sequence, local timing matrix, chemistry panels, kits, and manual dependencies. Explicitly distinguish baseline/conditional/ongoing requirements from selected-visit instructions. Document who can approve and how provider sign-off differs by artifact. |
| Reproducible implementation | Ryan, Josh for context, Alina subject to confirmed capacity | Scope remaining extraction/assembly/editor changes. Re-run the exact supported profile; check source identity/version guards and a fresh document/version before claiming generality. Current verification includes embedded version-specific excerpts. Decide support, hosting/access and handoff ownership through IT discovery rather than assuming an integration. |
| Amendment proof | Ryan plus Mike/Lane | Obtain original protocol, actual amendment, affected original orders, and expected changed output; identify impact across visits; preserve unaffected content and human edits; show version/change evidence and human reapproval. This is a proposed test, not an implemented capability. |
| Input completion | Lane coordinates HMH | Confirm the authoritative blank template versus existing example/reconstruction; obtain customer amendment pair, relevant pharmacy/lab manuals and approved local instructions. Each gap needs a named source owner and achievable date. |
| Business baseline | Vinnie with Lane/Mike | Active studies, new protocols/year, typical pages, visit orders/study, amendments/year, orders affected/amendment, actual drafting/correction/review time, loaded cost and capacity constraints. The earlier 3–4-hour denominator cannot be assumed. |
| Commercial/governance | Vinnie with Lane and named budget/IT owners | Confirm budget owner, available funding, submission cutoff, IT/council/steering dates, required materials and procurement/security/contract path. Identify whether one-study evaluation is acceptable, paid/unpaid terms, delivery scope and approval decision it would enable. No agreed pilot exists. |
| Internal alignment | Vinnie/Ryan with product leadership | Confirm Alina's capacity/scope and Ryan/Josh handoff; reconcile $50K CRM versus $117K tracker; propose current CRM next step/date and tracker corrections for later authorized writeback. |

## Proposed evaluation contract

Begin with one agreed study/visit and one paired amendment case, then agree the breadth needed to establish usefulness across HMH's actual orders. A one-visit demonstration alone does not validate all approximately 12 example visit orders.

Before execution, agree the test corpus, expected requirements, reviewers, criticality definitions, timing target, permitted local inputs and failure handling. Suggested criteria to negotiate:

- All agreed clinically critical requirements retained, supported by the correct protocol/version/page and applicable visit/population.
- Conditions, exceptions, timing anchors/windows, procedure sequencing and safety follow-up preserved; missing/ambiguous inputs visibly routed to the appropriate reviewer.
- Familiar editable output accepted by Mike after actual visual/clinical review; record correction effort rather than counting generation alone as success.
- The real amendment changes the expected orders/lines, preserves unrelated content and local edits, and produces a reviewable version/change record.
- Human review and required provider authorization remain explicit, including return/correction paths.
- Measured end-to-end drafting + correction + review time improves against an agreed customer baseline without increasing correction burden.
- Results review occurs on an agreed date, with a defined go/no-go decision and decision owner.

Do not invent an accuracy percentage or promise a time-savings number before agreement. Assembly checks, quote matches and model coverage counts are diagnostic measures, not clinical accuracy scores.

## Evidence for moving beyond Scope

A sensible proposed next-stage milestone is a customer-agreed technical/business evaluation with Mike engaged, representative inputs, success criteria, named owners and dates, preliminary economics and a verified approval route. Map that evidence to the team's actual stage rules before changing the CRM. Technical repairs alone do not establish a stage transition.

For an approved pilot or commercial proposal, additionally obtain customer acceptance of evaluation results, a budget sponsor, bounded implementation/support effort, pricing aligned with verified usage, and confirmed governance/procurement sequencing.

For later negotiation/close, require the actual approved buying/contracting path and a credible customer decision date. January 15 is currently seller planning, not a customer deadline.

## Business-case model to validate

Annual labor benefit = initial-order drafting/correction time avoided across new studies + amendment rework time avoided across affected orders − remaining review/maintenance effort, multiplied by an agreed loaded hourly cost. Model implementation/support and product cost separately.

Any recruitment capacity benefit is an additional hypothesis to validate. The illustrative $8,372 sponsor reimbursement does not establish profit, universal reimbursement or incremental enrollments attributable to Reducto.

## Technical evidence boundaries

The retained repair test is BG-C0979-101 v2.0, Phase 1a monotherapy, Q3W, C1D1. It produces 54 distinct prepared instructions and 14 timing rows. The final document read-back retains all after excluding repeated continuation boilerplate; 49 matched before that exclusion, 54 after. Fourteen timing rows match; execution cells remain blank. Footers report 18 pages consistently.

Source audit: 78 coverage keys, model labels 64 supported/5 partial/9 unresolved; 104 normalized literal quote matches and seven requiring quotation cleanup/review. No structural linkage issues reported. These are saved diagnostic results from the repair session, not a new clinical audit performed for this handoff.

The 18-page output has not received visual/usability approval. Manual review is unapproved, multiple local/manual inputs remain open, and broader profiles/amendment handling remain unvalidated.

See [source coverage](../sources/2026-11-02-ryan-brief/coverage.md), [Slack message](2026-11-02-ryan-slack-update.md), and [repair report](2026-11-01-atlas-repair/README.md).

