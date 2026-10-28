# Common mistakes, support and meeting CTA

- Source provider: Codex app `read_thread`
- Source chat: Review Revantage testing email
- Thread ID: `01a178d5-cc6b-747c-9549-068dc2ff70c3`
- Source turn ID: `01a17941-18e9-7089-a289-e0a2dfdf339a`
- Source message ID: `msg_051de70d54c4150d016adf8dab66c48190a9e67add73b95a61`
- Event time (turn start): 2026-10-26T17:27:52.000Z (Oct 26, 2026, 1:27:52 PM EDT)
- Recovered: 2026-10-28T15:11:34Z
- Classification: Assistant-written email closing section draft
- Coverage: Complete assistant response, including introductory feedback, preserved verbatim. Contains a suggested 30-minute meeting CTA.

## Original message text

This works as a closing checklist. I’d make “response format” and “never took effect” more concrete, and finish with the meeting CTA:

**Common mistakes to avoid**

- **Using unchecked answers from your existing system.** Verify the expected answers against the original bills before using them to score Reducto.
- **Comparing the full response instead of the extracted values.** When citations are enabled, the response also includes source information. Your scoring script should compare the extracted values with your answer key.
- **Matching line items by row number.** Match them by their content or identifier so one missing row doesn’t make every subsequent row appear incorrect.
- **Assuming a setting was applied.** If you enable Deep Extract, check the response to confirm it was used.
- **Using the same bills for tuning and final evaluation.** Keep a few bills separate from schema adjustments, then use those to test how well the setup works on new examples.

**How we can help**

- Send us your schema and the results from five sample bills before running the full evaluation. We’ll review the setup with you and suggest any adjustments.
- We can review mismatches together, using citations to check each answer against the original bill.
- If a job fails or a result looks wrong, send us the job ID so we can investigate.

Would you have 30 minutes later this week or early next week to review your initial results together and work through any questions?

