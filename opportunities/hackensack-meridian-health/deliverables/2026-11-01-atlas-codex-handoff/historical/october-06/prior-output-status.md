# October 6 workflow layout repair

User authorized correction after reporting that the output still looked funny. This is technical execution evidence, not clinical approval or customer acceptance.

## Saved live

Workflow `47c7bbd0-b621-4805-905b-49a3fea4342d`, Edit node `01a0b06f-27f7-7128-a657-1e91e84ad2fa`, row `01a0b074-486e-7042-a63a-5ad7c227798e`.

Uploaded the repaired zero-token `../workflow-fix-2026-10-05/Cycle-1-Day-1-workflow-template.docx` through the native file picker after the Mac became available. No security or extension permissions changed. Template storage:
`47c7bbd0-b621-4805-905b-49a3fea4342d/config/071f9171-e9d8-4d43-bfe1-43250bdbe389/Cycle-1-Day-1-workflow-template.docx`.

Saved matching Edit instructions, then refined readable formatting rules in `edit-final.txt` after first-run visual inspection. Preserved all five upstream references, human review, patient blanks, hospital panel, unsupported-profile branch, and source uncertainty.

## First template run

Superseded v14 pending review stopped without approval. v15 Edit-only run generated a new document with zero tokens and all 18 primary instructions. Rendered and inspected all five pages. Order-table overflow and blank first page were fixed, but raw pipe-separated metadata and empty labels remained; some appendix bullets extended left of the page. Evidence retained in `first-template-run/` (output ID `01a11277-e286-7192-a075-2c57b6c1c5aa`).

Stopped v15 without approving review and reran Edit with explicit readable labels, no empty metadata, exact instruction preservation, distinct visit labels, zero appendix indents, and separate gap paragraphs. Final run verification pending.

## Extraction limitations remain separate

`before-results.csv` confirms the already-existing current extraction has 18 instructions but 68 unresolved topics, superseding the older 56-topic state. This repair did not rerun extraction or change its clinical content. Supplied sources have supporting text but null PDF/printed page references; no source pages or clinical missing values were invented. No clinical approval, customer acceptance, or production readiness established.

## Verified result and remaining integration

Latest raw workflow output ID `01a1127f-8d02-7224-b262-1bb653375abe` is preserved as `workflow-generated-raw.docx`. It passes checks for all 18 primary instruction texts, all nonempty detail values, and all 71 gap IDs (68 topics + 3 questions). Zero template tokens, pipes, raw visit enums and protocol p? strings. However, Markdown bold markers are literal, content is encoded with line breaks in long single paragraphs, and the footer draft label/appendix page break were not applied. The apparent left-edge clipping in some resized tool previews was not reproduced in a full-resolution single-page view; do not treat it as confirmed source-document text loss.

`Cycle-1-Day-1-review-draft.docx` is the locally normalized version of that raw output. `normalize_output.py` splits payloads into actual paragraphs, applies true bold formatting, removes surplus empty fill paragraphs, keeps short table rows together, adds draft footer labels, and starts the review appendix on a new page. `output-checks.json` confirms no missing instruction/detail/gap text. All seven pages in `final-render-v2/` inspected; no blank pages, authoring tokens or literal bold markers. Patient and assigned-dose blanks remain. This validates layout and preservation, not clinical correctness.

The live workflow's repaired template and improved content presentation are saved. The final deterministic Word normalization is NOT integrated. The inspected Add node/Show all menu exposed Edit, Agent, Extract, Formula, structures, reviews, Export and Webhook, but no standalone code/file-processing node. No external processing endpoint was configured. Latest live review remains pending; no approval made. A future automatic solution needs a supported document-formatting integration or Edit-engine behavior change. Do not claim the raw live file equals the locally normalized deliverable.
