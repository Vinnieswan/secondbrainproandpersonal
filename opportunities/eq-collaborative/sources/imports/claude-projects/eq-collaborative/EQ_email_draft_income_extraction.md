# Draft email to the EQ Collaborative team

**To:** Julie Bishop, Mai-Ling Garcia, Joy Bonaguro
**Subject:** Reducto income extraction: updated results and how aggregation fits in

**Attachment:** income_extraction_output.json

---

Hi Julie, Mai-Ling, and Joy,

Following up with the latest results from testing your income documents. We refined the extraction and wanted to share both what improved and how the household aggregation you described fits into the overall picture (the JSON output is attached for reference).

First, the per-document extraction is now clean and high confidence. On the sample earnings statement the pipeline correctly pulled the employee, employer, pay frequency (every other week), gross pay for the period ($310), year to date gross ($4,030), pay date, and pay period month. Two things we tightened up in particular:

1. We told the schema to always use the Gross Pay CURRENT column, never year to date and never Net Pay, so there is no ambiguity about which dollar figure represents a pay period.
2. We added an explicit verification flag. On this document it now returns "needs verification: false" with full confidence, meaning the system is confident the values are correct and no human review is required.

Second, on the household aggregation you raised (summing several pay stubs into a monthly total per person and per household, with derived fields that map to your Cal SAWS entry). That is exactly what the Workflows product Adit demoed on July 1 is built to do. The single document extraction you see attached is the foundation: it confirms we can read each document accurately. Workflows then sits on top of that layer and handles classifying a mixed batch, grouping documents by person and month, and calculating the aggregate totals. So the aggregation is very much part of the plan, not something set aside.

Our suggested sequencing is:

- **Phase 1:** confirm per document extraction accuracy on your real document types (where we are now).
- **Phase 2:** stand up a Workflow on a representative set of documents to produce the aggregated, calculated output your caseworkers would copy into Cal SAWS.

Happy to jump on a call to walk through the output together. If you are open to it, I would love to quickly scope out a Workflow with your team on that call. Once we have that scoped, we can get it up and running shortly and show you the aggregated and calculated output on your own documents.

Best,
Vinnie
