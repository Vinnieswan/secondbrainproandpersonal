# Output Formats

Read before Step 7. Three shapes: the dossier (inline, or one section per company in a document), the CSV (one row per company), and the per-company JSON the render script consumes. The dossier leads with intelligence, then the point of view, then the snippets, then the example messages.

## Dossier template

Use for a single company inline, and as the per-company section in a document. Keep the voice defaults: no em dashes, no buzzwords.

```
# {Company} : Reducto POV
{domain} · {vertical} · ~{headcount} people · Buyer: {PRODUCT or INTERNAL} · Fit: {HOT / WARM / COOL / COLD}

{One or two sentences on who they are.}

**Why this fit:** {one line: which signals were observed or inferred, whether a recent event exists, and what was missing}

## Dossier
- Documents: {the specific document types they work with}
- Edge cases: {which of those are hard, and why}
- Volume: {numbers if known, else implied scale, with the basis}
- AI / ML use case: {what they build or do with AI, and whether it touches documents}
- Current approach: {what parses their docs today, in-house / Textract / Azure / Google / Unstructured / LlamaParse / frontier model / manual + RPA, confirmed or inferred}
- Consequence if wrong: {the concrete stakes when extraction is wrong}
- Signals: {signal: evidence (observed/inferred, source)}; {signal: ...}
- Recent events: {YYYY-MM: event (source)}; or "none found in the last 6 months"

## Point of view (for the seller)
- Biggest pain: {one sentence}
- Where it breaks: {the specific product area, workflow, or document type}
- If their current approach keeps failing: {the cost to them, and to their customers if PRODUCT}
- Why Reducto: {matching capability + proof or benchmark edge, against the alternative they use today}
- Recommended angle: {persona to lead with, channel, and the single best hook}

## 3 ways Reducto helps
1. {12-word bullet}
   Why: {one line, for them}
2. {12-word bullet}
   Why: {one line, for them}
3. {12-word bullet}
   Why: {one line, for them}

## Messaging building blocks
Leader opener: {question + asking because + reason, under 35 words}
Doer opener: {question + asking because + reason, under 35 words}

Extra angles:
- Trigger event: {only if a real, dated event exists, else omit}
- Peer / proof: {only if a real, relevant Reducto customer exists, else omit}
- Insight line: {sharp framing of the pain}
- Value hypothesis: {one sentence, also usable as a subject line}
- Subject lines: {2 to 3 options}

## Example messages (rewrite in your own voice, swap in your real offer)
Example LinkedIn message:
{under 300 characters, question-led}

Example email:
{subject + four-move body, about 80 to 100 words}

## Paste-ready
USE_CASE_1: - {bullet}
USE_CASE_2: - {bullet}
USE_CASE_3: - {bullet}
OPENER (leader): {opener}
OPENER (doer): {opener}

## Sources
- {url}
- {url}
```

The "Paste-ready" block matches the strict format email tooling expects: every USE_CASE line starts with "- " right after the colon.

If the company is a COMPETITOR or NOT_RELEVANT, skip the dossier. Output one line: the classification, why, and the recommendation (do not pursue, or, for NOT_RELEVANT, what would have to be true for it to fit).

## CSV schema

One row per company. Columns, in this order:

`company, domain, vertical, headcount, buyer_type, fit, fit_reason, documents, edge_cases, volume, current_approach, consequences, biggest_pain, where_it_breaks, why_reducto, recommended_angle, use_case_1, use_case_2, use_case_3, leader_opener, doer_opener, value_hypothesis, linkedin_example, email_example, top_signals, situational_events, sources`

Cells hold the terse forms. `top_signals` and `situational_events` are semicolon-joined; `sources` is space-joined. Use the render script so commas and newlines inside openers and the example email are escaped correctly.

## Document structure

For a list delivered as a document:
1. Title and date.
2. A summary table for scanning: `Company | Fit | Buyer | Biggest pain | Recommended angle`, followed by a short "How fit is scored" legend so the rankings are self-explanatory to anyone who opens the document.
3. One dossier section per company (the template above), HOT first.
4. Competitors and non-fits at the end under "Not pursued," each with a one-line reason.

The document is generated as a Word `.docx` (built with python-docx): a title, the summary table, then one section per company with headings, bullets, the numbered use-case list, the messaging blocks, and the example messages. It opens in Word, Pages, or Google Docs (upload the .docx to Google Drive, or right-click and Open with Google Docs). A plain-text Markdown copy is saved in `source/` for editing or re-rendering.

## Per-company JSON (what the render script reads)

For a list, collect one object per company in this shape, write a JSON array, then run the script. A per-company subagent should return this.

