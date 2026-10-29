# Research, Dossier, and Point of View

How to gather the intelligence and turn it into a defensible point of view. Read during Steps 2 and 3. The dossier is the product; the snippets later just package it.

## Contents
1. The extract (pull these before forming any opinion)
2. Researching the harder fields
3. Forming the point of view (the wedge)
4. Worked POV examples

---

## 1. The extract

Before any opinion, write down what the research shows. Each item is load-bearing for the POV and the snippets.

- **Documents they work with**: the specific types. Never "documents" when you could write "redlined contracts," "custodial statements," "remittance advices."
- **Edge cases**: which of those are hard, and why (handwriting, nested or merged tables, multi-column, scans, rotated text, mixed formats, multilingual, multi-document packets). Reducto wins on the tail, so name the tail.
- **Document volume**: explicit numbers if stated, otherwise the scale their business implies, with the evidence for it.
- **AI / ML use case**: what they build or do with AI, and whether it touches documents.
- **Current approach and alternatives**: what parses their documents today, and the realistic alternatives in their space.
- **Consequences of getting it wrong**: the concrete stakes when extraction is wrong.
- **Buyer type**: PRODUCT or INTERNAL.
- **Data quality**: SPECIFIC (enough detail to be precise) or INDUSTRY DEFAULT (fall back to the industry, but still name real document types for it, from the per-vertical library in reducto-knowledge.md).

## 2. Researching the harder fields

These three are what make the dossier more than a summary. Spend the search budget here.

### Current approach and alternatives
Find or infer what they use to process documents today. Where to look:
- Job postings and engineering blogs (often name AWS Textract, Azure Document Intelligence, Google Document AI, OCR, Tesseract, an in-house pipeline).
- Their own docs or marketing (sometimes describe their OCR and even admit weak spots).
- Case studies, conference talks, GitHub.

When you cannot confirm, infer from vertical and scale and say so:
- Early or mid AI-native startup: often LlamaParse, Unstructured, or a frontier model called directly, plus glue code.
- Large enterprise: often AWS Textract or Azure Document Intelligence, a legacy IDP (ABBYY, Kofax, Hyperscience, Rossum), or an in-house OCR team.
- Operations-heavy incumbent with little AI: often manual review plus RPA, or an aging IDP.

Naming the real alternative is what lets the seller position. The pitch against in-house OCR ("the hard tail is your ceiling") differs from the pitch against manual review ("this is the headcount you keep adding").

### Document volume
Look for stated figures (pages, documents, transactions, customers) or the structural scale of the process (claims intake, loan processing, AP at scale, large diligence operations are inherently high volume). Volume is what turns a quality problem into an expensive problem, so quantify it when you can and cite it.

### Consequences of getting it wrong
Tie the stakes to their vertical. Examples of the real consequence:
- Healthcare: a wrong value in a clinical decision, patient safety and liability.
- Finance and investment: a wrong figure in a model, a bad capital decision.
- Legal: a missed clause or citation, malpractice and lost trust.
- Insurance: a wrong payout or missed detail, claims leakage and audit exposure.
- AP and spend: a miscoded line item or missed fraud, wrong payments and bad books.
- Any regulated workflow: a failed audit, fines, lost certification.
For a PRODUCT company, the consequence usually lands on *their customer*, which raises the stakes (their accuracy is their reputation).

## 3. Forming the point of view (the wedge)

The POV is a short, defensible thesis the seller can lead with. Five parts, a sentence or two each:

1. **Biggest likely pain**: the single sharpest pain, named in their terms. Resist listing three; pick the one.
2. **Where it breaks**: the specific product area, workflow, or document type that fails first.
3. **Consequence if their current approach keeps failing**: what it costs them, and for PRODUCT, what it costs their customers. Use the real alternative you identified.
4. **Why Reducto specifically**: the matching Reducto capability plus the proof or benchmark edge, positioned against the alternative they use today. If they already have a parser, the wedge is the accuracy ceiling on the hard tail, not "you need this." See the incumbent note in snippets-and-messages.md.
5. **Recommended angle**: which persona to lead with, which channel, and the single best hook (a trigger event or an admitted weak spot beats a generic one).

The POV should be honest. If fit is weak, say the wedge is thin and why. A seller trusts a dossier that admits a cold account more than one that oversells every row.

## 4. Worked POV examples

**Legal AI platform (PRODUCT, ~120 people, builds a litigation assistant)**
- Biggest pain: scanned and multi-column filings parse badly, so the assistant cites the wrong thing.
- Where it breaks: the RAG retrieval layer, when a filing's tables or columns are misread on ingest.
- Consequence: a wrong citation reaches a litigator, which is the one error their product cannot make and keep customers.
- Why Reducto: layout-aware parsing with sentence-level citations, benchmark-leading table accuracy, against an in-house or LlamaParse pipeline that plateaus on the hard tail.
- Angle: lead with the doer (the engineer who owns ingestion), email, hook on the admitted hard tail of scanned filings.

**Regional bank (INTERNAL, ~8,000 people, mortgage and loan operations)**
- Biggest pain: multi-format loan and mortgage packets still require large manual review teams.
- Where it breaks: exception handling, where anything non-standard falls out of the automated path.
- Consequence: every exception is paid headcount and slower closings, and a missed detail is compliance risk.
- Why Reducto: consistent accuracy across formats with audit-ready citations, against a legacy IDP plus manual review that does not scale.
- Angle: lead with a leader (Head of Lending Ops or the loan-platform owner), the cost-of-exceptions framing, reference the scale.

