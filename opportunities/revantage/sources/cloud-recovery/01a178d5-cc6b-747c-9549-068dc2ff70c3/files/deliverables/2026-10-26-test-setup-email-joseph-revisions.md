# Evaluation email draft incorporating Joseph's changes

- Source provider: Codex app `read_thread`
- Source chat: Review Revantage testing email
- Thread ID: `01a178d5-cc6b-747c-9549-068dc2ff70c3`
- Source turn ID: `01a1790e-5e45-7047-b774-49f6a79d4d04`
- Source message ID: `msg_051de70d54c4150d016adf80aa10a48190a074c6fcddda46de`
- Event time (turn start): 2026-10-26T16:32:27.000Z (Oct 26, 2026, 12:32:27 PM EDT)
- Recovered: 2026-10-28T15:11:34Z
- Classification: Assistant-written revised email draft; no sending evidence
- Coverage: Complete assistant response, preserved verbatim. Latest complete setup-email draft in this chat; later section drafts remain separate.

## Original message text

**Subject: Getting started with your Reducto evaluation**

Hi team,

As you get started with testing Reducto, here are a few practices to help you get a reliable read on how it performs on your bills.

1. **Use a realistic sample, and save some bills for the final test.**  
   Start with around 30 actual bills, including difficult examples such as long bills, scans, and Danish and Dutch documents. Keep a few separate while you adjust the extraction instructions, then test those last to check how well the setup works on new examples.

2. **Verify the expected answers against the actual bills.**  
   Build an answer key with the values you expect Reducto to extract. If you use your existing system’s output as a starting point, check each value against the original bill so existing errors don’t affect the evaluation.

3. **Agree on what each field means before scoring.**  
   For example, does “total due” mean the original charge or the remaining balance after prepayments? Which billing period should be extracted when several appear? Defining these upfront helps separate extraction mistakes from differences in interpretation.

4. **Write deterministic tests to compare results against your expected answers.**  
   These tests should apply the same fixed rules every time to check whether Reducto’s outputs match the answers you’ve curated. Account for equivalent number and date formats, and match line items by their content or identifier rather than their row number.

5. **Measure accuracy and check consistency across runs.**  
   Agree on which fields are essential to your workflow, then measure how many bills have all those fields correct. Record the initial score and any corrected score after resolving answer-key or scoring errors. Run the same setup three times to check consistency. If results vary, you can use Optimizer MCP to help refine your schema, or adjust it manually.

6. **Use built-in citations to investigate every mismatch.**  
   Enable Reducto’s citations to trace each extracted answer back to its source in the bill. When an answer differs from what you expected, use that source to determine whether it’s an extraction error, an answer-key error, or a field definition that needs clarification.

A useful first step is to run five representative bills, including a couple of your hardest examples, and send us your schema and outputs. We can review the setup before you run the full evaluation.

Would you have 30 minutes later this week or early next week to review the initial results together and work through any questions?

