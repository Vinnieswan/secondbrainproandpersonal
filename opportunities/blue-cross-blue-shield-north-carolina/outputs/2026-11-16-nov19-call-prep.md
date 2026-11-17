# Blue Cross NC: November 19 call preparation
Prepared November 16, 2026. Meeting: Thursday November 19, 3–4 PM Eastern.

## Two-minute brief
**Goal:** Find one consequential gap that is worth Steve's scarce implementation capacity. Do not treat this as an agreed pilot or a replacement of UiPath.
**Attendees:** Steve Fernandes (IT solution delivery; exact seniority and budget authority unverified), Vinnie, Ryan Clymer. Ryan accepted; Steve's current RSVP is needsAction. The call time was agreed verbally November 3.
**Recommended opening:** “Last time, you were looking for a meaningful gap we could fill alongside UiPath and Textract, without another interface for your users. What did the walkthrough clarify, and which gap would be worth spending time on now?”

## Verified changes since discovery
- November 4 walkthrough email was sent. November 11 r-1 mini follow-up was sent. Viewing/review by Steve is not verified.
- November 13 separate sample-request draft remains unsent. Do not chase Steve as though he committed to samples.
- Calendar is confirmed with a one-hour scoping agenda and explicitly says no test commitment or sample delivery is assumed.
- No newer customer reply was found in the scoped correspondence search. CRM stage/value not refreshed; earlier $100K/December close snapshot is not a qualified forecast.

## What Steve actually said
November 3 transcript:
- 2:34–4:53: mixed medical records, including large multi-component fax packets; claims is one of several workflows, not the entire scope.
- 21:13–22:53: downstream automations and human correction matter; review should remain close to extraction, with traceability through downstream systems.
- 25:28–30:49: splitting/classification approaches are being implemented already. He asked how split confidence and section definitions work. Zero-shot does not eliminate configuration of document sections/schema.
- 31:09–37:14: sparse information in large packets must justify automation spend against human effort. “Two minutes” and “$5” were illustrative comparisons, not measured account baselines.
- 42:12–45:25: this remains exploratory; multiple initiatives and limited capacity. He needs differentiation versus UiPath and Textract, not another similar option.
- 48:46–49:18: avoid a new user interface. Discuss fitting outputs and review into the existing workflow.
- 50:22–51:16: reconnection agreed November 19 at 3 PM ET.

## Objectives and questions
1. **Qualify a real gap.** “Of splitting, classification, sparse lookup, and reviewer correction, which currently creates the most avoidable effort? Which existing initiative already addresses it?”
2. **Choose a narrow unit of work.** “Could we walk through one representative packet, the exact output needed, and where it goes next? What does success look like for that packet?”
3. **Baseline the economics.** “What are packet-size distribution, monthly volume, active reviewer minutes, rework rate, and current processing charges? Are we comparing full processing or only one incremental step?”
4. **Fit the architecture.** “Where do UiPath and Textract sit today? Where should results, citations, and corrections appear so users do not change interfaces? Who owns integration?”
5. **Confirm evaluation capacity.** “If we find a meaningful gap, who could supply authorized samples and reference outputs, review results, and decide whether to proceed? If capacity is not available, what would change that?”

## Proposed agenda
- 0–10 min: What Steve learned from the walkthrough; priority/capacity check.
- 10–25: Map one current packet workflow, incumbent roles, manual touches and cost.
- 25–40: Ryan discusses only the relevant technical gap, including section definitions, confidence limitations, errors and downstream integration.
- 40–50: If warranted, define a small structured comparison and measurement plan.
- 50–60: Decide proceed/defer/no fit, named owner, prerequisites and date. Do not force a pilot.

## Demonstration and evaluation plan (proposal, not customer commitment)
Prefer a walk-through of packet boundaries, target field with source citation, and review handoff into their existing interface. Show an exception/missing field rather than only ideal extraction. Do not promise split confidence semantics or a ready-made integration without Ryan verifying them. Do not create/run pipelines or request live PHI as part of this prep.

Only if Steve wants to evaluate:
- Agree authorized/de-identified sample access and data-handling prerequisites before any upload.
- Include short/long packets and both typical/edge cases; Steve chooses the representative distribution and labels.
- Compare split/classification correctness, target-field accuracy, source traceability, reviewer minutes, latency and total cost per usable packet.
- Use the same packets, reference answers and operational definition of “accepted result.”
- Agree thresholds, reviewer, error severity, decision date and a path to wider evaluation.

