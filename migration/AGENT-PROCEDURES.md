# Agent procedures (reference)

Detailed procedures moved out of the root AGENTS.md on 2026-12-07 to keep it short. They still apply; AGENTS.md links here. Text is unchanged from AGENTS.md as of that date.

## Desktop project inventory and folder archiving

For desktop persistence, refresh the app project inventory so newly created projects are not missed. Preserve new mappings in the registry, resolve ambiguous identities before assigning customer facts, and run `python3 scripts/archive_project_folders.py` after synchronization. It preserves local files and divergent versions without changing source Git repositories. Add concise account identity and canonical-path guidance to new writable project folders after preserving existing instructions. Never claim that a local file or GitHub commit automatically updates cloud project settings.

## Personal skill import

On this Mac, after the initial workspace sync, run `python3 scripts/sync_personal_skills.py` to import new or changed personal skills from the roots in `migration/custom-skill-sources.json`. This includes the user's `.agents/skills`, `.codex/skills`, `.claude/skills`, and Reducto Skills authoring folders. Run workspace_sync.py again afterwards to publish the imported files and manifest. The importer never modifies originals or propagates source deletions. It preserves different same-name copies under `migration/skill-variants/`, excludes bundled/plugin caches and credential files, and redacts recognized embedded credentials. A cloud-only edit is retained; if both source and repository diverge, stop and reconcile without overwriting either version. Inspect the import report and `migration/custom-skill-manifest.json`; do not claim every arbitrary folder on the computer is watched.

## Codex chat history export

When full chat history is available through the app's read-thread tool, export it to `transcripts/codex/<thread-id>.md` and JSON, including all returned pages. Never export hidden reasoning, system/developer instructions, credentials, authentication tokens or session secrets. When full history is unavailable, save a dated session record of the visible user requests, results and decisions and explicitly identify the coverage gap. Continue preserving originals elsewhere until their exports are verified.

## Desktop heartbeat history checkpoints (Codex chats)

Read `.sync/chat-checkpoints.json` before exporting chats. Normalize app `updatedAt` values to seconds when comparing them; some entries use milliseconds. Resolve account ownership with `migration/accounts.json`, `migration/transcript-index.json`, and the chat's project or working directory. Inspect projectless opportunity chats before assigning them. Skip unchanged chats and preserve existing histories.

For changed chats, use paginated `read_thread` and retain only visible user/assistant messages. Stop at an already preserved history boundary or exhaust pagination. Save sanitized captures under `.sync/chat-exports/<thread-id>.json`, following the existing capture schema, then run `python3 scripts/merge_chat_exports.py`. It appends missing messages to canonical JSON/Markdown exports and updates the transcript index and local checkpoints. Never place raw tool results, reasoning, or system/developer content in these inputs.

An oversized individual turn can remain unavailable even at one turn per page. Preserve the earlier recovered history and a `wait_threads` completion snapshot, document the exact gap, and retain partial status in the checkpoint. Do not repeatedly export or retry an unchanged oversized migration turn; retry if the chat changes or the export capability changes. File-recovery completion and conversation-export completeness are separate claims. Run workspace_sync.py again after saving histories and account updates.

## Cloud tasks: sync rules

In a cloud task, use authenticated Git or the GitHub connector. Fetch the latest main head, preserve its complete tree, commit only this task's files, and use a non-forced ref update or expected-head lease. If another writer moves main, reread and reconcile its updates before retrying. Never force-push, reset away user work, or overwrite another account's files. Cloud migrations must target only their named account folder. Existing cloud sessions need to read these instructions explicitly; updating GitHub does not inject them into already-running chats.

## Gong collection detail

Save full available text transcripts and provenance in each verified account's `transcripts/meetings/gong/`, then link the call index from INDEX.md and reconcile dated findings into CURRENT.md. Text belongs in this private GitHub repository. Do not fetch recording media merely to archive transcripts. Do not label the ordinary Gong plugin's synthesized answers as full transcripts, assume historical snippets are complete, or claim all calls were imported without exhausting the source's accessible pagination. Keep unavailable calls and ambiguous account matches explicit. An unavailable MCP connection must remain pending, not be reported as a successful import.
