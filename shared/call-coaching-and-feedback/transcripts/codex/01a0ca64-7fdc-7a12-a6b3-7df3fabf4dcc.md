# Evaluate Amerihealth call

Source: Codex conversation `01a0ca64-7fdc-7a12-a6b3-7df3fabf4dcc` · local

Coverage: all-returned-pages. The export tool limits each message to 20,000 characters. Attachments and tool outputs are separate from this conversation export.
## User

i just had a call with Amerihealth, it was so so so hard to understand him because he had such a think chinese accent, but please evaluate the call 


---

## Assistant

I’ll look for the AmeriHealth call and review how you handled discovery, the conversation, and next steps, while accounting for any unclear audio.


---

## Assistant

I found the call and compared two transcripts. You uncovered real needs around handwriting accuracy and unreliable outputs, but the clearest missed opportunity came when Lin described other tools inventing information. I’m separating those coaching points from wording that may simply reflect transcription errors.


---

## Assistant

**My coaching score: 6/10. You uncovered a real problem, but didn’t turn it into a focused evaluation or a firm next step.** There’s still something to work with here.

I reviewed both transcripts of [today’s AmeriHealth call](https://notes.granola.ai/d/d5acf2a7-7177-4f6c-a125-82d783e8df3e), not the audio, so I can assess the conversation but can’t judge how difficult he was to understand live. Having to concentrate that hard on understanding someone adds real mental effort.

**What you did well**

- **You established useful facts early.** By six minutes, you had identified Azure Document Intelligence, accuracy as the priority, handwriting as a weakness, and different formats across business units.
- **You asked for clarification instead of pretending to understand.** At **4:38**, you checked whether he meant handwritten content. At **5:40**, you summarized the business-unit structure and got confirmation. Both were good listening.
- **Your first demo was relevant.** The handwritten medical forms connected to his work; he later confirmed he had similar documents.
- **You eventually proposed the right kind of proof:** testing difficult documents against his expected results. Your point at **20:51** that his own benchmark matters most was strong.

**The biggest opportunities**

**1. You needed to adapt more quickly to his request to see the product.**

He asked for examples around **2:30**, then again at **9:07**. Between those moments, you did useful discovery, but also spent several minutes on broad positioning and architecture.

For this prospect, the demo could have carried the discovery: show one medical document, then ask, “Which part of this would your current system struggle with?”

That gives both of you something concrete to discuss and reduces the burden of understanding abstract questions.

**2. Your “why change?” question introduced an unsupported assumption.**

At **15:34–15:56**, you referenced AmeriHealth “making tons of money” and said 85% accuracy had been “serving the business well.”

He hadn’t said it was serving them well. You were trying to uncover urgency, which was the right objective, but that framing could sound dismissive of the problem he had just described.

A better question: “For the documents getting around 85%, what happens to the errors? Does an operations team correct them, or do they hold up the project?”

He then told you the requirements came from internal operations teams. That was the opening to explore consequences, ownership, and deadlines.

**3. The hallucination concern was the most important missed opportunity.**

At **23:58–25:17**, he explained that competing tools extracted much of a document correctly but also added information that wasn’t there.

You eventually identified the concern, but then spent roughly **two minutes and twenty seconds** explaining document complexity, autonomous-driving experience, and different police-report formats. That didn’t establish whether Reducto would handle his specific failure better.

The stronger response would have been:

“Let me check I understood: most of the output was correct, but it added details that weren’t in the source?”

Then ask which tool, what it invented, and whether he could share the **public document he had already used**. That was especially valuable because he’d just explained that company documents couldn’t be shared.

You did request public examples at the close. The missed opportunity was connecting that request immediately to a specific failure you could test together.

**4. The demo needed tighter preparation and more precise claims.**

The wrong window, searching for the cemetery example, and comments like “What the hell is going on here?” made the presentation less controlled. The cemetery document demonstrated difficult handwriting, but it also delayed answering his benchmark question and moved away from his medical workflow.

Keep one relevant example and the benchmark ready. Also:

- Separate **confidence scores** from measured accuracy on his documents.
- Avoid claims like supporting “any edge case.”
- Demonstrate comparative performance rather than saying another OCR solution couldn’t read something.

These details matter when your prospect is explicitly evaluating accuracy and invented information.

**5. You ended with interest, but little commitment.**

“Reconnect sometime in a week or two” left no date, agreed test, or clear responsibility. His director also entered the conversation without you learning what she would need to see.

A stronger close would establish one small evaluation: a public example, the specific error to check, and a scheduled review. If he needed his director’s input first, clarify when that conversation would happen and what material would help.

**How I read Lin’s interest**

He showed substantive engagement: he described his existing stack, asked about benchmarks and pricing, discussed other tools, and explained a concrete failure. But urgency remained low, and director support was unconfirmed. **This was an interested technical evaluator, not yet a qualified buying process.**

Also, the transcript does **not clearly confirm a million documents per month**. You suggested that number and moved on; keep volume marked as unknown.

**Your priority for the next call:** ask shorter, single-part questions and summarize each important answer before proceeding. You demonstrated that skill early. Using it consistently—especially around the hallucination concern—would have made this conversation much easier to navigate and much more productive.

---

## User

what went well, and be honest, am I experiencing the same set of problems? 


---

## Assistant

I’ll look for earlier call feedback so I can distinguish recurring habits from what was specific to this conversation.


---

## Assistant

**Yes, the core problems are recurring. But there were specific things you did well, and some evidence that you’re applying the feedback.** I checked your earlier Revantage and Kroll reviews and the urgency assessment before making that comparison.

**What went well on AmeriHealth**

1. **Your opening discovery followed his answers.** You moved from his pipeline → Azure → accuracy → dirty documents → handwriting. Asking “What does dirty mean in your world?” at **4:24** was particularly good. You took a vague label and uncovered a concrete failure.

2. **You checked your understanding.** At **5:40**, you summarized how different business units feed documents into his pipeline, and he confirmed it. Given how difficult you found the conversation, that was the right technique.

3. **You qualified intent early.** Around **1:20**, you asked whether he was exploring or solving an urgent problem. At **13:32**, you checked whether he was evaluating solutions. Compare that with Kroll, where timing came up near the end. That is a specific improvement in sequencing.

4. **You uncovered enough to design a useful evaluation.** Existing vendor, difficult documents, accuracy expectations, competing tools inventing information, and restrictions on sharing data. Those are useful findings. Your first medical-document example also fit his work.

Those strengths deserve credit. You weren’t simply delivering a pitch without learning anything.

**Where the same problems showed up**

| Recurring pattern | Earlier feedback | AmeriHealth |
|---|---|---|
| You uncover a technical problem, then leave its consequences unexplored. | Revantage’s errors and extra validation work weren’t developed into a business case. | You learned some documents achieve roughly 85%, but didn’t establish who fixes the errors or what they delay. |
| A revealing buyer answer triggers a broad product explanation. | Revantage’s build-versus-buy concern led into engineering background and benchmarks. | Lin’s hallucination concern led into the autonomous-driving story and document complexity. |
| The proposed test lacks a defined decision and date. | Kroll and Revantage ended with buyer dependencies and no firm review meeting. | “Send public examples” and “reconnect in a week or two” left progress loosely defined. |

**The clearest repeat was the response to hallucinations.** That was his most specific objection, and it deserved your most specific response. Instead, you returned to a familiar explanation of why Reducto is different. That closely resembles the Revantage feedback.

My interpretation is that **you recognize product fit quickly and start explaining before you’ve finished understanding the buyer’s problem.** You ask good initial questions; the inconsistency appears in what you do with the answers.

The communication difficulty may have made that harder. I can’t assess the accent from transcripts, but the same pattern appeared in earlier reviews, so I wouldn’t attribute it primarily to this conversation.

**Are you improving?** There’s evidence of better awareness and earlier qualification. There isn’t enough evidence in this call to say that deeper follow-up and closing discipline have become consistent habits. Asking about urgency earlier is progress; establishing why the problem deserves action still needs work.

For your next call, focus on one behavior: **after the buyer describes a failure, confirm it and ask one consequence question before explaining Reducto.**

For Lin: “So it adds information that isn’t in the document. When that happens, how do you catch it, and what work does that create?”

That one follow-up would have advanced this call more than another explanation of the models.
