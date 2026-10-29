---
name: reducto-account-pov
description: Research a target company (or a list of companies) for Reducto sales and build an account dossier with a supported, pain-led point of view a seller can act on. Surfaces the documents the company works with, the hard edge cases, document volume, their current parsing or OCR stack and the alternatives they likely rely on, and the consequences if extraction goes wrong. It ranks the account HOT, WARM, COOL, or COLD with the reason it earned that band (what was seen and what was missing). It forms positioning advice (the single biggest likely pain, the part of their business that breaks, what happens if their current approach keeps failing, and why Reducto), hands the seller ready building-block snippets (3 specific use-case ideas, a leader and a doer cold opener, extra angles, subject lines), and finishes with one example LinkedIn message and one example email the seller rewrites in their own voice. Use whenever a Reducto seller gives a company name or domain and wants account research, a point of view, value props, an angle, the likely pain, use cases, or example outreach for that account. Triggers on phrases like "research [company]", "build a POV on [company]", "what's our angle on [company]", "how can Reducto help [company]", "what's the pain at [company]", "give me a dossier on [company]", "use cases and an opener for [company]", or any time the seller pastes a list of target companies and wants this for each. Produces a per-company dossier and can export a CSV or a document. This skill researches the ACCOUNT and builds the point of view; to find specific PEOPLE or contacts at a company, use the reducto-lead-hunting skill, which complements this one. This skill is self-contained: it does not depend on any other writing skill.
---

# Reducto Account POV

Turn a target company name or domain into a sales dossier: what is true about the account, where documents break, and the sharpest point of view a Reducto seller can lead with. The seller then writes outreach in their own voice from the ammunition this gives them.

The job is **intelligence and a point of view, not copywriting.** We are not writing the seller's messages for them. We gather the right facts, form a defensible read on the biggest pain and what breaks, and hand over building-block snippets plus one example of each channel to adapt. The research is the product; the snippets fall out of it.

Two principles run through everything:
- **Specific beats generic, every time.** Output has to read like someone looked at the company's product, documents, and stack. "We help companies process documents" gets ignored. "The handwritten remittances your AP agent still kicks to manual review" gets a reply.
- **Pain is the center of gravity.** Lead with what hurts: the documents that break, the volume that makes it expensive, and the consequence when extraction is wrong.

## Self-contained and complementary

This skill stands alone. It does not call or assume any other writing skill, because it will be used by Reducto sellers who only have the Reducto skills installed. All the outbound craft it needs is in `references/snippets-and-messages.md`.

It complements `reducto-lead-hunting`: that skill finds the right people at an account; this skill researches the account and builds the point of view for reaching them. A seller often runs this first (know the account and the angle), then lead-hunting (find who to send it to), or the reverse.

## The two axes that shape the read

Decide both from research, never by assumption. They change the framing of the pain, the use cases, and the openers.

### Buyer type: PRODUCT or INTERNAL
- **PRODUCT** = they build software where documents flow through the product for *their customers* (a legal AI reading filings, a fintech parsing bank statements). Frame value around their customers and what their product delivers; a parsing miss is something *their* users feel.
- **INTERNAL** = an organization where documents are part of *their own operations* (a PE firm on CIMs, a bank on loan files, an insurer on claims). Frame value around their team's workflow and operating load.

### Persona: DOER or LEADER
- **DOER** = engineer, ML engineer, data engineer, tech lead, analyst. Cares about: not losing their week to parsing edge cases, the pipeline working, accuracy before data hits the model, shipping instead of fixing parsing bugs.
- **LEADER** = VP, Director, Head of, CTO, CDO, Managing Director. Cares about: the AI initiative succeeding, team velocity, no embarrassing failures, results.

Calibrate by headcount, because a title means different things at different scales:
- Under 50: most titles are hands-on, even "VP" or "Head of."
- 50 to 500: middle ground, judge by the title.
- 500+: senior titles are likely strategic.
- 1000+: assume a parsing solution is already in place. The pain is "it is not perfect at scale," not "you need to build this." Scale and the hard-document tail are the live pains.

If a specific person was named, set persona from them. Otherwise produce both a leader and a doer opener so the seller can pick.

## Modes: quick or guided

- **Quick (default).** They gave a company and want output. Resolve the domain, research, build the dossier, show it. Ask at most one question, and only if something is genuinely blocking.
- **Guided.** They are unsure or said "walk me through it." Offer a short menu: which company or companies; a specific person to target or cover both personas; how deep (full dossier / just the POV and snippets / everything); for a list, CSV or document or both.

Do not force a menu on someone who already told you what they want.

