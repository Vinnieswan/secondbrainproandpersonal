# Dodge Construction — MEDDPICC refresh, October 30, 2026

Verified in [Salesforce](https://reducto.my.salesforce.com/006an00000xGpyxAAC) after update. Amount $120,000; 2. Scope; Best Case; close 2026-12-15.

Next step: 11/2: Vinnie/Ryan get Sujit/Satyavrat's scored 30-drawing comparison, agree accuracy/auto-acceptance scorecard and NDA/rule sharing, then schedule CTO+SVP review of switching cost and a dated buying plan.

Next-step date: 2026-11-02. Planned action date unless the source expressly confirms a meeting. Economic Buyer and Champion contact lookups remain unfilled where qualification is unknown.

## Metrics

As of Oct 30, 2026: Customer baseline: ~80–85% extraction accuracy and 55–60% auto-acceptance, with false rejections adding review. The Oct 23 partial recording adds customer-stated desired accuracy of ~90–95/96% and auto-acceptance above 80%; these are targets, not achieved results. Fix denominator (all three attributes versus per-field), escaped-error tolerance and ground truth before scoring. Production routing thresholds of 90% discipline/75% sheet number/80% title are confidence cutoffs, not accuracy results. ~500K pages/month needs reconfirmation. Customer describes scaling the same five staff from 20 to 50 projects as an illustrative capacity benefit, not verified ROI. [D1-D3]

## Economic buyer

As of Oct 30, 2026: CTO and SVP were explicitly named in the Oct 23 partial recording as joint decision makers; Sujit/Satyavrat own the technical evaluation and cannot commit budget or timing. Names, funded budget, approval thresholds and signing authority remain unverified; obtain an introduction and a joint review. $120K is the internal forecast, not customer-approved spend. [D1]

## Decision criteria

As of Oct 30, 2026: Correct discipline, sheet title and sheet number, plus optional index tables; preserve parent/child table structure and apply Dodge's ambiguous-prefix business rules. Improve correct auto-acceptance without increasing escaped errors; validate extraction-value confidence separately from token bounding boxes/citations. Compare API usability, migration effort and total run/review cost against Landing AI. Figure descriptions and whole-document smart splitting are additional scope to qualify, not accepted production requirements. [D1-D3]

## Decision process

As of Oct 30, 2026: Hands-on API comparison comes first. Customer said a 14-day formal evaluation could be sufficient, but wanted independent testing before committing resources; it has no confirmed start/end dates. Oct 22 schema received; seller's Oct 27 guidance proposes starting with 30 drawings. No returned scored results were found. Next: common scorecard and rules -> technical readout -> CTO/SVP review of switching cost and ongoing economics -> funded decision. Customer explicitly declined to commit to a 30-day/year-end purchase. Dec 15 Best Case remains Vinnie's forecast. [D1-D3]

## Paper process

As of Oct 30, 2026: NDA/business-rule sharing permission is a gate to deeper schema support and the full-document use case. No executed NDA or completed legal/security/procurement path established in the reviewed evidence. Confirm contracting entity, NDA owner, security review, procurement lead and signer. Slack/Teams restrictions require an approved collaboration route. [D1-D2]

## Identify pain

As of Oct 30, 2026: Landing AI parse/extraction loses hierarchical table relationships and produces inconsistent attributes. Dodge's confidence workaround rejects correct outputs and sends too much work to human review, limiting project-processing capacity. Customer wants more projects handled by the same team. Financial impact, actual review time and switching cost are not yet quantified. [D1-D2]

## Champion

As of Oct 30, 2026: Satyavrat Bondre and Sujit Kumar supply schemas/samples, give detailed feedback and test locally. They are technical advocates, not established economic buyers. They said leadership must decide; qualify willingness and ability to sponsor the CTO/SVP business case. [D1-D3]

## Competition

As of Oct 30, 2026: Landing AI runs in two existing production systems, with Dodge's own confidence model and human review. Improving the incumbent stack or deferring a migration are credible alternatives. No scored competitive win or approved replacement established. [D1-D2]

## Sources

- D1 — Gong, Oct 23 customer call; partial recording, uploaded Oct 24: https://us02-20917.app.gong.io/call?id=7639354024900308988
- D2 — Granola, Oct 14 and Oct 23 notes: https://notes.granola.ai/d/fa3a9628-0089-4a89-8430-e077fb913522
- D3 — Gmail: Oct 22 customer schema / Oct 27 sent evaluation guidance: https://mail.google.com/mail/u/?authuser=vinnie%40reducto.ai#all/1a13d6a85a2ef935

Retrieved October 30, 2026. Original source coverage varies; Gong synthesis and meeting notes are not full transcripts. See the [shared research coverage](../../../shared/salesforce-updates/updates/2026-10-30-medpicc-forecast/research-coverage.json) and [forecast handoff](../../../shared/salesforce-updates/updates/2026-10-30-medpicc-forecast/forecast.md). Prior Salesforce field values are preserved in the shared before snapshot.
