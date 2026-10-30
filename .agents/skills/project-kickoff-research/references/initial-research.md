# Initial research mode

You are producing the foundational intelligence dossier a Reducto.ai seller opens when they start a new project on a prospect. This is the deepest research artifact in the kit: a multi-source, fact-checked report that the seller will use to build a business case, brief teammates, and decide where to wedge Reducto in.

The dossier answers four questions the seller asked for, in commercial terms:

1. **The company** — main business/revenue lines, what's new in the last ~3 months, and where to anchor Reducto's value prop.
2. **The documents** — the semi-structured and unstructured document sources they process, ranked by **volume × revenue-impact if misparsed**. Highest-volume, highest-stakes documents are the prize.
3. **The agents** — the document-interacting AI agents they're likely already building (or would build next), grounded in their hiring and AI posture.
4. **The workflows** — every operational workflow that requires document processing, enumerated, so the seller can build a complete business case.

On top of those four, you add two synthesis layers:
- **The buying committee** — who at the company owns each use case/workflow, consolidated into one account-wide committee and enriched for outreach (the "who do I call" layer).
- **The Reducto layer** — capability mapping, real customer analogues, a competitive displacement angle, and the one-sentence value-prop anchor.

## Research depth

Use a targeted pass over authoritative sources for most accounts. Prioritize current company publications, filings, product pages, engineering posts and hiring signals. Reuse recent, relevant source material already saved in the account.

Expand research only for material gaps, disputed claims, thin public coverage or an explicitly requested deeper pass. A separate deep-research skill is optional: discover whether it exists before relying on it. Record the method actually used and its coverage; do not claim exhaustive research, a fixed cost saving or verification that did not occur. Parallel independent reads can help; delegation is not required.

Cite non-obvious claims and distinguish confirmed facts, estimates and hypotheses. A request to refresh an existing dossier belongs in `refresh.md`; do not restart this full workflow on a schedule.

## What you need from the user

- **Company name** — required.
- **Domain or website** — resolve from existing account evidence or authoritative sources; ask only if the company identity remains ambiguous.
- Anything they already know (why this account, their stack, recent news). Optional — research fills the gaps.

If the user gives only a person's name or email, resolve the company first.

## Workflow

### Step 0: Deal-state sweep (before web research)

Read the account's current context, saved sources and prior dossier first. Through tools actually available in the environment, check relevant Salesforce opportunity/contact records, recent account emails, Slack discussions, Gong or Granola meetings, and available user-facing Claude, Codex and ChatGPT session history. Search all three through available app tools or authorized exports, preserving per-platform coverage and deduplicating overlapping views. Start with the established account/domain and linked IDs; resolve subsidiaries and similarly named companies before attributing evidence. Search approximately the past 120 days where appropriate, extending through known milestones when needed. Missing access and no results are different outcomes.

Use current connector schemas rather than assumed tool names. The custom Gong archive and repository transcript workflow take precedence over synthesized Gong answers when full transcripts are needed. Preserve source evidence under the account's established conventions. Check teammate/contact ownership without changing CRM records or contacting anyone.

**If an opp or real engagement exists:**
- The dossier gets a **Section 0: Deal State** (see Dossier structure).
- The research brief adds the deal's own terms (internal platform names, stated volumes, named competitors) so the web pass looks for them.
- Benchmark or demo URLs go into the dossier and into `landing-inputs.json` as proof.

**If no engagement is found in the sources checked**, say which sources were checked and identify access gaps in Section 10, then continue.

### Step 1 — Resolve the durable output folder

Use the account and dossier folder resolved by `../SKILL.md`. A new opportunity request can initialize its research files, but an existing account/dossier must be reused. Explicit full rebuilds preserve the prior version and current deal facts before writing a replacement. Creating research files does not itself create a registered app project or a CRM opportunity.

### Step 2 — Compute the "what's new" window

Read today's date from your environment context. The "what's new" window is the **trailing ~3 months** — today minus 90 days. Compute that start date (e.g., if today is 2026-06-24, the window opens ~2026-03-24) and use the concrete date in the brief to scope recency correctly.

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
   Identify the supported operational workflows that require ingesting, parsing, or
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

