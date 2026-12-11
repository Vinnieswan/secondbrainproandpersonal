# Brain log

Append-only. One entry per ingest, query filed back, or lint. Newest at the bottom.
Format: `## [YYYY-MM-DD] <ingest|query|lint|setup> | <subject> | <pages touched>`
Recent entries: `grep "^## \[" brain/log.md | tail -10`

## [2026-12-03] setup | brain layer created | README.md, index.md, log.md, brain-maintenance skill, AGENTS.md section
## [2026-12-03] ingest | seed pass over all 65 account briefs + shared coaching | 9 plays, 7 objections, 6 segments, 3 competitors, 6 lessons, me/how-i-work.md, index.md
## [2026-12-04] ingest | call-coaching backfill: 27 of Vinnie's calls + 32 peer calls scored (Gap Selling / Challenger / consultative rubric) | me/conversation-patterns.md (new), me/peer-benchmark.md (new), me/how-i-work.md, index.md
## [2026-12-04] ingest | call-coaching expansion: all 84 scorable Vinnie calls, 74 peer calls (P01–P11), 3 L01, 35 CEO calls; founder-lens supplement | me/conversation-patterns.md (revised), me/peer-benchmark.md (revised), me/ceo-comparison.md (new), me/how-i-work.md, index.md
## [2026-12-04] query | weakness review on 84 calls against the 397-call peer set; new pattern: letting offers pass | me/conversation-patterns.md (note), internal/coaching/2026-12-04-weakness-review.md
## [2026-12-04] ingest | focus habit widened to "take what's offered" at Vinnie's request | me/conversation-patterns.md, me/peer-benchmark.md
## [2026-12-07] ingest | Q4 leadership-asks review (hexaware, servus-credit-union, dhl) + Vinnie correction on stale send status | plays/executive-sponsorship-after-proof.md, me/how-i-work.md

- 2026-12-07: lessons/abm-limits — added the merge-field hook rule after the Marsh persona copy was rejected (marsh deliverables/2026-12-07-persona-field-rewrite).
- 2026-12-07: lessons/abm-limits — H&R Block persona copy rejected and rewritten under the same rule as Marsh; added greeting-name check (h-r-block deliverables/2026-12-07-persona-field-rewrite).
- 2026-12-07: lessons/abm-limits — Conduent persona copy (44 contacts) rewritten under the same rule; noted company-blog bylines as the best hook source (conduent outputs/2026-12-07-persona-field-rewrite).

## [2026-12-07] lint | first full lint + fill pass | segments/industrial-and-engineering.md (new), 12 pages revised, index.md
- Fixed: one broken scorecard link in me/peer-benchmark.md (file had gained a -p07 suffix).
- Confidence relabeled to match the evidence count: booked-readout, land-small (now has a Closed Won outcome), position-as-a-component and accuracy-and-hallucination moved to established; insurance moved from seen once to repeated (6 accounts, still hypotheses). Kept executive-sponsorship and healthcare at repeated: several of their accounts are drafts, counterexamples or one-off gates, not repeated confirmation.
- Stale: other-vendors TPG line (Aug 24) flagged "needs re-check". Nothing contradicted newer account evidence (checked every account update dated Dec 4–7).
- Coverage: of 27 accounts that no page cited, 17 have empty briefs (no dated evidence): atlas-abm (no CURRENT.md), baylor-university, careabout, cerberus-capital-management, commenda, conservice, crunchafi, d-e-shaw, guggenheim-partners, jeppesen-foreflight, morningstar, oetker-group, otto-group, questrade, rakuten-and-chime, snapsheet, sycomp. They need account work before the brain can learn from them. The capital-markets segment page was deliberately not created for the same reason.
- Filed from the rest: aecom, siemens (industrial page); finstra, sensiba (position-as-a-component, lending, tax); instead (land-small, metering, tax); healthfirst-nyc (healthcare, hypothesis); twitch (diagram-relationship question). Plus Dec 4–7 updates: mercor renewal won (land-small), levy endpoint-driven billing and price-ladder check (metering), plante-moran in-house harness and peer-quote clearance (in-house builds, component, references, tax), servus on-prem risk (lending).
- Not filed: cast-and-crew, autozone, benchmark-international (nothing that generalizes beyond what pages already say).
- Possible misfile for a human to check: opportunities/jane-street/ mostly holds Hexaware deal-prep material.

