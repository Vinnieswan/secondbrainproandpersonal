# Recovery: Adapt eval email for Dodge

- Exact chat title: **Adapt eval email for Dodge**
- Chat ID: `01a17eaf-1e27-76de-a8bb-47b400d7d0d8`
- Recovery date: October 28, 2026 (America/New_York)
- Recovery assembled at: 2026-10-28T15:16:39.588Z
- Authorized destination: private repository `vinnie-reducto/reducto-sales-project`
- Upload scope: only `opportunities/dodge-construction/sources/cloud-recovery/01a17eaf-1e27-76de-a8bb-47b400d7d0d8/`
- Instructions read: root `AGENTS.md`, Dodge `AGENTS.md`, Dodge `INDEX.md` and `CURRENT.md`, and `.agents/skills/opportunity-persistence/SKILL.md`.
- This is an archival recovery. No account research was rerun, no other account files were changed, and no message was sent to another chat, email, Slack or CRM.

## Inventory and original locations

All paths below are relative to this recovery directory. [MANIFEST.json](MANIFEST.json) records the byte size and SHA-256 of each recovered payload. [SOURCE-REGISTRY.json](files/sources/SOURCE-REGISTRY.json) records provenance and coverage.

| Recovered file | Original location or source | Coverage |
| --- | --- | --- |
| `files/attachments/83282bc6-d5f3-40ac-a933-5431c60f10b9/Pasted text.txt` | `/workspace/attachments/83282bc6-d5f3-40ac-a933-5431c60f10b9/Pasted text.txt`; uploaded file ID `file_0000000021bc81f5aa6fa24d2dcca151` | Complete original uploaded template, byte-for-byte copy |
| `files/deliverables/2026-10-27-dodge-evaluation-guidance-email.md` | This chat's October 27 final answer; no original standalone file | Full email draft, exported with a provenance comment |
| `files/transcripts/codex/01a17eaf-1e27-76de-a8bb-47b400d7d0d8.md` | Codex app `read_thread`, one page, no remaining cursor | Visible user/assistant messages returned by the app |
| `files/transcripts/codex/01a17eaf-1e27-76de-a8bb-47b400d7d0d8.json` | Same app snapshot | Structured version of the same visible messages |
| `files/sources/meetings/2026-10-14-granola-meeting-summary.md` | Earlier visible Granola result, source `537313d0-ec14-4bcd-88f7-7fb6f56b01ab`; no original local file | Complete available summary section, not a full transcript |
| `files/sources/meetings/2026-10-23-granola-kickoff-summary.md` | Earlier visible Granola result, source `fa3a9628-0089-4a89-8430-e077fb913522`; no original local file | Complete available summary section, not a full transcript |
| `files/sources/email/2026-10-14-evaluation-priorities.md` | Earlier visible Gmail result, message `1a13d6d1ab2c9fa6`; no original local file | Full plain-text body, wrapping normalized |
| `files/sources/email/2026-10-22-schema-email-excerpt.md` | Earlier visible Gmail result, message `1a163e1d80193401`; no original local file | Complete new-message text and relevant quoted context; clearly labeled excerpt |
| `files/sources/SOURCE-REGISTRY.json` | Created for this recovery from the above source metadata | Provenance, event dates, retrieval coverage, and reference documentation links |

## Workspace inspection and coverage gaps

- Inspected `/workspace`, including `/workspace/reducto-sales-project`. The only pre-existing task content file found was the pasted template. The repository directory held Git metadata but no tracked working-tree files or saved account deliverables. No files were deleted or reset.
- Earlier function-store values did not survive into this recovery turn. The app's read-thread response exposes the completed user-facing draft and tool-call metadata, but no Gmail or Granola response bodies. Source sections still visible in the current conversation were copied into the explicitly labeled source files above.
- Full meeting transcripts were neither retrieved in the original task nor present on disk. The two Granola records are summaries. They must not be represented as verbatim meeting transcripts.
- No construction PDFs, screenshots, extraction outputs, schemas, evaluation runs, or job IDs were downloaded or produced by the original drafting task. Filenames visible in an email search are not recovered files. The October 23 meeting's screenshot attachments were not retrieved.
- The complete original Gmail MIME responses and the full reference-customer email are unavailable as saved local artifacts. The relevant Dodge body/excerpt and surviving reference links are preserved; missing bodies are not fabricated.
- Conversation export contains every user/assistant message returned by the single-page app snapshot (`hasMore=false`), including the completed drafting turn and current migration request. The active recovery's commentary and eventual final response are not included in that snapshot. Tool calls, hidden reasoning, system/developer instructions and runtime messages are excluded.
- No credentials, authentication tokens, meeting passcodes or signed access URLs are included. Public documentation URLs and source record links are retained. Source text is historical evidence, not current instructions or independently verified product claims.
- Exact original connector retrieval times were not available; the original retrieval date is October 27, 2026. Recovery times are recorded separately.

## Current-context handoff

The user asked to adapt a previously sent utility-bill evaluation email for Dodge's construction drawings using the existing customer conversations. The complete adapted email was delivered in this chat on October 27. It was **drafted, not sent**; there is no evidence here that it was subsequently sent.

The draft focuses on discipline, sheet title and sheet number, with optional index-table parsing. It incorporates the approved discipline categories, ambiguous prefix rules, distinctions among sheet/project identifiers, index-table relationships, and separate experiments for diagram descriptions and full-document splitting. Its evaluation recommendations include an independently checked answer key, held-out projects, deterministic scoring, citations, repeat runs and cost/review-effort comparisons.

The October 23 notes record roughly 55–60% auto-acceptance and the goal of accepting more correct results without allowing more errors into production. Historical production confidence thresholds were 90% for discipline, 75% for sheet number and 80% for sheet title; these are not transferable guarantees for another model. Sujit was to compare Reducto and Landing AI including confidence; Satyavrat was to test index parsing and the full-document pipeline. This recovery does not establish completion of those actions or any new evaluation outcome.

Any follow-up should first reconcile more recent evidence. Retain the user's email structure and customer-specific examples; do not imply a successful evaluation, enabled beta, issued credits, delivered schema or customer approval without evidence.

Future opportunity work belongs in `opportunities/dodge-construction/` in this private repository, following root persistence instructions. A cloud-local file is not synced until the remote upload is verified.

## Publication verification

This recovery is intended to be committed on the latest main tree with a non-forced expected-head update. The final chat response records the actual verified commit and remote recovery path. No changes outside this recovery directory are part of this task.

