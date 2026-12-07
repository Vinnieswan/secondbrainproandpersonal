---
name: followup
description: Draft the follow-up email for an account after a call. Shortcut for the reducto-customer-followup skill with the account's snapshot and newest evidence loaded first.
argument-hint: <account> [meeting]
disable-model-invocation: true
---

# Follow-up (shortcut)

1. Resolve the account and read the snapshot at the top of `opportunities/<slug>/CURRENT.md` plus the newest call transcript and this account's items in `commitments/open.md`. If the call hasn't been debriefed yet, run `.agents/skills/debrief/SKILL.md` first (it's quick and keeps the commitments right).
2. Then follow `.agents/skills/reducto-customer-followup/SKILL.md` exactly: Vinnie's three-section format, nothing invented, saved as a Gmail draft, never sent.
3. Put the draft link in the commitment item it fulfils (status "drafted, not sent") and in the account's dated log.