## [2026-12-07] ingest | backfill of internal Granola meetings Oct 1–Nov 18 (46 notes in internal/meetings/) + newly found loss/win reasons | plays/run-technical-and-commercial-in-parallel, lessons/qualify-power-early, plays/booked-readout-before-test-access, plays/buyer-owned-evaluation, plays/price-per-accepted-document, competitors/cloud-and-legacy-idp, plays/land-small-then-expand, objections/platform-fee-too-high, objections/no-bandwidth-or-bad-timing
- Outcomes filed: wiley (lost: price before value, single-threaded through a coach), sensiba (lost: decision maker not looking), amtrust and eq-collaborative (lost: stalled, no reply), ascent-funding (won: simple docs, tailored workflow, hands-on guidance, dated signing push).
- New guidance: value story before the order form; coach vs champion and the contact's personal win; failure modes and a day 3–4 check-in for unassisted trials; buyer-worded POC metrics; ROI per business unit; confirm the incumbent's underlying model; cheaper parse tier and renewal sizing; Atlas POC qualification.
- Evidence is internal meeting notes, which are seller-side readouts; confidence labels unchanged.

## [2026-12-08] ingest | mtm account context build | plays/land-small-then-expand
- New evidence: multi-team customer outgrew Growth on governance (SSO/RBAC/cost centers/audit) rather than usage; side-team pipeline stalled during the enterprise pricing talk. Guidance added: price the step-up on governance; track each team's ask as part of the deal.
- Evidence: account brief built from Granola notes, Gong transcripts and email; deal outcome not yet known, confidence unchanged.

## [2026-12-08] ingest | dhl | plays/buyer-owned-evaluation
- New evidence: DHL's original criteria docx separates nine mandatory pass/fail gates from 16 scored capabilities with an undefined overall score; two Critical capabilities are scored only. Guidance added: split gates from scored items and ask how the score is calculated. Confidence unchanged (established).

## [2026-12-11] ingest | weekly review: placeholder left in a sent customer email | lessons/dont-commit-unapproved-claims.md. No outcomes this week (no deal flipped to won or lost). Lint: not run this week, last full lint 2026-12-07.

## [2026-12-11] ingest | stall deep dive across my calls and account snapshots | plays/run-technical-and-commercial-in-parallel, lessons/qualify-power-early, objections/security-residency-and-deployment, plays/price-per-accepted-document, plays/safe-test-before-nda, me/conversation-patterns, lessons/record-the-loss-reason (new), index.md
- Asked by Vinnie on Dec 11. Source: [internal/coaching/2026-12-11-why-deals-stall.md](../internal/coaching/2026-12-11-why-deals-stall.md), built from the Dec 4 rollup, scorecards for stalled accounts, about 35 account snapshots and raw transcripts for AmTrust, Sensiba and Hackensack.
- New evidence: stalled-vs-advanced tag rates; dated next steps (Wiley, ZeOmega) didn't save deals without power; Best Case deals with no buyer milestone (Revantage, Dodge, Regional); late security and governance gates (Servus on-prem Dec 10, DHL, Hackensack); per-page price fights against cheap baselines (GW, Hexaware, Wiley, Servus); buyer-owed documents with no fallback (Crunchafi, AECOM, AmTrust).
- New page: record-the-loss-reason (about half of lost deals have no reason).
- Resolved: the Servus open question on which deployment tier wins (security chose full on-prem Dec 10); outcome of the deal still open.
- Caveats: 7 stalled calls across 5 accounts; scorecards are model-scored; calls after Dec 2 are not scored. Confidence labels unchanged except the new page (repeated).
