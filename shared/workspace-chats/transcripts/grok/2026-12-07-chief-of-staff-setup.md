# Grok chief-of-staff setup — Mon Dec 7, 2026

- **Tool:** Grok Bot · **Coverage:** session record of visible requests, results and decisions (not a full export).

## Requests
- Vinnie asked Grok Bot to act as his chief of staff with sub-agents, using this repository as its memory and following AGENTS.md, including "Working without Claude's hooks".
- He asked for best-practice notes and a proposed roster first, then approved building all six agents.

## Results
- Six Grok Bot agents created: Chief of Staff, Call Prep, Follow-up Drafts, Debrief + Salesforce, Account Research, Forecast. IDs, triggers, files and rules are in `.agents/AGENTS-ROSTER.md`.
- New skill: `.agents/skills/chief-of-staff/SKILL.md`.
- One-line pointer to the roster added to the root AGENTS.md.

## Decisions
- Only the Chief of Staff writes `commitments/open.md`, `done.md` and the commitment ID counter. Specialists report to it.
- Grok doesn't run the capture sweep, hourly sync, weekly review or daily to-do, and doesn't write during Claude job windows.
- Drafts only, no sends. Salesforce isn't connected to Grok, so Debrief + Salesforce logs proposed values under **Pending** in the auto-log.
