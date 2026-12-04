---
title: Founder lens — supplemental rubric
type: method
updated: 2026-12-04
owner: Vinnie (corrections win)
---

# Founder lens: what the CEO does that an AE can learn

The [main rubric](rubric.md) measures the sales process: discovery, impact, power and the close. When a founder and CEO sells, a different set of skills carries the room. These are **authority, a point of view, technical depth, executive altitude and conviction.**

An AE can't borrow a founder's title, but every one of these skills can be learned. The founder lens scores them, so Vinnie and the CEO can be compared directly.

## How it's used
- **Who gets scored:**
  - every CEO call in the sample, scored on the main rubric *and* this lens;
  - every Vinnie call scored from 2026-12-04 onward, on both as well.
- **Joint calls**, where Vinnie and the CEO are both on the call:
  - each gets a scorecard;
  - the scorer also writes a `joint_note` on how the two divided the call, and whether Vinnie kept ownership of the deal or deferred.
- **Same standard as the main rubric:** the Coach is fair and hard to impress. A 3 is a competent senior seller; a 5 belongs on a training reel. Every score needs a timestamp and a short quote, and every score of 3 or below needs a rewrite.

## The six dimensions

### F1. Point of view and narrative
- **What a 5 looks like:**
  - **A thesis, not a deck.** A crisp, memorable story about why the buyer's world is changing and why now. The buyer could retell it to their boss.
  - **The reframe works.** It is backed by something specific, and the buyer engages with it rather than nodding along.
- **5:** the buyer repeats or builds on the framing.
- **3:** a clear pitch, but generic, or a list of features.
- **1:** no story at all, only answers to questions.

### F2. Credibility and depth
- **What a 5 looks like:**
  - **Depth when challenged.** Hard technical or industry questions get specific, confident answers that come from real experience: architecture, accuracy trade-offs, what other customers do.
  - **The rep stays in the conversation.** Questions aren't reflexively handed to someone else, and there's no hand-waving.
  - **Proof the buyer can check:** numbers, named patterns, or a live example.
- **5:** turns a skeptic, or wins the room's technical trust.
- **3:** solid answers, but defers the deep questions.
- **1:** vague, or wrong.

### F3. Executive altitude
- **What a 5 looks like:**
  - **Altitude matches the audience.** With executives: strategy, risk, P&L and competitive position, said briefly and answer-first. With engineers: specifics.
  - **Smooth level changes.** Moves between the two levels without losing either audience.
  - **Economy of words.** Says more with less.
- **5:** an executive leans in and asks the next strategic question.
- **3:** right content, but too long or too low-level for the audience.
- **1:** a technical monologue to an executive, or fluff to an engineer.

### F4. Candor and conviction
- **What a 5 looks like:**
  - **Honest limits.** Says what Reducto doesn't do. Disqualifies a bad fit and names trade-offs.
  - **Holds firm.** Holds a position under pressure, on price, scope or approach, without overselling or caving.
  - **Constructive tension.** Pushes back on the buyer's assumptions.
- **5:** a candid "no" or a pushback that builds trust and moves the deal.
- **3:** honest when asked, but avoids friction.
- **1:** overpromises, or agrees with everything.

### F5. From vision to deal
- **What a 5 looks like:**
  - **The big picture becomes a concrete shape:** a partnership structure, a phased path, a strategic or commercial next step, a mutual plan.
  - **Senior buyers get asked to do something.** No time with them ends as "interesting".
- **5:** a vision-level conversation ends with a specific, senior-owned commitment.
- **3:** good energy, but the next step is left to the AE or kept vague.
- **1:** no bridge at all.

### F6. Presence and room control
- **What a 5 looks like:**
  - **Controls pace and energy.** Draws in quiet stakeholders and manages several senior people at once.
  - **Commands without dominating.** Listens as hard as they talk.
  - **On joint calls, lifts the AE rather than replacing them,** for example by handing the deal back explicitly.
- **5:** the room clearly follows the rep's lead, and the AE leaves the call with more authority than they came in with.
- **3:** steady but flat; the call runs itself.
- **1:** loses the room, or talks over people.

## JSON
Add these fields to the scorecard schema in [SCORING.md](SCORING.md):

```json
"founder_lens": {
  "narrative":   {"score": 1-5|null, "evidence": "[mm:ss] quote", "rewrite": "…|null"},
  "credibility": {…}, "altitude": {…}, "candor": {…}, "vision_to_deal": {…}, "presence": {…}
},
"with_ceo": true|false,
"joint_note": "how the AE and CEO split the call; who owned the deal (joint calls only)"
```
