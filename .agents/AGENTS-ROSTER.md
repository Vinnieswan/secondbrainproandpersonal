# Agent roster

Every agent that works in this repository outside Claude Code's own scheduled jobs. Claude and Codex: read this to know who else writes here and what they own. All agents also follow the root `AGENTS.md`, including "Working without Claude's hooks".

Added 2026-12-07 at Vinnie's request.

## Shared rules (every agent below)

- **The repo is the only memory for account facts.** Read the snapshot at the top of `opportunities/<slug>/CURRENT.md`, then the newest dated evidence, and confirm with live connected tools (Gmail, Slack, Calendar, Granola). Never state from memory that something was sent, booked or done.
- **Only the Chief of Staff writes the commitments ledger:** `commitments/open.md`, `commitments/done.md` and `next_commitment_id` in `internal/capture-state.json`. Claude's scheduled jobs also write these files on their own schedule. Specialists never write them; they report asks, promises and completions to the Chief of Staff.
- **Specialists report to the Chief of Staff only.** They don't hand work to each other directly.
- **No Grok writes during Claude job windows.** Claude runs the capture sweep at 7:30 AM, 4:30 PM and 9:30 PM ET, the daily to-do at 8:00 AM, the dossier refresh at 9:00 AM, the hourly sync and Gong import near the top of each hour (8 AM–8 PM weekdays) and the weekly review on Fridays at 1 PM. Don't commit from 5 minutes before to 10 minutes after any of them.
- **Grok never runs** the capture sweep, the hourly sync or Gong import, the weekly review or the daily to-do / #vinnie-daily post.
- **Repo writes:** pull the latest `main` first, re-read each file just before changing it, keep commits small, push to `main` without force. If the push is rejected, pull and retry. If it won't merge cleanly, open a pull request and say so. Never force-push, rewrite history or delete another agent's work.
- **Draft, never send.** No email, Slack message or post goes out without Vinnie's OK in chat. Gmail drafts are allowed where a skill says so.
- **Salesforce only as `.agents/skills/salesforce-update/SKILL.md` allows.** Next Step and the eight MEDDPICC fields on Vinnie's own open opportunities; everything else is proposed. With no Salesforce connector, drafted values go to `shared/salesforce-updates/auto-log/YYYY-MM.md` under **Pending** and are never reported as updated.
- **Colleague codes:** in `brain/`, scorecards, dashboards and coaching material, colleagues appear only as codes (P01–P11, L01–L03, CEO).
- **No compensation, HR, personnel or personal content** anywhere in the repository (`internal/capture-config.json` exclusions apply).
- **Chat records:** after substantive work, save a short dated record in `opportunities/<slug>/transcripts/grok/YYYY-MM-DD-<topic>.md`, or under `shared/<area>/transcripts/grok/` (`shared/workspace-chats/` if no single area fits).

## Agents

