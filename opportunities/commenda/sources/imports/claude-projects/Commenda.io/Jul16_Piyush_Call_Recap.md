# July 16 Testing Check-In with Piyush — Full Recap

**33 minutes. Attendees who actually spoke: Vinnie, Joseph, Piyush.**
Sam and Adarsh were invited but Piyush said at the top they had a conflict and wouldn't join. **No Commenda buyer or decision-maker heard this conversation.** That matters — everything discussed reached Sam, Daniel and Yaacov only through Piyush's retelling.

Timestamps below are from the Circleback recording: [Jul 16 Testing Check-In](https://app.circleback.ai/meetings/xJYYuDoUceilSFCIBQMOh)

---

## What actually happened, in order

**2:10 — You open by framing the problem as configuration.**
You said that per Daniel, the accuracies weren't at a point where he'd feel comfortable recommending Reducto, and asked if that was fair. He confirmed. You then said Daniel had been "pleased with the results" of the demo schemas, and that "the success we see with our customers is when things are configured correctly," and offered to get him to a point where classify and split gave him what he wanted.

**2:51 — Piyush states the problem.** "Our use case is kind of pretty ad hoc. I tested classify, extract, and split, but there are discrepancies in the result I was expecting compared to what the ground truth is."

**4:08 — First deflection on the screen share.** You asked him to share his screen and walk through what he'd done. He said he hadn't packaged up the app and would rather "discuss the concept." Nobody pushed back.

**4:28 — Joseph goes to the artifact.** He named the specific documents where Reducto wasn't scoring 100 — `group-structure-2026`, `neuralace-ny-authority`, `percona-board-officers` — and asked to pull them up.

**4:53 — Piyush explains his test design.** Two sets: prompted and unprompted. His reason for unprompted: "we would get a lot of documents from our end user, and in most cases we won't know which document it is." He also noted prompted missed some fields even when he explicitly asked for country and jurisdiction.

**5:47 — Joseph challenges the premise.** "Are you guys gonna use unprompted in production? Because from what I'm hearing from Sam, you guys don't want to use this in production."

**6:00 — Piyush corrects him, and this is the pivotal exchange of the whole cycle.** "It's something like a mid-way approach — not completely prompted, but not exactly unprompted, because we won't really know which document we're getting. We need at least 10 fields to incorporate an entity, so we'd provide 10–12 fields, but I'd still consider it semi-prompted."

**6:43–10:39 — The grading interrogation.** This is the stretch you're remembering. Sequence:

- Joseph: did you run classification, or feed everything to the API with no schema? → "a very basic schema, this is a document, fetch fields from it. Very generic."
- Joseph: "how did you grade this?" → Piyush mishears: "how did I say it worked?" Question gets lost.
- Joseph re-approaches: unprompted returns a long JSON with no keys — "how are you able to compare the results when it doesn't produce any keys?"
- Piyush: "I'm not sure if that was the case," then describes a "very vibe-coded app" he built to compare products.
- Joseph flags it directly: "there's no way for you to match up the keys because it doesn't know what keys you're looking for."
- **Piyush answers this clearly:** "We are not looking to match exact keys, we are mostly interested in the value. If I write `company_name` and you return `CompanyName`, that's fine — I can run an LLM over it. What I'm interested in is whether I'm getting all the key-value pairs that should be there."
- Joseph asks to see the actual schemaless output. → **Second deflection: "I still have to look for it because I changed my context and was working on something else. But I can share it in the Slack group."**
- Joseph floats a theory — our grading might be too strict on keys. Piyush shuts it down: "Not really. I was just checking for values. If keys differed in casing but values were there, my script gave it 100%. So if something was missing, that means something was not returned."

**10:39–23:00 — Twelve minutes of architecture debate.** Joseph makes five successive attempts to get Piyush onto a schema-based approach, and Piyush declines each one:

| Joseph's proposal | Piyush's objection |
|---|---|
| You'll build a jurisdiction database over time, so strengthen classify/split prompts | "We're not interested in creating a library... there could be thousands of documents, and we're expanding into a lot of countries" |
| Are the CommendaOS fields finite? | Finite in the DB, but "a dynamic JSON thing" fed by a self-updating content pipeline |
| Why not just create a schema for the 10–20 incorporation fields? | If you specify 20 fields, director and shareholder documents "would be ignored very easily" — they want everything present, not just the required set |
| What if we use nullable fields? | "You're expecting me to provide a very large JSON to all the documents" — hundreds of fields passed to return two, "the rest nulls" |
| A large JSON only if you skip split; with split we group intelligently | "Even then we have to create a mapping for each document" |

At 19:12 Joseph says out loud: "I'm trying to wrap my mind — sorry, this is so confusing. This is a very hard problem."

**15:58 — The value bar, stated plainly, and missed.** "I'm not in favor of running an agent to figure out from the OCR. I can run OCR on Gemini as well — that won't be a very big task. But if you're using a third party tool, then it should provide us some incentive that we should just build a very thin layer on our CommendaOS and it should just do the job."

Translation: *Reducto has to be enough better than a cheap LLM that a thin mapping layer is all we write.* Nobody responded to this.

**16:45 — He describes his production pipeline, and it's mostly Joseph's.** Classify first to detect single vs. multi-document → split if needed → parse and extract each. The disagreement was never about classify and split. It was about whether extract runs on a **per-doc-type schema** or a **vague common prompt**. Narrower than it felt on the call.

**23:47 — His actual evidence against split.** The 75-page minute book: "each of the models that we tested — even [Reducto] split it into 60 documents. So how would we create mapping for each of those if the split is not even correct?" By his own account **every vendor failed that document the same way**, so it wasn't a discriminator — but it shaped his whole view of split.

**24:26 — Joseph asks for three things:** the hard documents, the schemas he's running, the ground truth.
**24:58 — Piyush agrees**, and volunteers to add the expected split structure. **None of it ever arrived.**

**25:15 — Your best question of the cycle.** "What needs to happen from a result standpoint for you to think this is an absolute no-brainer for you to move forward with Reducto?"

**25:32–30:23 — You extract the bar in five minutes:**
- 99%+ extraction with a human in the loop, generic pipeline, no ongoing refinement
- You push: what is "as accurate as possible"? → **"It should be as accurate as possible, I guess. No benchmark."**
- You test it with a hypothetical: if LlamaParse gives 81% and Reducto 81.5%, is Reducto better? → "Not really, because if you're not getting all the things, it's of no use to us."
- You reframe as precision *and* recall. You ask about consistency → **"What do you mean by consistency?"** You explain; he agrees consistency is a gate.
- He volunteers a second use case: an **indirect tax team** processing invoices with **no human in the loop**.
- You: "so for that team, results should be 100% accurate." → "Exactly."
- You: "so whoever gives you the most accurate results on this test is the best solution, because the secondary use case needs 100%?" → "That's correct, yeah."

**31:12 — The visibility problem surfaces.** Piyush invites you to look at his run history in your dashboard. Joseph: we can see Studio activity, not API-key requests. Piyush: "I did my API key." Reducto had no way to see any of his runs.

**31:58 — He asks to be met halfway, and nobody takes it.** "What would be the ideal scenario use case for us? I understand it would be very difficult for you to optimize a product for an unprompted case, because it's a challenge for me as well to build a pipeline out of it. **So we have to maybe settle in some midway kind of thing.**"

Joseph's answer: he'd try to build a better classify and split, and asked Piyush to send a list of every document type and field. Piyush: **"That would be, what I would say, impossible."** Call ends there.

---

## Your recollection, checked

**You remember he couldn't answer basic questions like "what is the ground truth." Partly right — be precise about which part.**

He *did* explain his methodology coherently: a per-document list of expected values, value-based matching, case-insensitive, LLM normalization for key naming, missing value = miss. Joseph tested that answer twice and Piyush held up both times. If you claim in the post-mortem that he couldn't explain his grading, Joseph will correct you in the room — don't go there.

What he genuinely **could not or would not** produce:

1. **The actual schemaless outputs** — asked directly at 9:57, deflected ("I changed my context")
2. **A numeric accuracy threshold** — "as accurate as possible, I guess. No benchmark"
3. **A definition of consistency** — he asked you what you meant
4. **The list of document types and fields** — called it "impossible"
5. **The documents, ground truth, and expected splits he committed to at 24:58** — never sent
6. **Any run visibility** — API keys only

So the accurate framing: *he could describe his method but never produced the artifacts, and never named a bar we could aim at.*

---

## Where Piyush was wrong

1. **He graded recall on schema-less output without sharing ground truth.** Testing "did you return all the fields I expected" is a legitimate test of *his* use case — but it's a recall test, not an accuracy test, and a missing field could simply be absent from the document. Unverifiable without his expected-value list, which he never sent.
2. **He committed to sending documents, ground truth and expected splits, and didn't.** Then let a comparative result stand as the basis for a decision.
3. **He set an unfalsifiable bar.** Refused a threshold, then agreed 100% was required. No vendor can clear that, including Extend.
4. **He judged split on a document every vendor failed identically** — a non-discriminator that nonetheless drove his conclusion.
5. **He tested through API keys and then assumed we could see his runs.** He didn't understand the tooling well enough to know we were blind.
6. **He wanted mutually-tensioned things** — dump-everything extraction *and* clean relational structure — and half-acknowledged it: "we can't really just dump everything."

---

## Where you went wrong

1. **You opened by re-selling instead of diagnosing.** "Success comes when things are configured correctly" plus "Daniel was pleased with the results" told the evaluator his results were a configuration error before you understood his test. That set a defensive frame for the next twenty minutes.
2. **You asked the right question 25 minutes in.** "What would make this a no-brainer?" belonged at minute three. Asked at minute 25, you got the answer with no time left to act on it, and the call ended on an impossible ask.
3. **You never got the screen share.** He deflected at 4:08 and again at 9:57 and it was dropped both times. You left the call having never seen the harness or a single actual output.
4. **You accepted "I'll send it async" for the fourth time.** No date, no owner, no next call booked. That was the moment to say: "Let's hold thirty minutes Friday and go through it together — send the zip beforehand."
5. **You anchored on 100% instead of negotiating it down.** Getting him to state the bar was excellent discovery. Ratifying it — "so in short we need 100% accuracy and 100% consistency" — validated a standard nobody could hit, and then you had to go win against it. The better move: "For incorporation with a human in the loop, would 95% with confidence flags on the uncertain ones get you there?" Turn an impossible bar into a winnable one while you have him agreeing.
6. **You let the twelve-minute schema debate run.** You were sick and Joseph was driving, but you were the deal owner in the room. Somewhere around minute 15 — after Piyush had declined the schema approach three separate ways — the call needed a redirect: "Sounds like schema-less is the requirement, not a preference. Let's stop arguing it and go make schema-less work on your hardest docs."

---

## The 90-second version for the post-mortem

> Piyush was the only Commenda person on that call — Sam and Adarsh no-showed, so no buyer heard any of it. He'd built his own benchmark in Claude and run it through API keys, so we had no visibility into his runs. He tested two modes: prompted, where we did well, and unprompted, where he graded whether we returned every field he expected. He explained the method coherently, but he never produced the outputs, never named an accuracy threshold — "as accurate as possible, I guess, no benchmark" — and never sent the documents, ground truth or expected splits he committed to at the end of the call.
>
> We spent twelve minutes of a thirty-minute call trying to move him onto schema-based extraction. He declined five different ways: strict schema, nullable fields, split-based grouping, building a jurisdiction library. His reason was consistent and reasonable — a small team expanding into new countries can't maintain thousands of document mappings. Near the end he said plainly: "we have to maybe settle in some midway kind of thing." That was an invitation and we didn't take it. We asked him instead for a list of every document type and field he might need, and he told us that was impossible.
>
> My mistake was framing his results as a configuration problem before I understood his test, and asking what would make this a no-brainer at minute 25 instead of minute 3. I also got him to agree that he needed 100% accuracy and 100% consistency — good discovery, but I ratified a bar no vendor could clear instead of negotiating it to something winnable.
