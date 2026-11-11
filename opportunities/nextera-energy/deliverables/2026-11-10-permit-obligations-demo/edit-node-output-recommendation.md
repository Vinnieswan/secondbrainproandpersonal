# Recommended Edit-node deliverable

November 10, 2026 (America/New_York). Recommendation only; no Edit node or workbook has been created.

User asked what the Edit node should write to support the permit-obligations use case. Recommend a **Permit Obligations Register (.xlsx), one workbook per project**, produced from a shared Excel template after the completed project determination.

1. **Project determination:** project/permit identity, packet assessment, concise summary, key findings and next actions.
2. **Obligation register:** one row per source candidate, with action/prohibition, applicability, triggering event, fixed or relative timing, stated day basis, frequency, explicit responsible party, required evidence, conditions/exceptions, document/version, source location and unresolved flag. Preserve overlapping versions rather than silently deduplicating.
3. **Questions and amendments:** unresolved timing/reference issues, potentially duplicated or changed provisions, and the specific information or decision needed.
4. **Source documents:** title, issuer, date, version, final/draft/correspondence status, source link and excerpt coverage.

Use the existing completed determination and full candidate register as inputs. The Edit node formats the deliverable and carries forward source citations and qualifications. Do not invent owners, fill missing trigger dates, calculate deadlines, or label the register human-approved/compliant. No intermediate review gate is added.

Demo payoff: open a project's workbook, read its determination, filter the register to preconstruction or event-triggered duties, and follow a source citation. This supports specialist verification and transfer into an existing tracker; no measured time saving is claimed.

Atlas MCP guidance checked this turn: Edit supports an uploaded shared template and XLSX output, with deepEdit enabled for spreadsheets. This is capability guidance, not a completed execution.

Coverage: records this advisory exchange; the active turn's final message is not yet part of the canonical chat export.


Update November 10, 2026: the user selected Word instead of Excel. The completed implementation is documented in [word-output/README.md](word-output/README.md).
