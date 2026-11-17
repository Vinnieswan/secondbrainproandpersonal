# Marsh personalization rewrite — November 17, 2026

[Read all 49 finished emails](finished-emails.html). These are assembled previews using the actual template and verified Salesforce values; they are not evidence of live Nooks rendering.

Completed the authorized rewrite for the existing49 approved contacts. Wrote only Dynamic_Hook__c, Persona_Pain__c and Persona_Solution__c:147 changed values. Every value exactly matched Salesforce readback, both before and after Nooks sync. All61 other selected identity/editable fields per contact remained unchanged. Salesforce-managed audit/system fields are outside that comparison.

Synced all49 confirmed existing Nooks prospects using their verified Salesforce IDs. Every result returned created:false with the same existing Nooks ID; no errors. All49 sequence-state snapshots were unchanged. All43 existing Marsh Mid Level manual-email tasks remain ready, incomplete and attached to unsent drafts with the expected three custom-field tokens. The exact saved subject/HTML/template remained unchanged.

No emails or test emails sent, enrollments changed, contacts/prospects created, or templates edited. No field-update or sync blockers. Prior enrollment gaps persist: five without verified emails (Fazal Abbas G., Diego Gaston Silva, Mazreen Montalib, Alison Todd, Chereen Heyward); Dipanjan Paul remains in James Gashi's exclusive sequence. These six still received the authorized three-field rewrite and existing-prospect sync. Prior seven research holds remain outside the49-record scope.

## Verification limits

Actual live rendered previews verified:0. Nooks MCP exposes the stored token-bearing template/drafts and reports sync success; it does not return rendered custom-field values. Native Chrome accessibility was attempted, but the preview selector could not be used reliably while shared Chrome state changed. The offline package preserves the actual greeting, subject, CTA and signature using verified source values. Live rendering is unverified, not inferred from sync success. No test email was sent to resolve this limit.

## Files

- **proposed-values-and-rationales.json** — canonical final49 replacements, complete assembled emails, individual rationale, sources, evidence caveats and copy review. Supersedes the retained drafts-*.json working versions.
- **finished-fields.csv** — exact147 final values, regenerated after final copy review and checked against Salesforce readback.
- **finished-emails.html** — searchable49 email cards, separate rationales and source links. Research caveats retain original evidence-time limits; current CRM/Nooks status is established by this completion report.
- **salesforce-before.json / salesforce-after.json** — original full selected field snapshots and final readback.
- **contact-field-metadata.json** — discovered API names, permissions and lengths.
- **salesforce-write-receipts.json / field-verification.json** — all49 writes and exact field/unrelated-value comparisons.
- **nooks-sync-receipt.json / nooks-prospects-before.json / nooks-prospects-after.json / nooks-sequence-state-verification.json** — existing-ID checks, no-create sync results and unchanged enrollment snapshots.
- **nooks-template-before.json / nooks-template-after.json / nooks-draft-receipts.json / nooks-draft-verification.json** — exact saved merge-template and43 stored unsent-draft checks, not rendered-preview receipts.
- **batch-quality-review.json / research-pack.json / approved-product-context.json** — full-batch copy review, per-person evidence and current Atlas product guidance.
- **completion-summary.json / live-preview-verification.json / rendering-and-scope-notes.txt** — precise scope, counts and verification limitations.
- **user-request.txt / visible-session-messages.json / session-record.md** — exact request, retrieved visible current-turn messages and dated result. Earlier chat history is retained under ../../transcripts/codex/.

## Product evidence

Current Reducto Atlas MCP product/node guidance was read November17; it distinguishes APIs from configured Atlas workflows. Cross-document comparison, calculation, conditional checks and cited source references are configurable capabilities, not a claim of a native Marsh integration or autonomous approval. Official documentation read: /configs/extract/citations.mdx and /configs/parse/table-output-formats.mdx. Additional official material: https://reducto.ai/ and https://reducto.ai/guides/agentic-document-processing . Personal source URLs and historical/current-role uncertainties remain attached to each contact outside the prospect fields. Fresh public searches for limited-evidence contacts (Matthew Kermeen, Chereen Heyward, Ebru Islam and Arun Yadav) did not establish additional individual workflow ownership; role-based hypotheses remain labeled in the internal rationale.
