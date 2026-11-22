# Dodge Construction: paired evaluation scorecard
Internal prep only • November 21, 2026 • No test run or observed comparison result

## Verified history
Dodge reported roughly 55–60% current auto-acceptance and unnecessary manual review when correct values score low. Sujit planned to compare Reducto and Landing AI in Dodge's setup. Satyavrat specified discipline, sheet title and sheet number as required; index-table extraction was optional. Vinnie's October guidance proposed around 30 representative sheets across projects, source-verified keys, separate held-out projects, consistent scoring and independent confidence calibration. November 9 outbound asked about restarting; bounded email review did not surface a subsequent customer reply or a scored comparison. A November 15 internal SE summary mentions a >80% aspiration and ground truth awaiting NDA; that is internal reporting, not a new Dodge commitment or verified current NDA status. Alpha tests on other drawing sets are not Dodge results.

Sources read Nov 21: [October kickoff generated notes](https://mail.google.com/mail/u/?authuser=vinnie%40reducto.ai#all/1a16901fe06171a9) · [Vinnie's October evaluation email and Satyavrat's quoted requirements](https://mail.google.com/mail/u/?authuser=vinnie%40reducto.ai#all/1a17eb82f0fa79b6) · [Nov 15 SE thread](https://reductoai.slack.com/archives/C09UM59D9DY/p1794782207192729).

## Proposed measurement, if Dodge re-engages
Use the same authorized sheets and source-verified key for both systems. Keep project-level holdout untouched through tuning. Freeze per-vendor thresholds on tuning sheets, with the same proposed tolerance for wrong auto-accepts, before scoring holdout. Never compare vendors' raw confidence numbers as if they were equivalent. Score all three required fields using the same written rules; report optional index tables separately. Classify failures/missing required output as review, not dropped sheets.

| Holdout metric | Landing AI | Reducto |
| --- | --- | --- |
| All sheets attempted (N) | — | — |
| Auto-accepted sheets (A) and A/N | — | — |
| Auto-accepted sheets with any wrong required field (E) and E/A | — | — |
| Routed to review (R), including failures | — | — |
| Correct sheets unnecessarily sent to review | — | — |
| Total timed review minutes × 100/N | — | — |
| All-three-field sheet accuracy, per-field accuracy, optional index score | — | — |

Show raw counts with every rate; E/A is undefined if A=0. Time the same reviewer workflow and report any material project or document-type concentration. At the same agreed error ceiling, +10 percentage points of auto-acceptance means 100 fewer sheets routed to review per 1,000, before any timing differences. Illustrative only: 0 wrong approvals among 24 independent auto-accepted sheets still gives a one-sided 95% exact binomial upper bound of 11.7% (1−0.05^(1/24)); sheets within a project can be correlated, so do not use that simple bound as a production guarantee. The 30-sheet exercise is a pilot. Confirm Dodge's production error ceiling, NDA/data-sharing permissions and a larger representative holdout before any deployment conclusion.

No customer agreement to these metrics, verified result, outreach, or CRM change.

## November 22 addendum: optional index handling

[Satyavrat sent three positive index-page examples on October 23](https://mail.google.com/mail/u/0/#all/1a168f2369385215), separate from the earlier internal batch. Ryan confirmed receipt and showed preliminary parsed tables on the [kickoff](https://notes.granola.ai/d/fa3a9628-0089-4a89-8430-e077fb913522). The call did not establish whether gaps were source blanks or extraction misses. Treat those pages as development material only and confirm reuse permission. Sujit’s rough hypothesis about index usefulness for the first three fields is not the 55–60% existing auto-acceptance estimate above.

If Dodge restarts and elects to measure index handling, use a fresh unseen positive index paired with its actual sheets and non-index key-plan/revision controls. On the same holdout, compare sheet-only vs. sheet-plus-index without changing the error ceiling. Measure correct sheet-number/title linkage, wrong-row associations, true blanks vs. dropped cells, and reviewer time. Ask Dodge how conflicts between index and title block should route. No newer restart was found in scoped mail; no attachments were copied or test run.
