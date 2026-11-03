---
name: project-kickoff-research
description: Run a deep, repeatable research dossier on a single prospect company for Reducto.ai outbound and project kickoff. Research depth is matched to the target — a cost-efficient targeted first-party pass by default, escalating to the full deep-research harness only for hard or low-footprint targets (or when the user asks). Always starts with a deal-state sweep (Salesforce, Gmail, Slack, Gong, Granola, past Claude sessions) so a warm account never gets pitched cold, and adds a Section 0 deal state when an opp exists. Also writes landing-inputs.json, the hand-off file the reducto-landing-page skill builds from. Use this whenever the user says "kick off a project on [company]," "deep dive on [prospect]," "start a new project on X," "run the full research on [account]," "run project-kickoff-research," or is about to build a Claude project around a specific prospect and needs the foundational intelligence first. Produces a comprehensive, cited dossier covering the company's main revenue lines and what's new in the last ~3 months; where to anchor Reducto's value prop; the semi-structured/unstructured document sources ranked by volume × revenue-impact-if-misparsed; the document-interacting AI agents they're likely building; and every document-processing workflow with the account buying committee that owns each one (enriched via Clay/Apollo, with relationship ownership checked in Salesforce), mapped to a Reducto business case with real customer analogues from the live Customer Analysis Sheet. Distinct from reducto-account-research (tight outreach profile) and reducto-target-qualification (structured JSON brief): this is the most thorough, multi-source artifact — the one to open when starting a new prospect engagement. One company per run.
---

# Project Kickoff Research

You are producing the foundational intelligence dossier a Reducto.ai seller opens when they start a new project on a prospect. This is the deepest research artifact in the kit: a multi-source, fact-checked report that the seller will use to build a business case, brief teammates, and decide where to wedge Reducto in.

The dossier answers four questions the seller asked for, in commercial terms:

1. **The company** — main business/revenue lines, what's new in the last ~3 months, and where to anchor Reducto's value prop.
2. **The documents** — the semi-structured and unstructured document sources they process, ranked by **volume × revenue-impact if misparsed**. Highest-volume, highest-stakes documents are the prize.
3. **The agents** — the document-interacting AI agents they're likely already building (or would build next), grounded in their hiring and AI posture.
4. **The workflows** — every operational workflow that requires document processing, enumerated, so the seller can build a complete business case.

On top of those four, you add two synthesis layers:
- **The buying committee** — who at the company owns each use case/workflow, consolidated into one account-wide committee and enriched for outreach (the "who do I call" layer).
- **The Reducto layer** — capability mapping, real customer analogues, a competitive displacement angle, and the one-sentence value-prop anchor.

## Match research depth to the target (cost discipline)

The goal is depth **and** cost-efficiency. The full deep-research harness costs millions of tokens because it fans out across many agents and runs 3-vote adversarial verification on *every* claim. That machinery earns its cost only on **uncertain or contested** facts — it is wasteful on facts that are already authoritative. Pick the cheapest pass that produces a trustworthy dossier:

