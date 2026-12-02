# Regional Management — follow-up email and call script (December 2, 2026)

Prepared for Vinnie's call with Prabhash Verma on Wednesday, December 2, 2026. Draft only: nothing has been sent and no Gmail draft was created.

## Where things stand (internal, not for the customer)

- **Last two-way contact:** Prabhash's email on Nov 2 asking who signs the MNDA. Vinnie replied with Mark Terwilliger (mark@reducto.ai).
- **Vinnie's unanswered touches:** recap on Nov 9 and NDA nudge on Nov 11. No reply since. Three weeks of silence.
- **NDA:** Mark said on Nov 3 in #deal-desk that he hadn't received it. A Slack search today found no later receipt. Treat it as **not received** until Mark confirms.
- **His timeline:** finalize architecture and vendor list by end of 2026, with use starting early 2027. About four weeks left in the year.
- **His scope (Nov 3):** classification and extraction first, with uncertain ("yellow") cases flagged for underwriters and people still reviewing. Fraud and AI-generated documents need a separate vendor. He has Studio API access and mentioned pointing Claude at the API himself.
- **Unknowns to fill:** budget owner, who else is on the vendor decision, whether his legal team ever sent the MNDA, and which architecture he's leaning toward.

## Call script

**Opener**
> "Hi Prabhash, it's Vinnie from Reducto. Did I catch you at an OK time for two minutes?"

**Reason for the call**
> "You mentioned you wanted the architecture and vendor list settled by year-end, and we're about four weeks out. I wanted to see where things landed and whether there's anything stuck on our side, especially the NDA."

**Questions (pick 2–3)**
1. **NDA:** "Did your legal team send the MNDA to Mark? He hadn't seen it on our side, so I want to make sure it didn't get lost."
2. **Architecture:** "Last time you were weighing a standalone document agent against feeding Reducto into your broader decision engine with DMV and credit data. Which way are you leaning?"
3. **Decision:** "Who else weighs in on the vendor list, and is there a budget owner I should be aware of?"
4. **Self-serve:** "Have you or the team tried Classify through the API on your own since we spoke? Anything you ran into?"
5. **Timing:** "Is year-end still the target, or has it moved?"

**If the NDA is still stuck, offer a way to keep moving**
> "We can start before the NDA clears. If you send us public or synthetic examples, like a wrong document in the ID slot, a document type you won't accept, and an unreadable photo, Ryan can set up a Classify config and show you how it handles those cases. Then we swap in your real documents once legal clears."

**Common responses**
- *"Still with legal."* → "Totally understand. Who's handling it on your side? I'll make sure Mark is ready to sign the same day."
- *"Busy / not a priority right now."* → "Makes sense. Is it still a year-end decision, or should I check back in January?"
- *"Looking at other vendors."* → "Good to know. What would you need to see from us to make the shortlist? Happy to run your test cases side by side."
- *"We're building it ourselves with the API."* → "Great. Ryan can review the schema and category setup so you don't trip on edge cases, like making sure a wrong upload doesn't get forced into the closest category."

**Close: get a specific next step**
> "Can we put 30 minutes on the calendar next week with Ryan to either walk through test cases or review your setup? Does [day/time] work?"

**Voicemail (about 20 seconds)**
> "Hi Prabhash, Vinnie from Reducto. You'd mentioned finalizing your architecture and vendor list by year-end, so I wanted to check in and see whether the NDA made it to Mark. I'll send a quick note with a way we can keep testing in the meantime. My number is 201-290-9680. Thanks."

## Follow-up email (send after the call, or after the voicemail)

**Subject:** Regional / Reducto — getting to your year-end architecture decision

Hi Prabhash,

[If you spoke: Thanks for the time today.] [If voicemail: I just left you a quick voicemail.] With your year-end target for the architecture and vendor list coming up, I wanted to make it easy to keep moving.

**What we heard**
- Your first goal is to catch wrong or unacceptable uploads early and pull the right fields, so underwriters spend their time on the uncertain "yellow" cases, not on routine checks.
- You want people to stay in the loop while you decide whether document reasoning lives in a standalone agent or in your broader decision engine alongside application, DMV and credit data.
- Authenticity and AI-generated-document detection will be handled by a separate solution.

**How we can help**
- Classify can sort each upload into your document categories, including an explicit "other" category, so a wrong document isn't forced into the closest match.
- Extract can return the fields you need as structured JSON with citations back to the source, so reviewers can check results quickly.
- Either approach fits your architecture: we can send outputs into your decision engine, or we can evaluate a document agent if you'd rather it own more of the review.

**Next steps**
- **NDA:** Could you confirm whether your team has sent the MNDA to Mark Terwilliger (mark@reducto.ai)? He hasn't received it on our side yet.
- **Start before the NDA clears:** If you share public or synthetic examples (a wrong document in an ID slot, a document type you don't accept, an unreadable photo), Ryan and I can set up a Classify test and walk you through the results.
- **If you're testing on your own:** The [agent guide](https://docs.reducto.ai/agent-guide) and [Classify API reference](https://docs.reducto.ai/api-reference/api/sections/classify/operations/classify) are set up for exactly the "point Claude at the API" approach you mentioned. Ryan is happy to review your schema.
- Would 30 minutes next week work to review test cases or your setup? [Proposed day/time]

Best,
Vinnie

## Before sending

- Replace the bracketed opener and proposed time based on how the call goes.
- If Mark confirms the NDA arrived before you send, replace the NDA bullet with a request for representative documents, expected outputs and policy guidance.
- If Prabhash names other stakeholders or a budget owner on the call, add them to `CURRENT.md`.
