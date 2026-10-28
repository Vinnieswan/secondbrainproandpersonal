# Ryan's proposed evaluation email, as supplied by the user

- Source provider: Codex app `read_thread`
- Source chat: Review Revantage testing email
- Thread ID: `01a178d5-cc6b-747c-9549-068dc2ff70c3`
- Source turn ID: `01a178d6-a9ae-7312-b303-d1deb8c868b5`
- Source message ID: `01a178d6-b389-72ea-a9fa-f5a2bc7dcf28`
- Event time (turn start): 2026-10-26T15:31:36.000Z (Oct 26, 2026, 11:31:36 AM EDT)
- Recovered: 2026-10-28T15:11:34Z
- Classification: User-supplied draft email context; not a sent-email record
- Coverage: Complete original user message, including the pasted draft and user's feedback. Ryan's authorship is attributed by the user; no mailbox message or headers were supplied.

## Original message text

Ryan mentioned this would be a good email to send to the team at Revantage to get them started on their own. let me know your thoughts and whats missing in this email. At first glance, I think we are missing a call to action to meet this week or next at the end of the email. I am going to assume they will start doing this week&#x20;

Since your team will be testing Reducto directly, here are the practices that make the biggest difference to a fair, useful result, and the missteps we see most often. Happy to go deeper on any of them.\
\
**How to set up the test**1. Use real bills, including your hardest. About 30 is enough for a first read: long bills, scans, Danish and Dutch. Set a few aside before you start and don't look at them while you adjust anything; score them last.2. Build the answer key from the bills themselves. If it starts from your current pipeline's output, check each value against the bill. Otherwise every case where that output is wrong and Reducto is right counts against Reducto.3. Agree the conventions before scoring: for example, which period counts when a bill covers several, and whether the total due is before or after prepayments. These are decisions, not errors, and they cause most early disagreements.4. Score with fixed rules in code rather than a model, so the result is the same every time: identifiers compared exactly, numbers read with the bill's decimal format, dates in the format your system loads, and line items matched by what they are, not by their position.5. Lead with one number: bills where every critical field is right. Report it before and after you've reviewed the mismatches, and run each setup three times, since single runs vary.6. Check every mismatch against the bill. Many turn out to be answer-key errors or undecided conventions rather than extraction errors.\
\
**Getting good results from Reducto**- The schema matters most. Name fields the way the bill does, say where each value appears and what it is not, use fixed lists for known values such as currency, and extract raw values. Do totals and checks in your own code.- Use Deep Extract for long bills, and check each response to confirm it ran. Turn on citations so every value links to its place on the page.\
\
**Missteps we see most often**- An answer key copied from the system being replaced.- A scoring script that compares the response format instead of the values. With citations on, each value comes back alongside its citation.- Line items compared by position, so one missing row shifts everything after it.- A setting, such as Deep Extract, that never took effect.- Tuning the schema on the same bills used for the final score.\
\
**How we can help**- Send us your schema and five outputs before you score the full set, and we'll review them with you.- We can walk through your mismatches with you, with each value's source on screen.- If a job fails or a result looks wrong, send us the job ID and we'll trace it.


