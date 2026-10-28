# Commenda Post-Mortem — Call Prep

**Mon Aug 3, 4:30–5:00 PM ET (30 min) · You're the organizer**
Attendees: Elliot Goldwater · Melanie Goelz (Sales Director, new) · Josh Nkoy (Founding SE) · Joseph Hartono (SE on the deal)

**Your goal:** a clean accountability review. Own it precisely, show the corrected process, don't over-apologize, don't relitigate.

---

## Read the room

- **Elliot** already has Daniel's verbatim feedback from the July 22 call. Anything that sounds like spin will land badly — he knows more than the doc says.
- **Melanie** is new and this is likely her first substantive read on you. What she should take away: this guy diagnoses his own losses without being asked and without flinching.
- **Josh Nkoy** is Founding SE. He'll hear any AE-side framing of "the SE missed it" as an attack on his function. Do not let the room drift there.
- **Joseph** is in the room. He already told you privately he thinks he should have caught the schema-less signal. **Do not let him absorb that publicly.** It was a joint judgment call and you were on every call where it was made. If he starts self-blaming, redirect: "That read was ours together, and I owned the deal."

---

## Run of show (30 min)

| Time | Segment |
|---|---|
| 0:00–2:00 | Frame: what this is and isn't |
| 2:00–06:00 | What happened — timeline, tight |
| 6:00–12:00 | Root cause: the schema-less miss |
| 12:00–18:00 | What I own + what I'd do differently |
| 18:00–26:00 | Open discussion / their questions |
| 26:00–30:00 | The three process changes, close |

---

## Opening (say roughly this)

> "I lost this one and I want to walk through why, because the reason is specific and it's fixable. Short version: we were not losing on accuracy. We were at 98.4% prompted against LlamaCloud's 94.1%. Extend was at 99.9% at twice our price. What beat us is that Commenda asked for schema-less extraction and we kept selling them prompted schemas plus split — the better architecture, and the wrong sale. When their eval shifted to unprompted on July 13, Extend set the scoreboard aside and co-built with them. We asked them for documents and ground truth. I own that as the deal owner."

Then go to timeline. Don't linger on the opening.

---

## The three things you own — say them unprompted

**1. I let the customer own the evaluation.**
No named document set, no shared ground truth, no rubric, no grader — nothing operationalized in the MSP. Piyush built his own harness in Claude, ran it through API keys rather than Studio so we couldn't see the runs, and benchmarked largely on documents we were never given. Joseph asked the exact right question on July 9 — "are vendors being evaluated on the same doc set?" — Commenda never answered, and **I didn't escalate it.** Four days of runway before the benchmark ran, unused.

**2. I let the economic buyer go dark for a month.**
Yaacov was in the room June 22 and never again. He declined June 29 and explicitly asked to review eval results before committing. I never got him that session. Per Daniel, Extend's CTO was involved throughout.

**3. I sold a demo instead of proof of value.**
We never showed how Reducto's output lands inside CommendaOS end to end — the only demonstration that actually closes this deal. The hard material never arrived (the 75-page minute book, the long-tail custom docs) and I never made it a gate.

---

## Root cause, said carefully

The headline is: **what a customer says they want and what they technically need are different things. Follow what they want first, earn trust, then advise.**

Commenda told us repeatedly that maintaining a per-country, per-doc-type schema library was infeasible for a small team expanding into new jurisdictions. We answered with seven prompted pipelines and classify-then-split. Every recommendation was individually correct and collectively asked them to absorb maintenance work they'd already said they couldn't.

The move available: extract everything schema-less, hand back the full field set with citations, let them choose the key-value pairs that matter. **Then** say "unprompted is working well — longer term you'll get more out of prompted with split." Same recommendation, made from credibility instead of resistance.

**Framing note:** say "we" throughout this section. Joseph is in the room and Josh runs the function.

---

## Anticipated questions → your answers

**"Did you know Extend was in it?"**
Yes, from the first call June 19, and re-confirmed with Daniel July 9. That's not the gap — the gap is that I knew it was competitive and still let the eval run on their terms.

