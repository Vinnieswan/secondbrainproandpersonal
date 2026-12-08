# ABM call openers + voicemails: steps 2 and 4 (Day 3, Day 8)
Draft v2, Dec 8, 2026. Call Prep for Vinnie. For pasting into each sequence's Nooks dialer notes. Nothing has been sent or posted, and nothing has been written to Salesforce or the repo.

**How to use it**
- **Structure (from the writeup):** Day 3 = step 2, a call two days after the Day 1 email, built on the writeup's question "who keys it?". Day 8 = step 4, a call plus a LinkedIn connect with no note. It follows the Day 6 email: r-1 mini at $1 per 1,000 pages makes the **back-file** affordable, and the ask is to see it on a few of their own documents. "Not you? Who owns it?" sets up the Day 11 email.
- **Applied from the cold-call-scripts skill:**
  - Each opener uses the tailored-permission format: one sourced account fact, then "this is a cold call", then "Can I take 30 seconds?".
  - After the pause comes one problem scene, phrased as an "if", then one sentence on what Reducto does, then one question.
  - If the prospect is interested, ask which day works. No invented times.
  - Day 3 voicemail = the skill's voicemail 1 (context only, points to the email). Day 8 voicemail = voicemail 2 (context plus one supported fact).
  - Each account has 2 likely responses and an exit. Sources are kept out of the spoken lines.
- **Delivery:** `[pause]` = stop and let them talk. Openers run about 15 seconds and pitches about 25–30 seconds. Say your number where it says **[callback number]**. Word counts cover the spoken words only, and the number counts as one word (about 3 seconds aloud).
- **Before any Day 3 call:** the scripts say "I did send you a short note". Only use that line if step 1 actually went out to that contact. [verify in Nooks]

---

## 1. FM Global
**Document type: engineering reports** · Pains sourced: yes

**Call angle:** FM's loss-prevention engineers make about 50,000 location visits a year, and its AI submission agents are being extended to impairment work. If the values in engineering reports still get pulled out or checked by hand, Reducto is the parsing piece underneath FM's own stack, not a replacement for it.

### Day 3 call opener
> "{{first_name}}, I saw FM's engineers make about 50,000 location visits a year. It's Vinnie at Reducto. This is a cold call, though I did send you a short note. Can I take 30 seconds to explain why that caught my eye?" `[pause]`
>
> "Those visits produce a lot of engineering reports. If the values in them still get pulled out or checked by hand before underwriting uses them, that's a lot of rereading. We turn reports like that into structured data, with every value linked to the page it came from. Quick question: when one comes in today, who keys it?" `[pause]`
>
> *If it's people:* "Would it be worth 15 minutes to see that on a report like yours? What day works?"

### Day 3 voicemail (47 words, ~20 sec)
> Hi {{first_name}}, it's Vinnie at Reducto. FM's engineers make about 50,000 location visits a year, and I had one question about the reports that come out of them: who keys the values today? I'll send a short note with why I'm asking. My number is [callback number].

### Day 8 call opener
> "{{first_name}}, I saw FM's submission agents are being extended to impairment work. It's Vinnie at Reducto, following up on my notes. Got 30 seconds for a different angle?" `[pause]`
>
> "FM builds its own AI, and I'm not here to replace it. If long engineering reports are the hard part, we're the piece underneath: structured data, a page link for every value. Our r-1 mini model does it at $1 per 1,000 pages, so years of old reports are affordable too. Worth seeing it on a few of your own reports?" `[pause]`
>
> *Not their area:* "Who owns engineering reports there? A name is plenty."

### Day 8 voicemail (53 words, ~20 sec)
> Hi {{first_name}}, Vinnie at Reducto. FM's submission agents are moving into impairment work, and engineering reports are the hard part. We turn them into structured data, each value linked to its page. Our r-1 mini model runs $1 per 1,000 pages, so old reports are affordable too. I'll send a note. [callback number].