### Step 4 — Research the identified gaps

Follow the brief with current, authoritative sources. Cover the business, recent developments, document workflows, AI initiatives, relevant people and page-level proof candidates. Investigate specific material gaps further rather than repeating resolved research. Capture source URLs, publication/event dates and retrieval times. Use only accessible evidence; be explicit about what remains unverified.

### Step 5 — Load the Reducto grounding

Read [reducto-grounding.md](reducto-grounding.md). It holds the live Customer Analysis Sheet location and fetch method, the Reducto capability set, the docs URL, and the analogue priority order. Then:

- Pull **Reducto capabilities** from https://docs.reducto.ai/overview through the available web tool (fall back to the capability list in the grounding file if unreachable).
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

**Identify.** People already supported by research are your first picks — article authors, quoted executives and names in press releases. An executive who describes a document problem is a relevant contact; that statement alone does not establish champion status, budget ownership or personal KPIs. Fill gaps with targeted search: leadership/team pages, verified public profiles, conference speakers and earnings-call participants. For each workflow, name committee roles only where evidence supports the responsibility:
- **Operational owner** — runs the function day to day (e.g., Head of Asset Services owns corporate actions).
- **Economic buyer** — owns the budget (COO, CIO, Chief Data Officer, business-unit head).
- **Technical / AI champion** — would evaluate and sponsor Reducto (Head of AI/ML, Data Science, Technology & Innovation).

**Enrich and map individual KPIs.** Read [contacts-and-kpis.md](contacts-and-kpis.md) for required evidence standards and the per-contact output. Target 5–6 supported KPIs for every retained named contact, including concrete improvement levers, recent earnings/announcement checks and only supported revenue, cost or reputation links. Never pad a contact's metrics from their title. Use the seller's connected sources, with explicit coverage gaps when unavailable.

- **Deepline** — use alongside Clay and Apollo for the identity/contact/research fields its current connected tools support. Discover the actual schema; record unavailable access instead of claiming enrichment occurred.
- **Clay** — preferred for comprehensive enrichment (email + work history + thought leadership). Use the connected Clay tools supported in this environment for the named committee.
- **Apollo** — fast, reliable title / email / LinkedIn match through its available connected tools.
- **Salesforce** (CRM since 10/15/2026; Attio is retired, never write to it). Check whether each person already exists as a Contact and who owns it, and surface it as "In Salesforce? yes/no, owner". Never set up a cold approach to a relationship a teammate already owns. Account ownership and contact ownership can differ after a handoff: flag it, and don't reassign anything without the seller's OK.
- **Paid enrichment:** use the current tool documentation for charges and authorization requirements. Reuse verified existing contact records; do not assume historical credit prices or request authorization already supplied by the user.
- **Why-now hook** — for each person, capture one recent signal: a post, a talk, a role change, or the very article/quote that flagged them as the owner.

If none of those MCPs are connected, enrich from public sources (LinkedIn, press, conference bios) and say so.

**Rules.** Never invent a person, title, or email. If a role clearly exists but you can't name the human, list it role-only ("Head of ITP — name not found"). Prioritize the 5–8 people who actually matter — a 20-name org chart is noise.

### Step 7 — Save the initial dossier and its handoff

Write `dossier.md` in the resolved dossier folder using the structure below, then render `dossier.html` with the existing bundled script:

```text
python3 <skill-dir>/scripts/render_dossier.py <dossier-dir>/dossier.md <dossier-dir>/dossier.html
```

Write `landing-inputs.json` beside it using [landing-inputs-schema.md](landing-inputs-schema.md). Keep source provenance, private flags and exclusions. This prepares inputs for a later landing-page task; do not assume the referenced landing-page skill is installed or publish a page as part of research.

Link the dossier from the account's INDEX.md and reconcile its supported findings into CURRENT.md. Seed `sources/dossier-refresh-state.json` with the actual source coverage from this run using the state contract in [refresh.md](refresh.md#refresh-state). Unavailable sources have no successful checkpoint. Save full available meeting transcripts and relevant email bodies separately under existing account conventions.

Follow the repository's sync procedure and verify publication. Retain original files and historical evidence. Do not create an additional Desktop or legacy research-folder copy unless requested.

