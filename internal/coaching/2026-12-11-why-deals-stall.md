# Why my deals stall, and what to change: deep dive, Dec 11, 2026

**Asked by Vinnie on Dec 11:** read my calls in the repo and second brain, and say why my deals typically stall and what to do about it.

**Sources read**
- [Conversation patterns](../../brain/me/conversation-patterns.md), [peer benchmark](../../brain/me/peer-benchmark.md), [Dec 4 weakness review](2026-12-04-weakness-review.md), the [rollup](../../shared/call-coaching-and-feedback/data/rollup.json) and [outcomes](../../shared/call-coaching-and-feedback/data/outcomes.json).
- 85 of my scored calls (tags and scores), the scorecards for the stalled accounts, and the snapshot of about 35 accounts (all lost and nurture deals, and every active deal with a risk).
- Raw Gong transcripts for three accounts, to check the scorecard quotes: AmTrust (Sep 23), Sensiba (Oct 9), Hackensack (Nov 13). All three quotes matched.
- The Oct 19 forecast review and the Nov 18 1:1 for what the team already concluded.

**Limits you should know about**
- The stalled group is small: 7 calls across 5 accounts (Wiley, AmTrust, Revantage, Sensiba, AECOM), against 30 calls on deals that advanced. Read the numbers as direction, not proof.
- Scorecards are the Coach's model-scored judgments, not independent ground truth. Calls after Dec 2 are not scored.
- Outcomes are as of Dec 4. About half of the 18 lost deals have no recorded loss reason, so the loss side leans on a few well-documented accounts.

## The short answer
Your deals rarely die in a bad conversation. They die in the gap after a good one: the next step belongs to someone with no power, no urgency or no time, and nothing on our side forces a date, a second person or a price conversation until that person goes quiet.

## What separates stalled from advanced (my calls, tag rates)

| Signal on the call | Stalled (7 calls) | Advanced (30 calls) |
|---|---|---|
| No "why now" found | 100% | 57% |
| Single-threaded | 71% | 33% |
| Vague next step | 86% | 50% |
| Dated next step | 14% | 47% |
| Customer owns an action | 29% | 73% |
| Success criteria agreed | 0% | 17% |
| Compelling event found | 0% | 10% |

Scores: Advance 2.43 vs 3.24, urgency 2.29 vs 2.66, decision and power 2.29 vs 2.63, root cause 2.29 vs 2.66. Current-state depth is equal (3.00 vs 3.00), so discovery depth isn't the problem.

**Caution:** a dated next step does not protect a deal. The first Wiley call (Oct 8) and the Sep 8 ZeOmega call both scored 4 on Advance and both deals still died, because the contact had no power or no capacity to follow through. Advance gets the meeting; power and urgency keep the deal alive.

## The six stall patterns

### 1. The contact has no power, and I don't test for it on the call
- **AmTrust, Sep 23:** the contact said he is on the AI council and "I don't have money to pay for stuff like that". I answered the council mention with "that's definitely something we can help with" and never asked who sits on it or what it decides. Closed Dec 4.
- **Sensiba, Oct 9:** the contact would "ping" the CPO, who "makes a decision on how they integrate and how they build". I said "I guess I won't hear back until early next week." Lost Nov 30 because the CPO wasn't looking at new tools.
- **ALLDATA, Oct 30:** the contact attended "for personal learning" and his team was nearly done with an in-house POC. Lost Nov 11.
- **Wiley, Oct 8:** "Leadership is also interested… Now, it's me." Accepted. Lost Dec 4 as stale, single-threaded through a coach.
- **AECOM, Sep 22:** "it's too early". Accepted. Lost Oct 29.
- Decision and power on discovery: 2.09 for me against 2.35 for peers.

### 2. The next step is technical, and no commercial or buyer milestone sits behind it
- **Revantage:** the Oct 30 reply was "deluged with work, will return later". Silent since. The deal is still in Q1 Best Case at $85K, with a close-lost due today.
- **Dodge:** no contact since the Oct 23 kickoff, and still in Q1 Best Case at $120K.
- **Regional Management:** the MNDA has been stalled since Nov 3 and the Jan 15 close date isn't tied to anything the buyer committed to. The buyer's year-end target is a vendor list, not a signature.
- **WPP:** the Nov 24 commercial checkpoint was canceled and nothing has replaced it. The buyer owner, Tom, is out Dec 18–31.
- **ZeOmega:** the POC existed for internal buy-in, not a buying process.
- This is the pattern the team's own review already names ([run technical and commercial in parallel](../../brain/plays/run-technical-and-commercial-in-parallel.md)). The data confirms it and shows it's mine too.

### 3. I let an offer pass, and then the follow-up is slow
This is the Dec 4 finding, and the clearest case is Hackensack.
- **Hackensack, Nov 13, 24:38:** Lane said "I am more than happy to set up time today… an hour and a half". At 28:31 I said I'd "follow up with you an email later today to just set some time up".
- **What followed:** no two-way contact since. A bump on Dec 1 (18 days later) and another on Dec 11 (28 days). The account is flagged "no dated next step".
- **Same shape:** DHL Nov 13 (offer to bring success criteria), Hexaware Nov 2 (offer of Santhosh), WPP Nov 20 (offer to go back to Tom), Regional Nov 3 ("I'll reach out when I need support" → "Sounds good").
- Invite sent while still on the call: 1% of my calls against 11% for peers.

