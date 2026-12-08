# Prep: DHL Supply Chain (DHL + Land): Testing Plan and Criteria, Wed Dec 9, 10:00–10:30 AM ET (4 PM CET)
Zoom is in the invite. **Attending:** Filipe Franco (accepted) and Alexandre Toshio (not yet replied) for DHL; Vinnie, Ryan Clymer (SE, accepted) and Arth (not yet replied) for Reducto.

**Where it stands:** In Salesforce this is Stage 3, Best Case, $100K, closing Dec 15. Filipe proposed nine POC gates on Nov 30, but neither side has agreed them. He sent European POD volumes on Dec 1: about 317K docs a year, roughly 1.27M pages. No test has run, no price has been quoted and no paper process has started. The MAP doc exists but hasn't been shared.
**Goal:** Leave with the gates, scorer and ground truth agreed, a readout date on both calendars, and the names of the people who sign off the technical win and the purchase.
**The one ask:** "Can we lock the criteria today and book the results readout before we hang up?" Send the invite while you're still on the call.

## The 3 things that matter
1. **Your Q4 vs Q1 answer to Dan (L03) is due today, and the evidence points to Q1.**
   - **For Q4:** DHL wrote the criteria and supplied the volumes, which is senior engagement. The volume is about 1M+ pages, "heavier" than the $100K placeholder (you, Dec 7). A rolled-over trial MSA *could* speed paper (Morris, Dec 7, not verified for DHL).
   - **For Q1:**
     - No economic buyer or procurement path has been identified.
     - No SLIP step has started (Dec 7).
     - The gates aren't agreed and no test has run.
     - Production needs an EU residency/security review.
     - Dan said on Dec 7: "I don't think so, but tell me if I'm wrong."
   - **Recommendation:** tell Dan Q1 after the call, unless Filipe confirms all three of these today: a named signer with budget; DHL will sign before Dec 23 *before* the POC finishes; and a contracting path measured in days. All three are unlikely.
2. **Agree the gates before quoting a price.**
   - The tough ones: zero fabricated critical values; ≥98% field and split accuracy; P95 ≤30s end to end; EU residency.
   - Pin down where the P95 timer starts and stops, the blind holdout set, who scores, and how retries count toward cost per accepted document.
   - Don't quote a cost per transaction until the page mix (POD plus Packing List/Invoice) is known. The cost answer is owed (C-0018).
3. **The decision process is the biggest gap.** It's unclear who signs the technical win and who approves the money. The Head of AI route via Adnan is unconfirmed (C-0037), and that person's personal win still needs mapping (C-0081). The Nov 3 note says consensus across business units is the blocker, so let Filipe coach you through it.

## 3 questions (one at a time; open, not leading)
1. "Once the test passes, what happens next, and who besides you has to say yes?"
2. "What does procurement look like for a new vendor at DHL Supply Chain, and how long did the last one take?"
3. "Is there anything forcing a start date, like a budget cycle, a go-live or a contract ending, or is the timing ours to set together?"

## Opening move
Give a 20-second recap: "You sent the nine gates and the POD volumes, thank you. Today I'd like to agree how we score them, put dates on a plan together, and leave with the readout booked." Then screen-share the MAP and walk the gates row by row. Doc Agents only if time allows.

## MAP: DHL × Reducto (base: the Dec 7 draft doc; all dates *proposed* unless marked)
| # | Milestone | Owner | Date | Success criterion | Status |
|---|---|---|---|---|---|
| 1 | Gates, scorer, ground truth and timer boundaries agreed | DHL + Reducto | **Dec 9** (booked call) | All 9 gates + cost metric accepted in writing | Open |
| 2 | Test plan against the 9 gates and cost-per-accepted-doc method | Reducto (Vinnie, Ryan) | Dec 11 *proposed* | DHL confirms plan covers every gate | Owed (C-0018) |
| 3 | Test data: larger batch (Antonella), ground truth, Packing List/Invoice page volumes | DHL (Filipe) | Dec 16 *proposed* | Stratified dev set + separate blind holdout delivered | Open: **GAP**, no date from DHL |
| 4 | Test run (dev set plus blind holdout) | Reducto | Jan 5–15 *proposed* | Per-attempt log: pages, stage timings, accept/reject, retries, billed units | Not started |
| 5 | Results readout | DHL + Reducto | Week of Jan 19 *proposed* | Every gate scored; cost per accepted doc shown | **Book on the call** |
| 6 | Technical win decision | DHL (**signer: GAP**) | Jan 22 *proposed* | Written go/no-go | Not started |
| 7 | Security and EU residency review | DHL security + Reducto | Starts Dec 9, done by Jan 29 *proposed* | Production EU processing confirmed, including any human review | **GAP**: requirements unknown |
| 8 | Commercials and contracting (pricing, vendor onboarding, legal) | DHL procurement + Reducto | Feb *proposed* | Order form signed | **GAP**: process and approver unknown |

Dates in rows 3–8 are my proposals: neither DHL nor Reducto has agreed them. They assume a slower late-December period, which I haven't verified. Confirm or move each one live on the call.

## Watch-outs
- **Focus habits:**
  - Book the next meeting while still on the call (you do this on 1% of calls; peers do it on 11%).
  - Don't let an offer pass: if Filipe offers a person, data or time, take it.
  - Avoid leading questions.
  - Trade, don't give: if DHL asks for a free extended test, ask for the signer or a procurement intro in return.
- **Before sharing the MAP:** decide whether the internal name stays on the test-data row (open since the Dec 7 draft).
- **Keep it to this deal:** North America and GF Global Forwarding outreach is paused. The DHL EAF call (Dec 16) is a separate opportunity, so don't mix them.

*Sources: CURRENT.md snapshot and entries for Dec 1–8, 2026; the MAP doc (Dec 7); Calendar invite 716rq2rj…; Filipe's emails of Nov 30 and Dec 1; Granola Weekly Enterprise Forecast transcripts for Dec 7 and Nov 30; Salesforce DHL + Land (read-only); brain/me/conversation-patterns.md. Draft only: nothing has been sent.*
