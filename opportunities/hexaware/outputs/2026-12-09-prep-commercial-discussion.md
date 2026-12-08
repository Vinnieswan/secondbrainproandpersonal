# Prep: Hexaware Commercial Discussion, Wed Dec 9, 9:00–9:30 AM ET (Meet `vvv-abaj-mmd`)
v2, Tue Dec 8, 10:45 AM ET. Adds P04's Atlas pricing method (Granola, Dec 8, 10:20 AM ET) and Devin's Dec 8 cost data. Draft only; nothing sent.

**Invite:** Jith accepted. Santhosh Viswanathan hasn't responded. **Ryan Clymer declined.** Abhi was offered a seat but isn't on the invite. **SFDC:** Stage 3, $100K, close Dec 16, Best Case. Hexaware hasn't agreed to Dec 16.

## 3 things that matter
1. **The price has a method now, but it isn't approved yet.** Structure (P04's DH Pace approach, matching Abhi's):
   - Atlas platform fee, with the estimated agent cost bundled in and rounded up.
   - Endpoints at standard per-1K rates.
   - No charge for Aggregate or Lookup nodes.
   - P04: the agent margin is your call. Explain the method in the approval submission and it should pass. Ask Ibra (no code) what margin he recommends.
2. **240K pages won't carry $100K on usage.** Santhosh said "20000 pages monthly" in writing. Usage alone is about $17K a year, so the platform fee and expansion have to carry the rest (see the math below).
3. **There's no technical cover.** Ryan is out and Abhi is unconfirmed. Either confirm Abhi today or go solo: keep it commercial, and park technical questions for the Dec 11 session.

## Goal · Ask · Opening
- **Goal:** Jith agrees the shape of a Year-1 pool (DocAI first, plus headroom for other teams) and names the procurement/legal owner.
- **The one ask:** "Who owns procurement and legal, and can we book 30 minutes Fri Dec 11 to walk the order form?" Send the invite while you're still on the call.
- **Opening move:** "Santhosh says DocAI meets your needs, so let's use 30 minutes to agree what a first purchase covers and how it gets approved. You called it a 'kitty' for other teams. What should it unlock beyond DocAI's 20,000 pages a month?"
- Focus habit: take what's offered. Answer "makes sense" with a question.

## 3 questions
1. **Size:** which teams sit behind the 20K pages, what is the peak, and what does month 12 look like? (Earlier figures were 120–160K pages/mo on Aug 31 and 100K docs/mo on Oct 13.)
2. **Price the problem:** what does the Azure DI + LLM pipeline cost per loan package today? Azure Content Understanding is the named alternative. What budget did you have in mind?
3. **Paper:** who signs, and what do finance, security and legal each need? Can the October trial agreement roll into an order form? (C-0085)

## Pricing math (internal; not a quote until approved)
| Year 1 at 240K pages | $/yr | Source |
|---|---:|---|
| Deep Split, all pages ($40/1K) + Extract on ~68% ($20/1K) | ~$12.8K | Devin, prod, Dec 8 |
| Agent: our model cost ~$5.54/1K | ~$1.3K | Devin |
| Agent at a $15–20/1K price (63–72% margin), bundled into the fee | $3.6–4.8K | Devin proposal; you set the margin |
| Platform fee | **unconfirmed** | Abhi ~$15–25K ("I believe"); Metronome: DH Pace $65K, Brevet $50K, Sagard $30K |

- **Totals by platform fee:**
  - With a $15–25K fee: ~$32–43K.
  - With a $30–65K fee: ~$47–83K.
- **Getting to $100K** takes a fatter pool sized for a second team or workflow, or a written step-up.
- **Fallback:** a $25–50K first term, with the step-up trigger written into the paper.
- Pitch it as a cost per accepted package, not per page. A median packet (558 pages) costs ~$32.68 at list.
- Abhi thinks cheaper models and routing can cut agent cost. That's an internal margin lever, not something to promise.
- Don't cite DH Pace's $8.50 → $10/1K to Hexaware; it's another account's number.

## Before the call
- Get the price approved (C-0091).
- Confirm cover with Abhi.
- Check the live credit balance (C-0052): there have been no runs since Nov 26.
- Send Santhosh the roadmap deck (C-0022, partial).

## Close plan and risks
| When | Step |
|---|---|
| Wed EOD | Recap and security questionnaire, using the current SOC 2 bridge letter |
| Thu Dec 10 | Approved order form |
| Fri Dec 11 | Session with procurement |
| Dec 14–15 | Redlines |
| Dec 16 | Sign; the signers on both sides are unknown |

Risks:
- Santhosh called Dec 23 "quite difficult", and mid-January is possible. If Dec 16 slips, hold Dec 23 and don't discount to buy a date.
- Earlier paper took four redline rounds.
- Nov 23 statements about GA (mid-Jan), EU and SLAs must not become commitments.
- SFDC gaps: Economic Buyer, Champion and Paper Process are unset.

Sources:
- Granola `not_ml21p62ry6nhkp` (P04, Dec 8)
- Slack #vibe-coding Devin thread (`p1796739027639799`) and Group DM with Abhi (Dec 8)
- `CURRENT.md` (snapshot Dec 8)
- `sources/whatsapp/2026-12-08-santhosh-commercial-slot.md`
- Calendar `5vlbhvjt6nmcd8k3g5a79rb5rk`
- SFDC 006an00000xGpyUAAS
- v1 of this prep