### 4. I find out about the gate late
- **Servus:** Security recommended full on-prem on Dec 10. The sponsor was hoping otherwise and Servus IT is new to Kubernetes. The Dec 23 close is very unlikely.
- **DHL:** IT onboarding about 6 months and InfoSec not done by end of January.
- **Hackensack:** governance takes "no less than eight weeks" from submission, and the CRM close date is Jan 15.
- **ZeOmega** (BAA) and **BCBS NC** (no real PHI samples) hit the same wall.
- The pattern: I qualify the technical test early and the security, governance and paper path late, so the dated close was never realistic.

### 5. Price becomes a per-page fight against a cheap alternative, because I never sized the value
- **Wiley:** buyer baseline sub-cent a document against about 1–1.5¢ for us. Call-by-call, I asked about quantifying impact but accepted "no numbers" and moved to price ("if we were less than a cent…").
- **GW Inc:** in-house at about 0.036¢ a page against about 2¢ list.
- **Hexaware:** the buyer cannot spend more than he spends on Unstructured (about 1–3¢ a page). The Dec 23 date was framed as our fiscal year-end.
- **Servus:** I framed the bake-off as a per-page price fight against an in-house Sonnet build, then halved the platform fee on Nov 24 for nothing in return.
- **Commenda:** lost to Extend.ai on schema-less extraction. The post-mortem says we kept selling prompted schemas.
- Impact on later-stage calls: 2.19 for me against 2.32 for peers. Late deals compress when the order form lands without an executive value story (Oct 19 forecast review).

### 6. What the buyer owes us never arrives, and there is no fallback
- **Crunchafi:** promised documents never came, 15+ attempts. Lost.
- **AECOM:** test documents never received. Lost.
- **AmTrust:** documents depended on a company the contact called "stupid slow". Lost.
- **ARAG:** deck promised Oct 19, not seen.
- **Hackensack:** protocol and roadmaps requested Nov 19, receipt not verified.
- **NextEra:** more wind-turbine manuals, plus an intro to the project lead, still owed. No reply since Nov 19.
- **Dodge:** test start, ground truth and NDA, none received.
- The next step in each case is a task for a single contact with no deadline or reason of their own.

## What to change

| # | Change | Replaces | How you'll know it's working |
|---|---|---|---|
| 1 | **Four-line close before any thanks.** Name the next meeting with a date, who attends, the customer's homework and the date it's due. Send the invite while everyone is on the call. | "I'll send some info" / "reconnect next week" | `dated-next-step` and `invite-sent-live` on most calls |
| 2 | **Two power questions in the first 15 minutes, asked every time.** "Who else weighs in on a decision like this, and how have you bought tools like this before?" And before any test: "If it passes, what happens next, and who signs?" If the answer is "me" or "I'll ping my boss", ask for the boss's name and an intro that day. | Accepting "it's me" and "I'll ping the CPO" | `no-decision-process` and `single-threaded` fall under 40% |
| 3 | **A deal doesn't leave first-call status without a second person.** If there's no second person by the second call, mark it under-qualified, not "in scope". | Carrying single-threaded deals as Best Case | Best Case only for deals with a named buyer milestone and date |
| 4 | **Open the paper and security track at kickoff.** Ask for the security review, MSA, signer, purchasing path and deployment requirement alongside the test plan, with dates. | Finding on-prem or governance after the test | A written gate list with dates in each Stage 2+ snapshot |
| 5 | **Price the problem before any price.** Volume → failure rate → human rework → cost or risk → KPI and owner → deadline. When asked for a price move, trade it: "If X, I'll take Y to leadership." Never offer a discount, a credit or a reason for a date unprompted. | Per-page price fights against in-house builds | Impact ≥3; `traded-concession` above 0%; no unprompted concession |
| 6 | **Every owed item gets an owner, a date and a fallback.** If the buyer won't send documents by day 5, offer a public or synthetic packet ([safe test](../../brain/plays/safe-test-before-nda.md)) and a date for the readout. | Waiting on one person's "I'll send it" | No "they owe us" item older than 7 days without a fallback sent |
| 7 | **Follow up within 24 hours, to the thing offered.** If the buyer offered time or a person, the email contains two specific slots or the intro draft. | A generic bump at day 18 and day 28 | Customer replies within 3 days on at least half of follow-ups |
| 8 | **Record the reason on every loss.** One line in Salesforce and the snapshot: who, why, what we would do differently. | "Reason not recorded" on about half of lost deals | Every closed deal has a reason |

## Live deals where this applies this week
- **Hackensack:** book the 60-minute working session with two specific slots, ask who presents at IT review, and put the 8-week governance path on the timeline now.
- **Regional Management:** get a dated MNDA path and a photo-test date; ask who owns the vendor list due at year-end.
- **Servus:** have the on-prem answer ready (runbook, named engineer, price, timeline) and use Boyan's budget check to ask who decides on on-prem spend.
- **WPP:** get a commercial checkpoint date from Tom before Dec 18, and ask what executive case he needs to show.
- **Hexaware:** trade any price movement for the purchase board date and the approver; don't frame Dec 23 as our deadline.
- **Revantage and Dodge:** commitments C-0023 and C-0011 already say close-lost if still silent. Do it, record the reason, and move to a BDR cadence.
