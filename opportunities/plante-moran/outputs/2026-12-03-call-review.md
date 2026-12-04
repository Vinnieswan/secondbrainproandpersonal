# Plante Moran: Dec 3 call review (internal coaching)

Source: [full Gong transcript](../transcripts/meetings/gong/5538403571705691608.md), call 5538403571705691608, Dec 3, 2026, 3:45 p.m. ET. Fred joined at 07:51; customer conversation ran about 28 minutes. Written Dec 3, 2026 from the full available transcript text.

## What Fred asked for (33:53–35:41)

- **From peer tax firms specifically**, not accounting in general: the feedback they gave on where they got lift or a value play.
- **Four or five discrete items**, concrete enough to compare against what Reducto showed.
- **Purpose:** take them to his tax team and ask whether those friction points exist in their production setup.
- **Gate:** only if the tax team finds a real friction point will he bring everyone back together on a call.
- **Not agreed:** sending sample documents ("I'll have to think about it") or the Wednesday/Thursday follow-up. He wants the peer feedback first.

## Customer facts

- Plante Moran built a firm-wide context layer: an ontology linking the lakehouse, Microsoft 365, semantic layers and communication protocols.
- Extraction today uses frontier models from Anthropic and OpenAI. An earlier custom Azure ensemble (stacked vision-language models plus OCR) was outperformed by current frontier models in their tests.
- One-shot extraction is unreliable at volume (about 4,000 documents into the context layer). They iterate with training cases and persistent checks.
- Target workflows take several people 10–20 days. Example: financial due diligence, defined as about 15 required outputs, automated through to a first draft.
- They have their own harness, a versioned skill library and full lineage across workflow steps.
- Tax uses a domain SaaS platform. The transcript renders its name as "abacus"; verify before using it. The custom harness work is not yet fully in production.
- Evaluation uses ground truth created by SMEs. They compared the old ensemble with Cowork and Anthropic models.
- He has heard of no quality problem yet. He expects a quality wall later, around 88% accuracy against a 99% requirement.

## Critique

**Arth jumped ahead twice**
1. At 11:38, his first contribution was the accounting and tax-prep use case, before discovery was complete.
2. At 15:57 he asked the best discovery question of the call. Fred answered with 10–20 days of work, multiple people and financial due diligence. Arth went straight into a W-2 tax-agent demo instead of probing. That was a workflow Fred had not raised, and Arth said he did not really understand taxes to the AI lead at a top-15 accounting firm. Fred's next question asked how much of the demo was out of the box and how much was custom: a credibility check.
3. At 24:44 he claimed Reducto was significantly more accurate than Azure and frontier models, without evidence, to a buyer who measures against ground truth.
4. Pitching an agent harness to someone who built his own creates competition. Fred later framed the real entry point himself (29:16): whether Reducto's API is worthwhile inside his harness.

**Vinnie**
- Leading discovery: "accuracy, cost and latency" were offered as his pains. Two paraphrases put pain in Fred's mouth (13:53 and 23:05), and he corrected both. After the second, he said he had heard no complaints.
- When the buyer says there is no pain, ask where it will appear. Better questions: which documents worry him as FDD moves to production, and who in tax handles the exceptions.
- The financial-statements demo fit FDD well; the long-term-debt reclassification example was strong. It ran as a monologue of about 2.5 minutes. The per-page cost argument missed someone measuring workflow outcomes.
- Introductions came 3.5 minutes into the meeting, with no time check after Fred arrived late and said he had little time.
- The close stacked three asks: samples, a custom pipeline and a meeting. Fred declined to commit. Mirroring his ask and holding a tentative time would have been stronger.
- Not qualified: tax-team owner names, decision process, budget or mandate, timeline.

**Omar**
- The evaluation question at 29:42 was strong; it revealed the SME ground truth. "Where should we help first?" at 32:13 drew out the actual ask.
- His "self-improving workflows; we house the context" pitch repeated the harness-competition problem.

**Recording sensitivity**
- At 16:42, Fred asked for the note-taker to be turned off. The archived transcript continues to 35:47. Confirm what happened. Do not quote or share anything Fred said after 16:42 outside the team, and raise the recorder settings with the team.

## Deal read

Early discovery with low urgency and no pain he would admit. The deal runs only through Fred. The next gate is the tax team recognizing a friction point. The ground-truth set is the lever: a side-by-side test costs Plante Moran almost nothing.
