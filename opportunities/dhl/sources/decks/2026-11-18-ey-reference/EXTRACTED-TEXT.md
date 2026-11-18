# User-supplied reference deck: extracted text

Source: user attachment; extracted 2026-11-18T19:11:56.819451+00:00. All six pages. This is reference content, not independent validation of its claims.

## Reference PDF page 1

THE BUSINESS
Agentic document platform for world-class AI teams.
CONFIDENTIAL
A Big Four firm
 Top 5 Global Hedge Fund
CONFIDENTIAL
A top-10 US accounting
and advisory firm
 Top 5 Global CRE
CONFIDENTIAL
A global tax,
legal and audit
information provider
Leading POS Provider
CONFIDENTIAL
Top 5 Global Tech Co
Cloud database, Series G
 Legal AI, Series F
 Finance AI, Series C
 Finance AI, Series C
 Data AI, Decacorn
 Data AI, Series G
 Compliance AI, Series D
1.5B+
Pages processed a month
Busiest day: 26.1M pages
$159M
Raised
a16z, Benchmark, First Round, Y Combinator
~100
People in San Francisco and New York
Founded at Y Combinator, Feb 2024.

## Reference PDF page 2

THE PROBLEM
Unlimited money and
time still can't save an
agent that misreads
the page.
EVERY AGENT HERE GETS
∞ budget ∞ time The best model
An agent is only as accurate as the page
it read.
Underwriting agent Approves on the wrong revenue
Claims agent Pays the wrong amount
Accounts payable agent Pays the wrong invoice total
Tax prep agent Files the wrong number
Trade operations agent Settles the wrong terms
STEP ONE, EVERY TIME
Read the page
ONE MISREAD COMMA
$271,500 → $271.50


## Reference PDF page 3

01 Primitives 02 Intelligence 03 Agents 04 Across documents
We spent years building world-class document primitives.
Five APIs on Reducto-built models, reading 1.5B+ pages a month.
01 Sort /classify Labels every document by type. Invoice0.99 Bank statement0.99 Lease0.97
02 Read /parse Turns any page into text, tables and figures. Title Text
Table Figure
03 Split /split Breaks a combined file into its documents. Invoice
pp 1–3
Statement
pp 4–5
Lease
pp 6–8
04 Extract /extract Fills your schema, with a citation for every value. { "balance": 63786.45,
"cite": "p.3", "confidence": 0.98 }
05 Edit /edit
Fills PDF forms, and edits Word, Excel and PowerPoint
with Reducto Office. Margin grows 12% 14% DOCX XLSX PPTX PDF
UNDER EVERY API
Reducto-built models r-1 parse OCR · Layout · Tables · Charts · Handwriting · Reading order Split Deep Extract Edit Citations


## Reference PDF page 4

01 Primitives 02 Intelligence 03 Agents 04 Across documents
Then we made them superintelligent, and cheap to run.
Frontier-beating accuracy, at a cost that keeps falling.
ACCURACY micro1 LongExtractionBench
225 documents, averaging 358 pages and about 88,700 fields each.
99.6%
Recall for Deep Extract. Only Deep Extract clears 99%, the bar
for straight-through processing.
SYSTEM RECALL FINISHED
Reducto Deep Extract 99.6% 225 / 225
FRONTIER MODELS, CALLED DIRECTLY
GPT-5.5 52.7% 198 / 225
Claude Opus 4.8 70.7% 116 / 225
Gemini 3.1 Pro 48.6% 112 / 225
COST
Cheaper with every release
Deep Extract · cost per document
17x cheaper at v3
8x cheaper again at v4, today
Same accuracy bar at every version.
Parse · price per 1,000 pages
$10
r-1
→ $1
r-1 mini
→ $0.80
mini, batch
r-1 mini launched Nov 5 2026.
Sources: micro1 LongExtractionBench, June 30 2026, commissioned by Reducto. Prices: reducto.ai/pricing, Nov 2026.
99% · straight-through

## Reference PDF page 5

01 Primitives 02 Intelligence 03 Agents 04 Across documents Illustrative example
Customers asked for more. Atlas agents run the whole file.
Built on the same primitives that read 2.4M pages in our busiest hour.
ONE LOAN FILE
2,412pages Colored by document type
p. 413 3 values cited
p. 2,037 confidence 0.62
ATLAS WORKFLOW
Loan intake
Complete · 2,412 pages
TO YOUR SYSTEMS JSON · custom schema
{
"total_deposits": {
"value": 312480.00,
"confidence": 0.99,
"cite": "p.413 · Sum. 2" },
"closing_balance": {
"value": 63786.45,
"confidence": 0.99,
"cite": "p.413 · Bal. 1" }
}
HUMAN REVIEW QUEUE Exceptions only
Insurance certificate · limit
Handwritten amendment · p. 2,037 0.62
The other 2,411 pages flow straight through
Classify
Labels every page
Parse
2,412 pages with r-1
Split
7 documents
Extract
184 values, each cited
Checks
Rules and agent review
Review
1 exception to a person

## Reference PDF page 6

01 Primitives 02 Intelligence 03 Agents 04 Across documents Illustrative example
Atlas agents reconcile across every document in a file.
Financial statements
p. 214
Revenue, FY2024
3,742,100
Tax return (1120-S)
p. 1,983
Gross receipts, line 1a
3,742,100
Bank statements
pp. 411–424
Deposits, 12 months
3,118,400
HUMAN REVIEW QUEUE Exceptions only Passing checks flow straight through
Revenue vs. deposits −16.7%, outside the 5% tolerance Flag
Financial statements p. 214 Tax returnp. 1,983 Bank statements pp. 411–424
SAME AGENTS, NEW CHECKS
Reconciliation wherever the
numbers have to agree.
Lending
Financials vs. bank deposits
Trade operations
Trade confirms vs. settlement instructions
Underwriting
Submissions vs. loss runs and SOVs
Commercial claims
Claims vs. policy terms and limits
Real estate
Leases vs. rent rolls
Advisory and audit
Ledgers vs. invoices and bank statements
Accounts payable
Invoices vs. POs vs. receipts
Reported revenue · 3,742,100
−16.7%
Financials vs. tax return Match Deposits vs. revenue Flag
