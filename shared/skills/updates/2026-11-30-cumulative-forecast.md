# Cumulative forecast convention — November 30, 2026

Provider: visible user/assistant conversation in Codex. Event date and retrieval date: November 30, 2026, America/New_York. Coverage: relevant visible request excerpts and the resulting decision; this is not a full conversation export. A stable chat identifier and full app export were not retrieved.

## User instructions

> Most Likely = Commit + Most Likely Number
> Best Case = Commit + Most Likely+ Best CAse

After the assistant incorrectly kept Closed Won outside the cumulative forecast, the user clarified:

> why is commit at $0 and Most likley also at $0 if its cumulative totals
> the number should be $26K

The user then requested:

> please remember that for the future, in fact lets create a skill for this so you never forget

## Saved decision

Closed Won is included in every cumulative forecast total. Commit = Closed Won + open Commit; Most Likely = Commit + open Most Likely; Best Case = Most Likely + open Best Case. Apply the same rules to prior-week comparisons. Closed Won can be displayed independently as an included subtotal.

The corrected historical Q4 example is Closed Won $26,000; open Commit $0; open Most Likely $0; open Best Case $232,800. Reported Commit and Most Likely are each $26,000; Best Case is $258,800. These amounts are conversation examples and must be refreshed before future reporting.

Portable skill: [reducto-sales-forecast](../../../.agents/skills/reducto-sales-forecast/SKILL.md). The root AGENTS.md routes future forecast requests to it, and the shared skill catalog lists it.
