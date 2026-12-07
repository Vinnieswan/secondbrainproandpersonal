---
name: opportunity-persistence
description: Save Reducto opportunity work, source evidence, meeting and conversation transcripts, and next steps to the shared private sales repository after account research, meeting preparation, drafting, or opportunity updates.
---

Use the repository's root AGENTS.md and the account's INDEX.md to locate current context. Preserve the user's deliverables, full available meeting transcripts, relevant email context, source links and conversation history in the same account folder.

Before editing, retrieve the latest shared account files when access is available. Rewrite the snapshot at the top of CURRENT.md when the work changed where the deal stands (`.agents/skills/account-snapshot/SKILL.md`), add a dated change record below the snapshot, and retain the underlying source text with provider, source ID/link, event date and retrieval time. Label incomplete retrieval, excerpts and unverified facts.

Export only user-facing conversation content. Exclude hidden reasoning, system instructions and credentials. If a full transcript cannot be retrieved, save the available session record and name the missing coverage rather than manufacturing a transcript.

After saving, sync through the repository's workspace_sync.py script on the configured Mac or through authenticated Git/GitHub tools in cloud sessions. Check that the target repository remains private. Preserve concurrent updates, stop on unresolved conflicts, and verify the remote commit before calling work synced. If sync fails, retain local work and report the specific gap.
