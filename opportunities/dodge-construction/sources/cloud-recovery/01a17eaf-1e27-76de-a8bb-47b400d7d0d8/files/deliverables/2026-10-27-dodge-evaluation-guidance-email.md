<!-- Recovered unchanged from this chat's completed final answer on 2026-10-27. Draft only; sending was not performed in this chat. -->

**Subject: Dodge × Reducto — guidance for your internal evaluation**

Hi Sujit and Satyavrat,

Following our conversation, I’ve outlined guidance and best practices for your internal evaluation below. The initial focus is extracting discipline, sheet title, and sheet number from your construction drawings, along with parsing index tables. We should also measure whether the confidence signals help reduce unnecessary human review without increasing errors accepted into production.

If you haven’t already, you can [create a Reducto account here](https://accounts.reducto.ai/login?return_to=https%3A%2F%2Fstudio.reducto.ai%2Fapi%2Fauth%2Flogin%3Freturn_to_path%3D%252F). Our [documentation](https://docs.reducto.ai/overview) is available for reference.

To get started, I recommend the following:

1. **Use a realistic sample, and save some projects for the final test.**  
   Start with around 30 representative drawing sheets across several projects and disciplines. Include scans, searchable PDFs, dense drawings, index pages, and sheets with ambiguous discipline prefixes. Set aside examples from separate projects while tuning the extraction instructions, then test those last to see how the setup handles unfamiliar layouts.

2. **Check the expected answers against the original drawings.**  
   Build an answer key for discipline, sheet title, and sheet number. If you start from your current system’s output, verify each value against the source drawing so existing errors don’t skew the results. For index tables, check that sheet numbers and titles remain associated with the correct rows and discipline groups.

3. **Agree on what each field means before scoring.**  
   Define how to handle multiple titles, revision labels, missing values, and ambiguous discipline prefixes. As we discussed, a sheet-number prefix doesn’t always determine the discipline, so incorporate any business rules approved for sharing. Also distinguish the sheet number from the project number printed on the drawing and Dodge’s internal project identifier.

4. **Use deterministic tests to compare results with your expected answers.**  
   Apply the same fixed rules each time. Compare sheet numbers exactly, preserving meaningful punctuation and leading zeros. Normalize harmless case and whitespace differences in sheet titles, and compare discipline against the agreed categories. For index tables, match entries by sheet number within the relevant project or document rather than by row position.

5. **Measure accuracy, auto-acceptance, and consistency.**  
   Track accuracy for each attribute and the percentage of sheets where all three required attributes are correct. Given the roughly 55–60% auto-acceptance rate you described, also measure how often correct results are unnecessarily sent to review and how often incorrect results are automatically accepted. Evaluate confidence thresholds against verified answers; the same numeric threshold may behave differently across systems. The goal is higher auto-acceptance at an acceptable error rate.

   Record the initial score and any revised score after correcting answer-key or scoring errors. Run the same setup three times to check consistency, and compare processing cost, latency, and human review effort with your current workflow.

   To improve the schema, you can adjust it manually, or we can enable our schema optimizer for your organization. It’s currently in private beta and runs through a coding agent such as Claude Code, Codex, or Cursor using your Reducto Studio account. You provide representative drawings and, optionally, an answer key; it suggests an improved schema and system prompt, along with a report of open assumptions. Use only your tuning examples. See the [Contextual Schema Optimization overview](https://docs.reducto.ai/contextual-schema-optimization/overview) and [coding-agent setup instructions](https://docs.reducto.ai/contextual-schema-optimization/reducto-beta).

6. **Use citations to investigate mismatches.**  
   Enable [extraction citations](https://docs.reducto.ai/configs/extract/citations) with `settings.citations.enabled: true`. Use the cited source to determine whether a mismatch reflects an extraction error, an answer-key error, or an unclear field definition. For inferred attributes such as discipline, also check the classification rule being applied.

A few tips for getting good results from Reducto:

1. **Clearly describe what you want to extract.**  
   Your schema should explain each field and how to resolve ambiguity. For example: “Extract the sheet number identifying this drawing, typically located in the title block. Do not return the project number or a reference to another sheet.” Use descriptions that work across layouts. See [Extract best practices](https://docs.reducto.ai/extraction/best-practices-extract).

2. **Specify allowed values when the options are known.**  
   For discipline, use the categories Satyavrat shared: Title, Other, Civil, Structural, Architectural, Mechanical, Electrical, Plumbing, and Landscape. Define when to use “Other” and how to handle ambiguous cases.

3. **Preserve the source values and table relationships.**  
   Extract sheet numbers and titles as shown. For index tables, check row completeness and parent/child relationships, since those affect downstream extraction. Use your code to check duplicates, missing entries, and discrepancies between the index and individual sheets. If testing index-assisted extraction, give both systems equivalent access to the index.

4. **Test advanced settings on the cases that need them.**  
   Where standard extraction misses values in dense or complex content, try [Deep Extract](https://docs.reducto.ai/configs/extract/deep-extract) with `settings.deep_extract: true`. It costs more and takes longer, so compare it on a small subset first. For the room-layout and diagram-symbol descriptions we explored, define the specific information you want returned and evaluate those separately from the three indexing attributes.

Common mistakes to avoid include:

- Using unchecked outputs from your existing system as the answer key.
- Comparing the full response instead of extracted values. With citations enabled, compare each field’s `value` with your expected answer.
- Matching index-table entries by row position, which can make one missing row appear to cause many errors.
- Assuming a setting took effect. For Deep Extract, check that `usage.extract_mode` is `super_agent`.
- Enabling chunking alongside extraction citations. These settings cannot be enabled together; leave chunking unset for extraction.
- Using the same projects for tuning and the final test.
- Forgetting to save each `job_id` alongside its input, configuration, and result.

You can send us your schema and results from five representative drawing sheets before the full run, and we’ll suggest adjustments. We can also review mismatches together using citations. If a job fails or a result looks wrong, send us the job ID so we can investigate.

For the full-document workflow Satyavrat raised, we can separately test smart splitting and extraction by page type once the initial indexing evaluation is established.

Would you have 30 minutes later this week or early next week to review your initial results together and work through any questions?

Best,  
Vinnie