**Likely responses**
- *"We build our own on Azure."* → "Makes sense. When a report layout changes, does your pipeline handle it, or does someone fix it?" If someone fixes it, offer to look at that one step. If it works, say "Sounds covered, thanks."
- *"Not my area."* → "Who owns engineering reports? A name is plenty."
- *Exit:* "Understood. Thanks for being direct, I'll leave it there."

**Sources:** `opportunities/fm-global/research/2026-12-08-atlas-abm.md`
- The 50,000 visits figure and the 93% of risk reports delivered through the portal: Business snapshot.
- The submission agents "extending to claims and impairment": fm-h2/fm-h5, from the Nimble Gravity case study.
- The in-house Azure build risk: Gaps and risks.
- The component framing is the brain play *position-as-a-component*. `CURRENT.md` (stub, no customer touch) agrees.

---

## 2. Conduent
**Document type: faxes and scanned forms** · Pains sourced: yes

**Call angle:** At Investor Day (Sept 30, 2026), Conduent said GenAI now automates about 60% of roughly 1.2 million EOBs a year, and that it plans to reuse that work for purchase orders, property damage forms and mortgage documents. The CEO called handwriting recognition key. The opening is the other 40%, plus every new form type.

### Day 3 call opener
> "{{first_name}}, I saw at Investor Day that GenAI now handles about 60% of Conduent's 1.2 million EOBs a year. It's Vinnie at Reducto. This is a cold call, though I did send a short note. Can I take 30 seconds on why that caught my eye?" `[pause]`
>
> "If the other 40% are the faxed, handwritten or odd-layout ones, I'd guess a person still keys them. We turn faxes and scanned forms into structured data, with a page link for every value. Quick question: when one of those comes in today, who keys it?" `[pause]`
>
> *If it's people:* "Would it be worth 15 minutes to see that on a few of the hard ones? What day works?"

### Day 3 voicemail (48 words, ~20 sec)
> Hi {{first_name}}, it's Vinnie at Reducto. Your Investor Day said GenAI handles about 60% of your EOBs. I had one question about the faxes and scanned forms it can't read: who keys those today? I'll send a short note with why I'm asking. My number is [callback number].

### Day 8 call opener
> "{{first_name}}, I saw Conduent plans to reuse its EOB work for purchase orders, property damage forms and mortgage documents. It's Vinnie at Reducto, following up on my notes. Got 30 seconds for a different angle?" `[pause]`
>
> "If every new form type means new build work, one parsing layer you reuse across all of them could save a lot of it. Our r-1 mini model reads faxes and scans at $1 per 1,000 pages, so even an old scan backlog is affordable to run. Would it be worth seeing it on a few of your own forms?" `[pause]`
>
> *Not their area:* "Who owns faxed and scanned forms there? A name is plenty."

### Day 8 voicemail (52 words, ~20 sec)
> Hi {{first_name}}, Vinnie at Reducto. You plan to reuse your EOB work for purchase orders, property damage forms and mortgage documents. We'd be one parsing layer across all of them. Our r-1 mini model reads scans at $1 per 1,000 pages, so old backlogs are affordable. I'll send a note. [callback number].

**Likely responses**
- *"We already automated that."* → "Right, that's why I called. What happens to the ones it can't read?" Follow their answer, or exit.
- *"We use FastCap / our own tools."* → "Got it. Which form type was hardest to add?" Only go on if they name one.
- *Exit:* "Understood. Thanks for being direct, I'll leave it there."

**Sources:** `opportunities/conduent/research/2026-12-08-atlas-abm.md`
- The EOB figures, the reuse plan and the handwriting quote: What's new and cnd-h1. The Investor Day transcript was only partly read.
- Possible overlap with FastCap/Conni and the in-house EOB build: Gaps and risks.
- `CURRENT.md` snapshot: step 1 went to 5 contacts on Dec 7 (Olmo, Panchapakesan Subramanian, Dockett, Hawkins, Khatri).

---

## 3. H&R Block
**Document type: tax forms and statements** · Pains sourced: yes

