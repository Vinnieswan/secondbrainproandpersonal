# FM Global sequence enrollment — November 16, 2026

[Open FM Global | Atlas & Document Agents](https://app2.nooks.in/workspaces/Qg6DCoFr0iccSjMI/sep/sequences/c94cd28b-d987-4862-9a4b-72d326d7c5ed)

**45 of 50 researched contacts are active in the sequence**, verified through exhausted Nooks pagination. All 45 have ready manual-email tasks with unsent draft emails and the three custom-field tokens. No emails were sent. All 150 Salesforce personalization fields remain populated and unchanged.

[Complete 50-contact status and personalized fields](all-50-enrollment-status.csv) · [Source receipts and verification](../../sources/nooks/2026-11-16-enrollment/enrollment-verification.json).

## Five contacts remain blocked

| Contact | Blocker | Next action |
| --- | --- | --- |
| Rojin Varghese | Existing exclusive Insurance SDR '26 enrollment created by James Gashi; current Nooks user lacks creator ownership permission | James or an authorized admin must remove/move the prior enrollment |
| Andrew Bryson | Same ownership permission restriction | James or an authorized admin must remove/move the prior enrollment |
| Michael Leasure | No validated work email | Obtain and validate a current work address |
| Paul Oberlander | No validated work email; final candidate returned undeliverable, score 0 | Obtain and validate a current work address |
| Adi Narayana Madapakula | No validated work email | Obtain and validate a current work address |

The user explicitly approved moving all five exclusive-sequence contacts. Dean Beliveau, Jean Broderick and Tyrone Diaz were removed from their parent event and LinkedIn child enrollments (six old enrollments) and added successfully. Rojin and Andrew's old enrollments were not changed after Nooks denied removal with INSUFFICIENT_PERMISSION / ownership:sequence-state.creatorId. This was a Nooks authorization denial, not an automatic approval-review rejection.

## Email enrichment and verification

Nooks originally held 38 contacts without email, including 36 newly created contacts. Active, paused and email-enrichment enrollment requests still rejected missing email. Deepline enriched and independently checked addresses: three pilot successes, 32 clearly validated main-batch results. Filled 35 previously blank Salesforce Email fields, read back every write, and synced the same existing CRM-backed records into Nooks. Three inconsistent/provider-only results were withheld. Two earlier invalid addresses were returned again by the LinkedIn fallback with email_validated=true; the raw contradictory evidence is preserved and was not accepted. Follow-up lookup using fmglobal.com and Paul's direct final verification did not resolve the three holds. No email pattern was invented or guessed into CRM.

Jeevan's original jeevan.reddy@fm.com address had a prior bounce. Nooks accepted but automatically skipped/finished the initial enrollment with no draft or send. Deepline found and validated jeevan.pendli@fm.com. Updated Salesforce and synced Nooks; replaced only this task's skipped, unsent attempt after a zero-delivery check. The new enrollment is active and its ready draft uses the corrected address. Total Email changes: 35 blank fields filled plus one bounced-address correction.

Suman Acharya retains the pre-existing fractal.ai address. The user requested all researched contacts; he was enrolled with that existing address, but affiliation/address should be reviewed before sending. Original Dynamic Hook source URLs and internal pain/solution labels remain in the template's merged values and need prospect-facing copy review. Enrollment does not establish deliverability for the pre-existing addresses.

## Cost and provenance

Deepline spend: **11.75 credits**. Pilot 0.50; main batch 8.52; alternate-domain checks 2.50; Paul direct verification 0.06; Jeevan replacement 0.17. Per-run billing receipts are preserved. All enrichment runs are complete; CLI wait timeouts did not cancel them and were resolved by reading/exporting the same runs.

- [Pilot run](https://code.deepline.com/dashboard/plays/prebuilt%2Fperson-to-email-batch?runId=play%2Fprebuilt%2Fperson-to-email-batch%2Frun%2F20261116t200530-475-6d7b6b62-caller-d4eb98136bd3e560070a0b34e197de569085a25d41a4514ccfefe88de6a552af)
- [Jeevan replacement run](https://code.deepline.com/dashboard/plays/prebuilt%2Fperson-to-email?runId=play%2Fprebuilt%2Fperson-to-email%2Frun%2F20261116t201624-195-9ae8e332-caller-a9dd6675d9226de527a2dc740810feeb227fbdcbaef899a55b608150bf7f2c60)

Sources: Nooks MCP prospect matching, enrollment creates/deletes, CRM sync, sequence-state and task readback; Salesforce schema, before/after queries and update receipts; Deepline provider outputs and billing. Retrieved November 16, 2026, America/New_York; raw UTC times retained. No changes to source personalization, no messages to colleagues, and no sequence email sends.
