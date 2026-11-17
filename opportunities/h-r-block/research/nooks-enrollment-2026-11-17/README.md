> **Final November 17 result:** 33 newly validated email addresses saved and enrolled; 47 total researched contacts are in the sequence. Three remain without verified work email. [Final enrichment report](../email-enrichment-2026-11-17/README.md). Earlier counts and approval status below are historical.

> **Approval received later November 17:** The user approved email enrichment, validated-address writeback and enrollment of the remaining 36. [Approval evidence](../email-enrichment-2026-11-17/approval.json). The pending-approval description below is historical.

# H&R Block sequence enrollment — November 17, 2026

The user explicitly requested adding all 50 researched contacts to [H&R Block | Atlas & Document Agents](https://app2.nooks.in/workspaces/Qg6DCoFr0iccSjMI/sep/sequences/a6cd0771-6109-4459-a325-b1216350b888).

## Verified result

- Fourteen enrollment records created through Nooks MCP under Vinnie Vaswani, using the exact researched Salesforce-to-Nooks identity mapping. No duplicate prospects or duplicate enrollments were created.
- Thirteen enrollments are active, each with a ready manual email task and unsent draft.
- Rob Horrobin’s enrollment was immediately marked `finished`; its manual email task is `skipped` and has no email draft. The API does not expose a reason. No attempt was made to restart or bypass that state.
- Thirty-six researched contacts remain unenrolled because they lack email addresses. The representative Liji Thomas enrollment failed with “requires a valid email address” for both active and paused enrollment. The other 35 missing-address records were not needlessly retried.
- Nooks’ email-enrichment enrollment option was proposed for Liji Thomas, but automatic approval review rejected it before execution. It was not retried through another provider or method.
- The sequence remains enabled and visible. Its first step remains a manual email. Zero delivered emails; no send tools were called.

[All 50 enrollment statuses](all-50-enrollment-status.csv) · [Exact remaining 36 requiring email addresses](remaining-36-email-required.csv) · [Original API receipts, validation errors and verification](enrollment-evidence.json).

## Remaining approval

Approval is pending for Nooks/Deepline email enrichment for the 36 contacts lacking addresses, saving validated work emails to Salesforce/Nooks, and enrolling those contacts. The approval question explicitly explains that the lookup shares names, company and profile details with lookup providers. No answer has been received as of this record.

Automatic approval review rejected enrichment because sequence enrollment did not explicitly authorize the additional third-party data lookup/export. Do not run equivalent enrichment through another tool until the user approves. The unaffected 14 enrollments were completed before asking.

## Email content and boundaries

Enrollment uses the existing first-email template and its Dynamic Hook, Persona Pain and Persona Solution tokens. Kyle Donaldson’s Nooks first name is blank, so his enrollment alone uses the current template with “Hi Kyle,” based on the researched name. The three custom-field tokens and all other content are retained. No CRM identity fields were changed and no addresses were guessed.

All 50 researched Nooks prospect IDs and Salesforce Contact IDs were verified against the correct H&R Block account before writing. Nooks account pagination was exhausted over 25 + 25 + 10 records. The enrollment and task verification each returned 14 records with no further page.

Provider: Nooks MCP. Sequence `a6cd0771-6109-4459-a325-b1216350b888`; manual email step `e7289dc2-9a0a-41fc-918e-5893eeef98a9`; owner `sq8wKKqaT7NQpZQSgH3O36I3g1j1`. Retrieved November 17, 2026 (America/New_York); raw provider timestamps are UTC. Customer buying intent and prior Closed Lost / Timing history are unchanged.
