# Snippets and Example Messages

The building-block snippets a seller lifts into their own outreach, plus the self-contained outbound mechanics needed to draft the two example messages. This skill does not depend on any other writing skill; everything needed is here.

Important framing: these are **clean cold-outbound defaults, not any one person's personal voice.** The snippets are raw material and the example messages are illustrations. The seller rewrites them in how they actually write, with their real meeting offer.

## Contents
1. The 3 use-case ideas
2. The leader and doer openers
3. Extra angles
4. If they already have a parser (incumbent framing)
5. Outbound mechanics (opener forms, poke-the-bear bank, four moves, channels)
6. Voice defaults
7. Example LinkedIn message and example email

---

## 1. The 3 use-case ideas

Three bullets that show how Reducto solves a real problem for this company, specific enough to read like someone looked at their stack.

Framing by buyer type:
- PRODUCT: frame around their customers and what their product delivers.
- INTERNAL: frame around their team's operations and workflows.

The three slots:
- **Bullet 1 (always this shape)**: "Accurately parse and extract data from [their specific doc types] for [their specific workflow or product]."
- **Bullet 2**: their most specific pain signal, the edge case, extraction failure, or pipeline-quality issue most theirs.
- **Bullet 3**: the stakes, what breaks, what is at risk, or what manual process this replaces.

Rules:
- Max 12 words per bullet. The cap forces specificity.
- Technical tone. Write for an engineer, not a marketer.
- No fluff: leverage, streamline, unlock, empower, cutting-edge, transform, optimize, solution.
- Specific beats generic. Use their real document types and workflows.
- Match the problem to their pain, do not recite features.

In the dossier, show each bullet with a one-line "why this, for them" underneath. The bullet is paste-ready; the why is context for the seller. In a CSV, only the bullet goes in the cell.

Examples:

**Legal AI (PRODUCT, SPECIFIC)**
- Parse court filings and redlined contracts for their RAG pipeline.
  - Why: parsing is upstream of every answer their product gives.
- Handle multi-column contracts that break standard OCR.
  - Why: layout is where their current parser fails first.
- Ensure table accuracy for AI-powered contract analysis.
  - Why: a wrong figure becomes a wrong answer to their customer.

**PE firm (INTERNAL, SPECIFIC)**
- Parse and extract data from CIMs for due diligence.
- Handle financial-statement tables with nested footnotes.
- Feed clean portfolio data into deal-screening models.

**Healthcare AI (PRODUCT, INDUSTRY DEFAULT)**
- Parse and extract data from medical records for clinical AI.
- Handle handwritten physician notes that fail standard OCR.
- Ensure accuracy for patient data where errors create liability.

## 2. The leader and doer openers

A short opener that makes the reader recognize a pain they likely have. Produce one for a leader and one for a doer unless a specific person was named.

Format: Question + "Asking because" + reason. Max 35 words.

The question pokes at their specific pain:
- DOER: time on parsing edge cases, accuracy before data hits the model, things breaking in the pipeline.
- LEADER: AI quality issues that trace back to parsing, team time on infrastructure instead of features.

The reason shows you understand: why the problem exists, why it matters to someone in their role, and a tie to their document types when known.

Framing rules:
- Do not guess specifics you do not have; keep it to their industry and role if unsure.
- Focus on the individual: their time, credibility, success, not "the company."
- Safe to forward: if sent to a colleague, nobody looks bad.
- Assume something is already in place, especially at 1000+. The pain is "it is not perfect," not "you need to build this."
- No selling. Frame the problem; they connect the dots.
- Peer to peer, like someone who has seen this before.

Examples:

**DOER at a legal AI company (PRODUCT, 80 people)**
> How much of your week goes to the documents that don't parse cleanly? Asking because edge cases in legal filings tend to eat more engineering time than anyone budgets for.

**LEADER at a PE firm (INTERNAL, 200 people)**
> When your AI surfaces a wrong number, how often does it trace back to something that broke in document extraction? Asking because parsing errors tend to be the silent killer of AI accuracy.

**DOER at a large bank (INTERNAL, 50,000 people)**
> Curious how much of your time still goes to the documents that don't parse cleanly on the first pass? Asking because the exception handling tends to be where the real work hides.

## 3. Extra angles

Beyond the two openers, a small kit the seller can pull from. Include only angles that are real for this company; an invented hook is worse than none.

- **Trigger-event hook**: tied to a dated event from research (funding, a shipped document-AI feature, a senior AI hire, a partnership). Strongest timing angle when a real event exists.
- **Peer / proof line**: one sentence naming a relevant Reducto customer in their space, only if a genuine on-point one exists (see reducto-knowledge.md).
- **Insight line**: a sharp, non-obvious framing that earns a "hm, interesting." Example: "Most AI accuracy problems are not model problems, they are parsing problems one layer down."
- **Value hypothesis**: the one sentence for why Reducto for them; doubles as a subject line.
- **Subject lines**: 2 to 3, short, curiosity over cleverness.

## 4. If they already have a parser (incumbent framing)

Most prospects already process documents somehow, especially at 1000+ headcount. Do not write "you need to build this"; it shows you did not look. The pain is the ceiling, not the absence:
- the hard-document tail (handwriting, poor scans, nested tables, odd layouts) where their accuracy drops,
- the manual review that tail creates,
- the risk that a wrong field reaches their customer or their books.

