> **Later November 17 update:** Fourteen researched contacts now have enrollment records (13 active, one skipped/finished); 36 require email-enrichment approval. [Enrollment status and evidence](../nooks-enrollment-2026-11-17/README.md).

# Nooks sequence visibility corrected — November 17, 2026

[Open H&R Block | Atlas & Document Agents](https://app2.nooks.in/workspaces/Qg6DCoFr0iccSjMI/sep/sequences/a6cd0771-6109-4459-a325-b1216350b888).

The user reported that the sequence was missing from Nooks. The prior setup had archived it by setting `enabled:false`. That was an agent mistake: keeping a sequence visible does not require enrolling prospects or sending mail.

Used the Nooks MCP `updateSequence` to set `enabled:true`, then `listSequences` with the exact sequence name to verify one matching, enabled sequence owned by Vinnie Vaswani. Reused the existing sequence and its saved email rather than creating a duplicate.

The first manual email is intact. Its subject is `question on {{company_name}} documents`, and its body contains the exact `{{contact.Dynamic_Hook__c}}`, `{{contact.Persona_Pain__c}}`, and `{{contact.Persona_Solution__c}}` tokens from the user's screenshot. The step and template IDs are unchanged. The earlier Bob Crawford preview verified these values render from Salesforce.

The sequence remains unarchived. No prospect was enrolled and no email was sent by this correction. The pre-update sequence-filtered prospect query returned zero records with no further page; analytics also showed zero activity.

Full before state, email-step readback, update receipt and exact-name verification are preserved in [visibility-correction.json](visibility-correction.json). Provider: Nooks MCP. Retrieved November 17, 2026; provider timestamps are UTC, user-facing date is America/New_York. This supersedes the archived-state guidance in the November 16 report.
