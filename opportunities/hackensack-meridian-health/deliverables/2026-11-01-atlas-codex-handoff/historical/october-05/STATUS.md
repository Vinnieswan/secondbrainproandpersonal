# Workflow repair status

October 5, 2026. User explicitly requested the workflow fix.

## Applied and tested live

Workflow `47c7bbd0-b621-4805-905b-49a3fea4342d`: https://workflows.reducto.ai/workflows/clinical-protocol-physician-order.

- Formula node `01a0b0a5-f009-754d-91c7-a97afc463e22`: corrected arm alias in profile_supported, section_content, review_notes with explicit Extract references. Other conditions preserved.
- Edit node `01a0b06f-27f7-7128-a657-1e91e84ad2fa`: edit-after.txt saved live. Supported/unsupported branches separated; review notes follow form.
- Ten scenarios pass across all three formulas (verify-formulas.mjs). final-results.csv: profile TRUE, 11 section entries containing 18 instructions across 5 nonempty sections, 56 unresolved topics, no false mismatch message.
- Old v12 pending run and intermediate v13 test stopped without approving review. Latest run reached human review, unassigned. No clinical approval made.
- Output path ID `01a10db1-94e7-700e-b9ca-93e092335e99`; row `01a0b074-486e-7042-a63a-5ad7c227798e`.

## Remaining defect and prepared repair

New live output inserts instructions but retains all 130 original placeholders. Rendered output has 7 pages; first two inspected show clipped policy panel and mostly blank first page. End-to-end fix is NOT complete.

Cycle-1-Day-1-workflow-template.docx is repaired, derived from the user reference, with zero tokens, natural-height continuing order rows and preserved hospital/patient elements. Its single page in template-render-v4 was visually checked. Original unchanged. Compatibility normalization preserved non-body XML semantics (artifact.md and normalization-checks.json).

edit-final.txt is prepared but NOT saved live. Current live template is still user's (1).docx.

Blocker: direct browser upload requires unavailable extension file-URL permission. Native upload fallback reports Mac locked and automatic unlock failed. User asked to unlock. No security settings changed or repaired-template upload completed.

## Resume

1. Once Mac unlocked, open Edit node, Replace via native picker with Cycle-1-Day-1-workflow-template.docx in this directory. Save together with edit-final.txt, retaining five upstream references.
2. Stop superseded pending review run without approving it; run from Edit node.
3. Download fresh CSV/DOCX. Verify zero tokens, 18 available instructions, blank patient fields, review appendix, missing-citation disclosure and draft status. Render/inspect every page; fix layout before claiming completion.
4. Update current opportunity context. The 56 unresolved topics and absent citations are separate extraction limitations.

Locally-verified-review-draft.docx is ONLY an internal populated sample, not workflow output or completed deliverable. First three pages inspected; sparse continuation page needs improvement. Do not deliver as verified output.

## October 6 superseding progress

Template upload blocker resolved and repaired template saved live. See ../workflow-fix-2026-10-06/STATUS.md. Latest raw workflow output has zero tokens and all 18 instructions; a local normalized draft corrects remaining Word formatting. Normalization is not integrated into the live workflow. Current extraction has 68 unresolved coverage topics, already present before Edit-only reruns.
