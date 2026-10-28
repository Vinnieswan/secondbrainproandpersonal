# H&R Block demo brief (for Adit)

## What the workflow does

It is a multi-document draft-return assembler built for the assisted / tax-pro flow, and it maps directly to the dream state Bob described on the June call: a client uploads all their documents at once, and the tax pro gets back a draft return to review instead of keying in data.

The pipeline runs in these stages:

1. **Intake.** A taxpayer's full set of documents is uploaded together (W-2, 1099-R, 1099-INT, 1098 mortgage, and a consolidated brokerage 1099).
2. **Classify.** Each document is categorized into its form type.
3. **Extract.** A type-specific extractor pulls the relevant fields from each form, with citations back to the source. The consolidated brokerage statement is split into its underlying 1099-DIV, 1099-INT, and 1099-B pieces, including short-term vs long-term lots. The taxpayer's SSN (last four digits) is used as the join key, so masked and unmasked versions still tie to one person.
4. **Aggregate.** All of a taxpayer's documents are grouped into a single case.
5. **Reconcile.** Deterministic checks run across the documents: name consistency, SSN presence, and whether any brokerage lots are missing cost basis.
6. **Compute the 1040.** A chain of formula steps builds the full draft return: income lines, AGI, standard vs itemized deduction, taxable income, and tax using the Qualified Dividends and Capital Gain worksheet, so long-term gains and qualified dividends get preferential 0/15/20 rates while short-term gains are taxed as ordinary income. It then applies the foreign tax credit, totals the tax, and computes the refund or balance owed.
7. **Triage.** Cases with a reconciliation flag or a low-confidence field route to a tax-pro review queue. Clean cases can clear automatically.
8. **Fill and deliver.** A form-fill step writes the computed values onto a Form 1040, and egress webhooks can push the result to downstream systems.

The point to land: this is the stateful, multi-document layer on top of their current single-document extraction. It slots against their existing Azure setup for the individual documents and adds the reasoning across documents that they have not built yet.

## What Adit should present tomorrow

Run it on the mock filer, Michael Smith. Suggested flow:

1. **Frame it.** "This is the dream state you described in June: all the documents in, a draft return out, the tax pro reviews and consults instead of doing data entry."
2. **Show the inputs.** Briefly show Michael's documents, including the deliberately messy scanned brokerage statement, to set up the real-world intake point.
3. **Classify and extract.** Show each document typed correctly and its fields pulled, with citations. Call out the messy composite brokerage 1099 being split into its 1099 pieces, since that is the long-tail case Bob flagged as hard.
4. **Reconcile.** Show the single taxpayer case and the flags firing: the name mismatch (the 1098 reads "Michael A. Smith") and the missing cost basis on noncovered lots.
5. **Show the computed 1040.** Total income about 154,615, proper preferential tax treatment, tax about 21,218, balance owed about 4,139. Emphasize that this is deterministic tax logic, not a guess, and every figure traces to a source document.
6. **Show the payoff.** Open the pre-filled Form 1040 (page 1 the return, page 2 a reviewer sheet with per-line provenance and the flags). This is the deliverable: a pre-filled return the tax pro reviews and corrects.
7. **Close.** Accuracy first, human-in-the-loop on the hard cases, and a clear runway from where they are today to the full draft-return experience.

## Practical notes so the live demo goes smoothly

- **Use the clean brokerage PDF for the numbers.** Extraction on the intentionally mangled scan varies run to run, so run the stable version for the headline figures and use the messy one only to tell the OCR-robustness and triage story.
- **Show the filled 1040 from the file, not a live node edit.** Open `Mock Tax Docs - Michael Smith / Form1040_Prefilled_MichaelSmith.pdf`. There is currently a save quirk in the builder, so avoid changing node config live in front of Bob.
- **Frame the tax number as a draft.** Filing status is assumed Single, and state tax, NIIT, and QBI are out of scope. That is expected for a first-pass draft that a professional finalizes.

## Key assets
- Workflow: https://workflows.reducto.ai/workflows/say3w8si
- Mock documents and both 1040 PDFs: `Mock Tax Docs - Michael Smith/`