```json
{
  "company": "Acme Legal AI",
  "domain": "acme.ai",
  "vertical": "Legal Tech AI",
  "headcount": "120",
  "buyer_type": "PRODUCT",
  "fit": "HOT",
  "fit_reason": "HOT: document AI on filings and complex contract tables both observed, high volume observed, and they shipped a contracts module last month; nothing material missing.",
  "overview": "RAG litigation assistant over case law and filings.",
  "documents": "court filings, redlined contracts, case law",
  "edge_cases": "scanned filings, multi-column contracts, tables inside contracts",
  "volume": "millions of filings indexed; scale implied by enterprise law-firm customers",
  "ai_use_case": "RAG assistant that cites primary sources for litigators",
  "current_approach": "in-house pipeline on an open-source parser, plateaus on scanned and multi-column docs",
  "consequences": "a wrong citation reaches a litigator, the one error that loses customers",
  "top_signals": ["ai_ml_on_documents: RAG over filings (observed)", "complex_documents: multi-column contracts (observed)", "accuracy_requirements: citations must be exact (observed)"],
  "situational_events": ["2026-04: shipped a contracts module (acme.ai/blog)", "2026-02: Series B raise (techcrunch)"],
  "biggest_pain": "scanned and multi-column filings parse badly, so the assistant cites the wrong thing",
  "where_it_breaks": "the RAG retrieval layer, when a filing's tables or columns are misread on ingest",
  "consequence_if_unfixed": "wrong citations erode the trust their product is sold on",
  "why_reducto": "layout-aware parsing with sentence-level citations and benchmark-leading table accuracy, versus an in-house parser that plateaus on the tail",
  "recommended_angle": "lead with the doer who owns ingestion, email, hook on the scanned-filing tail",
  "use_cases": ["Parse court filings and redlined contracts for their RAG pipeline.", "Handle multi-column contracts that break standard OCR.", "Ensure table accuracy for AI-powered contract analysis."],
  "use_case_why": ["parsing is upstream of every answer", "layout is where parsers fail", "a wrong figure becomes a wrong answer"],
  "leader_opener": "When your assistant cites the wrong thing, how often does it trace back to a filing that parsed badly? Asking because that tends to be the quiet ceiling on accuracy.",
  "doer_opener": "How much of your week goes to the filings that don't parse cleanly? Asking because edge cases tend to eat more engineering time than anyone budgets for.",
  "trigger_event": "You shipped the contracts module in April. As that scales, how are you holding table accuracy on the messy ones?",
  "peer_proof": "Teams like Harvey and Legora hit the same wall on scanned filings.",
  "insight_line": "Most AI accuracy problems are not model problems, they are parsing problems one layer down.",
  "value_hypothesis": "If litigators trust your citations, the parsing layer is your accuracy ceiling.",
  "subject_lines": ["the filings that don't parse cleanly", "table accuracy on redlined contracts"],
  "linkedin_example": "Hi {first}, nice to connect. Still building RAG over filings? Guessing accuracy on scanned, multi-column docs is the part that quietly eats time. Open to comparing notes on the parsing layer under it?",
  "email_example": "Subject: the filings that don't parse cleanly\n\nHi {first},\n\nHow much of the team's week goes to the filings that don't parse cleanly...",
  "sources": ["https://acme.ai", "https://acme.ai/blog/contracts"]
}
```

## Where outputs are saved

Every run goes to one consistent place so a seller can find it again:

```
Reducto Account POVs/                        (parent folder, in the working directory by default)
└── <label> (<date>)/                        (one folder per run)
    ├── <label> - Reducto POV.csv            spreadsheet (CRM / Clay import)
    ├── <label> - Reducto POV.docx           the document (Word; opens in Word, Pages, Google Docs)
    └── source/
        ├── results.json                     machine data, not a deliverable
        └── <label> - Reducto POV.md         plain-text copy
```

The label is the company name for a single account, or a short descriptive name for a list. The parent folder defaults to the working directory but can be anywhere the seller wants (`--root`). The JSON and the markdown copy are tucked into `source/` so the seller sees only the two deliverables.

## Render script

`scripts/render_outputs.py` creates the run folder and writes all of the above from a JSON array (the per-company objects).

```bash
python3 ~/.claude/skills/reducto-account-pov/scripts/render_outputs.py results.json --label "Ramp"
python3 ~/.claude/skills/reducto-account-pov/scripts/render_outputs.py results.json --label "Q3 fintech list"
python3 ~/.claude/skills/reducto-account-pov/scripts/render_outputs.py results.json --label "Ramp" --root "/path/to/wherever/they/want"
```

It orders the document HOT first, puts competitors and non-fits under "Not pursued", handles CSV escaping, and prints the run-folder path. The `.docx` is the Word document to open or share. Pass `--root` to save anywhere (a shared or synced folder works for team access), or `--out-dir DIR` to write straight to a specific folder. The Word file needs python-docx (`pip install python-docx`); without it the script still writes the CSV and a markdown copy and tells you how to enable Word output.