## Workflow (per company)

### Step 1: Intake and resolve the domain
Given a name only, find and confirm the official domain (watch for same-name collisions; if two plausible entities exist, ask which). Capture any person or title mentioned.

### Step 2: Research the account and build the dossier
Read `references/reducto-knowledge.md` (what matters, what counts as fit) and `references/research-dossier-pov.md` (how to research the harder fields and form the read) first. Then research with web search and assemble the dossier. Be efficient and cited: homepage, product and docs pages, engineering or careers pages (often reveal the stack), and recent news usually cover it. Capture every field, because each one feeds the POV and the snippets:

- **Snapshot**: one-line overview, vertical, headcount, classification (COMPETITOR / PRODUCT / INTERNAL / HORIZONTAL / NOT_RELEVANT), buyer type.
- **Documents they work with**: the specific document types, as concrete as possible.
- **Edge cases**: which of those documents are hard (handwriting, nested or merged tables, multi-column layouts, scans, rotated text, mixed formats, multilingual, multi-document packets). This is where Reducto wins, so be specific.
- **Document volume**: explicit numbers if stated, otherwise the scale implied by their business, with evidence.
- **AI / ML use case**: what they build or do with AI or LLMs, and whether it touches documents.
- **Current approach and alternatives**: what they likely use for parsing today, an in-house OCR, a cloud service (AWS Textract, Azure Document Intelligence, Google Document AI), an open-source or LLM approach (Unstructured, LlamaParse, a frontier model), or manual review and RPA. Research it (job posts, eng blogs, case studies) and infer where you cannot confirm. Naming the real alternative lets the seller position against it.
- **Consequences of getting it wrong**: the concrete stakes if extraction is wrong (bad investment call, wrong dosage, missed clause, failed audit, wrong payment, a wrong number reaching their customer). This is the spine of the pain.
- **Six ICP signals** (defined in reducto-knowledge.md), each marked observed (a page states it, with a source URL you read) / inferred / none.
- **Situational events** in roughly the last 6 months, dated and cited (funding, a shipped document-AI feature, a senior AI hire, a partnership). These drive timing and the trigger-event angle.

Discipline that keeps the dossier trustworthy: mark a signal observed only when you can cite and quote a source. Otherwise inferred or none. Do not invent document types, customers, volumes, stacks, or events. Inference is fine when labeled as inference.

**If the company is a COMPETITOR** (document parsing or OCR is their core product, see the list in reducto-knowledge.md), stop and tell the seller this is a competitor, not a prospect. Same for NOT_RELEVANT (no document workflows): flag it and explain, do not force a POV.

### Step 3: Form the point of view (the wedge)
This is the positioning advice the seller asked for. Follow the POV method in `references/research-dossier-pov.md`. From the dossier, write a short, defensible thesis:
- **Biggest likely pain**: one sentence naming the sharpest pain.
- **Where it breaks**: the specific product area, workflow, or document type that fails.
- **Consequence if their current approach keeps failing**: what it costs them (and, for PRODUCT, what it costs their customers).
- **Why Reducto specifically**: the matching Reducto capability and the proof or benchmark edge from reducto-knowledge.md, positioned against the alternative they use today (not "you need this" if they already have a parser, see the incumbent note in snippets-and-messages.md).
- **Recommended angle**: which persona to lead with, which channel, and the single best hook (often a trigger event or the admitted weak spot).

### Step 4: Fit ranking (always with the reason)
Rank the account HOT / WARM / COOL / COLD, or EXCLUDE for competitors and non-fits, using the rubric in `references/reducto-knowledge.md`: the six ICP signals give a fit score, the situational events give a timing read, and the two combine into the band. Always pair the band with a one-sentence reason that says what you saw and what you did not see: which signals were observed or inferred, whether a recent event exists, and what was missing. The reason is required and goes in the dossier as `fit_reason`. A band on its own is not enough, because the reason is what tells the seller whether to act now or wait.

### Step 5: Building-block snippets
Read `references/snippets-and-messages.md`. Produce, framed by buyer type and persona:
- **3 use-case ideas** (paste-ready 12-word bullets, each with a one-line "why this, for them").
- a **leader opener** and a **doer opener** (Question + "Asking because" + reason, max 35 words).
- **extra angles**: a trigger-event hook (only if a real event exists), a peer or proof line (only if a genuinely relevant Reducto customer exists), an insight line, a one-line value hypothesis, and 2 to 3 subject lines.

These are raw material, not finished messages.

