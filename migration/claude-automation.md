# Claude Code automation

Set up December 2, 2026 (America/New_York) to replace the Codex automations. Both systems work on this same local clone (`/Users/vinniesfolder/Documents/Codex/reducto-sales-project`) and the same GitHub repository.

## Scheduled tasks (Claude desktop app, this Mac)

| Task ID | Schedule | Replaces | What it does |
|---|---|---|---|
| `reducto-gong-transcripts` ("Sync workspace + Gong transcripts") | Hourly, 8 AM to 8 PM, weekdays | Codex heartbeat `sync-reducto-opportunity-workspace` (every 30 minutes) | `workspace_sync.py`, `sync_personal_skills.py`, `archive_project_folders.py`, sync again; then Gong collection per `migration/GONG-TRANSCRIPTS.md` through the Gong connector (same `calls.reducto.ai` server), `import_gong_captures.py`, sync |
| `reducto-daily-dossier-refresh` ("Daily dossier refresh") | 9 AM, weekdays | Codex cloud job `daily-dossiers` | `project-kickoff-research` refresh mode, scope `both`, for every account with a baseline; accounts without one stay `needs_baseline`; `intriq-ai` excluded |

Task prompts live in `~/.claude/scheduled-tasks/<task-id>/SKILL.md`. They run only while the Claude app is open and the Mac is awake; a missed run starts at the next launch.

Not migrated: the Intriq AI monitor (paused in Codex; the user chose not to recreate it). Codex-only steps (exporting Codex threads with `read_thread`, reconciling ChatGPT projects with `list_projects`, cloud recovery with `wait_threads`) have no Claude equivalent; Claude sessions save a dated session record instead (see CLAUDE.md).

A macOS LaunchAgent was tried for the 30-minute script sync but macOS privacy controls block background jobs from reading ~/Documents, so the scripts run inside the hourly Claude task instead.

## MCP servers added to Claude Code (user scope)

`reducto-studio` (studio.reducto.ai), `reducto-office` (office.reducto.ai), `reducto-atlas` (api.workflows.reducto.ai), `reducto-atforce` (atforce-mcp.reducto.ai). Each needs a one-time sign-in. Gong, Gmail, Slack, Calendar, Drive, Granola, Circleback, Attio, Nooks, Clay and Notion come from the user's Claude connectors.

## Skills

`.claude/skills` is a local, git-ignored link to `.agents/skills`, so repository skills load in Claude Code on this Mac.

## Cutover

Until the Codex heartbeat and the Codex cloud `daily-dossiers` job are paused in Codex, both systems run. That is safe (imports deduplicate by call ID and `workspace_sync.py` merges) but duplicates work.
