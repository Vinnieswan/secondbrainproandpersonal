# Method and source notes

## Source and scope

Adapted from the user-supplied `cold calling sucks.json`, whose document title is *Cold Calling Sucks (And That's Why It Works): Audiobook Guide*. The JSON contains a 73-page parsed guide, including talk tracks, chart descriptions, and worksheets. It is an audiobook companion, so do not claim access to the full audiobook, audio delivery examples, QR destinations, or material not present in the JSON.

These notes are a paraphrased working adaptation. The installed skill is self-contained and does not require the original Downloads file. Page numbers below refer to the JSON's original-page metadata.

| Source location | What this skill uses |
| --- | --- |
| Minimum viable framework, p. 5 | Context → permission → problem → solution → interest |
| Chapter 1, pp. 8–15 | Two main openers, sparse-research fallback, conversational delivery |
| Chapter 2, pp. 16–24 | Concrete problem construction, one-sentence solution, interest ask |
| Chapter 3, pp. 26–28 | Acknowledge, invite explanation, propose a useful exploratory conversation |
| Chapter 4, pp. 29–50 | 18 objections and the distinction between interruptions and product objections |
| Chapter 5, pp. 51–57 | Gatekeeper progression, two voicemail formats, email continuity |
| Chapter 6, pp. 60–65 | Account fit, buying signals, right persona, timing |

Account evidence labeling, explicit claim verification, output sizes, and the timing targets in SKILL.md are implementation choices for this skill. They are not quotations or claimed rules from the book. Some book examples use guilt, assumptions of familiarity, or promises to prevent future calls. Retain the underlying conversational method without importing unsupported claims or overriding a clear refusal. The book's conversion figures are historical context, not guaranteed outcomes or current benchmarks. No chart claims are needed to write a script.

## Choose the opener

### Tailored permission: default

Use when you have a relevant fact about the account. Structure: relevant observation → honest acknowledgment of the cold call → brief permission request. Identify the caller and company naturally.

Adaptable original wording:

> “[Name], I saw [verified workflow-relevant fact]. It's [caller] with [company]—this is a cold call. Can I take 30 seconds to explain why that caught my attention?”

The fact should lead directly into the problem, not merely prove that the caller found the website. A new office is useful only if expansion changes the workload, handoffs, or operational constraint you address.

### Familiarity: use a real connection

The guide calls this “Heard The Name Tossed Around.” Structure: genuine shared context → introduction → ask whether the company is familiar. Speak casually without pretending you already know the person.

> “[Name], we work with [supported relevant peer/customer]. It's [caller] at [company]. Have you come across us?”

If yes, ask what they know and build on the answer. If no, move smoothly into the short problem proposition. Do not fabricate a referral, imply a named person recommended the call, or infer that sharing an investor means the seller works with that investor's companies.

### Thin research: honest fallback

> “[Name], it's [caller] at [company]. This is a cold call about [specific workflow relevant to role]. Could I give you the short reason I reached out?”

Do not say the call is well researched if there is no meaningful research. Avoid filler greetings and asking whether this is a bad time as the default opening. If the prospect says the timing is bad, listen and adapt.

## Build a problem someone can picture

The guide deepens the problem in five layers:

1. Base problem: the task is difficult or slow.
2. Persona: who specifically encounters it?
3. Annoyances: which exact failures or repetitive tasks make it hard?
4. Scenery: when, where, and in what workflow does it happen?
5. Emotion: why is that moment frustrating, costly, or risky?

Use those layers to choose concrete words, not to cram five clauses into a long sentence. Prefer a single scene: someone reconciling mismatched entries before a deadline, chasing missing fields after an upload, or rebuilding reports after a format change. Name artifacts and handoffs when supported. Don't invent a dramatic consequence or put emotions into the prospect's mouth as fact.

**Generic:** “We help teams improve efficiency with automation.”

**Specific hypothetical scene:** “If each supplier sends a different invoice layout, your team can end up fixing the same fields again before those invoices reach approval.”

**One-sentence solution:** State the mechanism that changes that scene, using only known capabilities. Then stop talking about the product.

**Interest ask:** Offer a useful next conversation, such as examining that workflow or seeing a supported approach. Ask for interest first. “Would it be worth seeing how that could work for your team?” is enough.

## Tone and timing

Use calm, direct delivery. Sound engaged when describing the annoyance, matter-of-fact about the solution, and relaxed when asking for interest. Humor is optional and should fit the seller and prospect; self-deprecation is not required.

Put `[pause]` after permission and after the interest question. Slow down when hearing an objection. Let the answer determine the next branch. Script only the seller's possible responses; do not present imagined prospect admissions as known facts.

Estimate timing at roughly 125–150 spoken words per minute. A pitch of about 55–65 words leaves more room inside a 30-second promise than a dense 90-word pitch. Count actual spoken language, not labels and notes. These are drafting checks, not performance guarantees.

## Original worked example with fictional inputs

**Supplied facts for this example only:** The fictional seller FieldCheck flags missing invoice fields before approval. The fictional target Northstar Fixtures announced that it is adding suppliers. The caller is Maya and the target is operations leader Jordan. No customer results or current Northstar problems are known.

**Opener:**

> “Jordan, I saw Northstar is adding suppliers. It's Maya with FieldCheck—this is a cold call. Can I take 30 seconds to explain why I reached out?”

`[Pause for permission.]`

**Problem → solution → interest:**

> “If those suppliers send invoices in different layouts, your team can end up chasing missing fields just as invoices need approval. FieldCheck flags missing invoice fields before they reach that step. I don't know whether that's an issue for you, but would it be worth seeing how that could work for your team?”

`[Pause.]`

**If interested:**

> “We could walk through how the missing-field check works and see whether it fits your approval process. What day tends to work for you?”

The conditional “if” is essential: an announcement about suppliers does not establish a broken invoice process. The fictional product capability is explicit input, not something inferred from its name.
