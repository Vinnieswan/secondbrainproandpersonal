# WPP pipeline audit — September 28, 2026

**Verdict: useful first-pass invoice extraction, but not yet a faithful implementation of Tom's market requirements or a trustworthy input for one-click payment.** The results contain material semantic errors even when the underlying text is present and confidence is high. I would present this as a baseline with identified defects, not as a completed successful evaluation.

The strongest results are document detection, invoice separation, many header amounts, and several multi-page tables. The weakest areas are payment semantics, retaining every financial component, matching identifiers, and translating the market manifest into a complete output contract.

## Scope and evidence

Reviewed the supplied customer manifest, Tom's latest requirements, the saved live pipeline configuration, all 29 PDF/output pairs, and the 29 Parse exports subsequently supplied by Vinnie. The corpus contains 128 PDF pages, 45 extracted invoice/credit records (41 invoices and four credits), and 192 extracted line records. These are corpus/output counts, not accuracy percentages.

The review combines rendered source pages, PDF text, parsed blocks/tables, extraction citations, and programmatic structure/arithmetic checks. Every file received a document-level review; financial and matching defects below were checked against their source pages. This is not an independently labeled, all-field gold-standard benchmark. No customer-approved ground truth, vendor master, booking database, or final canonical schema was supplied, so no defensible global accuracy percentage or straight-through-processing rate can be assigned.

The supplied Parse exports have Parse job IDs; the Extract exports have separate job IDs. The export envelope does not explicitly link each Extract run to its exact Parse run/configuration or schema version. The pipeline snapshot is the live v3 configuration reviewed during this audit, not proof of the exact historical configuration for every exported job. Several relevant citation parent blocks match the supplied Parse blocks exactly. Stage attribution below is based on available parsed content plus the Extract citations; it is not a claim of complete execution lineage. For example, the Criteo citation presents a Markdown table while the new Parse export presents HTML, but both clearly put 10% in the fee-rate column.

Original PDFs and extracted results were left unchanged. Parse exports were copied into `parse-results/`; the pipeline was not edited or rerun. [Machine checks](</Users/vinniesfolder/Documents/Customers and Prospects/WPP/audit-2026-09-28/checks.json>), [check script](</Users/vinniesfolder/Documents/Customers and Prospects/WPP/audit-2026-09-28/check_outputs.py>), [pipeline snapshot](</Users/vinniesfolder/Documents/Customers and Prospects/WPP/audit-2026-09-28/pipeline-snapshot.json>), and the file index at the end make the audit reproducible.