### Step 6: Example messages (illustrations to adapt)
From the most compelling, pain-led POV, draft **one example LinkedIn message** and **one example email**, using the mechanics in snippets-and-messages.md. Label them clearly as examples for the seller to rewrite in their own voice and with their own meeting offer. One of each, not a sequence.

### Step 7: Save and deliver
Every run is saved to one consistent place so a seller can always find it again. See `references/output-formats.md` for the templates and the exact folder layout. The parent folder is `Reducto Account POVs/` in the seller's current working directory by default; if they want it somewhere specific, ask and pass `--root` to honor that. Inside the parent, each run gets its own subfolder named `<label> (<date>)`. The deliverables, labeled by type, are a `.csv` spreadsheet and a `.docx` Word document. The intermediate JSON and a plain-text copy live in a `source/` subfolder and are not deliverables.

Collect each company's result as a JSON object, write the array to a `results.json`, then run the script, which creates the folder and writes everything:
```
python3 ~/.claude/skills/reducto-account-pov/scripts/render_outputs.py results.json --label "<company name, or a name for the list>" [--root "<where to save>"]
```
Then tell the seller the run-folder path, and that the `.docx` is the document to open or share. It opens in Word, Pages, or Google Docs (drop the .docx into Google Drive, or right-click and Open with Google Docs).

- **Single company**: also show the dossier inline in chat, and save the files (label is the company name).
- **A list**: do not dump many dossiers into chat. Save the run folder and point the seller to it. The document lists companies HOT first, with competitors and non-fits under "Not pursued".

## Handling a list (batch)

Confirm the list, then process each company at full depth. For more than a few, spawn one subagent per company (Agent tool, general-purpose) that runs Steps 1 to 6 and returns the structured per-company result as JSON; the main thread collects them into a results.json and runs the render script to write the run folder. Depth per company stays constant whether the list has 1 entry or 50. Give each subagent the absolute paths to this skill's reference files (under `~/.claude/skills/reducto-account-pov/`) so it follows the same research, ranking, and writing standards. If you ever cap or batch a long list in waves, say so plainly rather than letting it look like full coverage.

## Voice defaults (self-contained; full craft in snippets-and-messages.md)

The example messages and the snippets use clean cold-outbound style so a seller can drop them into their own voice with minimal editing:
- Peer to peer. "I" and "you", not "we" and "our company."
- No buzzwords: leverage, streamline, unlock, empower, transform, solution, optimize, synergy, align, circle back, cutting-edge, game-changing.
- No em dashes, no exclamation points. Use commas, colons, or restructure.
- Technical and concrete for the use-case bullets. Write for an engineer, not a marketer.
- Word caps are real: 12 words per use-case bullet, 35 words per opener, 300 characters for a LinkedIn connection request.
- Verified facts only, about the company and about Reducto. A made-up detail signals you did not look.

## Reference files

- `references/reducto-knowledge.md` : Reducto's products, proof points, the six ICP signals and fit scoring, the competitor and alternatives list, the per-vertical use-case library, and pains by persona.
- `references/research-dossier-pov.md` : how to research the harder dossier fields (current stack, volume, consequences) and form the point of view.
- `references/snippets-and-messages.md` : the use-case bullets, openers, extra angles, the incumbent framing, the self-contained outbound mechanics, and the two example messages.
- `references/output-formats.md` : the dossier template, CSV schema, document structure, and the render script.
- `scripts/render_outputs.py` : save a run to a `Reducto Account POVs/` folder (in the working directory by default, or `--root` elsewhere) as a CSV spreadsheet and a Word `.docx`, with the JSON and a markdown copy tucked into `source/`. Uses python-docx for the Word file.

## Quality bar (check before delivering)

- Domain resolved to the right entity.
- Dossier fills every field, including current approach / alternatives, volume, edge cases, and consequences, with sources or honest "inferred" labels.
- The POV names a single sharpest pain, where it breaks, the consequence, and why Reducto against the real alternative.
- The fit band (HOT / WARM / COOL / COLD / EXCLUDE) carries a one-sentence reason naming what was seen and what was missing.
- Buyer type and persona set from research.
- Each of the 3 bullets names a real document type or workflow; bullet 1 follows the "Accurately parse and extract data from [their doc types] for [their workflow or product]" shape; all under 12 words.
- Openers are a question plus "Asking because" plus a reason, under 35 words, safe to forward, no selling.
- Example LinkedIn and email are present, pain-led, and labeled as examples to rewrite.
- Every Reducto claim is supported by reducto-knowledge.md; every company claim by research.
- No buzzwords, no em dashes, no exclamation points.
- Competitors and non-fits are flagged, not force-fit.