**Call angle:** At its Dec 3, 2026 Investor Day, H&R Block named "Eliminate Data Entry" and said it would cut variable labor hours by more than 20% (about $100M) by FY2029. Its Second Look service, which reviews up to 3 years of prior returns, tripled in volume. Call before tax season (Jan–Apr).

### Day 3 call opener
> "{{first_name}}, I saw at the Dec 3 Investor Day that H&R Block wants to eliminate data entry and cut variable labor hours by more than 20%. It's Vinnie at Reducto. This is a cold call, though I did send a short note. Can I take 30 seconds on why?" `[pause]`
>
> "If tax pros are still typing from W-2s, 1099s and long brokerage statements, that's a big piece of those hours. We turn tax forms and statements into structured data, with every value linked to its page, and your team keeps the tax rules. Quick question: when a client sends one in today, who keys it?" `[pause]`
>
> *If it's people:* "Would it be worth 15 minutes before the season starts? What day works?"

### Day 3 voicemail (54 words, ~20 sec)
> Hi {{first_name}}, it's Vinnie at Reducto. Your Investor Day set a goal to eliminate data entry. I had one question about tax forms and statements: when a client sends a W-2 or a brokerage statement, who types it in today? I'll send a short note with why I'm asking. My number is [callback number].

### Day 8 call opener
> "{{first_name}}, I saw Second Look tripled in volume, reviewing up to three years of prior returns. It's Vinnie at Reducto, following up on my notes. Got 30 seconds for a different angle?" `[pause]`
>
> "If those prior returns come in as PDFs from other preparers, someone has to read every line. Our r-1 mini model turns tax forms into structured data at $1 per 1,000 pages, so three years per client is affordable to run. Would it be worth seeing it on a few sample forms before the season starts?" `[pause]`
>
> *Not their area:* "Who owns tax-form intake there? A name is plenty."

### Day 8 voicemail (53 words, ~20 sec)
> Hi {{first_name}}, Vinnie at Reducto. Second Look reviews up to three years of prior returns, and it tripled in volume. Our r-1 mini model turns tax forms and statements into structured data at $1 per 1,000 pages, so prior years are affordable too. I'll send a note before the season starts. [callback number].

**Likely responses**
- *"It's almost tax season, no time."* → "Totally fair. Is a quick look before January better, or May?" Honor whichever they pick.
- *"We looked at this before."* → "That's fair. What got in the way?" Don't bring up the earlier evaluation unless they do. [verify whether this contact was part of it]
- *Exit:* "Understood. Thanks for being direct, I'll leave it there."

**Sources:** `opportunities/h-r-block/research/2026-12-08-atlas-abm.md`
- Eliminate Data Entry, the more than 20% / ~$100M target and the Second Look figures: What's new, hrb-h1 and hrb-h3. The Investor Day transcript was only partly read.
- "Call before tax season": Gaps and risks.
- `CURRENT.md`: Closed Lost on Sept 2, 2026, after Bob Crawford paused. Greeting problems: Kyle Donaldson's first name is blank and John Rajan's name is reversed.
- The brain segment *tax-accounting-and-legal* rules out ever saying "we generate the return".

---

## 4. Elevance Health
**Document type: faxed auth packets** · Pains sourced: yes

**Call angle:** Health OS (June 2026) cut prior-auth denials for insufficient information by 61% and saved about 15 minutes per case, but only where providers are connected. The prior-auth API deadline is Jan 1, 2027. The opening is the faxed packets from non-connected providers. Clinicians keep every decision.

### Day 3 call opener
> "{{first_name}}, I saw Health OS cut prior-auth denials for missing information by 61%. It's Vinnie at Reducto. This is a cold call, though I did send a short note. Can I take 30 seconds on why that caught my eye?" `[pause]`
>
> "That works where providers are connected. If the rest still send faxed auth packets, a nurse is paging through a fax to find the evidence. We turn faxed packets into structured data, with a page link for every value, and clinicians still make every call. Quick question: when a faxed packet comes in today, who keys it?" `[pause]`
>
> *If it's people:* "Would it be worth 15 minutes to see that on a sample packet? What day works?"

