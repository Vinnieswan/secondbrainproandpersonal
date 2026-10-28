# Cast and Crew — source document snapshot

Source: https://docs.google.com/document/d/1FTKkdvfDl9aMROk1UkfyOyffQg7YC25qcwxtz62ngIk

Original document date: August 11, 2026. Retrieved October 28, 2026. This preserves the source's claims without newly verifying them. Coverage: all paragraph text returned across document tabs; images and original visual layout are not embedded.

---

## Reducto Account POV: Cast & Crew

2026-08-11

### How fit is scored

Fit combines how well the account matches Reducto's ICP (six signals: AI on documents, complex documents, accuracy stakes, document volume, general AI maturity, compliance) with timing (funding, a shipped document-AI feature, a senior AI hire, or a partnership in the last ~6 months).

- HOT: strong fit and a live timing signal. Reach out now.

- WARM: strong fit but quiet, or a moderate fit with a timing signal.

- COOL: moderate fit, no urgency.

- COLD: weak fit and quiet.

- EXCLUDE: a competitor or no document workflows.

### Cast & Crew

castandcrew.com · Entertainment payroll, production accounting & production-incentive services · ~1,000-5,000 people (75+ offices across the US, Canada, and UK via Sargent-Disc) · Buyer: PRODUCT · Fit: HOT

Founded in 1976, Cast & Crew is the dominant payroll, production-accounting, and production-incentive services provider to the film/TV/streaming industry, running timecards, onboarding, purchase orders, residuals, and tax-incentive administration for the majority of major studio productions.

Why this fit: HOT: ai_ml_on_documents observed (actively hiring a Senior Manager, Software Engineering to run OCR/Document Management and push accuracy past AWS Textract and Azure Form Recognizer), complex_documents and high_document_volume observed (handwritten set timecards, incentive receipts/invoices, 4M+ purchase orders processed since 2012), accuracy_requirements and compliance_audit observed (payroll, tax, and residuals data plus a 2025 breach exposing SSNs and financial data; state tax-incentive audits across 30+ jurisdictions); timing HIGH with three 2026 platform releases (Start+ in March, the unified hub in April, Studio+ in May) rebuilding onboarding, timecard, and file-transfer workflows. Nothing observed says the OCR accuracy problem itself has shipped a fix yet, which is exactly the opening.

#### Dossier

- Documents: crew timecards (Hours+), onboarding and I-9 paperwork (Start+), purchase orders and vendor invoices (Digital Purchase Order/Studio+), W-2s and other tax forms, state production-incentive applications (invoices, receipts, residency declarations, insurance certificates, budgets), residuals statements, workers' comp and union agreement documents

- Edge cases: handwritten paper timecards signed on set, often in remote filming locations before being scanned; invoice and receipt formats that vary by vendor and by the 30+ state/international tax-incentive programs Cast & Crew administers; multi-document incentive-application packets bundling budgets, invoices, and certificates; OCR today runs on AWS Textract and Azure Form Recognizer per the company's own engineering job posting

- Volume: over 4 million purchase orders sent through Digital Purchase Order since 2012, plus timecards, W-2s, and tax documents for crew on the majority of major studio film/TV/streaming productions across 75+ offices — implies tens of millions of documents processed annually

- AI / ML use case: an OCR + document-management platform, built on AWS Textract and Azure Form Recognizer, that the company is actively staffing to push toward higher accuracy and more automation (per its own "Senior Manager, Software Engineering - OCR - DM" posting); separately, a Backstage data-engineering team is building a customer data platform for "intelligent customer interactions"

- Current approach: AWS Textract and Microsoft Azure Form Recognizer, wrapped in an in-house document-management system the company is actively building out — confirmed by its own OCR/Document Management engineering job posting, which names both platforms and asks candidates to "explore and integrate advanced AI/ML techniques for improving OCR accuracy"

- Consequence if wrong: a misread line on a tax-incentive invoice threatens the audited paper trail a production's state tax credit depends on (credits can run into the millions per production); a misread timecard is a wrong union paycheck; given the 2025 breach that exposed SSNs, financial account data, and health information tied to its Business Affairs/Team Companies division, any manual exception queue that holds sensitive documents longer than necessary adds compliance and security exposure on top of the accuracy risk

- Signals: ai_ml_on_documents (observed, careers.ta.com job posting); complex_documents (observed, product pages + job posting); high_document_volume (observed); accuracy_requirements (observed); compliance_audit (observed); ai_ml_usage_general (observed, Backstage data-engineering job posting)

- Recent events: 2026-03: Start+ (digital onboarding) release; 2026-04: unified "One Connected Hub" platform launch tying MyCast&Crew, Start+, Hours+, Studio+, and Reporting+ together across the production lifecycle; 2026-05: Studio+ (purchase order and secure file transfer) release

#### Point of view

