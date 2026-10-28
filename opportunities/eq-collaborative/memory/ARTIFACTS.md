# EQ Collaborative artifacts and technical detail

## Customer test schema

The schema has three aggregation levels:

1. `incomes[]`
   - `person`
   - `employment`
   - `incomeDocuments[]`: `sourceDocument`, `frequency`, `amountPerPayPeriod`, `payPeriodMonth`, `needsVerification`
   - `monthlyIncomeByMonth[]`: `month`, `monthlyIncome`, `canCalculateMonthlyIncome`
2. `personMonthlyIncomeByMonth[]`
   - `person`, `month`, `totalMonthlyIncome`, `canCalculateMonthlyIncome`
3. `totalMonthlyHouseholdIncomeByMonth[]`
   - `month`, `totalMonthlyHouseholdIncome`, `canCalculateMonthlyIncome`

The schema rule says monthly values become non-calculable when a contributing document/source needs verification.

## Reducto demos and links

- Initial Workflows build: <https://workflows.reducto.ai/workflows/5zi6yprq>
- Initial internal share link: <https://workflows.reducto.ai/share/694d6abf-7db8-43e4-9ed5-aa15db413426>
- Customer-facing final workflow: <https://workflows.reducto.ai/share/4292f6c0-c47c-4679-a3ef-f8598ec65d1d>
- Customer-facing per-document Studio pipeline: <https://studio.reducto.ai/share/md72pgm6qsyn8e7zkf6bb2gfgn8a9p1p>
- Earlier Solutions test output: <https://studio.reducto.ai/share/md761rq5e5m1aa6tzhsvr2sv618a36m7>
- Trust center: <https://trust.reducto.ai>
- Scale AI case study: <https://reducto.ai/blog/scale-ai-reducto-case-study>
- LEA case study: <https://reducto.ai/blog/lea-reducto-case-study>
- Harvey case study: <https://reducto.ai/blog/reducto-harvey-legal-ai-customer-story>
- micro1 benchmark shared on Jul 20: <https://www.micro1.ai/benchmark/long-extraction>

## Internal implementation references

- Solutions issue SE-147: <https://linear.app/reducto/issue/SE-147/eql-collaborative-studio-pipeline-schema-optimization-dataset>
- Solutions issue SE-166: <https://linear.app/reducto/issue/SE-166/eq-collaborative-studio-pipeline-parse-extract>
- Hour-log pipeline: <https://studio.reducto.ai/pipeline/k974vhsse63ehmmdw8ykgx1d6d89k1wm>
- Pay-stub pipeline: <https://studio.reducto.ai/pipeline/k971pjpnarg140wx5fa4shep5189jge3>
- Employment-letter pipeline: <https://studio.reducto.ai/pipeline/k976jrmcsz37wmyyn7sf4byf2h89j2v7>
- Fax/checkbox pipeline: <https://studio.reducto.ai/pipeline/k97e5b0tppta0e36yjvye0fqts89k04g>
- Photo-of-pay-stub pipeline: <https://studio.reducto.ai/pipeline/k977hkyj3kg18hdsqtdy0zhvbn89jhss>

## Demo workflow behavior

- Input through upload, Google Drive sync, dedicated email, or webhook.
- Zero-shot classification into seven classes.
- Per-class extraction, with Deep Extract used for dense pay-stub/timesheet tables.
- Group by applicant name in the demo; a production deployment should use a case ID.
- Aggregate and calculate hours/income across source documents.
- Conditional eligibility/review routing.
- Human review interface with source-side verification and correction.
- Webhook output for downstream systems.

## Known product gaps or dependencies

- CalSAWS API access is unavailable or controlled by an entrenched vendor.
- Browser/RPA auto-fill was discussed, not delivered as part of the demonstrated workflow.
- Applicant-facing submission validation was a requested workflow but was not the center of the delivered test.
- Automatic blurry, duplicate, expired, and missing-page detection is not uniformly out of the box; some checks require custom workflow rules.
- No published VPAT/ACR was available when the July response was sent.