**Requirements sources:** [Tom's September 25 handoff](https://mail.google.com/mail/u/?authuser=vinnie%40reducto.ai#all/1a0da95dc606e9d8), [customer manifest](</Users/vinniesfolder/Documents/Customers and Prospects/WPP/wpp-idp-invoiceexamples-260920/idp_invoice_schemas_by_market.json>), [evaluation context](</Users/vinniesfolder/Documents/Customers and Prospects/WPP/EVALUATION_CONTEXT.md>). The manifest is a description of several existing market systems and a proposed target architecture. It explicitly says the standardized ERP-aligned schema remains a development requirement. Therefore “matches his schema” has two separate answers: the JSON generally conforms to the demonstration schema, but that demonstration schema only partially covers his requirements.

## What works

- The two multi-invoice PDFs yield the expected ten Edmunds/Mazda invoices and thirteen Kenshoo invoices, with one record per source invoice. No merged or missing invoice was identified in these two packets.
- The five statement/order/reminder files yield no invoice records. A list of open invoices on a statement was not mistaken for new payable invoices.
- Four credit notes are recognized as credits. The payment/sign contract still needs correction, as detailed below.
- The hidden Mitu invoice is found on page 5, and both Spectrum invoices are found after their cover pages.
- Apple retains all 33 numbered amount rows and the $7,969,319.39 total; 84.51 retains nine order lines totaling $48,117.16. These are useful multi-page successes.
- Spanish scanned invoices generally retain their core amounts and dates, and European decimal amounts are generally converted correctly. VML Belgium's seven priced rows reconcile to €2,960.00.
- All 29 clean outputs pass the saved schema's key/type/enum/date checks. Clean values match their citation-bearing counterparts. Invoice and citation page references fall within the source files. All 2,205 non-null scalar fields checked have at least one citation. **A citation establishes traceability, not semantic correctness.**

## Material findings

“Blocking” means this would block my approval for unattended payment using this output. “Major” means a field or representation materially impairs matching, accounting, or the stated demo. It does not mean the pipeline performed an actual payment.

### F01 — Blocking: account balance copied into thirteen invoice amounts due

**Document 17, pages 1–13 — Kenshoo / `42410598_invoices_multi-invoice single PDF`.** All thirteen records have `amount_due = 20172.26`. Each source page has its own invoice total and repeats the same customer “Balance Owed.” The thirteen invoice totals themselves sum to **$20,172.26**.

The first invoice, `26USIV03192`, has a total of **$180.31**, yet its output says **$20,172.26 due**. Summing the thirteen extracted amounts due produces **$262,239.38**, or **$242,067.12 more** than the sum of their invoice totals. This is a hypothetical consequence of consuming the field per invoice, not an observed payment.

**Stage:** semantic extraction/contract error. Parse preserves both the invoice total and the repeated customer balance. The first wrong `amount_due` has an Extract confidence of **0.932**, labeled high.

**Fix:** separate invoice balance from account balance, preserve scope/evidence, and reject unexplained invoice-level balances larger than the relevant invoice liability. Do not silently allocate an account balance across invoices. Validate whether invoice total is payable or whether a credit/payment adjustment requires another source.

### F02 — Blocking: payment-changing attachment is treated as ignorable content

**Document 19, pages 1–5 — `9-406 Notice…`, invoice `INV15677`, $182,500.00.** The output selects the invoice's account ending **8195** and Mitu remittance address from page 5. Pages 1–2 contain an assignment/direction-to-pay notice naming MEP Evergreen Fund and a different account ending **0456**. Both sets of instructions are present in Parse. The extracted invoice has no conflict flag, assignment record, alternate beneficiary, or attachment dependency.

This is not a misread bank number: it is correct transcription of only one part of the packet. The prompt says to ignore non-invoice pages, and the schema cannot express this conflict. The invoice account is cited with **0.973** Extract confidence, which does not resolve the conflicting instructions.

**Fix:** distinguish irrelevant pages from payment-relevant supporting documents. Extract the conflict and its provenance and require WPP's approved resolution process. Do not automatically substitute the notice's bank details either; this audit establishes conflicting document instructions, not which account is authorized for payment.

### F03 — Major: Google loses five financial rows, including a negative adjustment

**Document 14, pages 1, 3–4 — Google invoice `5647262328`.** Output includes twelve ad/invalid-activity rows totaling **€3,584.40**, but omits all five page-4 fee rows:

| Source row | Amount |
|---|---:|
| France operating costs | €3.46 |
| Turkey operating costs | €1.78 |
| Spain operating costs | €0.45 |
| Italy regulatory operating costs | €0.20 |
| UK DST adjustment | −€1.62 |
| **Missing net component** | **€4.27** |

The extracted total is correctly **€3,588.67**, but there is no field/row representing the €4.27 bridge. Parse has the five rows both in the page-1 overview and in the page-4 cost table. This is downstream omission, not missing OCR text.

The existing line-sum-to-subtotal instruction would **pass** here: the twelve lines equal the selected advertising subtotal. It would still miss the incomplete total decomposition. Retain all seventeen financial detail rows, or model five separate document charges/allowances, without double-counting their summary appearances. This failure directly affects the Google/Meta line-detail problem Tom highlighted for NL.

### F04 — Major: Google merges two different campaign descriptions

**Document 14, page 3, first two lines.** The €2,647.77 row is `BE_SEA_Solden_01/07/2026 created on 7/1/2026 11:00 AM`. The €1,061.77 row is `2384200845§AU§BE(FR)_SEA_Generic_Q2_Solden_01.07.2026`. Both extracted rows instead contain the same concatenation of both descriptions.

The parsed HTML separates these two rows correctly, and this same table appears in the extraction citation. Row-specific matching information is corrupted even though the quantities and amounts survive. Preserve each row's description and its own evidence. Separately, `order_number = 9507-8711-2177` is actually the labeled **billing ID**, not an order number; the actual PO is already correctly captured as `2384200845-002`.

### F05 — Major: service-fee percentage misclassified as tax

**Document 23, pages 2–3 — Criteo credit `B13US12604019949`.** Seven “Demand side fees” rows show **10.00% under Unit Price / Rate**. The output maps all seven to `line_items[].tax_rate = 10.0`, despite the document's explicit tax rate and tax amount being zero.

Parse and the extraction's source table retain the column meaning. This is semantic mapping, not failure to read “10.” One erroneous tax-rate citation has Extract confidence **0.988**, labeled high. Add a fee-rate/rate-basis representation and keep tax fields tied to actual tax evidence. The fourteen line amounts and $4,998.15 credited total themselves reconcile.

### F06 — Major: French supplier number mapped to order number

**Document 09, page 1 — Sophie Carton.** Source and Parse explicitly say `Numéro du fournisseur: 1023384`, alongside PO `2461106435`. Output sets `order_number = 1023384` and leaves `vendor_supplier_number = null`.

This is a clear field-assignment error. It matters because the France manifest uses **invoice number + year + supplier number** for duplicate lookup. Put `1023384` in the supplier field and do not retain it as the order number without independent evidence. The related source block is present in the citation, so this can be targeted at extraction instructions/examples.

### F07 — Major: media matching identifiers are present but not structured

**Documents 23, 27 and 28.** Criteo prints `CAA/CRT/75` in the reference, yet `cpe` is null. Both Spectrum invoices print **Client Code Z3C, Product Code SPECSN, Estimate 066**, but `cpe`, `booking_number`, and `product_or_brand` are null. Parse retains these labels and values. The Spectrum estimate is a particularly direct omission from a field explicitly defined to capture estimate numbers.

Agree the exact CPE composition rule with WPP: Spectrum also has EDI Product `REG`, so the audit should not invent which product code belongs in a composite CPE. Retain the separately labeled components and estimate with leading zeros. Do not treat a long description containing a code as equivalent to a populated matching field.

### F08 — Major: credit/sign semantics are internally inconsistent

**Document 11, Getty credit `5502412`, compared with documents 06, 21 and 23.** Getty has a positive header subtotal of **€308.75**, but negative line net **−€308.75**, quantity **−1**, and tax **−€64.84**. Dell, Future, and Criteo are represented as positive credit magnitudes. Thus the same downstream summation logic cannot handle all four credits consistently.

The source itself uses mixed signs, so this is chiefly a normalization-contract failure. A blanket “all amounts positive” instruction is also wrong for ordinary invoices containing real negative adjustments, such as Google. Preserve source signs, define a normalized signed or magnitude-based convention with explicit adjustment types, and keep payment direction separate. Criteo currently has both positive `credit_amount` and positive `amount_due` of $4,998.15; consumers must not interpret that as a new debit payable.

### F09 — Major schema gap: charges cannot be reconciled consistently

**Document 06, Dell credit `1200336754`, pages 1–2.** Printed subtotal magnitude is **€69,509.00**, separate environmental contribution **€166.00**, taxable base **€69,675.00**, tax **€13,935.00**, and total **€83,610.00**. The output captures the environmental contribution as a line, and all lines sum to €69,675.00, while `subtotal_amount` stays €69,509.00.

**The €166 was not lost.** The problem is that the schema has no explicit document-charge bridge, so its own line/subtotal instruction fails and `subtotal + tax` is €166 short. Model printed subtotal, additional charges, taxable base, and grand total distinctly; do not “fix” this by dropping the contribution or inventing a new source subtotal.

**Document 13, BeFrank.** The only nonzero charge is **€1.03 interest**, extracted as a line and total, but `subtotal_amount = 0.0`. There is no separate interest/charge field explaining the difference. The source also says the amount will be collected by direct debit within a week; the output has no payment-method/collection flag. The extracted vendor IBAN is not the payer IBAN and should not be labeled an OCR error.

### F10 — Moderate: explicit due date omitted

**Document 11, page 1 — Getty.** “Betalen voor 04-AUG-26” is present in the PDF and Parse; `due_date` is null. It should retain **2026-08-04** as the printed date. The credited balance due is zero, so this is lower payment risk than F01, but it is an avoidable omission from an existing field.

### F11 — Major for matching: campaign string truncated

**Document 19, page 5.** The output's `campaign_description` is only **`NFEP_The Campaign`**, losing most of the printed Odyssey campaign string and dates. The Parse table scrambles some reading order, but retains the additional tokens; Extract then returns a much shorter fragment. Its citation has low Extract confidence **0.078**. This is a combined layout/reading-order and extraction-completeness problem, distinct from the payment conflict in F02.

Do not automatically rewrite the campaign's printed `7/14/2025` start into 2026 merely because the service month is July 2026. Preserve raw text and flag conflicting context.

### F12 — Moderate taxonomy error: both Spectrum packets misclassified

**Documents 27–28, pages 1–6.** Each contains a promotional cover, a mostly blank mailing page, an invoice/remittance page, glossary, and invoice detail. The saved enum defines a packet with cover/non-invoice pages as `invoice_with_other_documents`, but both outputs say `invoice`. Their invoice numbers, July/August dates, discount, and **$23,999.37** totals are retained.

This is a document-type mismatch, not failure to find the invoice. A single start/end range also cannot represent noncontiguous invoice pages or separately identify relevant supporting pages.

### F13 — Tax flags need evidence semantics, not automatic tax decisions

**Document 21 — Future.** `reverse_charge = true` is based on conditional boilerplate: “Where applicable, this credit note is subject to reverse charge in the country of receipt.” Parse retains the qualification. A mention detector may return true under the current loose field definition, but that is not evidence that reverse charge actually applies to this transaction. Separate `reverse_charge_mentioned`, the quoted condition, and an applicability decision made by WPP's tax rules.

**Documents 09–10 — French artists.** The pipeline returns `artist_certificate` using Maison des Artistes references. Its own field description allows this association, but the invoices' membership references do not independently prove the exact certificate/Tax Code 2 condition intended by WPP. This is an SME/rule-validation gap, not a proven tax-code error. No positive car-leasing example or validated encaissement/debit decision suite is demonstrated here.

### F14 — Rate and payment information does not fit the output contract

**Future (21):** quantities and rates include CPM, package flat rate, and cost per unit, but the output lacks rate basis/unit fields. For example, **35,551 × $19 / 1,000 ≈ $675.47** is correct CPM arithmetic. A naive quantity × unit-price check would falsely reject it. Added-value rows also need a no-charge/allowance interpretation, not invented revenue.

**Apple (26):** 33 amounts and quantities are retained, but source Ad Model values such as CPT-KW/CPT-TT/CPT-ST/CPT-WB have no dedicated field. Numeric prefixes survive in description text; their interpretation as campaign IDs needs an agreed mapping rather than blind guessing. The separate payment reference **PR20676670**, beneficiary, and ACH-versus-wire routing distinction are not structured. Apple explicitly distinguishes a monthly-summary payment reference from invoice-number references for individual invoices.

**Point d'Orgue (08):** a line description reduced to “Services” omits the nearby Pantène/Alice placement context from the line itself, although some context is retained in header fields. Strengthen full-description handling without treating every contractual paragraph as a new billable line.

## What the Parse exports change about the diagnosis

The supplied parses contain the key evidence for the largest failures: Google's five fee rows, the separate first two Google ad rows, supplier label `1023384`, both payment accounts in the Mitu packet, Spectrum's estimate/product/client codes, and Criteo's fee-rate heading. **Replacing OCR alone would not fix these failures.**

Parse is not flawless. Google's invalid-activity descriptions spread across columns and mix reading order; Mitu's campaign string is reordered within a table; Apple's first region cell is empty and one page-3 region cell contains an extraneous character before `US`. These are observed layout/OCR defects in the supplied parses. They justify targeted parsing improvements, especially where downstream matching depends on intact descriptions. They do not explain the disappearance of Google's complete, readable fee table.

The appropriate sequence is to fix the field meanings and accounting model, improve extraction where parsed evidence is already correct, and then address the remaining Parse layout defects. Changing parsing settings indiscriminately would make it harder to tell what actually improved.

## Comparison with Tom's requested output

### US AP Digital field crosswalk

The manifest describes “15 fields” but enumerates sixteen entries including classification. All sixteen are considered below. Differing property names are not intrinsically wrong if an adapter is agreed; no such adapter is included in this export.

| Manifest field | Demonstration field | Assessment |
|---|---|---|
| Invoice Number | invoice_number | Represented; raw identifiers mostly retained. Sanitization rules are not separately implemented/versioned. |
| Invoice Amount | total_amount | Represented; must not substitute account balance/amount_due. |
| Invoice Date | invoice_date | ISO dates represented; no formal locale/ambiguity validation layer. |
| Tax Amount | tax_amount | Represented; header amounts often correct, but line fee/tax semantics fail in Criteo. |
| Vendor | vendor_name | Represented; vendor-master identity resolution not demonstrated. |
| Remittance | remittance_address, banking fields | Partial; attachment conflict, beneficiary and payment-method structure missing. |
| Email | vendor_email | Partial interpretation: “email on invoice” can also be billing/remittance/client email. Define roles. |
| Credit | credit_amount, invoice_type | Semantic mapping unresolved: US manifest says Credit drives not-an-invoice classification. |
| MOS | month_of_service | Represented; source service month or invoice-date fallback. Derived fallback needs provenance and agreed convention. |
| Client | client_name | Represented, not matched to WPP client master. |
| Insertion Order | insertion_order | Represented; PO vs IO aliases need WPP mapping, not inference from ID shape alone. |
| CPE | cpe | Field exists, but remains null where usable references/components are present. |
| Campaign ID | campaign_id | Represented; some identifiers remain only in descriptions. |
| Campaign Description | campaign_description | Represented but materially truncated/merged in examples above. |
| PDF Text | No clean-export field | Missing from deliverable. Parse content exists separately and should be linked/mapped. |
| Not An Invoice | inverse of is_invoice, document_type | Not directly equivalent for credits: demo includes credits as invoices; US flow treats Credit as a non-invoice routing signal. Requires market-specific mapping. |

### Other market and platform requirements

| Requirement | Current evidence | Judgment |
|---|---|---|
| France header/line/order/PO/vendor entity relationships | One nested JSON record, not Dataverse/Maconomy entity mapping | Useful extraction precursor; not the entity contract. Supplier-number defect affects a key lookup. |
| France IBAN check against vendor and duplicate lookup | IBAN text extracted; no master/API result supplied | Not demonstrated; cannot infer validity from transcription or checksum. |
| France tax codes/search rules | Four related flags | Partial signals only; no validated tax-code decisions or adequate positive test set. |
| UK client/media/campaign/product/supplier/description/booking matching | Fields exist; no UK matching execution or database | Not demonstrated. Missing estimates/product codes show why field presence is insufficient. |
| MENA totals/variance alert | Prompt says line net sums to subtotal | Does not implement manifest's invoice-total reconciliation/alert. Taxes, charges, discounts and credits require explicit treatment. |
| MENA Excel + PDF handoff to SharePoint/ITP | JSON exports only | Requested adapter/handoff not demonstrated. Do not invent a phase-1 IDP exception queue; manifest says none. |
| NL UBL 2.0 generation | JSON only | Not delivered. UBL 2.1 is described as inbound; EN16931 is explicitly not used. |
| NL Google/Meta up to 171 orders | One Google invoice with missing fees; no 171-order evidence | Core pain only partially addressed; scale and Meta still untested. |
| Canonical tenant/market/version/run/duplicate/audit fields | Export has filename/job link, nested invoice data | Partial metadata; not `idp_invoice`/`idp_invoiceline` integration or tenant/market overlay implementation. |
| One-shot schema on new formats | Saved baseline outputs | Has real first-pass defects. No held-out-vendor/generalization score. |
| Multiple multi-page invoices in one PDF | Multi-page single invoices and multiple single-page packets | Combination not established by these examples. |
| Invoice plus junk | Invoice discovery works; two taxonomy errors and a payment-relevant notice discarded | Partially demonstrated; “junk” needs a safer document-role definition. |
| ZIP ingestion | Local ZIP unpacked and PDF results | Does not establish an automated/native ZIP ingestion path. |
| Correction/training loop | No correction/re-execution/versioned regression evidence in reviewed artifacts | Not demonstrated. Prompt changes, correction memory, and model retraining must be distinguished. |
| Languages | English/French/Spanish/Dutch invoice material, plus a Turkish invoice in the FR folder | Does not establish requested Arabic, German, Japanese, Vietnamese, Thai, Malay/Bahasa or Korean performance. Multilingual T&Cs are not invoice-extraction tests. |
| Four-way matching and one-click payment | Extracted fields only | Not established; no match result, payment decision, or business validation evidence. |

The 90% accuracy/confidence figure in the manifest belongs to an existing US NMS workflow. It is not a customer-approved acceptance threshold for this Reducto run.

## Schema and pipeline changes needed before calling this complete

1. **Define a versioned output contract.** Keep raw source fields separate from normalized values. Specify invoice versus account balance, charges/allowances, tax bases, credit direction, payment status, rate basis, and the roles of vendor/buyer/payee. Add typed reference arrays or separate identifiers so billing ID, PO, supplier number, campaign, and estimate cannot be silently interchanged.
2. **Retain supporting document roles.** Model invoice pages, bank/RIB attachments, assignment notices, and irrelevant pages separately. Add conflict evidence rather than silently choosing one payment instruction.
3. **Correct the observed extraction failures.** Use the exact Google, Kenshoo, Criteo, Sophie, Getty, Mitu and Spectrum examples as regressions. Preserve negative adjustments, leading zeros, full descriptions, and distinct line boundaries.
4. **Implement deterministic checks outside the prompt.** Conditional required fields; reconciliation of lines/charges/discounts/tax/credits; account-versus-invoice balance scope; page/document grouping; and typed payment details. Reconciliation should produce an explicit status and evidence, using each market's policy. A prompt promising a sum is not a validator.
5. **Map the output to each actual consumer.** Agree US credit/not-invoice behavior and PDF-text linkage, France supplier/order/tax mappings, NL UBL, and MENA delivery format. WPP may own these adapters; the evaluation still needs to name the boundary.
6. **Prove corrections on held-out material.** Freeze this baseline, apply fixes in a new version, rerun the corpus, and then use unseen vendors/languages and mixed multi-page packets. Measure critical-field exact match, line/charge recall, false invoice positives, and complete-invoice pass rate against SME labels. Show one correction carried through to a later run without claiming model retraining unless that actually happened.

All four top-level and all fifty invoice-level fields in the saved demonstration schema are optional. That is permissive for extraction but insufficient as an acceptance contract: a syntactically valid record could lack a payment-critical field. Add conditional completeness checks instead of globally requiring fields that legitimately do not occur.

Do not repair source inconsistencies by guessing. Iberian's printed “60 días” conflicts with its December 17 to March 17 due-date span; the output preserves both. Telefónica's tax is printed with more than two decimal places and rounds into the total. Dell's environmental amount is already captured. Future's CPM arithmetic is valid. Those require normalization rules or source-conflict handling, not accusations of missing OCR.

## File-by-file disposition

“No material defect found in reviewed core fields” is not certification of every optional field or downstream market integration. IDs below match `inventory.json`, `source-text/`, `parse-text/`, and rendered page filenames.

| ID | Source shorthand | Records | Assessment |
|---|---|---:|---|
| 01 | Hogarth ES | 1 | Core invoice/PO, €405.35 total and one line retained; no material defect found in reviewed core fields. |
| 02 | Iberian Media | 1 | €418.66 total/two lines and invoice pages retained; source payment-term/date conflict needs flagging. |
| 03 | ISS ES | 1 | €87.60 total and November service context retained; no material defect found in reviewed core fields. |
| 04 | Malt | 1 | Two lines, €762.30 total and due date retained; normalize MOS casing if required by consumer. |
| 05 | Telefónica | 1 | €130.20 total and two lines retained; explicit rounding rule needed for printed tax precision. |
| 06 | Dell credit | 1 | €83,610.00 credit retained; environmental contribution/accounting representation issue F09. |
| 07 | VMLYR Turkish invoice | 1 | €9,200.00 and PO retained; correct EUR selection despite TRY equivalents. Folder is not evidence of French language. MOS fallback is derived, not observed service period. |
| 08 | Point d'Orgue | 1 | €6,600.00 total retained; line description loses placement context; tax/artist applicability needs SME definition. |
| 09 | Sophie Carton + RIB | 1 | €3,684.00/five lines and attached IBAN retained; supplier number misrouted, F06. |
| 10 | Marie Gibault | 1 | €1,860.00/2.5 days and PO retained; certificate flag not an independently validated tax decision. |
| 11 | Getty credit | 1 | €373.59 credit/zero balance retained; inconsistent signs and omitted printed due date, F08/F10. |
| 12 | Securitas | 1 | €843.19, PO, service period and detailed charge retained; no material defect found in reviewed core fields. |
| 13 | BeFrank | 1 | €1.03 total retained; subtotal/interest and direct-debit semantics incomplete, F09. |
| 14 | Google NL | 1 | Major omissions/row mapping errors, F03/F04; correct grand total hides missing financial detail. |
| 15 | VML Belgium | 1 | Seven priced rows and €2,960.00 total reconcile; reverse-charge wording retained. Minor buyer-address transcription: source Amsteldijk vs output Amsterdijk. |
| 16 | Edmunds/Mazda packet | 10 | Ten distinct invoices/amounts retained. Seven replacement references are populated in a field documented only for credits; broaden to a typed replaced-invoice relation. |
| 17 | Kenshoo packet | 13 | Correct separation and totals; repeated account balance makes every amount_due unsafe, F01. |
| 18 | 84.51 | 1 | All nine order lines and $48,117.16 total retained. Printed truncated descriptions should not be guessed/expanded. |
| 19 | Mitu assignment packet | 1 | Correct page-5 discovery; blocking remittance conflict and campaign truncation, F02/F11. |
| 20 | Dynata AR statement | 0 | Correctly rejected as new invoice; listed open items are statement contents. |
| 21 | Future credit | 1 | Twelve rows/$152,332.17 credit retained; conditional reverse charge and missing rate basis, F13/F14. |
| 22 | FETV cash statement | 0 | Correctly rejected as invoice. |
| 23 | Criteo credit | 1 | Fourteen amounts/$4,998.15 retained; seven fee rates mapped as tax, CPE missing, positive amount_due on credit, F05/F07/F08. |
| 24 | Axios insertion order | 0 | Correctly rejected as invoice, including schedules and terms. |
| 25 | Digital Turbine final notice | 0 | Correctly rejected as new invoice. “statement_of_account” is acceptable within this taxonomy for the overdue-item reminder. |
| 26 | Apple | 1 | All 33 numbered amount rows/$7,969,319.39 retained; ad model and payment-reference/routing structure missing, F14. |
| 27 | Spectrum August | 1 | $23,999.37 and commission retained; matching identifiers and mixed-document class fail, F07/F12. |
| 28 | Spectrum July | 1 | Same gaps as 27; distinct invoice/date, not a duplicate of August. |
| 29 | Zubi/Mobile Fuse order | 0 | Correctly rejected as invoice across order, schedules, terms, signatures. |

## Practical readout to Tom

“The baseline successfully finds and separates the invoice records in the supplied packet and handles several complex multi-page tables. Our review found failures in account-balance interpretation, supporting payment documents, some line/fee extraction, and media-reference mapping. We are correcting those and defining market-specific validation/output mapping before describing the result as ready for matching or payment. The broader language coverage, correction loop, and output adapters still need to be demonstrated.”

That is a defensible account of this run. “All 29 processed successfully, so the schema is covered” is not.

## Source and output index

| ID | PDF | Extracted values | Supplied Parse | Extract job |
|---|---|---|---|---|
| 01 | [Hogarth Worldwide Production Services_01.pdf](</Users/vinniesfolder/Documents/Customers and Prospects/WPP/wpp-idp-invoiceexamples-260920/FR_NL_ES_Invoices (1)/ES Invoices/Hogarth Worldwide Production Services_01.pdf>) | [JSON](</Users/vinniesfolder/Documents/Customers and Prospects/WPP/wpp_idp_extract_results/values/Hogarth Worldwide Production Services_01.json>) | [JSON](</Users/vinniesfolder/Documents/Customers and Prospects/WPP/audit-2026-09-28/parse-results/Hogarth Worldwide Production Services_01.json>) | [Studio](https://studio.reducto.ai/job/2ad9ac8a-31c0-4b2a-9fc3-1c9376fca6c2) |
| 02 | [Iberian Media Productions_01.pdf](</Users/vinniesfolder/Documents/Customers and Prospects/WPP/wpp-idp-invoiceexamples-260920/FR_NL_ES_Invoices (1)/ES Invoices/Iberian Media Productions_01.pdf>) | [JSON](</Users/vinniesfolder/Documents/Customers and Prospects/WPP/wpp_idp_extract_results/values/Iberian Media Productions_01.json>) | [JSON](</Users/vinniesfolder/Documents/Customers and Prospects/WPP/audit-2026-09-28/parse-results/Iberian Media Productions_01.json>) | [Studio](https://studio.reducto.ai/job/055c4e79-493b-4b9d-8bc2-0b1f5d6f4648) |
| 03 | [Iss Facility Services Sa_02.pdf](</Users/vinniesfolder/Documents/Customers and Prospects/WPP/wpp-idp-invoiceexamples-260920/FR_NL_ES_Invoices (1)/ES Invoices/Iss Facility Services Sa_02.pdf>) | [JSON](</Users/vinniesfolder/Documents/Customers and Prospects/WPP/wpp_idp_extract_results/values/Iss Facility Services Sa_02.json>) | [JSON](</Users/vinniesfolder/Documents/Customers and Prospects/WPP/audit-2026-09-28/parse-results/Iss Facility Services Sa_02.json>) | [Studio](https://studio.reducto.ai/job/6ee9345c-9686-4449-8ce9-1ef0234e2a15) |
| 04 | [Malt_01.pdf](</Users/vinniesfolder/Documents/Customers and Prospects/WPP/wpp-idp-invoiceexamples-260920/FR_NL_ES_Invoices (1)/ES Invoices/Malt_01.pdf>) | [JSON](</Users/vinniesfolder/Documents/Customers and Prospects/WPP/wpp_idp_extract_results/values/Malt_01.json>) | [JSON](</Users/vinniesfolder/Documents/Customers and Prospects/WPP/audit-2026-09-28/parse-results/Malt_01.json>) | [Studio](https://studio.reducto.ai/job/91c91b65-205e-446f-a780-6cc2d4d029de) |
| 05 | [Telefonica_02.pdf](</Users/vinniesfolder/Documents/Customers and Prospects/WPP/wpp-idp-invoiceexamples-260920/FR_NL_ES_Invoices (1)/ES Invoices/Telefonica_02.pdf>) | [JSON](</Users/vinniesfolder/Documents/Customers and Prospects/WPP/wpp_idp_extract_results/values/Telefonica_02.json>) | [JSON](</Users/vinniesfolder/Documents/Customers and Prospects/WPP/audit-2026-09-28/parse-results/Telefonica_02.json>) | [Studio](https://studio.reducto.ai/job/d2ea2b0f-8b48-4f31-b9b9-e0dd06ff62b9) |
| 06 | [1200336754.pdf](</Users/vinniesfolder/Documents/Customers and Prospects/WPP/wpp-idp-invoiceexamples-260920/FR_NL_ES_Invoices (1)/FR Invoices/1200336754.pdf>) | [JSON](</Users/vinniesfolder/Documents/Customers and Prospects/WPP/wpp_idp_extract_results/values/1200336754.json>) | [JSON](</Users/vinniesfolder/Documents/Customers and Prospects/WPP/audit-2026-09-28/parse-results/1200336754.json>) | [Studio](https://studio.reducto.ai/job/78c852b6-88b4-482d-9488-1faaacaa0b4c) |
| 07 | [AYR2026000000019WPPPartnerAgencyIncentiveBonusPO24611064189200EURO.pdf](</Users/vinniesfolder/Documents/Customers and Prospects/WPP/wpp-idp-invoiceexamples-260920/FR_NL_ES_Invoices (1)/FR Invoices/AYR2026000000019WPPPartnerAgencyIncentiveBonusPO24611064189200EURO.pdf>) | [JSON](</Users/vinniesfolder/Documents/Customers and Prospects/WPP/wpp_idp_extract_results/values/AYR2026000000019WPPPartnerAgencyIncentiveBonusPO24611064189200EURO.json>) | [JSON](</Users/vinniesfolder/Documents/Customers and Prospects/WPP/audit-2026-09-28/parse-results/AYR2026000000019WPPPartnerAgencyIncentiveBonusPO24611064189200EURO.json>) | [Studio](https://studio.reducto.ai/job/6479859b-a57b-447a-9fd6-93c9822ed09f) |
| 08 | [F267647.pdf](</Users/vinniesfolder/Documents/Customers and Prospects/WPP/wpp-idp-invoiceexamples-260920/FR_NL_ES_Invoices (1)/FR Invoices/F267647.pdf>) | [JSON](</Users/vinniesfolder/Documents/Customers and Prospects/WPP/wpp_idp_extract_results/values/F267647.json>) | [JSON](</Users/vinniesfolder/Documents/Customers and Prospects/WPP/audit-2026-09-28/parse-results/F267647.json>) | [Studio](https://studio.reducto.ai/job/e582161b-3b34-447b-adcd-6c1604d57a42) |
| 09 | [Facture2026029PO…BIOGENSKYCLARYSComplementaire--75e9096b0a98492c8930b1b120df267b.pdf](</Users/vinniesfolder/Documents/Customers and Prospects/WPP/wpp-idp-invoiceexamples-260920/FR_NL_ES_Invoices (1)/FR Invoices/Facture2026029PO…BIOGENSKYCLARYSComplementaire--75e9096b0a98492c8930b1b120df267b.pdf>) | [JSON](</Users/vinniesfolder/Documents/Customers and Prospects/WPP/wpp_idp_extract_results/values/Facture2026029PO…BIOGENSKYCLARYSComplementaire--75e9096b0a98492c8930b1b120df267b.json>) | [JSON](</Users/vinniesfolder/Documents/Customers and Prospects/WPP/audit-2026-09-28/parse-results/Facture2026029PO…BIOGENSKYCLARYSComplementaire--75e9096b0a98492c8930b1b120df267b.json>) | [Studio](https://studio.reducto.ai/job/3d61e187-324d-4651-af8d-7a52abe5c0da) |
| 10 | [FactureF26•030OGILVYPARISPO2455104160Butagaz--6048cddd03b34bacb3ba980fb58e874d.pdf](</Users/vinniesfolder/Documents/Customers and Prospects/WPP/wpp-idp-invoiceexamples-260920/FR_NL_ES_Invoices (1)/FR Invoices/FactureF26•030OGILVYPARISPO2455104160Butagaz--6048cddd03b34bacb3ba980fb58e874d.pdf>) | [JSON](</Users/vinniesfolder/Documents/Customers and Prospects/WPP/wpp_idp_extract_results/values/FactureF26•030OGILVYPARISPO2455104160Butagaz--6048cddd03b34bacb3ba980fb58e874d.json>) | [JSON](</Users/vinniesfolder/Documents/Customers and Prospects/WPP/audit-2026-09-28/parse-results/FactureF26•030OGILVYPARISPO2455104160Butagaz--6048cddd03b34bacb3ba980fb58e874d.json>) | [Studio](https://studio.reducto.ai/job/41772174-423c-4b21-87f2-93b9b82c7654) |
| 11 | [N23752600458.pdf](</Users/vinniesfolder/Documents/Customers and Prospects/WPP/wpp-idp-invoiceexamples-260920/FR_NL_ES_Invoices (1)/NL Invoices/N23752600458.pdf>) | [JSON](</Users/vinniesfolder/Documents/Customers and Prospects/WPP/wpp_idp_extract_results/values/N23752600458.json>) | [JSON](</Users/vinniesfolder/Documents/Customers and Prospects/WPP/audit-2026-09-28/parse-results/N23752600458.json>) | [Studio](https://studio.reducto.ai/job/e766cf4e-eb6d-4a5a-974e-51a0b6d923e5) |
| 12 | [N23752600469.pdf](</Users/vinniesfolder/Documents/Customers and Prospects/WPP/wpp-idp-invoiceexamples-260920/FR_NL_ES_Invoices (1)/NL Invoices/N23752600469.pdf>) | [JSON](</Users/vinniesfolder/Documents/Customers and Prospects/WPP/wpp_idp_extract_results/values/N23752600469.json>) | [JSON](</Users/vinniesfolder/Documents/Customers and Prospects/WPP/audit-2026-09-28/parse-results/N23752600469.json>) | [Studio](https://studio.reducto.ai/job/86f185f7-7447-4660-b7bd-d402345ea382) |
| 13 | [N23792600020.pdf](</Users/vinniesfolder/Documents/Customers and Prospects/WPP/wpp-idp-invoiceexamples-260920/FR_NL_ES_Invoices (1)/NL Invoices/N23792600020.pdf>) | [JSON](</Users/vinniesfolder/Documents/Customers and Prospects/WPP/wpp_idp_extract_results/values/N23792600020.json>) | [JSON](</Users/vinniesfolder/Documents/Customers and Prospects/WPP/audit-2026-09-28/parse-results/N23792600020.json>) | [Studio](https://studio.reducto.ai/job/14c17367-9161-4ede-a2be-d1dcf6e7e1cd) |
| 14 | [N23842600333.pdf](</Users/vinniesfolder/Documents/Customers and Prospects/WPP/wpp-idp-invoiceexamples-260920/FR_NL_ES_Invoices (1)/NL Invoices/N23842600333.pdf>) | [JSON](</Users/vinniesfolder/Documents/Customers and Prospects/WPP/wpp_idp_extract_results/values/N23842600333.json>) | [JSON](</Users/vinniesfolder/Documents/Customers and Prospects/WPP/audit-2026-09-28/parse-results/N23842600333.json>) | [Studio](https://studio.reducto.ai/job/b7ed825d-ca7c-4c58-9af5-3d90b71679af) |
| 15 | [Y23842600147.pdf](</Users/vinniesfolder/Documents/Customers and Prospects/WPP/wpp-idp-invoiceexamples-260920/FR_NL_ES_Invoices (1)/NL Invoices/Y23842600147.pdf>) | [JSON](</Users/vinniesfolder/Documents/Customers and Prospects/WPP/wpp_idp_extract_results/values/Y23842600147.json>) | [JSON](</Users/vinniesfolder/Documents/Customers and Prospects/WPP/audit-2026-09-28/parse-results/Y23842600147.json>) | [Studio](https://studio.reducto.ai/job/e89a3ea7-4d4f-4866-832a-4eb96c0a6c04) |
| 16 | [02 26 Mazda_multi-invoice single PDF.pdf](</Users/vinniesfolder/Documents/Customers and Prospects/WPP/wpp-idp-invoiceexamples-260920/Invoices PDF Samples/02 26 Mazda_multi-invoice single PDF.pdf>) | [JSON](</Users/vinniesfolder/Documents/Customers and Prospects/WPP/wpp_idp_extract_results/values/02 26 Mazda_multi-invoice single PDF.json>) | [JSON](</Users/vinniesfolder/Documents/Customers and Prospects/WPP/audit-2026-09-28/parse-results/02 26 Mazda_multi-invoice single PDF.json>) | [Studio](https://studio.reducto.ai/job/3a62aaa6-d84b-45b3-a7c0-e9befb3c243c) |
| 17 | [42410598_invoices_multi-invoice single PDF.pdf](</Users/vinniesfolder/Documents/Customers and Prospects/WPP/wpp-idp-invoiceexamples-260920/Invoices PDF Samples/42410598_invoices_multi-invoice single PDF.pdf>) | [JSON](</Users/vinniesfolder/Documents/Customers and Prospects/WPP/wpp_idp_extract_results/values/42410598_invoices_multi-invoice single PDF.json>) | [JSON](</Users/vinniesfolder/Documents/Customers and Prospects/WPP/audit-2026-09-28/parse-results/42410598_invoices_multi-invoice single PDF.json>) | [Studio](https://studio.reducto.ai/job/191875c2-bbd7-434e-86fb-e53e44c62e8f) |
| 18 | [8451InvoiceINVP0000278733_MultipageInvoice.pdf](</Users/vinniesfolder/Documents/Customers and Prospects/WPP/wpp-idp-invoiceexamples-260920/Invoices PDF Samples/8451InvoiceINVP0000278733_MultipageInvoice.pdf>) | [JSON](</Users/vinniesfolder/Documents/Customers and Prospects/WPP/wpp_idp_extract_results/values/8451InvoiceINVP0000278733_MultipageInvoice.json>) | [JSON](</Users/vinniesfolder/Documents/Customers and Prospects/WPP/audit-2026-09-28/parse-results/8451InvoiceINVP0000278733_MultipageInvoice.json>) | [Studio](https://studio.reducto.ai/job/f68203ac-d919-4154-a3ed-cbbe495d502a) |
| 19 | [9-406 Notice_Invoice hidden in the pdf amongst other junk.pdf](</Users/vinniesfolder/Documents/Customers and Prospects/WPP/wpp-idp-invoiceexamples-260920/Invoices PDF Samples/9-406 Notice_Invoice hidden in the pdf amongst other junk.pdf>) | [JSON](</Users/vinniesfolder/Documents/Customers and Prospects/WPP/wpp_idp_extract_results/values/9-406 Notice_Invoice hidden in the pdf amongst other junk.json>) | [JSON](</Users/vinniesfolder/Documents/Customers and Prospects/WPP/audit-2026-09-28/parse-results/9-406 Notice_Invoice hidden in the pdf amongst other junk.json>) | [Studio](https://studio.reducto.ai/job/f0f15724-b2ad-4f2e-ac31-0151cb70abdc) |
| 20 | [Account AR Statement-_Not_An_InvocieSample.pdf](</Users/vinniesfolder/Documents/Customers and Prospects/WPP/wpp-idp-invoiceexamples-260920/Invoices PDF Samples/Account AR Statement-_Not_An_InvocieSample.pdf>) | [JSON](</Users/vinniesfolder/Documents/Customers and Prospects/WPP/wpp_idp_extract_results/values/Account AR Statement-_Not_An_InvocieSample.json>) | [JSON](</Users/vinniesfolder/Documents/Customers and Prospects/WPP/audit-2026-09-28/parse-results/Account AR Statement-_Not_An_InvocieSample.json>) | [Studio](https://studio.reducto.ai/job/97f1c770-9bcb-4846-842c-e61723e4e090) |
| 21 | [Credit Note_CR-FUS007422_Credit NoteSample.pdf](</Users/vinniesfolder/Documents/Customers and Prospects/WPP/wpp-idp-invoiceexamples-260920/Invoices PDF Samples/Credit Note_CR-FUS007422_Credit NoteSample.pdf>) | [JSON](</Users/vinniesfolder/Documents/Customers and Prospects/WPP/wpp_idp_extract_results/values/Credit Note_CR-FUS007422_Credit NoteSample.json>) | [JSON](</Users/vinniesfolder/Documents/Customers and Prospects/WPP/audit-2026-09-28/parse-results/Credit Note_CR-FUS007422_Credit NoteSample.json>) | [Studio](https://studio.reducto.ai/job/cedfd1bb-dff2-42fb-8ae0-b958f78ad574) |
| 22 | [FETVMediacom__Not_An_InvocieSample.pdf](</Users/vinniesfolder/Documents/Customers and Prospects/WPP/wpp-idp-invoiceexamples-260920/Invoices PDF Samples/FETVMediacom__Not_An_InvocieSample.pdf>) | [JSON](</Users/vinniesfolder/Documents/Customers and Prospects/WPP/wpp_idp_extract_results/values/FETVMediacom__Not_An_InvocieSample.json>) | [JSON](</Users/vinniesfolder/Documents/Customers and Prospects/WPP/audit-2026-09-28/parse-results/FETVMediacom__Not_An_InvocieSample.json>) | [Studio](https://studio.reducto.ai/job/cd1532b7-6cfa-4744-b19d-302766f88b92) |
| 23 | [Inv_B13US12604019949_Creadit_Memo.pdf](</Users/vinniesfolder/Documents/Customers and Prospects/WPP/wpp-idp-invoiceexamples-260920/Invoices PDF Samples/Inv_B13US12604019949_Creadit_Memo.pdf>) | [JSON](</Users/vinniesfolder/Documents/Customers and Prospects/WPP/wpp_idp_extract_results/values/Inv_B13US12604019949_Creadit_Memo.json>) | [JSON](</Users/vinniesfolder/Documents/Customers and Prospects/WPP/audit-2026-09-28/parse-results/Inv_B13US12604019949_Creadit_Memo.json>) | [Studio](https://studio.reducto.ai/job/f59c0ba1-dfa8-4cef-93bb-1420241da820) |
| 24 | [O-D2G5H15-R1_Not_An_InvocieSample.pdf](</Users/vinniesfolder/Documents/Customers and Prospects/WPP/wpp-idp-invoiceexamples-260920/Invoices PDF Samples/O-D2G5H15-R1_Not_An_InvocieSample.pdf>) | [JSON](</Users/vinniesfolder/Documents/Customers and Prospects/WPP/wpp_idp_extract_results/values/O-D2G5H15-R1_Not_An_InvocieSample.json>) | [JSON](</Users/vinniesfolder/Documents/Customers and Prospects/WPP/audit-2026-09-28/parse-results/O-D2G5H15-R1_Not_An_InvocieSample.json>) | [Studio](https://studio.reducto.ai/job/a973d7e5-964c-4a75-9327-2407909b30e2) |
| 25 | [Output_218343_Not_An_InvocieSample.pdf](</Users/vinniesfolder/Documents/Customers and Prospects/WPP/wpp-idp-invoiceexamples-260920/Invoices PDF Samples/Output_218343_Not_An_InvocieSample.pdf>) | [JSON](</Users/vinniesfolder/Documents/Customers and Prospects/WPP/wpp_idp_extract_results/values/Output_218343_Not_An_InvocieSample.json>) | [JSON](</Users/vinniesfolder/Documents/Customers and Prospects/WPP/audit-2026-09-28/parse-results/Output_218343_Not_An_InvocieSample.json>) | [Studio](https://studio.reducto.ai/job/05dc3f30-7700-4c68-844e-779a68fad6a2) |
| 26 | [Q201144444_MultipageInvoice.pdf](</Users/vinniesfolder/Documents/Customers and Prospects/WPP/wpp-idp-invoiceexamples-260920/Invoices PDF Samples/Q201144444_MultipageInvoice.pdf>) | [JSON](</Users/vinniesfolder/Documents/Customers and Prospects/WPP/wpp_idp_extract_results/values/Q201144444_MultipageInvoice.json>) | [JSON](</Users/vinniesfolder/Documents/Customers and Prospects/WPP/audit-2026-09-28/parse-results/Q201144444_MultipageInvoice.json>) | [Studio](https://studio.reducto.ai/job/065b0872-e331-4137-a390-9c1ced623a2c) |
| 27 | [Z3C REG_Invoice hidden in the pdf amongst other junk (2).pdf](</Users/vinniesfolder/Documents/Customers and Prospects/WPP/wpp-idp-invoiceexamples-260920/Invoices PDF Samples/Z3C REG_Invoice hidden in the pdf amongst other junk (2).pdf>) | [JSON](</Users/vinniesfolder/Documents/Customers and Prospects/WPP/wpp_idp_extract_results/values/Z3C REG_Invoice hidden in the pdf amongst other junk (2).json>) | [JSON](</Users/vinniesfolder/Documents/Customers and Prospects/WPP/audit-2026-09-28/parse-results/Z3C REG_Invoice hidden in the pdf amongst other junk (2).json>) | [Studio](https://studio.reducto.ai/job/b582b578-bda2-4cfe-8bff-0d1118896fae) |
| 28 | [Z3C REG_Invoice hidden in the pdf amongst other junk.pdf](</Users/vinniesfolder/Documents/Customers and Prospects/WPP/wpp-idp-invoiceexamples-260920/Invoices PDF Samples/Z3C REG_Invoice hidden in the pdf amongst other junk.pdf>) | [JSON](</Users/vinniesfolder/Documents/Customers and Prospects/WPP/wpp_idp_extract_results/values/Z3C REG_Invoice hidden in the pdf amongst other junk.json>) | [JSON](</Users/vinniesfolder/Documents/Customers and Prospects/WPP/audit-2026-09-28/parse-results/Z3C REG_Invoice hidden in the pdf amongst other junk.json>) | [Studio](https://studio.reducto.ai/job/ecdaad16-d171-45f3-afb3-83e292db6eb8) |
| 29 | [Zubi_RIO -Not_An_InvocieSample.pdf](</Users/vinniesfolder/Documents/Customers and Prospects/WPP/wpp-idp-invoiceexamples-260920/Invoices PDF Samples/Zubi_RIO -Not_An_InvocieSample.pdf>) | [JSON](</Users/vinniesfolder/Documents/Customers and Prospects/WPP/wpp_idp_extract_results/values/Zubi_RIO -Not_An_InvocieSample.json>) | [JSON](</Users/vinniesfolder/Documents/Customers and Prospects/WPP/audit-2026-09-28/parse-results/Zubi_RIO -Not_An_InvocieSample.json>) | [Studio](https://studio.reducto.ai/job/9a693a20-febb-4a3f-99a5-e20bb08a1e18) |
