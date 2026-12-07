@AGENTS.md

## Claude Code notes

- AGENTS.md above is the shared source of truth for Codex and Claude. Put workspace-wide rules there, not here.
- When a session starts inside `opportunities/<account>/`, that folder identifies the active account. Read its AGENTS.md, INDEX.md and CURRENT.md before account work.
- Repository skills live in `.agents/skills/`. On this Mac, `.claude/skills` is a local, git-ignored link to that folder, so they load as Claude skills. If one is missing from the skill list, read its SKILL.md directly.
- Claude chats are exported automatically to the account's `transcripts/claude/` (see "Claude chat export" in AGENTS.md), so no manual session record is needed for them. For other Codex-specific features with no Claude equivalent, save a dated session record of the visible requests, results and decisions instead, and note the coverage gap.