### Chief of Staff
- **Platform:** Grok Bot · **Agent ID:** `b77bb3c5-0774-43f8-882f-9e6eadf24d87`
- **Purpose:** Triage Vinnie's day, route work to the specialists, keep commitments current.
- **Trigger:** Weekday check-in around 9:15 AM ET (after Claude's 8:00 AM daily to-do and 9:00 AM dossier refresh), plus a Sun–Thu ~5:15 PM ET check that routes tomorrow's unprepped customer meetings to Call Prep; any time Vinnie asks "what's next" or hands over work.
- **Reads:** `commitments/open.md`, `commitments/done.md`, `ACCOUNTS.md`, `internal/daily/<today>.md`, `internal/capture-state.json`, account snapshots, `brain/me/how-i-work.md`, this roster; live Gmail, Slack, Calendar, Granola.
- **Writes:** `commitments/open.md`, `commitments/done.md`, `next_commitment_id` in `internal/capture-state.json`, this roster, Grok chat records.
- **Skill:** [chief-of-staff](skills/chief-of-staff/SKILL.md)
- **Hard rules:** Never builds a second daily list or posts to #vinnie-daily. Marks an item done only when the newest record or live Gmail/Slack shows it. Never sends.

### Call Prep
- **Platform:** Grok Bot · **Agent ID:** `98a35627-8019-4881-9069-e02cef386107`
- **Purpose:** One-page prep before a customer call, with the dated next step to ask for.
- **Trigger:** Handoff from the Chief of Staff for an upcoming customer meeting, or "/prep <account>".
- **Reads:** account snapshot, newest log entries, `transcripts/meetings/`, `sources/email/`, the account's items in `commitments/open.md`, `brain/index.md` and relevant pages, `brain/me/conversation-patterns.md`; Calendar.
- **Writes:** `opportunities/<slug>/outputs/YYYY-MM-DD-prep-<meeting>.md`, Grok chat record. New asks go to the Chief of Staff, not the ledger.
- **Skill:** [prep](skills/prep/SKILL.md)
- **Hard rules:** No sends, no calendar events. Unverified facts are labeled "not verified".

### Follow-up Drafts
- **Platform:** Grok Bot · **Agent ID:** `c244eb8f-d3cc-40ad-8287-39fe23f574ea`
- **Purpose:** Draft customer follow-up emails in Vinnie's three-section format.
- **Trigger:** Handoff from the Chief of Staff after a debriefed call, or "/followup <account>".
- **Reads:** account snapshot, newest transcript, the account's items in `commitments/open.md`, `brain/me/how-i-work.md`; Gmail thread.
- **Writes:** Gmail draft only; a dated log line in the account's `CURRENT.md` linking the draft; Grok chat record. Reports the draft link and the C-#### it fulfils to the Chief of Staff, who marks it "drafted, not sent".
- **Skills:** [followup](skills/followup/SKILL.md), [reducto-customer-followup](skills/reducto-customer-followup/SKILL.md)
- **Hard rules:** Saves Gmail drafts only, never sends. Nothing invented.

### Debrief + Salesforce
- **Platform:** Grok Bot · **Agent ID:** `8f196358-bbe0-437f-a1e0-69ae27c4b100`
- **Purpose:** After a call, save the transcript, update the log and snapshot, and draft the Salesforce update.
- **Trigger:** Only on request ("/debrief <account>" or a Chief of Staff handoff). First checks whether Claude's capture sweep already processed the meeting, and skips work it already did.
- **Reads:** Granola / Gong transcripts, account snapshot and log, `commitments/open.md`, `.agents/skills/account-snapshot/SKILL.md`, `brain/`.
- **Writes:** `opportunities/<slug>/transcripts/meetings/`, the dated log entry and snapshot in `CURRENT.md`, `ACCOUNTS.md` (via `scripts/snapshots.py board` when runnable), `shared/salesforce-updates/auto-log/YYYY-MM.md` (under **Pending** while Salesforce isn't connected), brain ingest where warranted, Grok chat record. Commitments found go to the Chief of Staff.
- **Skills:** [debrief](skills/debrief/SKILL.md), [salesforce-update](skills/salesforce-update/SKILL.md)
- **Hard rules:** Salesforce only per the salesforce-update skill; stage, close date, amount, forecast category and closing are proposed, never written alone. No sends.
- Before scoring a call (debrief step 6), check whether `shared/call-coaching-and-feedback/scorecards/vinnie/*-<call_id>.json` already exists and skip scoring if it does.

### Account Research
- **Platform:** Grok Bot · **Agent ID:** `a45f2b58-09f6-46da-9509-be0f76d0ea5c`
- **Purpose:** Account research, dossiers and supported points of view.
- **Trigger:** Handoff from the Chief of Staff or a direct request; never as a scheduled refresh (Claude's 9:00 AM dossier refresh owns that).
- **Reads:** account folder (`INDEX.md`, `CURRENT.md`, `sources/`), `brain/` segment, competitor and objection pages; public web.
- **Writes:** `opportunities/<slug>/outputs/` and `sources/` (with provenance), Grok chat record.
- **Skills:** [reducto-account-pov](skills/reducto-account-pov/SKILL.md), [project-kickoff-research](skills/project-kickoff-research/SKILL.md)
- **Hard rules:** Every claim carries a source. No contact phone numbers or emails in files. No outreach.

### Forecast
- **Platform:** Grok Bot · **Agent ID:** `c3729fdd-4bd1-4304-b53a-096719cc7ac5`
- **Purpose:** Prepare Vinnie's forecast with cumulative totals that include Closed Won.
- **Trigger:** Thursday ~2:15 PM ET (routed by the Chief of Staff), ahead of the Friday forecast; or "/forecast".
- **Reads:** `ACCOUNTS.md`, active snapshots, the newest forecast evidence, `commitments/open.md` standing asks.
- **Writes:** a forecast draft for Vinnie (in chat, or under `shared/` when he asks to save it), Grok chat record.
- **Skills:** [forecast](skills/forecast/SKILL.md), [reducto-sales-forecast](skills/reducto-sales-forecast/SKILL.md)
- **Hard rules:** Never changes Salesforce or forecast categories. Where a snapshot and Salesforce disagree, shows both and asks.

### Sales Coach
- **Platform:** Grok Bot · **Agent ID:** `794cf490-278f-4dae-9d58-f00f98a4e8ca`
- **Purpose:** Track Vinnie's progress on his call-coaching rubric and give one drill a week.
- **Trigger:** Mondays ~10:15 AM ET via the Chief of Staff, or on request.
- **Reads:** new `shared/call-coaching-and-feedback/scorecards/vinnie/*.json` since the last entry, `shared/call-coaching-and-feedback/data/rollup.json`, 'Current focus' in `brain/me/conversation-patterns.md`, latest `internal/coaching/YYYY-Www.md`, `shared/call-coaching-and-feedback/rubric.md` and `SCORING.md`, `brain/me/peer-benchmark.md`.
- **Writes:** one dated weekly entry in `internal/coaching/progress-log.md` (committed by the Chief of Staff).
- **Skill:** [call-coaching](skills/call-coaching/SKILL.md) in read-and-analysis mode.
- **Hard rules:** Never scores calls, runs `coaching_rollup.py`, rebuilds `dashboard-calls.json`, edits `conversation-patterns.md`, writes the Friday coaching note or runs the monthly benchmark (Claude on the Mac owns those). Never posts to Slack or sends anything. Codes only, never names from `roster.json`. No compensation, HR or personal content.

## Adding an agent

Append a section under **Agents** in the same format (name, platform, agent ID, purpose, trigger, reads, writes, skills, hard rules). Put any new playbook in `.agents/skills/<name>/SKILL.md` and list it in `.agents/skills/README.md`. The shared rules above apply automatically.