### Day 3 voicemail (49 words, ~20 sec)
> Hi {{first_name}}, it's Vinnie at Reducto. Health OS cut prior-auth denials for missing information by 61% for connected providers. I had one question about the faxed auth packets from everyone else: who keys those today? I'll send a short note with why I'm asking. My number is [callback number].

### Day 8 call opener
> "{{first_name}}, with the prior-auth API deadline on January 1, I'm guessing faxed packets won't disappear that day. It's Vinnie at Reducto, following up on my notes. Got 30 seconds for a different angle?" `[pause]`
>
> "Our r-1 mini model reads documents at $1 per 1,000 pages, so running every faxed packet, even the long ones, is affordable. And we can start on synthetic or public sample packets, so no patient data has to move first. Would it be worth a look?" `[pause]`
>
> *Not their area:* "Who owns faxed auth packets there? A name is plenty."

### Day 8 voicemail (52 words, ~20 sec)
> Hi {{first_name}}, Vinnie at Reducto. The prior-auth API deadline is January 1, but faxed auth packets won't vanish. Our r-1 mini model reads them at $1 per 1,000 pages, every value linked to its page. We can start on sample packets, so no patient data moves. I'll send a note. [callback number].

**Likely responses**
- *"Health OS handles that."* → "For connected providers, sure. How do the faxed ones get handled?" Follow their answer.
- *"We can't share patient data."* → "Understood. We'd start on synthetic or public packets." Only offer this if it's confirmed. [verify]
- *"Not my area / owned by a shared platform."* → "Who owns that platform? A name is plenty."
- *Exit:* "Understood. Thanks for being direct, I'll leave it there."

**Sources:** `opportunities/elevance-health/research/2026-12-08-atlas-abm.md`
- The Health OS figures, the CMS-0057-F deadline of Jan 1, 2027 and Lavu's "AI does not make denials": What's new and elv-h1.
- The "shared horizontals" reply: What's new, from Salesforce.
- `CURRENT.md` lists who not to call (see flags below).
- Brain play *safe-test-before-nda* (public or synthetic packets) and the *healthcare* segment page.

---

