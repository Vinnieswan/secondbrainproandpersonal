**I’d score the call 5/10 on a sales-manager standard.** You earned a follow-up and identified a plausible opportunity. You left the customer’s central requirement insufficiently validated, the business impact unquantified, and the buying process largely unexplored.

I reviewed the full [October 14 Circleback transcript](https://circleback.ai/meetings/E42HhPSmXnYy2kS0ydspd). This assessment covers your language, questioning, and call structure.

**1. Your biggest weakness was saying you understood before demonstrating that you understood.**

At **7:14**, Sujit explicitly raised confidence scoring for extracted attributes. At **22:54–24:31**, Satyavrat explained why: they need to decide which extracted values deserve human review.

At **26:17**, you summarized their problem as lacking the ability to determine whether something should go to a human. Sujit immediately corrected you: they already built their own confidence model.

That is a material discovery failure. They have extraction, confidence logic, and review routing. They want better signals to make that existing process more effective.

The response I wanted from you was:

> “You already have the review workflow. You need more reliable confidence for each extracted value so you can reduce review without letting more errors through. Let’s walk through one example.”

Then stay with that example until you understand the input, extracted value, confidence score, routing decision, and resulting human effort.

**2. You demonstrated what you had prepared instead of proving the problem they identified.**

At **11:37**, Sujit described hierarchical tables: parent, child, and subchild relationships getting lost. Your response moved into maps, small town names, and broad model capabilities.

Those examples showed document-reading ability. They did little to establish that Reducto would preserve the relationships Dodge cares about.

Your next move should have been:

> “Which relationship gets lost, and how does that change the attribute you extract?”

Then demonstrate that exact failure mode or request the document. A relevant demonstration should end with buyer confirmation that the output addresses their problem.

**3. You were too confident when the technical question required precision.**

At **15:08–16:38**, token-level bounding boxes became a discussion about chunking, then word and character coordinates, followed by assurances that Reducto supported it.

At **26:59**, you assured them you could provide the requested confidence capability without showing the exact output.

The issue is whether your assurance matched their requirement. These are separate capabilities:

- Locating an extracted value on a page.
- Returning coordinates for individual words or characters.
- Attaching confidence to a specific extracted value.
- Producing scores that reliably identify errors.

A confident score does not establish that the value is correct. Dodge needs to test whether those scores improve review decisions.

I would expect you to say:

> “Let me confirm the exact granularity and show you the response with our SE.”

That protects your credibility and makes the next step concrete.

**4. Your accuracy questions weakened discovery.**

At **19:32**, asking whether they wanted 95–99% accuracy produced the predictable answer that everyone wants better accuracy. It revealed little about their buying criteria.

Your comment about businesses accepting 85% was unnecessary. Dodge was explaining a legitimate tradeoff between quality and operating cost.

You also repeatedly introduced 99% without defining their current 80–85% figure. Is that measured across fields, pages, documents, or particular attributes? Which mistakes matter most?

Review rate and error rate also remained tangled together around **25:37**. They are different measurements: correct results can still be reviewed, and incorrect results can escape review.

You needed an agreed measurement method before discussing improvement.

**5. You found the business case and failed to quantify it.**

At **24:55**, Satyavrat essentially gave you the economic argument: cheaper processing is not worthwhile if it requires more people.

That was the moment to investigate:

- What share of pages currently requires review?
- How long does a review take?
- Which errors still reach downstream systems?
- What reduction in review effort would justify switching?

You uncovered approximately **500,000 pages monthly**, but scale alone does not establish value. Without review effort and incumbent dollar costs, you cannot demonstrate the financial benefit of a change.

**6. You left buying intent and the decision process underqualified.**

Sujit opened by calling this exploratory. Later, he described the issue as somewhat urgent and said results would go to his CTO and other stakeholders.

That supports continued discovery. It does not establish a purchase timetable or a qualified champion.

You needed to uncover who owns the affected systems, who controls spending, what evidence leadership requires, and whether an incumbent renewal or internal deadline affects switching.

I would keep this opportunity early-stage until that path becomes clearer.

**7. Your evaluation requirement was correct; your explanation needed work.**

Requiring guided SE involvement and schema setup before trial credits is sound. Preserve that requirement.

At **31:14**, however, you initially framed it around your need to get approval. Lead with its value to Dodge:

> “We’ll configure and validate the schemas together so your comparison measures extraction performance. Then you can run the evaluation through your existing pipeline.”

Your close also needed a deadline for sample delivery, an agreed test scope, and a results-review meeting. A scheduled kickoff is useful progress; a complete evaluation plan still needs those commitments.

Finally, at **28:41–29:22**, historical price reductions became reassurance about future pricing. Predictable pricing requires supportable commercial terms. Their model-continuity question likewise deserved a specific support and versioning discussion.

You did several things correctly: set an agenda, prepared examples, uncovered volume, asked about incumbent pricing, proposed success criteria, and secured a dated next meeting. Those behaviors created progress. **Your largest improvement opportunity is to slow down at the moments when the buyer explains something consequential.** Accurate understanding will make your demonstrations, business case, and closing substantially stronger.

The follow-up should demonstrate that understanding and give Tuesday a clear purpose.

---

**Subject: Dodge × Reducto — evaluation priorities and October 20 kickoff**

Hi Sujit and Satyavrat,

Thank you for walking me through Dodge’s current workflow. My takeaway is that improving extraction accuracy matters alongside having reliable confidence for individual extracted values, reducing human review, and managing total cost across approximately 500,000 pages per month.

For the evaluation, I suggest we focus on three areas:

- **Hierarchical tables and varied PDFs:** Use Reducto’s [layout-aware parsing](https://reducto.ai/parse) and schema-based extraction to test preservation of parent/child relationships and consistent attribute extraction across searchable PDFs and scans.
- **Confidence and review decisions:** Reducto’s [Extract capabilities](https://reducto.ai/extract) include field citations and confidence information. Our SE will walk through the exact output and validate the value/token granularity and bounding-box requirements you raised. We should measure whether those signals improve your existing confidence model and reduce unnecessary review.
- **Operating economics:** Compare processing costs and human review effort together, using your current workflow as the baseline.

For our **Tuesday, October 20 session at 9:00 a.m. ET**, we’ll work through schema setup with our SE, agree on the test scope and success criteria, and then provision the credits needed to run the comparison through your existing pipeline.

A few questions I’d like us to cover:

1. Which attributes and document types matter most, and how are you measuring the current 80–85% accuracy?
2. What share of pages goes to human review today, how long does review take, and what level of errors escaping review is acceptable?
3. What is your effective processing cost, and are there existing contract commitments that affect switching?
4. What results would your CTO and other stakeholders need to approve a change, and what decision timeline are you targeting?

Ahead of Tuesday, please send a few representative PDFs—including the hardest hierarchical tables and scans—along with the expected attributes, known errors, and approximate evaluation page count, using your approved sharing method.

I’ll also follow up on volume pricing and your questions about pricing predictability and model continuity. We should leave the kickoff with an agreed test plan and a date to review results together.

Best,  
Vinnie