## Economics worksheet
Current cost per accepted packet = current tool charges + reviewer/correction time × loaded labor rate + attributable rework.
Proposed cost = parse + split/classify + extraction + other orchestration/integration charges + remaining reviewer/correction effort.
Compare equal accepted outputs and include implementation effort. Do not assume selective extraction avoids parsing/splitting every page.

The November 11 email described $1 per 1,000 pages **for parsing only**. That is historical seller correspondence, not an all-in pipeline quote or guaranteed current price. Reconfirm applicable pricing before quoting. The November 4 single handwritten-record comparison is a sample result described in the sent email, not Blue Cross NC validated accuracy or a general benchmark.

## Desired close
“If this gap is worth pursuing, can we agree the workflow owner, authorized sample route, reference output, and success measure before setting a test date?” If not, identify the specific missing differentiation or capacity trigger and leave the opportunity exploratory.

## Sources and limits
- [November 3 full call](https://notes.granola.ai/d/173bc7d3-8685-4038-8f9f-bd5670593f18), full 55,920-character timestamped transcript read in two pages; existing original archive retained.
- [November 4 sent walkthrough](https://mail.google.com/mail/u/?authuser=vinnie%40reducto.ai#all/1a1a798ed66dc48c)
- [November 11 sent follow-up](https://mail.google.com/mail/u/?authuser=vinnie%40reducto.ai#all/1a1cbaa50fd8d34b)
- [November 13 unsent draft](https://mail.google.com/mail/u/?authuser=vinnie%40reducto.ai#all/1a1d4fe29e5f7fae)
- [Calendar event](https://www.google.com/calendar/event?eid=N21nZGJpZmJpbnBnZTV1NTA1bzlhNG9hZWogdmlubmllQHJlZHVjdG8uYWk)
- Evidence retrieved November 16. No customer outreach, CRM modification, pipeline execution or clinical decision was performed. Latest available Gong index reports no verified matching call as of November 10, not proof that none exists. Prep relies on full Granola record and current calendar/email evidence.

## November 17 source check

- [November 16 timing reconfirmation](https://mail.google.com/mail/u/?authuser=vinnie%40reducto.ai#all/1a1e6629085342f5): Vinnie sent “Hi Steve- Just wanted to confirm this time slot still works for you this Thursday? -Vinnie” at 5:03 PM ET through the calendar thread. Sent status verified. This is an outbound question, not Steve confirming attendance.
- Calendar re-read November 17: November 19, 3–4 PM America/New_York remains scheduled; Steve needsAction, Ryan and Vinnie accepted. No later Steve reply found in the scoped mailbox search (Steve address, after November 15). Do not send another reconfirmation solely because the earlier prep predates this message.
- November 3 transcript explicitly names historical “Datum Rapid Capture,” alongside current UiPath/AWS Textract. Treat the historical vendor spelling as transcript-derived, not independently verified. UiPath and Textract are the two largest current footprints Steve asked to compare.
- His 1,000-page fax example is about cost proportional to the useful output: finding a member/claim ID on an unknown page may not justify processing the whole packet at per-page rates. No monthly-volume, actual reviewer-time or validated cost baseline was supplied. Human correction should stay near extraction/source evidence and fit existing systems, not introduce another interface.
- The handwritten-record demo/sample comparison and November 11 r-1 mini parse-price email are separate evidence. Never present the demo’s sample result as a mini-model benchmark or infer a full-pipeline price from parsing. The [demo-build Slack thread](https://reductoai.slack.com/archives/C08U6KF4AGM/p1793810599790599?thread_ts=1793761016.918129&cid=C08U6KF4AGM), read November 17, corroborates the builder-reported configuration: Deep Extract plus an instruction to use words above crossed-out text; historical list price $0.04/page. This is the builder’s report, not an independently rerun benchmark. It reports 7 correct / 2 near-miss / 1 incorrect fields for Reducto and 1 / 2 / 7 for Textract, applying the same near-miss rule. The 94% versus 44% paragraph result is a separate one-page sample metric, not BCNC accuracy, general performance or an r-1 mini result. Reconfirm current pricing/configuration before quoting or reproducing. The thread’s later visit-log report does not establish Steve viewed the page; an external open was described as likely a scanner, not verified human engagement.

Sources: [full November 3 transcript](transcripts/meetings/granola/2026-11-03-steve-fernandes.md), [calendar](https://www.google.com/calendar/event?eid=N21nZGJpZmJpbnBnZTV1NTA1bzlhNG9hZWogdmlubmllQHJlZHVjdG8uYWk), [November 4 email](https://mail.google.com/mail/u/?authuser=vinnie%40reducto.ai#all/1a1a798ed66dc48c). No outreach, draft changes, calendar changes, CRM updates or pipeline execution performed.