**Default — targeted first-party pass (use this for most accounts).** A focused **8–15 `web_search` + `web_fetch` call** pass across first-party and recent sources (latest earnings release / 10-K / IR newsroom for public companies; the company's own KYB/AML, disputes, product, and careers pages; a job-postings search for AI/ML/risk roles; recent news in the ~3-month window). This is the right tool when the target is a **public company or has a strong first-party footprint**, because its financials and facts come straight from filings and press releases that do not need adversarial verification. This produces the same dossier this skill is known for at roughly **1/15th–1/25th the token cost** of the harness.

**Escalate to the full `deep-research` harness only when warranted:**
- the target is **private / thin public footprint**, so facts must be triangulated from many secondary sources;
- the deal is **high-stakes** and the seller needs claims adversarially bulletproofed; or
- the **user explicitly asks** for the full harness ("run the full research," "use deep-research").

When you do escalate, build a fully-specified brief (template below) so the harness runs immediately without stopping to ask clarifying questions; answer any clarifying questions yourself from context. **Scope it tight** — and note that the harness adds little to dossier Sections 5–7 (document sources / agents / workflows), which are inherently *inference + a few first-party page fetches* the harness cannot verify anyway. Don't run the harness *for* those sections.

**Always, regardless of pass:**
- Cite every non-obvious claim; tag confirmed-from-source vs. inferred. Honesty about a gap beats a confident guess.
- **Reuse, don't re-run.** If `~/Documents/Reducto/Prospect-Research/<company-slug>/dossier.md` already exists and is recent, read it instead of re-researching; the downstream outreach/qualification/pre-meeting skills should read the dossier, not re-research the account.
- If you're unsure which pass fits, **do the targeted pass first** — you can always escalate specific gaps to a narrowly-scoped harness run afterward.

## What you need from the user

- **Company name** — required.
- **Domain or website** — strongly preferred; ask if not given, or infer from an email domain.
- Anything they already know (why this account, their stack, recent news). Optional — research fills the gaps.

If the user gives only a person's name or email, resolve the company first.

## Workflow

### Step 0: Deal-state sweep (always, before any web research)

Check what Reducto already knows about the account before researching the company. A request that reads like a cold account ("BNP Paribas bank") can be a live opp with a benchmark already built. On the BNP run (10/20/2026) this sweep found a $150K Scope opp, a 9/9 demo, a blind benchmark vs Mistral OCR, and a pricing call proposed for the next morning. None of that was in the request. Without the sweep, the dossier would have pitched a warm account cold.

Run these in parallel (read-only):

- **Salesforce** (the CRM since 10/15/2026; Attio is retired). Search Account by name and website domain, including subsidiaries (one "BNP Paribas" record was really Cardif). Pull Opportunities (stage, amount, close date, NextStep log, MEDDPICC fields), Contacts with their owners, and recent Tasks (logged emails).
- **Gmail**: `participant:<domain>` and the company name, last ~120 days.
- **Slack**: the company name across all channels, including #ask-solutions (SE requests), #vibe-coding (demo and benchmark builds), forecast channels and DMs.
- **Gong** (`ask_account` / `ask_deal`) and **Granola** for call notes.
- **Past Claude sessions**: search session transcripts for the company and its key contacts. Prior sessions often hold quoted email threads the connectors miss. Also check for another session working the same account right now, and don't duplicate its output.

**If an opp or real engagement exists:**
- The dossier gets a **Section 0: Deal State** (see Dossier structure).
- The research brief adds the deal's own terms (internal platform names, stated volumes, named competitors) so the web pass looks for them.
- Benchmark or demo URLs go into the dossier and into `landing-inputs.json` as proof.

**If nothing exists**, say so in one line in Section 10 and carry on.

### Step 1 — Resolve inputs and set up the output folder

Confirm the company and domain. Create a per-prospect folder so each project has one durable home:

```
~/Documents/Reducto/Prospect-Research/<company-slug>/
```

`<company-slug>` is the company name lowercased with non-alphanumerics replaced by hyphens (e.g., `Discount Tire` → `discount-tire`). Use `mkdir -p`. If a dossier already exists there, you're re-running for a new project — that's expected; overwrite the dossier files (the generation date in the header is the version marker).

### Step 2 — Compute the "what's new" window

Read today's date from your environment context. The "what's new" window is the **trailing ~3 months** — today minus 90 days. Compute that start date (e.g., if today is 2026-06-24, the window opens ~2026-03-24) and use the concrete date in the brief so deep-research scopes recency correctly.

### Step 3 — Build the research brief

Fill the template below. Replace `{COMPANY}`, `{DOMAIN}`, and `{START_DATE}`. Keep every section — they map 1:1 to what the seller needs.

```
Conduct deep, multi-source research on {COMPANY} ({DOMAIN}). This supports a B2B evaluation
by a document-processing AI platform, so emphasize anything involving documents, forms,
filings, data extraction, and AI/ML initiatives — but report the company objectively and
flag confirmed facts vs. reasonable inference.

Produce a cited report answering ALL of the following, in this order:

1. BUSINESS & REVENUE LINES
   What are {COMPANY}'s main business / revenue lines? Break down by segment or product with
   rough revenue mix or relative size where findable. Business model, who pays, and scale
   (revenue, customer count, transaction/throughput volume).

2. WHAT'S NEW — TRAILING ~3 MONTHS (since {START_DATE})
   Only items dated {START_DATE} to today: product/feature launches, funding, M&A, exec and
   leadership hires (especially AI / ML / data / engineering), partnerships, regulatory
   developments, and public statements about AI strategy. Prioritize first-party sources
   (their newsroom, blog, SEC/regulatory filings, careers page, exec posts). Date each item.

3. DOCUMENT SOURCES — VOLUME × REVENUE IMPACT
   Identify the SEMI-STRUCTURED and UNSTRUCTURED document types central to their operations
   (contracts, claims, statements, filings, forms, applications, policies, reports,
   submissions, packets, transcripts, correspondence, etc.). For EACH: where it sits in the
   workflow, estimated VOLUME / throughput, and the REVENUE or cost IMPACT if it is misparsed
   or misprocessed (regulatory penalty, lost revenue, customer churn, manual rework, fraud
   exposure, bad downstream decisions). Explicitly call out which sources are both
   highest-volume AND highest-stakes. Ignore clean structured data (databases, APIs) — the
   focus is messy documents.
   Then DECOMPOSE each source into the constituent sub-documents/components that compose it
   (the "packet contents" — e.g., a claims packet = FNOL form + photos + police report +
   medical records + repair estimates). For each component note its structure type: fixed
   form / semi-structured form / table-heavy / scanned image / handwritten / free-text
   narrative. A single packet is usually many heterogeneous documents — that internal variety
   is the core parsing difficulty.

4. DOCUMENT-INTERACTING AGENTS
   Given their AI posture, hiring, and roadmap, what AI agents that READ, EXTRACT FROM, or ACT
   ON documents are they likely already building or would plausibly build next (e.g.
   claims-triage agent, underwriting copilot, contract-review assistant, KYC/onboarding agent,
   analyst agent over filings)? Ground each in evidence: job postings, engineering blog,
   product roadmap, exec statements. Distinguish confirmed initiatives from inference.

5. EVERY DOCUMENT-PROCESSING WORKFLOW
   Exhaustively enumerate the operational workflows that require ingesting, parsing, or
   extracting from documents. For each: the workflow, its document inputs, the apparent
   current approach (manual keying, legacy OCR, in-house parser, general-purpose LLM), and
   what breaks if documents are misprocessed.

6. PAGE-LEVEL PROOF CANDIDATES (for the landing page)
   While searching, note 3-5 of {COMPANY}'s OWN public documents that show the hard
   parsing problem: a results deck page whose chart carries the number, a disclosure
   table that spans pages, a scanned or non-English filing. For each: URL, page number,
   and what a weak parser gets wrong on it. Also capture, verbatim with URL and date:
   (a) the company's published AI / data / cloud policy lines (data residency,
   human-review rules, model policy), and (b) the internal names of their AI platforms
   and document systems.

Requirements:
- Cite every non-obvious claim with a source URL.
- Prioritize first-party and recent sources; note when a claim is inferred vs. confirmed.
- If signal is thin for any section, say so explicitly rather than padding or guessing.
```

### Step 4 — Run the research pass (pick the cheapest that fits)

Decide the pass per "Match research depth to the target" above.

- **Large enterprises (banks, insurers, conglomerates):** split the targeted pass across 3-4 parallel research subagents with self-contained briefs: (1) business lines, financials and what's new; (2) AI posture, agents and hiring; (3) document workflows, volumes and penalties; (4) named people and the vendor entry path. Each returns a cited memo. This keeps the main context lean and took about 4 minutes on BNP. Don't run the full harness for this; it's still a first-party pass.
- **Default (targeted first-party pass):** run **8–15 `web_search` + `web_fetch` calls** against the brief's five sections — prioritizing the company's latest financial disclosure (earnings release / 10-K / IR newsroom), first-party operational pages (KYB/AML, disputes, product, careers/job-postings), and recent news in the ~3-month window. Capture source URLs as you go — they carry into the dossier as citations. This is the right pass for public companies and strong-footprint targets.
- **Escalation (full harness):** only when the target is private/low-footprint, the deal is high-stakes, or the user asked. Call the `deep-research` skill with the filled brief, let it run to completion, and keep its citations. Note the harness self-reports its coverage gaps — fold those honestly into Source Coverage.

Either way, you end Step 4 with a cited set of findings covering the brief. If the targeted pass leaves a specific, material gap, you may escalate *just that gap* to a narrowly-scoped harness run rather than re-researching everything.

### Step 5 — Load the Reducto grounding

Read `references/reducto-grounding.md` (bundled with this skill). It holds the live Customer Analysis Sheet location and fetch method, the Reducto capability set, the docs URL, and the analogue priority order. Then:

- Pull **Reducto capabilities** from https://docs.reducto.ai/overview via `web_fetch` (fall back to the capability list in the grounding file if unreachable).
- Load the **Customer Analysis Sheet** (it is the single source of truth for analogues — never invent one). If it's unreachable, proceed without analogues and flag it in Source Coverage.

### Step 6 — Synthesize the Reducto layer

This is your value-add on top of the external research. Be specific and tie everything back to evidence:

- **Value-prop anchor.** The single wedge: which document source or workflow, if Reducto nailed it, opens the account. Write the one sentence the seller leads with.
- **Document-source scorecard.** Take the document sources from research and rank them by **priority = volume × revenue-impact-if-misparsed**. High-volume + high-stakes sits at the top. This table is the heart of the business case.
- **Document-agent mapping.** For each likely agent (research Section 4), name the document dependency it lives or dies on, and the Reducto capability that de-risks it. An agent is only as good as its document parsing — that's the wedge.
- **Workflow business case.** For each document workflow (research Section 5), attach the Reducto capability that fixes it and a customer analogue who runs it in production.
- **Customer analogues.** 1–3 from the Sheet, by the priority order in the grounding file. Each gets one sharp "why it's the analogue" sentence and the recognizable end customers if any.
- **Competitive displacement.** Infer the likely incumbent (legacy OCR, in-house, general-purpose LLM) from stack signals, and where Reducto wins for *their specific* hardest documents.
- **Quantified value model.** Turn the cost/volume figures from research into a directional ROI an economic buyer can defend — not anecdotes. Anchor on the highest-priority document source (the one with real numbers). Build it as: `volume × addressable share × Reducto-enabled reduction × unit cost = $/yr`, give a **conservative / base / aggressive** range rather than one false-precision number, and **tag every input confirmed-from-research vs. assumption**. Add the levers you can't cleanly monetize as risk-avoidance (error/penalty/rework exposure at their scale) and speed. Close with **"tighten in discovery"** — the 3–4 actuals to get from the prospect (their real error/STP rate, internal handling cost, FTE count, fail cost) that replace your assumptions. A ranged model with exposed assumptions earns trust; a single confident number invites a fight.

Ground every claim. If something isn't supported by research or the Sheet, say so — don't fabricate. Honesty about a gap is more useful to the seller than a confident guess that breaks on the call.

### Step 6.5 — Map the account buying committee (who owns each workflow)

For each document workflow / use case from Step 6, work out who at the company owns it, then consolidate into **one account-wide buying committee** — each person listed once, tagged with the workflow(s) they touch. This is what turns the dossier from "what to sell and where" into "who to call." A document agent or workflow is bought by a specific human; name them.

**Identify (always — web/deep-research, no tool dependency).** The people the harness already surfaced are your first picks — article authors, quoted executives, names in press releases (e.g., the exec who publicly described the document pain *is* the champion). Fill gaps with targeted search: leadership/team pages, LinkedIn titles ("[company] head of [function]"), conference speakers, earnings-call participants. For each workflow, try to name three committee roles where findable:
- **Operational owner** — runs the function day to day (e.g., Head of Asset Services owns corporate actions).
- **Economic buyer** — owns the budget (COO, CIO, Chief Data Officer, business-unit head).
- **Technical / AI champion** — would evaluate and sponsor Reducto (Head of AI/ML, Data Science, Technology & Innovation).

**Enrich (use the seller's stack when those MCPs are connected; fall back to web otherwise).**
- **Clay** — preferred for comprehensive enrichment (email + work history + thought leadership). Use the Clay MCP's find-and-enrich-contacts-at-company tool for the named committee.
- **Apollo** — fast, reliable title / email / LinkedIn match (`apollo_people_match`, `apollo_mixed_people_api_search`).
- **Salesforce** (CRM since 10/15/2026; Attio is retired, never write to it). Check whether each person already exists as a Contact and who owns it, and surface it as "In Salesforce? yes/no, owner". Never set up a cold approach to a relationship a teammate already owns. Account ownership and contact ownership can differ after a handoff: flag it, and don't reassign anything without the seller's OK.
- **Apollo credits:** `apollo_people_match` costs 1 credit per match and its tool rules require explicit confirmation. Ask once for the whole batch ("5 contacts, up to 5 credits") rather than skipping enrichment silently.
- **Why-now hook** — for each person, capture one recent signal: a post, a talk, a role change, or the very article/quote that flagged them as the owner.

If none of those MCPs are connected, enrich from public sources (LinkedIn, press, conference bios) and say so.

**Rules.** Never invent a person, title, or email. If a role clearly exists but you can't name the human, list it role-only ("Head of ITP — name not found"). Prioritize the 5–8 people who actually matter — a 20-name org chart is noise.

### Step 7 — Write the dossier

Write the full report to `~/Documents/Reducto/Prospect-Research/<company-slug>/dossier.md` using the structure below. Then render the shareable HTML:

```
python3 <skill-dir>/scripts/render_dossier.py \
  ~/Documents/Reducto/Prospect-Research/<company-slug>/dossier.md \
  ~/Documents/Reducto/Prospect-Research/<company-slug>/dossier.html
```

(`<skill-dir>` is this skill's directory.) The script is stdlib-only and turns the markdown into a styled, self-contained HTML file — no per-run HTML hand-crafting.

### Step 7.5: Write `landing-inputs.json` beside the dossier

Write `~/Documents/Reducto/Prospect-Research/<company-slug>/landing-inputs.json` following `references/landing-inputs-schema.md`. It is the hand-off to `/reducto-landing-page`: the hero facts in the prospect's own words, their internal system names, their published policy lines, the proof-page candidates from brief item 6, any benchmark numbers including losses, and a `private` flag on every fact that came from a call or email rather than a public source. The landing skill reads this file first, so a page can be built without re-reading the whole dossier. Only write what the research supports; leave an array empty rather than padding it.

Then copy `dossier.html`, `dossier.md` and `landing-inputs.json` to a Desktop folder named `~/Desktop/<Company> dossier <M-D>/` and reveal it with `open -R`. The seller opens files from Finder and can't see `~/Documents/Reducto/Prospect-Research`.

### Step 8 — Report back

In chat, give the seller a tight executive summary (the wedge, the top document source, the strongest analogue, the value-prop anchor) and the paths to both files. When Section 0 exists, lead with the deal state: what's owed to the prospect, the next meeting, and any risk to it. Offer to update the Salesforce opp (only on the seller's yes), build the landing page (`reducto-landing-page`, which reads `landing-inputs.json`), draft outreach (`reducto-cold-outreach`), or check warm paths (`reducto-warm-paths`) as next steps. This dossier feeds all of them.

## Dossier structure

Write `dossier.md` in exactly this order. Markdown headings, scannable, every non-obvious claim cited inline with a source link.

```
# {Company} — Reducto Project Kickoff Dossier
*Generated {date} · {domain} · Research: deep-research harness ({N} sources)*

## 0. Deal State (only when Step 0 found an opp or real engagement)
- The opp: name, Salesforce id, stage, amount, close date, forecast category, which MEDDPICC fields are blank.
- Timeline table (Date | What happened | Source), first-hand sources only.
- What the prospect asked for, and which asks are delivered vs still owed.
- Proof already built (benchmarks, demo viewers): headline numbers AND where we lose.
- Next meeting: proposed or confirmed (check the calendar), and who is out of office.
- Teammate collisions and contact ownership.
- The deal in one line.

## 1. Executive Summary
- 5–7 sharp bullets: who they are, the wedge, the single highest-value document workflow,
  the strongest customer analogue, and the value-prop anchor sentence.

## 2. Business & Revenue Lines
What they do and how they make money, by segment/product with relative size where known. Scale.

## 3. What's New — Last ~3 Months (since {start_date})
Dated items only. Launches, funding, exec hires, AI initiatives, regulatory, M&A. Why each matters.

## 4. Where to Anchor Reducto's Value Prop
The wedge thesis (3–5 sentences) and the one sentence the seller leads with.

## 5. Document Sources — Volume × Revenue-Impact (+ what's inside each)
| Document Source | Where in Workflow | Est. Volume | Impact if Misparsed | Priority | Evidence |
|---|---|---|---|---|---|
Rank rows by priority (volume × impact), highest first. Priority = High/Med/Low with a one-word why.

### Inside each input — document anatomy
For each major source above, decompose the packet into its component documents — a single "packet" is usually many heterogeneous documents, and that internal variety *is* the parsing challenge (the Classify/Split wedge: route each component to the right extraction). One small table per source:

| Component | Structure | Parsing challenge | Reducto capability |
|---|---|---|---|

Tag each component's structure (fixed form / semi-structured form / table-heavy / scanned / handwritten / free-text narrative). Ground in research where the contents are confirmed; where it's industry-standard packet composition rather than company-specific fact, label it `[industry-standard]`. Note the target structured output (the message/record the packet must become) where relevant.

## 6. Document-Interacting Agents They're Likely Building
For each: the agent, its document dependency, the evidence it's real or likely, and the
Reducto capability that de-risks it.

## 7. Every Document-Processing Workflow (Business-Case Spine)
For each workflow: document inputs · current approach · what breaks if misprocessed · Reducto fit + analogue.

## 8. Buying Committee & Workflow Owners
One consolidated committee for the account — each person listed once, tagged with the workflow(s)/use case(s) they own. Enrichment source flagged per row; never fabricated (unknown owners shown role-only).

| Person | Title | Committee role | Owns (workflow / use case) | Why now / hook | Contact | In Salesforce? (owner) | Source |
|---|---|---|---|---|---|---|---|
(5–8 people who matter — operational owner / economic buyer / technical champion across the workflows; role-only where the name isn't found)

Coverage note: which workflows have a named owner vs. role-only; which contacts are enriched (Clay / Apollo) vs. web-only.

## 9. Reducto Business Case
- **Capability mapping** — their hardest document problems → specific Reducto capabilities.
- **Customer analogues** — 1–3 from the live Sheet, each with a one-line "why it's the analogue" + recognizable end customers.
- **Competitive displacement** — likely incumbent (with the signal that justifies the guess) and where Reducto wins for their specific documents.
- **Quantified value model (directional)** — a defensible ROI, not anecdotes. Expose inputs (each tagged confirmed vs. assumption), show conservative/base/aggressive scenarios with the math, add risk-avoidance + speed levers, and list the 3–4 actuals to "tighten in discovery." See the structure below.

  *Inputs table* (`Input | Value | Source/confidence`) → *Scenario table* (`Scenario | Math | $/yr`) → *Risk-avoidance & speed* (levers you can't cleanly monetize) → *Expansion* (land-and-expand path) → *Tighten in discovery* (the actuals to request). Frame value to how the prospect actually funds purchases (e.g., a cost-mutualized cooperative reduces industry cost for its members; a growth company buys revenue/scale).

## 10. Sources & Coverage
- Citations (carried from deep-research).
- Source coverage: deal-state sweep (Salesforce / Gmail / Slack / Gong / Granola / past sessions) ✓/nothing found · web research ✓/partial/thin · deep-research harness ✓/fallback · Customer Sheet ✓/unreachable/no clean match · Reducto docs ✓/fallback · enrichment Apollo/Clay ✓/not run (why).
```

## Behavioral rules

- **Check the deal before the company.** Step 0 runs every time. A dossier that pitches a warm account as cold costs the seller credibility on the very next call.
- **Cheapest pass that's trustworthy.** Default to the targeted first-party pass; reserve the full `deep-research` harness for private/low-footprint or high-stakes targets, or when the user asks. Never spend adversarial verification on first-party financials (filings, IR releases) — they don't need it. Note in Source Coverage which pass ran.
- **The document angle is the spine.** A company without clear hard-document workflows is a weak Reducto fit — say so plainly rather than manufacturing complexity.
- **Rank by volume × stakes.** The seller cares most about high-volume documents whose misparse costs real money. Lead with those; don't bury them under low-stakes ones.
- **Ground every claim.** Research backs the company facts; the Sheet backs analogues; docs.reducto.ai backs capability claims. Anything ungrounded gets flagged in Source Coverage, never fabricated.
- **Real people only.** Every buying-committee member must be a verifiable person — never invent a name, title, or email. Role-only when the human isn't found. Respect CRM ownership: flag when a teammate already owns the relationship rather than teeing up a cold approach.
- **Specificity over coverage.** Two sharp document sources tied to dollar impact beat eight generic ones. Cut filler.
- **One company per run.** If the user lists several, do them one at a time.
- **It composes.** This dossier is the foundation; point the seller to `reducto-target-qualification`, `reducto-cold-outreach`, `reducto-warm-paths`, and `reducto-pre-meeting-brief` as the next moves it feeds.