- Biggest pain: Cast & Crew is staffing a team specifically to push OCR accuracy past AWS Textract and Azure Form Recognizer, which means the handwritten timecards, vendor invoices, and tax-incentive receipts moving through Hours+, Digital Purchase Order/Studio+, and its incentive practice today are still landing in manual review more often than the business wants.

- Where it breaks: invoice and receipt scanning inside Digital Purchase Order/Studio+ and the production-incentive practice, plus OCR-parsed timecards behind Hours+, wherever a handwritten, scanned, or state-specific source document hits the Textract/Form Recognizer pipeline.

- Why Reducto: Reducto beats both platforms named in Cast & Crew's own job posting on complex documents (RD-TableBench: about 90.2% versus Azure Document Intelligence 82.7% and AWS Textract 80.9%), with per-field confidence scores and citations that map directly onto a business built on documentation that state auditors and payroll compliance teams review. The pitch is not "you need OCR," it is replacing the ceiling on the exact Textract/Form Recognizer stack they are already staffing a team to fight.

- Recommended angle: lead with the hiring manager or an engineer now on the OCR/Document Management team, by email, hooking on the fact that they are already staffing to solve exactly this; a leader-level alternate angle ties to the 2026 platform unification and the new CEO's "next phase of innovation" mandate.

#### 3 ways Reducto helps

- Accurately parse timecards, invoices, and incentive receipts for production accounting.Why: parsing is the input to every payroll run and every incentive claim they process.

- Push OCR accuracy past Textract and Form Recognizer on handwritten set timecards.Why: this is the exact gap their own OCR/Document Management job posting says they are hiring to close.

- Keep tax-incentive paper trails audit-ready so state credits don't get clawed back.Why: a bad line item on an incentive application is real money left on the table for their customer.

#### Messaging building blocks

Leader opener: When a state auditor flags a tax-incentive claim, how often does it trace back to a receipt or invoice your OCR pipeline misread? Asking because that paper trail is what the credit actually depends on.

Doer opener: How much of your week goes to fixing timecards and receipts that Textract or Form Recognizer parsed wrong? Asking because that tail tends to be where OCR teams lose the most time.

Extra angles

- Trigger event: You've unified Start+, Hours+, Studio+, and Reporting+ into one hub this year and you're hiring to push OCR past Textract and Form Recognizer. As more paperwork flows through that hub, how's accuracy holding on the handwritten and scanned tail?

- Insight line: Most payroll and tax-incentive errors aren't payroll bugs, they're OCR misreads one layer upstream.

- Value hypothesis: If a state auditor or a union can pull the thread on any payment, the OCR layer under your timecards and invoices is your actual accuracy ceiling.

- Subject lines: the timecards Textract still misreads; past the Form Recognizer ceiling; audit-ready receipts for incentive claims

#### Example messages (rewrite in your own voice, swap in your real offer)

Example LinkedIn message:

Hi {first}, saw your team's OCR/Document Management posting. Guessing Textract and Form Recognizer still miss on handwritten set timecards and incentive receipts. Open to comparing notes on a different approach to that layer?

Example email:

Subject: the timecards Textract still misreads

Hi {first},

How much of your team's week goes to fixing timecards, invoices, and incentive receipts that came out of Textract or Form Recognizer wrong? Asking because that tail is usually where a state tax-incentive audit trail, or a union paycheck, actually breaks.

Most OCR setups handle the clean documents and plateau on handwritten timecards and messy scans. We took a different approach, layout-aware models plus a correction pass, that holds accuracy on exactly those.

Worth a short walkthrough with the engineer behind it, or a test against a batch of your trickiest timecards or receipts? Not a pitch, you'd keep the comparison either way.

#### Sources

- https://www.castandcrew.com/

- https://careers.ta.com/companies/cast-crew/jobs/51635995-senior-manager-software-engineering-ocr-dm

- https://careers.ta.com/companies/cast-crew/jobs/57261154-data-engineer-customer-data-analytics-backstage

- https://www.prnewswire.com/news-releases/cast--crew-acquires-lebog-software-adding-award-winning-cloud-based-digital-purchase-order-dpo-to-its-leading-product-portfolio-301263505.html

- https://www.castandcrew.com/products/accounting-and-financial/dpo/

- https://blog.castandcrew.com/cast-crew-one-platform-to-solve-all-your-production-payroll-needs

- https://support.castandcrew.com/hc/en-us/categories/30846183300244-What-s-New

- https://www.businesswire.com/news/home/20250303793006/en/Cast-Crew-Announces-Jen-Hollingsworth-as-New-CEO-to-Lead-Next-Phase-of-Innovation-and-Growth

- https://variety.com/2025/film/news/jen-hollingsworth-ceo-cast-and-crew-1236328579/

- https://www.globenewswire.com/news-release/2025/11/25/3194797/0/en/The-TEAM-Companies-Data-Breach-Claims-Investigated-by-Lynch-Carpenter.html

- https://www.zoominfo.com/c/cast--crew-llc/21549278

