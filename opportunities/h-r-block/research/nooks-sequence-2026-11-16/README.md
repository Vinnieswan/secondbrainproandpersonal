> **Current status, November 17:** The sequence is now unarchived (`enabled:true`) so it appears in Nooks. [Correction and current link](../nooks-sequence-2026-11-17/README.md). The November 16 archived-state description below is historical.

# H&R Block Nooks sequence — November 16, 2026

Created [H&R Block | Atlas & Document Agents](https://app2.nooks.in/workspaces/Qg6DCoFr0iccSjMI/sep/sequences/a6cd0771-6109-4459-a325-b1216350b888) in Vinnie Vaswani’s Nooks workspace, using the Nooks MCP to create and verify the sequence. The MCP exposes no step/template creation tool; the native Nooks app editor was used to save the first email.

## Verified result

- Private interval sequence, ID `a6cd0771-6109-4459-a325-b1216350b888`.
- One manual email step, immediately scheduled if later enrolled. Step ID `e7289dc2-9a0a-41fc-918e-5893eeef98a9`; template ID `a3a3ca0b-c706-4854-af7b-48ddeed277e6`.
- Subject and body match the supplied screenshot, including the three exact Salesforce custom-field tokens. The saved HTML and subject were read back through the Nooks MCP.
- Bob Crawford’s read-only preview successfully rendered all three tailored Salesforce paragraphs, H&R Block in the subject, Bob in the greeting and Vinnie in the closing. No test email was sent. This verifies the field mapping and one existing contact’s rendered values, not every contact’s individual preview.
- Final sequence `enabled:false` (Nooks archives an inactive sequence). It was temporarily unarchived to access the app editor, then archived after saving. An unintended empty call step was removed; final MCP readback confirms one email step only.
- Zero enrolled prospects, verified with a sequence-filtered read and exhausted pagination. Zero delivered emails or other sequence activity in the API analytics.
- Nooks account pagination exhausted over 25 + 25 + 10 records. All 50 selected Salesforce Contact IDs already exist as CRM-sourced Nooks prospects under the correct account. Fourteen have an email address on file; 36 do not. Presence in Nooks does not establish email deliverability.

## Exact first email

```
Subject: question on {{company_name}} documents

Hi {{first_name}},

{{contact.Dynamic_Hook__c}}

{{contact.Persona_Pain__c}}

{{contact.Persona_Solution__c}}

Open to connecting for 15 minutes next week?

Best,
{{sender.first_name}}
```

## Evidence and boundaries

The user requested the sequence and first-email fields, not enrollment or sending. No prospect was enrolled, no test email was sent, and no outreach was launched. The earlier Salesforce writeback verified all 150 personalized values for the 50 contacts; see [that report](../sfdc-personalization-2026-11-16/README.md).

Automatic approval review rejected an attempted bulk Salesforce-to-Nooks sync because the sequence request did not specifically authorize transferring all 50 CRM records. It did not execute and was not retried. Subsequent read-only Nooks queries established that all 50 records were already available, so a separate manual sync was unnecessary.

Sources: Nooks MCP `createSequence`, `getSequence`, `listSequenceSteps`, `getEmailTemplate`, and `listProspects`; native Nooks editor and read-only Bob Crawford preview. API source IDs, timestamps and complete account-availability pagination are preserved in [verification-and-source-responses.json](verification-and-source-responses.json). Nooks workspace `Qg6DCoFr0iccSjMI`; Nooks account `25d2c52f-ec2f-4b2e-bd94-454c09915621`; Salesforce account `001fn00000ee0K1AAI`. Retrieved November 16, 2026 (America/New_York). The API timestamps are preserved in UTC.

The attached reference screenshot is represented exactly in [first-email.txt](first-email.txt) and [saved HTML](first-email.html). The sequence is ready for review. Before any later enrollment, obtain missing verified addresses, confirm scope and timing, and receive the user’s outreach instruction. Existing Closed Lost / Timing history is unchanged.

[Successful Bob Crawford preview](bob-crawford-rendered-preview.png) · [User-provided email reference](reference-first-email.png)
