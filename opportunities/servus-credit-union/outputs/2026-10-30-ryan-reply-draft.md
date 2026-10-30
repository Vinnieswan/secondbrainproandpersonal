# Proposed Ryan reply — unsent draft

Source: [Explain and critique email](../transcripts/codex/01a18e09-a263-776c-b8bd-9b38391850e4.md). Draft technical assertions require Ryan verification; this is not a sent email or proof of implementation.

Hi Boyan,

Thanks for the detailed review. Your example gets at an important distinction: the mapping uses both the printed label and its context.

1. **Configuration for the two “Long term debt” lines**

   We didn’t add a rule specific to that document. The shared instructions tell the model to consider the label, the surrounding heading, and whether the liability is current or long-term. The configured item list includes both debt categories, so the line under current liabilities mapped to `current_portion_long_term_debt`.

   We did refine the general instructions while reviewing the 30 sample files. The results therefore reflect that configuration work; testing on unseen files will help us assess how well it generalizes.

2. **How the mapping fields are produced**

   Yes, there is context-dependent AI classification. In this setup, it happens in the same extraction call as the values, with the statement context available to the model.

   - `standard_item_id` identifies the proposed category from the configured item list.
   - `match_type` indicates whether the model considers the label an `exact` match, a `known_variation`, or a `new_label`.
   - `mapping_note` explains non-exact assignments.

   These are model-generated proposals. The match type can help organize review, but it shouldn’t be treated as a confidence score: familiar wording can still be ambiguous, as your example illustrates.

3. **The current configuration**

   Attached is the current JSON configuration, including the settings, instructions, and output schema. It contains the shared rules developed during sample review and a provisional standard-item list based on your Financials spread.

   This should make the current setup inspectable. We can refine it against your ground truth and agreed category definitions during the POC.

**For the hierarchy**, our proposed approach would be to use the current files to generate candidate categories and parent-child relationships, with example source labels and citations supporting each proposal. Servus would review that draft as a starting point. This would be an additional step using the extracted information, and we can keep the discussion focused on feasibility and architecture at this stage.

**For approvals in Databricks**, your debt example also highlights a requirement for the design: approved mappings need to account for relevant context, not just the label text. An approved mapping would take precedence when the label and context match; new or ambiguous cases would be flagged for review. Servus would own that approval process.

On your other points:

- **Scoring:** We suggest reporting extraction accuracy separately from mapping accuracy, and agreeing on acceptable category equivalents before counting mapping differences as errors.
- **Collateral:** We’ll focus the next credit-application version on collateral value, type, collateral-to-facility relationships, total lending secured by each collateral item, and LTV. The relationship structure needs to preserve the one-to-many and many-to-many cases you described. We should also distinguish values printed in the document from classifications or calculations requiring business rules.
- **Annual sales:** Understood—Servus will apply those business rules using the underlying financial statement information we capture.

Thanks for working on the ground truth. We look forward to your update in the first half of next week. A few additional files, with reference answers and kept out of configuration tuning, would let us run an independent accuracy evaluation.

Thanks,  
Ryan
