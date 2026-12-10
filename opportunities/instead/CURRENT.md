# Instead — workspace context

<!-- snapshot:start -->
## Snapshot — as of 2026-12-10

- **Status:** active
- **Outcome:** won 2026-09-11 — reason not recorded (Salesforce amount $265K; contract per Devin: $240K usage commit + $25K Growth platform fee, Sep 11 2026 – Sep 11 2027); renewal still open
- **Stage / forecast:** Open renewal "Instead | Renewal | Q3 2027" · $265K · 1. Discovery · close 2027-09-11 · owner Grace Riley (SFDC verified 2026-12-10; forecast category not verified). Original "instead.com" Closed Won 2026-09-11.
- **Next step:** Instead call Thu 2026-12-10 at 3:00 PM PT, Grace leading commercials — due 2026-12-10 (C-0123)
- **Last customer touch:** 2026-10-12 — Annotated Parse follow-up call with Michael and Ashwin ([Gong transcript](transcripts/meetings/gong/1222352567107009603.md)); Dec 10 call scheduled, not yet held
- **We owe them:** better tooling for usage visibility, rate limits and concurrency (committed Oct 12; delivery not verified)
- **They owe us:** tax-season (Jan–Apr 2027) volume estimates (to ask on Dec 10)
- **People:** Michael Bergman (primary customer contact; decision role not confirmed) · Ashwin (technical, role not confirmed) · Grace Riley (CSM; owns the renewal) · Joseph (SE)
- **MEDDPICC gaps:** expected tax-season volume, economic buyer, whether the concurrency cap hurts them at peak
- **Risks:** Dec 8–9: 89.1% of pages stayed on r-1 mini, and 64% of r-1 routing was the 1,000-page mini cap being full, not quality (Devin, #internal-instead, Dec 9). Projected use about $152–162K of the $240K commit, so roughly $78–88K unused (#vibe-analytics, Dec 9) — contraction risk at the Sep 2027 renewal. The Nov 23 renewal-note math (~$340K a year) is stale; that note is retired.
- **Newest source:** [Dec 10 call prep](outputs/2026-12-10-prep-reducto-instead.md)
<!-- snapshot:end -->

## December 10, 2026 — Renewal opp verified; call prep

- Salesforce read (Dec 10) confirms an open renewal Vinnie does not own: "Instead | Renewal | Q3 2027", $265K, 1. Discovery, close 2027-09-11, owner Grace Riley. Forecast category was not in this read. The Dec 9 line "no open expansion or renewal opportunity verified" is superseded. No Salesforce write: this is pre-call prep on Grace's opportunity, so there is no auto-log entry.
- Cap cause, Dec 8–9 (Devin, [#internal-instead, Dec 9](https://reductoai.slack.com/archives/C0C2LK3AEJ2/p1796871771071749)): 89.1% of pages stayed on r-1 mini, and 64% of r-1 routing was because the 1,000-page mini cap was full, not quality. Projected use is about $152–162K of the $240K commit, so roughly $78–88K would go unused ([#vibe-analytics, Dec 9](https://reductoai.slack.com/archives/C0ACZKZMPUH/p1796860490230869)). The Dec 9 log's 97.35% figure is Dec 9 only; use the Dec 8–9 mix above.
- The Nov 23 renewal note to Michael was never sent. Its math (about $340K a year, May 2027 exhaustion) predates the Dec 8 autorouter cutover and is stale. Retired; do not send. [Draft](deliverables/2026-11-23-michael-tax-season-renewal-note.md) · [context](updates/2026-11-23-tax-season-renewal-note.md)
- Next step: Instead call Dec 10 at 3:00 PM PT. Grace leads commercials. [Prep](outputs/2026-12-10-prep-reducto-instead.md) · [session record](transcripts/grok/2026-12-10-call-prep-reducto-instead.md) → C-0123.

## December 9, 2026 (evening) — Autorouter usage and Dec 10 call

- Grace asked Devin how Instead uses the autorouter. Instead cut production over to `r-1 mini` with `auto_route: true` on Dec 8 (5:21 PM PT). Dec 9: 97.35% of autorouter pages stayed on r-1 mini, 2.65% routed to r-1 for quality; 246 jobs (7.2% of pages) overflowed whole to r-1 at the 1,000-page r-1 mini concurrency cap during US daytime peaks. Latency in line with the r-1 baseline, no 5xx errors. Credits per page 0.228 vs 0.687 on r-1. [thread](https://reductoai.slack.com/archives/C0ACZKZMPUH/p1796860490230869)
- Concurrency options (Devin, from the pricing source of truth): Growth caps them at 1,000 concurrent pages on r-1 mini and 2,000 on r-1; Enterprise ($50K platform fee vs $25K) raises that to 2,000 / 4,000 and allows custom caps; or stay on Growth and let overflow spill to r-1; or use the batch queue for non-urgent bursts (20% discount).
- Commit math (Devin, internal estimate): $82.7K of the $240K commit used (34.5%). At December's pace on r-1 mini they would use $152–162K for the year, leaving $78–88K unused; break-even needs 2.0–2.3x December's volume. Upsell angle: pull more workflows or endpoints (/extract, /split) into the commit; Enterprise only if throughput matters.
- Hex: December run rate ~109.9K pages/day (Dec 1–9) vs ~119.5K in October (3.71M pages; ~148K/day counting only the 25 active days). [thread](https://reductoai.slack.com/archives/C0ACZKZMPUH/p1796860534186039) Vinnie's read to Grace: at the daily run rate they would process ~65% more pages than they subscribed to (stated before the r-1 mini cost impact was known).
- Grace said Michael had not booked time; Vinnie gave her outreach wording (parse citations, Q1 tax volume, the autorouter) ([DM](https://reductoai.slack.com/archives/D0BD8A10M7S)). A call with Michael and Ashwin is now set for Thu Dec 10; they want to cover autorouter performance and metrics too. Grace: hear him out, get tax-season estimates, explain what the Enterprise platform fee gets him; she may lead commercials and hand to Vinnie only if there is expansion. Joseph asked Devin for concurrency, page-size and escalation stats to prepare. [#internal-instead](https://reductoai.slack.com/archives/C0C2LK3AEJ2/p1796871771071749) → C-0123; C-0121 closed.

## December 9, 2026 — Early-renewal check with the CSM

Vinnie asked Grace Riley in DM whether Michael Bergman ever booked time with her, suggesting an early renewal ahead of tax season ([DM, 5:23 PM ET](https://reductoai.slack.com/archives/D0BD8A10M7S/p1796855035445789)). Awaiting Grace's reply (C-0121). The Nov 23 renewal note to Michael is still not seen sent.

This index was assembled on 2026-10-28. It locates preserved work; it does not assert a newly verified deal status.

## Recent conversations

- [Polish incorrect document email](transcripts/codex/01a09226-1081-71a3-beb1-096314e3f82c.md)
- [Review Amanda email reply](transcripts/codex/01a091f3-d485-7c81-affb-811564446de8.md)
- [Polish email to Amanda](transcripts/codex/01a081d6-d664-7bd3-acc5-e6b41439ffcb.md)
- [Analyze insted.com stalled deal](transcripts/codex/01a06798-6fc1-7ea2-b3b5-e2ca88a64156.md)

## Next update

Read the latest dated account materials and evidence, reconcile changes, then maintain the current status, decisions, open questions and next steps here. Preserve supporting emails and full available meeting transcripts separately.

<!-- gong-archive:begin -->
## October 28, 2026 — Gong archive evidence added

Preserved 5 verified matching call transcripts, dated 2026-08-06 through 2026-10-12. [Call index and coverage](transcripts/meetings/gong/INDEX.md) · [Dated source context and next steps](sources/GONG-CONTEXT.md).

Latest source: [Annotated Parse Follow-up](transcripts/meetings/gong/1222352567107009603.md), provider date 2026-10-12T13:30:15-07:00.

Gong-generated historical summary: Vinnie, Alex, Joseph and Grace from Reducto, along with Michael and Ashwin from Instead, discussed Instead's positive experience with Reducto's parsitations, which are now in production, and addressed concerns regarding usage visibility, rate limits, and concurrency. Reducto committed to providing better tooling for monitoring these metrics and clarified billing inquiries, while also announcing upcoming improvements to their parsing models and features.

The full transcript is the primary evidence. This historical import does not supersede later emails or updates above, verify seller claims, or establish completion of proposed next steps.
<!-- gong-archive:end -->

## November 20, 2026 — Salesforce MEDPICC refresh verified

Updated 1 Salesforce opportunity record(s) from available dated evidence, with unknowns explicitly identified; the fresh readback matched all planned field values. [Record-specific fields, sources and shared before/after audit](updates/2026-11-20-medpicc-sfdc-refresh.md). This receipt records CRM reconciliation, not new customer acceptance or a new buying commitment.

## November 23, 2026 — tax-season volume and possible early renewal

Reviewed the November 3–23 internal Slack usage thread. Whether the October spike indicates January–April 2027 volumes remains an open customer question. Prepared an unsent, conditional early-renewal note to Michael; no customer forecast or renewal agreement was established. [Dated context](updates/2026-11-23-tax-season-renewal-note.md) · [Draft](deliverables/2026-11-23-michael-tax-season-renewal-note.md) · [Full returned Slack thread](sources/slack/2026-11-23-usage-thread.md).

November 23 draft revision: added the dated usage baseline, spike, commitment consumption and conditional May 2027 exhaustion estimate to explain the early-renewal rationale. These remain internal Hex estimates. Michael’s expected January–April volumes are unconfirmed. Draft remains unsent.

## December 7, 2026 — Backfill from internal Granola meetings (Oct 1–Nov 18)

- Nov 12 sync with Dan: Instead is testing R1 Mini. That could lower consumption against the commitment and change the renewal conversation. [not_63qdplux2blrh2](https://notes.granola.ai/d/not_63qdplux2blrh2)

Source: internal meeting notes in `internal/meetings/`, captured in the Dec 7 backfill. These are internal readouts, not customer statements.
