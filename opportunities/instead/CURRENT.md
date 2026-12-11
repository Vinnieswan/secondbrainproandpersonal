# Instead — workspace context

<!-- snapshot:start -->
## Snapshot — as of 2026-12-10

- **Status:** active
- **Outcome:** won 2026-09-11 — reason not recorded (Salesforce amount $265K; contract per Devin: $240K usage commit + $25K Growth platform fee, Sep 11 2026 – Sep 11 2027); renewal still open
- **Stage / forecast:** Open renewal "Instead | Renewal | Q3 2027" · $265K · 1. Discovery · close 2027-09-11 · owner Grace Riley (SFDC verified 2026-12-10; forecast category not verified). Original "instead.com" Closed Won 2026-09-11.
- **Next step:** Grace follows up with Michael early week of 2026-12-14 on queuing, capacity and priority/on-demand pricing after talking to engineering; she will also post tax-season capacity questions in the shared channel and set a monthly call ([Gong, Dec 10](transcripts/meetings/gong/5301785588687446795.md), 14:41, 33:12)
- **Last customer touch:** 2026-12-10 — Grace and Joseph with Michael Bergman and Ashwin Kumar ([Gong transcript](transcripts/meetings/gong/5301785588687446795.md)); Vinnie not on the participant list
- **We owe them:** engineering answer on an r-1 mini queue instead of overflow to r-1 (Joseph); custom capacity / priority-pricing options and SLA (Grace); intro to Adele Wu (marketing) for a case study; meeting summary and monthly invite (Grace). Oct 12 usage-visibility tooling: delivery still not verified.
- **They owe us:** rough tax-season volume estimates; examples where r-1 beats r-1 mini; Ashwin's stats on extra citation blocks under the autorouter
- **People:** Michael Bergman (primary customer contact; decision role not confirmed) · Ashwin Kumar (engineer, ran the autorouter evals) · Grace Riley (CSM; owns the renewal) · Joseph Hartono (SE)
- **MEDDPICC gaps:** tax-season volume in numbers, economic buyer, how they would pay for burst capacity (platform-fee step vs per-page priority)
- **Risks:** Commit pacing: Grace told Michael $83K of $240K used (35% at 25% of term); Michael expects to use all of it, citing new firms, expansion within firms, a 50–100x peak in the two weeks before Apr 15, and self-serve onboarding in January ([Gong](transcripts/meetings/gong/5301785588687446795.md), 10:52–17:43). Internal Dec 9 projection ($152–162K at December's pace) assumed no tax-season bump. Michael questioned doubling the platform fee for double concurrency as a one-off step; he prefers queuing for parsing and is open to paying per page for priority.
- **Newest source:** [Dec 10 Gong transcript](transcripts/meetings/gong/5301785588687446795.md)
<!-- snapshot:end -->

## December 10, 2026 — Grace's post-call notes (Slack)

Grace's rundown in [#internal-instead, 3:53 PM PT](https://reductoai.slack.com/archives/C0C2LK3AEJ2): autorouter shows 40–60% cost reduction with a small accuracy hit; they are 35% through the $240K commit at 25% of term and expect to burn it all; free self-serve onboarding launches in January and audit expansion is planned. Tax season: 50–100x peaks (up to 150x) in the two weeks before April 15; they prefer queuing on r-1 mini (5–30 min delay OK) over escalating to r-1, and pushed back on a flat +$25K platform fee for 2x capacity. Yes to a case study (Grace intros Adel). Grace to Vinnie at 4:12 PM PT: Michael is comfortable with the headroom and would rather pay a platform fee for bespoke peak options than shift committed spend ([thread](https://reductoai.slack.com/archives/C0C2LK3AEJ2)). Grace also asked Deal Desk (Ibrahim, Elliot) at 2:26 PM PT whether $25K of commit could move to the platform fee for Enterprise at flat $265K TCV ([#deal-desk](https://reductoai.slack.com/archives/C0B8QJ7796D)). Grace owns the follow-up.

## December 10, 2026 — Call with Michael and Ashwin (Gong)

Grace (CSM) and Joseph (SE) met Michael Bergman and Ashwin Kumar, 3:01 PM PT, 34 min. [Full transcript](transcripts/meetings/gong/5301785588687446795.md). Customer statements below unless marked.

- **Autorouter:** Michael said Instead's own router and Reducto's routed almost identically; r-1 mini saved 40–60% for a small accuracy hit, and r-1 is still needed for some documents (02:53). Parse citations are "the most loved" feature (18:22).
- **Concurrency:** Joseph (seller) said about 70% of mini-to-r-1 routing is the r-1 mini cap, not quality (05:20). Michael prefers an r-1 mini queue over auto-escalation and wants mini and r-1 capacity balanced to usage (08:04–09:12). Joseph is taking the queue request to engineering.
- **Commercials:** Grace quoted Enterprise at $50K vs their $25K fee for 2,000 mini pages (09:39). Michael asked what happens beyond that and raised burst capacity or a per-page priority fee with an SLA, anywhere from 5 to 30 minutes (28:37–32:33). Grace will bring a custom option back.
- **Tax season:** peak 50–100x current volume in the two weeks before Apr 15; workflows run 1–2 hours, so a few minutes of parse queueing is fine, hours is not; self-serve onboarding opens in January (11:36–17:43). He expects to use the full commit (15:59).
- **Feedback owed:** Ashwin will send stats showing the autorouter returns more citation blocks, raising their downstream Luna cost (under 5% of total, per Michael) (26:56–28:12). No downstream split/classify need today; audit work starts in about a month (21:47).
- **Next:** monthly call agreed; Michael open to a co-marketing case study on accuracy and cost, intro to Adele Wu (25:08). Grace follows up early next week. C-0123 updated.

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

<!-- gong-archive-revision:19717a37f7ffdc16193f6971b7b13db16efce690419f0df916f616629a50a044 -->
## December 10, 2026 — Gong archive evidence added

Preserved 6 verified matching call transcripts, dated 2026-08-06 through 2026-12-10. [Call index and coverage](transcripts/meetings/gong/INDEX.md) · [Dated source context and next steps](sources/GONG-CONTEXT.md).

Newly preserved or updated source: [Reducto <> Instead](transcripts/meetings/gong/5301785588687446795.md), provider date 2026-12-10T15:01:19-08:00.

Gong-generated historical summary: Joseph and Grace from Reducto, along with Michael and Ashwin from Instead, discussed optimizing concurrency and auto-router performance ahead of tax season. The parties agreed to explore custom capacity solutions and queuing strategies to manage increased volume, and Michael confirmed interest in a co-marketing case study. Grace committed to consulting her engineering team on these proposals and following up early the following week.

The full transcript is the primary evidence. This historical import does not supersede later emails or updates above, verify seller claims, or establish completion of proposed next steps.