## 5. Marsh
**Document type: submissions and policies** · Pains sourced: partly (dossier and Dec 1 hypothesis; there's no Dec 8 ABM research file)

**Call angle:** Marsh launched Broker WorkBench (Sept 22, 2026) for London-market placement, so Reducto should complement it, not compete. The opening is the document checks still done outside it: comparing policies, binders, quotes and endorsements, with coverage calls staying with experts.

### Day 3 call opener
> "{{first_name}}, I saw Marsh launched Broker WorkBench for placement this fall. It's Vinnie at Reducto. This is a cold call, though I did send a short note. Can I take 30 seconds on why?" `[pause]`
>
> "WorkBench runs the placement flow. If someone still checks a policy or binder against the quote and the submission, page by page, that's the piece we help with. We turn submissions and policies into structured data, with every value linked to its page, and coverage calls stay with your experts. Quick question: when a policy comes back today, who checks it?" `[pause]`
>
> *If it's people:* "Would it be worth 15 minutes to see that on a sample policy? What day works?"

### Day 3 voicemail (45 words, ~20 sec)
> Hi {{first_name}}, it's Vinnie at Reducto. With Broker WorkBench running placement, I had one question about submissions and policies: when a policy comes back, who checks it against the quote today? I'll send a short note with why I'm asking. My number is [callback number].

### Day 8 call opener
> "{{first_name}}, WorkBench is built for new placements, so I wanted to ask about the policies already on the books. It's Vinnie at Reducto, following up on my notes. Got 30 seconds for a different angle?" `[pause]`
>
> "WorkBench handles new placements. If the old book is where the checking piles up, at renewal, our r-1 mini model reads policies at $1 per 1,000 pages, so running the whole book is affordable, not just new submissions. Every value links to its page. Would it be worth seeing it on a few of your own policies?" `[pause]`
>
> *Not their area:* "Who owns policy checking there? A name is plenty."

### Day 8 voicemail (48 words, ~20 sec)
> Hi {{first_name}}, Vinnie at Reducto. WorkBench handles new placements, but renewals mean checking old policies. Our r-1 mini model reads submissions and policies at $1 per 1,000 pages, every value linked to its page, so the whole book is affordable to run. I'll send a note. [callback number].

**Likely responses**
- *"WorkBench does that."* → "Agreed for placement. Which checks still happen outside it?" Follow their answer.
- *"We use Insurants / Blue[i]."* → "Got it. What does it still leave to people?" Don't criticize either tool.
- *Exit:* "Understood. Thanks for being direct, I'll leave it there."

**Sources:**
- WorkBench (W01, "do not propose replacing"), workflow 3 (policy and endorsement discrepancy review) and the Blue[i]/Insurants overlap: `opportunities/marsh/MARSH-DOSSIER.md` and `CURRENT.md`.
- The Dec 1 hypothesis ("Which evidence does a broker still assemble or verify manually before a specialty submission is ready for market?"): `CURRENT.md`.
- Hook rules: `deliverables/2026-12-07-persona-field-rewrite/README.md`.
- The Day 8 pain ("renewal") is generic and tied to the document type. Nothing in the repo shows a renewal backlog at Marsh. [verify]

---

## Flags before you dial
**Applies to all accounts**
- **"I did send you a short note"** is only true if step 1 went out to that contact. The FM records conflict: the writeup says 44 FM emails went out on Nov 18, but FM's `CURRENT.md` says 0 of 45 had been sent as of Nov 17. [verify in Nooks]
- **$1 per 1,000 pages for r-1 mini** comes from your own sent email, per the writeup. The brain play *price-per-accepted-document* suggests talking about cost per accepted document once a conversation starts.
- **"See it on a few of your own [DOC]"** is the writeup's offer. The skill says not to promise a free trial or benchmark. Offer a look, and book a readout before giving anyone test access (brain play *booked-readout-before-test-access*).

**FM Global**
- The engineering-reports document type fits underwriting and engineering contacts. Many of the 44 sequence contacts are in claims or AI roles. [verify per contact]
- The SDR is also working Bryson, Varghese, O'Connor, Sanders and Ding. Coordinate before calling them.

**Conduent**
- [verify] that EOBs arrive as faxes or scans. The research says "scanned", but the intake channel isn't stated.
- The billing contacts (Dockett, Kell) may not fit the EOB angle. [verify]

**H&R Block**
- Closed Lost Sept 2. **Don't use these cold-call scripts on Bob Crawford.** He's a past evaluator, and his step-1 email (C-0043) still hasn't gone out.
- Check the merge-field greetings for Kyle Donaldson and John Rajan. Rob Horrobin has left.

**Elevance Health**
- **Don't call:** Kiran Canchi (do-not-contact), Ashok Nandepu and Dang Vo (said no interest), Brian E Harvey (declined 3 times). Shane Hochradel has left.
- The emails for Ashok Chennuru and Naga Vellala bounced.
- Rajeev Ranjan is in another owner's sequence.
- The account is called "Anthem" in Salesforce.
- Confirm a synthetic or public sample-packet route is available before you offer it. [verify]

**Marsh**
- WorkBench is a London-market specialty tool. For claims and FACS contacts outside that, the WorkBench hook and the submissions-and-policies document type may not fit. The dossier's lead workflow is claims cost-to-evidence reconciliation. [verify per contact]
- Skip Clive Foley (meeting Dec 15) and Dipanjan Paul (in a colleague's exclusive sequence).
- Sam Attwood is out until late January; his auto-reply points to Janice Dawkins.
- Meredith Cheong and Yusuf Supriyanto were out of office until Dec 8.