Position Reducto as the higher-accuracy layer for the documents their current setup misses, against the specific alternative they use (in-house OCR, Textract, Azure, Google, an open-source or LLM approach, or manual plus RPA), and lean on the benchmark edge in reducto-knowledge.md. If their own docs or marketing admit a weak spot ("accuracy drops on poor scans"), name that exact tension.

## 5. Outbound mechanics

Enough cold-outbound craft to draft the two examples without any other skill.

### Opener forms (best first)
- **Action anchor (strongest when real)**: reference a real action or artifact (a launch, a hire, a public post, a job listing). Undeniable relevance. Use when a real signal exists.
- **Poke-the-bear question (the cold default)**: a neutral question that surfaces whether the pain is live, often naming a blind spot. Draw from the bank below.
- **Permission style (lowest friction)**: "Do you ever compare notes with folks working on this?" Useful when the offer is to share insight, not book a meeting.

The opener must land as one of two reactions: "yes, that is a real pain" or "hm, interesting framing." Generic statements ("scaling is hard") fail. Specific framings ("parsing falls apart on tables and handwriting") pass.

### Poke-the-bear bank (pick by persona psychology, not just topic)
- **Classic**: "How are you currently handling {X}?" "Do you have a reliable way to do {X} yet?"
- **Status / FOMO**: "Have you solved {X} yet or is it still manual?" "Are you doing {X} like the top teams in your space?"
- **Soft humility**: "I may be wrong, but do you have something in place for {X}?"
- **Ego stroke (senior)**: "You probably have this dialed in, but how are you handling {X}?"
- **Risk-based (compliance, finance, ops)**: "How do you make sure {X} does not slip through as you scale?"
- **Efficiency (under-resourced)**: "How are you doing {X} without adding headcount?"
- **Constraint (CFO, COO)**: "What is your visibility into {X} right now?"
- **Binary**: "Is your system for {X} where you want it, or still ad hoc?"

Mapping: senior or C-suite to ego stroke or constraint; operator or IC to classic or efficiency; compliance owner to risk-based; someone who likely has a partial solution to soft humility or binary; a hot category to status or FOMO.

### The four moves (email body)
1. **Opener**: the pattern interrupt above.
2. **Why**: one or two sentences of problem framing sharper than their inbox average. Frame the environment as the source of the problem, never them as failing. "Most approaches fall apart on tables and handwriting" beats "you're probably struggling."
3. **Offer**: concrete and low-friction. For a Reducto seller, common offers: a short technical walkthrough with the engineer behind the approach, a test of Reducto on their trickiest documents, or a peer chat to compare notes. Bound the time (15 to 25 minutes), say what it is not (not a pitch), and name a concrete takeaway. The seller swaps in their real offer.
4. **CTA**: one soft question. "Worth a look?" "Open to it?" No calendar link in a first touch. The message should be useful even if they never reply.

### Channels
- **Email**: about 80 to 100 words, 120 ceiling. Full four moves.
- **LinkedIn connection request**: 300 character hard limit. One question, one micro-reason, one soft CTA. Almost always question-led, no room for proof.
- **LinkedIn first message (after they accept)**: warmer, about 70 to 90 words, open with "Thanks for connecting," then the four moves.

### Hidden-objection check (run it in your head)
The reader silently asks: did this land in the right inbox; is this a pitch in disguise; how long; who would I meet; what do I walk away with; why now; why me. Pre-empt the two or three that are loudest for this reader inside the message. You do not need to answer all of them.

## 6. Voice defaults

Clean cold-outbound style, neutral, so a seller can adapt it fast:
- Peer to peer. "I" and "you", not "we" and "our company."
- Contractions. Short paragraphs, 2 to 4 sentences, whitespace.
- No em dashes, no en dashes, no exclamation points.
- No buzzwords: leverage, synergy, align, circle back, loop in, solution, optimize, streamline, unlock, empower, transform, cutting-edge, game-changing.
- No filler openers ("I hope this finds you well," "I wanted to reach out"), no "Dear / Sincerely," no congratulations as filler.
- Every specific must be true. A made-up detail tells the reader you did not look.
- The 100/0 filter: every line is about what *they* get, not what Reducto wants. "We built a new approach" becomes "you'd see how this handles your trickiest docs."

## 7. Example LinkedIn message and example email

Draft one of each from the most compelling, pain-led POV. Label both clearly so the seller knows to rewrite them in their own voice and drop in their real offer. One of each, not a sequence.

**Example LinkedIn connection request (under 300 characters)**
> Hi {first}, nice to connect. Still building RAG over filings? Guessing accuracy on scanned, multi-column docs is the part that quietly eats time. Open to comparing notes on a different approach to the parsing layer under it?

**Example email (pain-led, four moves, seller adapts the offer)**
> Subject: the filings that don't parse cleanly
>
> Hi {first},
>
> How much of the team's week goes to the filings that don't parse cleanly, the scanned and multi-column ones? Asking because that tail tends to eat more engineering time than the volume suggests, and it is usually where a wrong citation sneaks into the product.
>
> Most parsing setups handle the clean 85 percent and plateau on the rest. We took a different approach, layout-aware models plus vision-language review, that holds accuracy on exactly those hard documents.
>
> Worth a short walkthrough with the engineer behind it, or a test on a few of your trickiest filings? Not a pitch, and you'd keep the comparison either way.

Both examples are illustrations. Tell the seller to swap the document types, the offer, and the wording for their own.

