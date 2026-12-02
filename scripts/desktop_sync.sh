#!/bin/bash
# 30-minute desktop sync for the Reducto sales workspace (replaces the
# script-only parts of the Codex "Sync Reducto opportunity workspace" heartbeat).
# Run by the macOS LaunchAgent ai.reducto.sales-desktop-sync. Needs no AI:
# GitHub sync, personal-skill import and mapped project-folder archiving.
# Gong transcript collection runs separately as a Claude scheduled task.
set -u
REPO="/Users/vinniesfolder/Documents/Codex/reducto-sales-project"
LOCK="$REPO/.sync/desktop-sync.lock"
export PATH="/usr/local/bin:/opt/homebrew/bin:/usr/bin:/bin:$HOME/.local/bin"

cd "$REPO" || { echo "$(date '+%F %T') cannot open $REPO"; exit 1; }
mkdir -p "$REPO/.sync"

# Skip if a previous run is still going; clear a lock left by a crashed run.
if [ -d "$LOCK" ] && [ -n "$(find "$LOCK" -maxdepth 0 -mmin +60 2>/dev/null)" ]; then
  rmdir "$LOCK" 2>/dev/null
fi
mkdir "$LOCK" 2>/dev/null || { echo "$(date '+%F %T') previous run still active; skipping"; exit 0; }
trap 'rmdir "$LOCK" 2>/dev/null' EXIT

echo "=== $(date '+%F %T') desktop sync start"
status=0
python3 scripts/workspace_sync.py || status=$?
if [ $status -eq 0 ]; then
  python3 scripts/sync_personal_skills.py || status=$?
  python3 scripts/archive_project_folders.py || status=$?
  python3 scripts/workspace_sync.py --message "Desktop sync: skills and project folders" || status=$?
fi
echo "=== $(date '+%F %T') desktop sync end (exit $status)"
exit $status
