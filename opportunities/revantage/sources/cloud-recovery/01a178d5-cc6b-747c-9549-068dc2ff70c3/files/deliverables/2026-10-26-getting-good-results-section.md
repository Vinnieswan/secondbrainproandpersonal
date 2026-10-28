# Customer-ready getting-good-results section

- Source provider: Codex app `read_thread`
- Source chat: Review Revantage testing email
- Thread ID: `01a178d5-cc6b-747c-9549-068dc2ff70c3`
- Source turn ID: `01a17927-a9ac-7381-831a-314766ed4c0a`
- Source message ID: `msg_051de70d54c4150d016adf87278ae48190b6c8b0c4a66578fd`
- Event time (turn start): 2026-10-26T17:00:05.000Z (Oct 26, 2026, 1:00:05 PM EDT)
- Recovered: 2026-10-28T15:11:34Z
- Classification: Assistant-written email section draft
- Coverage: Complete assistant response, preserved verbatim. This section explains schema descriptions, allowed values, calculations, Deep Extract and citations.

## Original message text

**Getting good results from Reducto**

1. **Clearly describe what you want to extract.**  
   Your schema is the list of fields you want Reducto to return, with instructions for each. Explain what each field means and what it might be called on the bill. For example: “Extract the final amount payable, usually labeled ‘Amount due’ or ‘Balance due.’ Do not confuse this with the subtotal or tax amount.” Use descriptions that work across different layouts.

2. **Specify allowed values when the options are known.**  
   For example, if your bills only use euros and Danish kroner, set the allowed currency values to `EUR` and `DKK`. This helps keep the output consistent.

3. **Extract the values shown on the bill; do calculations in your own code.**  
   Ask Reducto to extract the printed total and individual line items. Use your code to add up those items and check whether they match the total.

4. **Use Deep Extract for long bills, and enable citations.**  
   Check the response to confirm Deep Extract was used. Citations show where an extracted value came from in the document, making it easier to check an unexpected answer against the original bill.

