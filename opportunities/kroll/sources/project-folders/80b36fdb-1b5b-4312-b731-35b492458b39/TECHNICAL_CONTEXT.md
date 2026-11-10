# Kroll technical and evaluation context

## Requirements established in discovery

- Preserve deal/facility/tranche relationships so repeated maturity, margin and SOFR values are assigned correctly.
- Support analyst review with source transparency and citations; retain a human-in-the-loop process.
- Use target schemas per asset class, with room to evolve them.
- Distinguish facts stated in documents from calculations, normalization policy and professional judgments.
- Support the broader historical work-product mix: PDFs, spreadsheets, presentations and other advisory files.
- Design the output for Kroll’s Databricks semantic layer, not only embedded text chunks.

The first three requirements are grounded in [August 21 discovery](sources/gong-transcript.txt); the broader work-product and Databricks intent is grounded in [Veeral’s September email](emails/1a0938c45435e794.md).

## What was discussed versus demonstrated

Reducto proposed Deep Extract with contextual field descriptions and a system prompt for multi-pass reasoning. This was a proposed solution to the multi-facility problem, not a validated result on Kroll data. The customer also asked about changing schemas without reparsing, retention of parse job IDs, and spreadsheet formula/semantic relationships. The historical call discussed 12-hour default retention and a persist-results setting. Revalidate current product behavior and policy before making new commitments; the call is historical evidence, not current product documentation.

Lea said the demonstrated fields differed from Kroll’s emphasis, although the source-document extraction approach looked useful. The next evaluation should use their actual schema and facility-selection criteria.

## Existing assets

| Asset | Use and limitation |
|---|---|
| [Updated demo guide](https://docs.google.com/document/d/1JUKij0LlxrpGUBMg07OlD1V72-_AqGxBEYm1gG4jovs/edit) / [local text](sources/demo-guide.txt) | August 20 talk track; legal terms, borrower reporting and covenant monitoring; distinguishes 10-K enrichment from core private credit |
| [Credit-agreement pipeline](https://studio.reducto.ai/pipeline/k975jtkkjyp8jrf12te1gp6ddd8cs8m0) | Internally prepared public examples including 1-800-Flowers, Innovative Solutions & Support, Barnes & Noble; live state not re-tested |
| [10-K pipeline](https://studio.reducto.ai/pipeline/k9778xjtvz6zarv850dvyvf1h58cs39q) | Public-company enrichment/demo asset; live state not re-tested |
| [Pipeline build guide](sources/pipeline-build-guide.md) | Existing internal instructions; not proof all steps were implemented or accepted |
| [Semantic-layer brief](sources/semantic-layer-brief.md) | Historical prep; read in light of later customer clarification |
| [Historical account POV](sources/historical-account-pov.md) | July 7 research and hypotheses; public-company claims were not independently refreshed |
| [SE-281](https://linear.app/reducto/issue/SE-281/kroll-inc-call-with-customer-parse) | Customer call support, marked Done August 26 in Slack; not an evaluation completion |

## Proposed evaluation

Start with a small approved set containing a standard agreement, a multi-tranche agreement, an amendment, and known difficult examples. Obtain the target schema, target facility and labeled expected output before scoring.

Evaluate field correctness and facility association separately. Include citation correctness, missing/ambiguous-value behavior, amendment lineage, analyst correction time and repeatability. Track sign, currency, scale, period and scope for financial figures. Agree thresholds with Kroll; none were found in the sources.

Keep reported source facts separate from governed calculations and judgment. For the broader work-product layer, define entities, relationships, lineage and permissions with Kroll’s Databricks owner before promising a firmwide architecture. Excel formula relationships and cross-document reasoning deserve explicit tests rather than an assumption that ordinary parsing covers them.