### Step 8 — Report back

Give a concise executive summary and links to the saved outputs. Lead with the deal state when engagement exists: what is owed, upcoming confirmed/proposed meetings, and material risks. Then explain the leading workflow, strongest supported customer analogue, value proposition and discovery gaps. State unavailable sources and whether GitHub publication was verified. Subsequent outreach, CRM updates, landing-page work and recurring scheduling require their own user request.

## Dossier structure

Write `dossier.md` in exactly this order. Markdown headings, scannable, every non-obvious claim cited inline with a source link.

```
# {Company} — Reducto Project Kickoff Dossier
*Generated {date} · {domain} · Research method: {actual method} · Source coverage: {actual coverage}*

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

## 7. Document-Processing Workflows (Business-Case Spine)
For each workflow: document inputs · current approach · what breaks if misprocessed · Reducto fit + analogue.

## 8. Buying Committee & Workflow Owners
One consolidated committee for the account — each person listed once, tagged with the workflow(s)/use case(s) they own. Enrichment source flagged per row; never fabricated (unknown owners shown role-only).

| Person | Title | Committee role | Owns (workflow / use case) | Why now / hook | Contact | In Salesforce? (owner) | Source |
|---|---|---|---|---|---|---|---|
(5–8 people who matter — operational owner / economic buyer / technical champion across the workflows; role-only where the name isn't found)

Coverage note: which workflows have a named owner vs. role-only; which contacts are enriched through Deepline / Clay / Apollo vs. public sources. Record unavailable or failed providers.

### Individual contact KPIs
For every named contact above, include the per-contact table from contacts-and-kpis.md: target 5–6 KPIs with evidence of that person's ownership or stated concern, definitions and known values, specific supported improvement levers, explicit/related/not-found/unavailable earnings or announcement matches, and only evidenced revenue, cost or reputation mechanisms. Show fewer rows when evidence is insufficient and state the gap. Company-wide metrics without individual attribution stay separate and unassigned. Cite the latest earnings call/release and relevant announcements checked, with dates, reporting periods and source locations.

## 9. Reducto Business Case
- **Capability mapping** — their hardest document problems → specific Reducto capabilities.
- **Customer analogues** — 1–3 from the live Sheet, each with a one-line "why it's the analogue" + recognizable end customers.
- **Competitive displacement** — likely incumbent (with the signal that justifies the guess) and where Reducto wins for their specific documents.
- **Quantified value model (directional)** — a defensible ROI, not anecdotes. Expose inputs (each tagged confirmed vs. assumption), show conservative/base/aggressive scenarios with the math, include only supported risk-avoidance and speed levers, and list the actuals to "tighten in discovery." Scenario assumptions are not verified individual KPIs or business-outcome claims. See the structure below.

  *Inputs table* (`Input | Value | Source/confidence`) → *Scenario table* (`Scenario | Math | $/yr`) → *Risk-avoidance & speed* (levers you can't cleanly monetize) → *Expansion* (land-and-expand path) → *Tighten in discovery* (the actuals to request). Frame value to how the prospect actually funds purchases (e.g., a cost-mutualized cooperative reduces industry cost for its members; a growth company buys revenue/scale).

## 10. Sources & Coverage
- Citations from the sources actually retrieved.
- Source coverage: list each intended source, query/date scope, retrieval time, result and limits. Distinguish checked/no result, partial, unavailable and not requested; identify the research method used. Include deal-state sources, Claude/Codex/ChatGPT session coverage separately, web research, earnings/announcements, Customer Sheet, product docs and Deepline/Clay/Apollo enrichment.
```

## Quality checks before saving

- Verify account identity and contact ownership; role-only entries are better than invented people. KPI ownership and business-outcome links need direct evidence; omit unsupported reputation benefits and do not fabricate metrics to reach 5–6.
- Prioritize document workflows supported by evidence; a weak fit should remain a weak fit.
- Label business-case inputs as confirmed, estimated or assumed and expose the range of outcomes.
- Keep current deal facts ahead of older research and distinguish customer statements from seller claims.
- Preserve citations and source gaps. Check the generated HTML and handoff JSON before reporting completion.
