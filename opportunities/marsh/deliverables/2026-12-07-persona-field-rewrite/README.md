# Marsh persona field rewrite — December 7, 2026

**[Read all 49 revised emails](all-49-emails.md)** (each with the previous Nov 17 copy collapsed underneath).

## Request

Vinnie said the Dynamic Hook values on the Marsh contacts were "absolute trash" and that Persona Pain and Persona Solution also needed work, and asked to review each of the ~49 contacts in the Marsh Nooks sequence and revise all three fields in Salesforce.

## What changed in the copy

Problems with the November 17 values:
- Hooks recited résumés or old employers ("Your profile describes more than thirty years in insurance", J.S. Held, Garanta, Crawford, HDI, Van Dessel, UK Athletics 2019), named third parties ("Julien Bardou named you"), or said nothing ("Your role covers NSW claims operations at Marsh").
- Pain questions were abstract and hard to answer ("how do you distinguish a factual inconsistency from a question that needs legal or coverage interpretation?").
- Solutions shared one jargon paragraph ("referenced evidence map", "readiness view", "while the coverage judgments remain yours") and never said plainly what Reducto does.

New rules applied to every contact:
- **Hook:** one short, true observation about their current work or a recent, attributable activity (a post, presentation, nomination, hiring, new role). No old-employer or biography hooks. Where only the title is known, a concrete observation about the documents in that role.
- **Pain:** one easy-to-answer question about time or manual work on named documents.
- **Solution:** two sentences. First, what Reducto reads and produces in their workflow (named documents, concrete output, page citations). Second, why that matters for their job. No measured-savings claims, no invented integrations, no fraud-detection or coverage-decision claims. Language support is mentioned only for non-English markets.
- Assembled email bodies run 81–106 words including greeting and CTA. No em dashes.

Evidence comes from the existing individual research ([Nov 17 research pack](../2026-11-17-personalization-rewrite/research-pack.json)); no new paid research was run.

## Writes and verification

- **Salesforce:** 49 Contacts updated via Deepline `salesforce_update_contact` (Vinnie's own Salesforce connection), only `Dynamic_Hook__c`, `Persona_Pain__c`, `Persona_Solution__c`. Before values matched the Nov 17 finished copy exactly. Fresh readback: **49/49 exact match** on all three fields; FirstName, LastName, Title, Email and AccountId unchanged on all 49. Files: `salesforce-before.json`, `salesforce-after.json`, `salesforce-write-receipts.json`, `finished-fields.csv`.
- **Nooks:** `syncProspects` on the 49 Salesforce IDs returned 49 × created:false, 0 errors (`nooks-sync-receipt.json`). No enrollments, sends, test sends or template edits.
- **Sequence status before the rewrite** (`nooks-sequence-tasks-before.json`): Marsh Mid Level has 43 manual-email tasks: 42 ready and unsent, and Clive Foley's skipped (he has a Dec 15 meeting). The drafts hold merge tokens, so unsent emails pick up the new copy at send time. Live Nooks-rendered preview not verified in this session.
- Not in the sequence: Dipanjan Paul (James Gashi's exclusive sequence) and five without verified emails (Fazal Abbas G., Diego Gaston Silva, Mazreen Montalib, Alison Todd, Chereen Heyward). Their fields were still updated.

## Copy cautions to know before sending

- Yusuf Supriyanto and Andrei Bodianschi hooks congratulate a 2026 role change (Apr and Sep 2026, self-reported). Alasdair Paterson's hook references his 2026 Market People Awards nomination.
- Jessica Yang and Matthew Kermeen have older role evidence (secondary listings); confirm they are still at Marsh before sending.
- Clive Foley's copy was revised too, but his sequence task is skipped and he has a meeting booked, so it won't be sent from this sequence.
