---
name: debrief
description: After a customer call or meeting, capture everything in one pass. Use for "/debrief <account>", "debrief the Levy call", "I just got off with DHL", "log that call". Saves the transcript, extracts what each side owes into commitments, rewrites the account snapshot, appends a dated log entry, files lessons to the brain, scores the call, and offers the follow-up draft.
argument-hint: <account> [meeting]
---

# Debrief a call

Goal: one command after a call leaves the repository fully current, with no manual note-taking.

## 1. Find the meeting
- Resolve the account (argument, sidebar section, folder, `migration/accounts.json`).
- Find the call: the most recent meeting with this customer today or the date given. Look in Granola (`search_meetings`, then `get_meeting_transcript`) and Gong (`search_calls`, `get_transcript`). Prefer the full transcript; notes and AI summaries overstate commitments (see `brain/lessons/verify-ai-call-summaries.md`).
- If Vinnie typed his own notes in chat, use them too and label them as his notes.
- If no transcript exists yet (Granola still processing, Gong not synced), say so, work from what's available, and label coverage.

## 2. Save the evidence
- Full transcript to `opportunities/<slug>/transcripts/meetings/` with provider, ID or link, meeting time, retrieval time and coverage (full transcript, notes, or excerpt). Follow AGENTS.md; skip if the Gong import already saved it.

## 3. Extract and update
1. **Commitments:** every ask of Vinnie, promise he made, and thing the customer or a colleague owes him, with dates resolved from the meeting date. Add or update items in `commitments/open.md` (format in `commitments/README.md`; next ID from `internal/capture-state.json`, then increment). Close items the call completed, with evidence, in `done.md`.
2. **Dated log entry** at the top of the log in CURRENT.md (under the snapshot): what happened, decisions, numbers, risks, with a link to the transcript.
3. **Snapshot:** rewrite it with `.agents/skills/account-snapshot/SKILL.md`. Last customer touch = this call. If the call ended without a dated next step, write "none dated — …" and point it out in your reply.
4. **Brain:** if the call taught something that generalizes (a new objection, a play that worked or failed, a segment fact), follow the ingest step in `.agents/skills/brain-maintenance/SKILL.md`. Most calls add nothing.
5. **Salesforce:** update the opportunity with `.agents/skills/salesforce-update/SKILL.md`: Next Step and MEDDPICC written and read back; stage, close date and amount changes asked in one line.
6. **Coaching:** score the call with section A of `.agents/skills/call-coaching/SKILL.md` if Vinnie led it and it's over 10 minutes.

## 4. Report and offer the follow-up
Reply in chat with:
- three to five bullets on what changed (stage, next step, risks);
- the Salesforce fields updated, and any stage, close-date or amount change waiting for a yes;
- the commitments added or closed (IDs);
- the coaching score and the one thing to do differently next time;
- "Want the follow-up email?" If yes, run `.agents/skills/followup/SKILL.md`.

Then run `python3 scripts/snapshots.py board` and `python3 scripts/workspace_sync.py --message "Debrief <account>: <meeting date>"`.

## Rules
- Never send email or Slack; offer drafts only. Salesforce changes follow `.agents/skills/salesforce-update/SKILL.md` only.
- Never score or quote content recorded after someone asked for recording to stop.
