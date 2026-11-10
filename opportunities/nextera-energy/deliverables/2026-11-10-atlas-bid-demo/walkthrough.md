# Plain-English walkthrough

The workflow reads four public procurement documents, builds one comparison of two supplier offers, highlights questions, and waits for a person to approve the comparison. Processing has completed; the current package is awaiting an unassigned reviewer.

The documents concern City of Washington, North Carolina's 2018 Slatestone Substation regulator purchase. They are examples for a proposed NextEra use case, not NextEra bids.

1. **Identify each document.** A buyer memo connects the offers; a requisition describes requested equipment; TMS and Eaton each supply a real quotation. Documents are labeled buyer records, supplier proposals, amendments or other. No amendment is present in this packet.
2. **Read facts into consistent fields.** Buyer records supply project references, quantities, ratings and control requirements. Offers supply supplier/quote/version, equipment descriptions, quantities, pricing units, unit prices, extensions, tax, included/excluded scope, delivery, payment, warranty and qualifications. Missing information stays missing, with source references retained.
3. **Put related documents together.** Four document rows become one package row. Supplier/version lists preserve both offers separately. This avoids confusing the quotations with unrelated construction lots.
4. **Check arithmetic and completeness.** Formulas check quantity times unit price; both printed extensions match. Complete delivered totals remain unresolved where tax, freight or other components are not stated. Missing values do not become zero.
5. **Compare meaning and draft questions.** A separate reasoning step compares each supplier to the limited buyer baseline. It flags uncertain package contents, control models, voltage configuration, missing terms and competing freight clauses. These are proposed findings for review, not certified technical equivalence or legal conclusions.
6. **Review, then export.** A procurement reviewer checks sources and resolves issues with engineering or the supplier. Approving the comparison enables the next step; holding stops it. This is not approval of a winning supplier. Google Sheets still needs a destination configured. The saved CSV is explicitly unreviewed.

## What to inspect in Atlas

Start with the four source documents and their extracted fields. Then open the **Procurement Package** table. Expect one row for the whole purchase. Expand **Requirements comparison**, **Exceptions**, **Supplier clarification list**, and **Line arithmetic checks**. The lists inside the row are deliberate; they are not separate document uploads or independent tasks.

The key actual findings are: TMS has stated tax/total but lacks several commercial terms; Eaton has detailed scope and conditional ex-factory lead time, but incomplete tax/grand-total information and freight clauses requiring clarification; equipment/package equivalence requires engineering confirmation.

## What a useful final output contains

A supplier-by-requirement comparison with original offer values, included/excluded scope, normalized comparison labels, source links, open issues and internal clarification questions. A reviewer can see what each price buys and which facts still prevent a complete comparison. It does not automatically name a winner or claim time savings.

## Review needed in this actual draft

Eaton original packet page119 was read as149 and propagated into generated source links. The specific13-week lead-time term is on121 while generated references also point to123. Correct these against the originals before sharing a reviewed result. A completed run is a draft ready for validation, not evidence every field or citation is correct.

See README.md for links to the live workflow, selected source register, exact configuration and actual unreviewed JSON/CSV outputs.
