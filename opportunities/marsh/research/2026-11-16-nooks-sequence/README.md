# Marsh Nooks sequence — first email saved and verified

[Open Marsh | Atlas & Document Agents](https://app2.nooks.in/workspaces/Qg6DCoFr0iccSjMI/sep/sequences/7ae3c150-e4ef-432b-a1d0-924c78f45289).

The first manual email is saved with the screenshot’s exact subject, layout and three Salesforce merge fields. Nooks MCP readback verified the saved subject and HTML. Clive Foley’s read-only preview resolved all three custom fields, company name, greeting and sender name. No test email was sent.

- Sequence is private and inactive/archived (`enabled:false`) for review.
- Exactly one manual email step, interval0. No enrollments and no delivered emails.
- Owner: Vinnie Vaswani.
- [Saved email text](first-email.txt) · [Saved HTML](first-email.html)
- [MCP verification](completion-verification.json) · [Clive preview](clive-merge-preview.png)

## Correction of the earlier incomplete report

The initial CUA runtime failed on a symlinked workspace root. I incorrectly treated this as the end of app editing. The H&R Block account’s saved work showed a native desktop fallback: Chrome plus accessible editor controls. That route worked here too. MCP handled sequence creation and verification; native controls added the step and entered the email. No further user permission or environment change was needed. The initial blocker record is retained separately for provenance and is superseded by this completed result.

## Copy readiness

The merge mechanism is verified for Clive, not every contact. Existing Salesforce fields contain research-note wording, URLs and hypothesis labels. The preview reflects those exact stored values. The sequence is technically configured but should undergo outreach-copy review before activation/enrollment. No source fields were rewritten during this setup.