**"Why didn't we know they wanted schema-less?"**
They told us; we heard it as a technical constraint to solve rather than a buying requirement to satisfy. On the July 16 call Piyush declined a strict schema, nullable fields, and split-based grouping in sequence, and closed with "we have to maybe settle in some midway kind of thing." He was asking to be met halfway on the call itself.

**"Was the pricing / zero data retention the issue?"**
No. Extend charges for ZDR too and waived it as a closing concession. Commenda never came back to ask us to match — which tells you preference had already moved. If we'd been the frontrunner, we'd have gotten that call.

**"Should you have escalated for a concession anyway?"**
Yes, on July 14 when Daniel flagged data retention. But it would have been treating a symptom.

**"Did the PTO week cost us the deal?"**
No. Coverage held — Elliot was in the channel July 17 and on the phone with Daniel eleven minutes after the loss notice. The deal was already lost by then; the decisive window was July 6–16.

**"Why were we at 59% unprompted?"**
Every vendor dropped sharply on unprompted in that test. The issue wasn't our score — it's that we spent the following week defending prompted results instead of working the unprompted problem with them.

**"What would you have done differently on July 13, specifically?"**
Two things, same day: name the shift out loud — "the criteria have moved, let's go deep on schema-less" — and take the work back: send us your real documents, we'll configure the pipelines ourselves, burn our credits, hand you a finished schema. Instead I made four asks over eight days.

**"Is this a you problem or a process problem?"**
Both, and the split matters: the process gap is that we have no standard eval protocol for competitive bakeoffs. The judgment gap is mine — I had the signals and didn't act on them.

---

## The three changes to land at the close

1. **Eval protocol as a gate in the MSP.** Named doc set, shared ground truth, agreed rubric, agreed grader, evaluators pushed to Studio so we can see runs. If a prospect won't share the eval set, that's a qualification finding to escalate — not a detail to work around.
2. **We publish the first scorecard.** Within 72 hours of receiving documents, we build ground truth on 20–30 and send graded accuracy. Whoever publishes the first number owns the scoreboard.
3. **Lead with the customer's preferred mode.** Show schema-less if they ask for schema-less. Earn the right to redirect them later.

If Elliot pushes for asks, these two: SE capacity for the 72-hour scorecard motion, and pre-authorized concession latitude so packaging objections can be answered in the moment.

---

## Landmines — do not say

- ❌ "They didn't give us a fair shot." Elliot has the feedback; this reads as deflection.
- ❌ "They went rogue." Use only as a factual answer about the benchmark, never as the explanation for the loss.
- ❌ "Joseph should have caught the unprompted signal." Even though he said it to you himself.
- ❌ "40/60 on competitive deals is normal." Unverified, and self-defense you don't need.
- ❌ Any version of "the pricing model cost us the deal."
- ❌ Over-apologizing. Own it once, precisely, then move to what changes. Repeated contrition reads as weaker than a clean diagnosis.

---

## Numbers at your fingertips

| | |
|---|---|
| Deal size | ~$45–50K ARR |
| Pricing quoted | $25K platform fee + $0.0175/credit, 3 credits/page |
| Volume | ~5K docs/mo pilot; 15–50K/mo at scale |
| Cycle | June 19 → July 22 (33 days) |
| Reducto prompted | 98.4% (LlamaCloud 94.1%) |
| Extend prompted | 99.9%, ~2x our price |
| Reducto unprompted | 59.1% (all vendors fell sharply) |
| Piyush's bar | ~99% incorporation w/ human in loop; 100% indirect tax, no human |
| POC deadline | July 14 (passed without reset); lost July 22 |

---

## Credit where it's due — say this too

Joseph was responsive throughout, flexed to IST repeatedly, asked the single sharpest question in the cycle on July 9, and had the correct technical read by July 16. Elliot was on the phone with Daniel within eleven minutes of the loss notice, which is why we have real feedback instead of guesses. Both worth naming out loud.
