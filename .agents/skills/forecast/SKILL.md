---
name: forecast
description: Build Vinnie's quarterly or weekly forecast. Shortcut for the reducto-sales-forecast skill, starting from ACCOUNTS.md and each deal's snapshot.
argument-hint: [quarter] [as-of date]
disable-model-invocation: true
---

# Forecast (shortcut)

1. Run `python3 scripts/snapshots.py check` and refresh any active snapshot that warns it is stale (`.agents/skills/account-snapshot/SKILL.md`). The forecast is only as good as the snapshots.
2. Start from `ACCOUNTS.md` and each active deal's snapshot (stage, forecast category, amount, next step), then verify against Salesforce or the newest forecast evidence.
3. Follow `.agents/skills/reducto-sales-forecast/SKILL.md` exactly. Totals are cumulative and include Closed Won. Change categories only on Vinnie's explicit instruction.
4. Where a snapshot and Salesforce disagree, show both and ask; don't pick one silently.
