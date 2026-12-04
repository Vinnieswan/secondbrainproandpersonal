# Prompt for Devin: tax-firm peer evidence for Plante Moran

Drafted Dec 3, 2026. Paste everything below the line.

---

I need your help researching our own records for a prospect follow-up. This is read-only research. Don't message customers or anyone else, and don't change any system.

## Background

Plante Moran is roughly the #13 US accounting firm. On Dec 3 we met with Fred De Letter, who leads their AI work. Before he involves anyone else, he asked for **four or five concrete feedback items from other tax firms we work with**: where they saw lift or a clear value play with Reducto. He'll take that list to his tax team and ask, "Do we have these friction points in what we already run?" A follow-up call happens only if his tax team recognizes a real problem.

What we know about Plante Moran's setup. Use this to judge what will land:
- They extract data from documents with frontier models (OpenAI and Anthropic). In their own tests those beat a custom Azure OCR plus vision-model ensemble they built six months earlier.
- They have their own agent harness, a versioned skill library and full lineage from output back to the source document.
- They score extraction against hand-built ground truth from subject-matter experts.
- Tax runs on a domain SaaS platform. Custom tax work outside it isn't fully in production yet.
- Fred mentioned K-1s explicitly. They push large batches (around 4,000 documents) through at once and say one-shot accuracy at that volume isn't 100%.
- He says nobody has reported a quality problem yet. He expects a wall eventually, around 88% accuracy against a 99% requirement.
- He's skeptical. He'll discount anything a strong frontier model or his own harness could already do, and generic claims or demos won't move him.

## What to search

Search everything you can access:
- Gong calls and transcripts
- Internal notes and account files, including our sales repository (`opportunities/*/CURRENT.md`, `transcripts/meetings/`, `sources/`)
- Slack, CRM notes, Notion, case studies and any customer-reference approvals

Include customers, late-stage prospects and churned or lost deals at:
- Accounting, tax and advisory firms (for example Baker Tilly, Big Four, top-100 CPA firms)
- Tax-tech vendors
- Anyone processing K-1s, 1099s, W-2s, trust or partnership returns, organizer packets, tax workpapers, or audit and due-diligence document sets

## What I need back

**1. Your top 4–5 items for Fred.** For each:
- **Friction point:** the specific problem the customer had before Reducto, in their words where possible.
- **What they had tried first:** especially frontier LLMs, Azure Document Intelligence, Textract or an in-house pipeline.
- **What changed with Reducto:** the result, plus any metric that was actually stated (accuracy, review time, turnaround, cost, volume).
- **Evidence:** who said it (customer or Reducto rep), with the Gong call link and timestamp or another source link, and a short verbatim quote.
- **Stage:** production, pilot or evaluation only.
- **Shareability:** named reference approved, anonymized only, or not cleared. Say how you know.
- **A yes/no question for Fred's tax team:** something they can check against their own setup, e.g. "Do K-1 packets with multi-page supplemental statements come back with missing or misallocated line items?"
- **Why it beats frontier models plus a custom harness:** be specific. If you can't make that case, say so.

**2. Runners-up:** other candidates you considered and why they ranked lower.

**3. Gaps:** where we have no hard evidence, metrics that look made up or unverified, and anything still needing reference approval.

## Ranking

- Prefer **customer statements over Reducto reps' claims.**
- Prefer **production results over pilots**, and **tax over general accounting** or other industries.
- Rank highest the firms that **tried frontier models or built in-house first**, because that matches Plante Moran.
- **Prefer failure modes that only show up at volume or on messy documents:** dense or multi-page tables, scanned or handwritten pages, conflicting values across documents or tax years, incomplete packets that trigger client follow-ups, slow source-finding on exceptions, and total cost per accepted output including reviewer time.

## Rules

- **Never invent or round up a metric.** If a number isn't in a source, write "no metric stated."
- **Label inferences as inferences**, separate from what was actually said.
- **Don't name a customer as shareable** unless you found an approval.
- If an item appears in only one call, say so.
