# H&R Block persona field rewrite — December 7, 2026

**[Read all 46 revised emails](all-46-emails.md)** (each with the previous Nov 17 copy collapsed underneath).

## Request

Vinnie said the Dynamic Hook values on the H&R Block contacts were "absolute trash", that Persona Pain and Persona Solution also needed work, and asked to review each of the ~47 contacts he added to the Nooks sequence and revise all three fields in Salesforce.

## Cohort

The [H&R Block | Atlas & Document Agents](https://app2.nooks.in/workspaces/Qg6DCoFr0iccSjMI/sep/sequences/a6cd0771-6109-4459-a325-b1216350b888) sequence has 47 enrollments (snapshot: `nooks-sequence-states-before.json`): 46 active and Rob Horrobin finished. All 47 were on step 1 (manual email) with 0 delivered. Before this rewrite, all 141 field values still matched the Nov 17 copy exactly.

## What changed in the copy

Problems with the November 17 values:
- Hooks recited remits or third-party sources ("H&R Block's leadership announcement connected your product remit…", "Your profile explicitly calls out…", "Aubrey's Finance Forward announcement names you…").
- Pain questions were abstract ("how do you distinguish a factual discrepancy to surface from a tax question needing expert interpretation…").
- Solutions shared one jargon frame ("Reducto Atlas can… prepare a source-linked discrepancy list", "agreed fields", "configured packet checks") and never said plainly what Reducto reads and returns.

Rules applied (same as the [Marsh rewrite](../../../marsh/deliverables/2026-12-07-persona-field-rewrite/README.md) earlier today):
- **Hook:** one short, true observation about current work or an attributable activity (their own talk, post, interview, launch, new role). Where only the title is known, a concrete observation about the documents in that role.
- **Pain:** one easy-to-answer question about time or manual work on named tax documents (consolidated 1099s, K-1s, W-2s, closing statements, invoices, receipts).
- **Solution:** two sentences. What Reducto reads and returns (structured data, page citations), then why that matters for their job. No "Atlas" jargon, no measured savings, no invented integrations, no retention or security guarantees, no tax-decision claims.
- Assembled emails run 67–104 words. No em dashes or semicolons.

Evidence comes from the existing individual research ([Nov 12 research](../../outputs/01a1d11b-073d-7b50-9eb0-a3ee1d454e40/hrblock-50-contact-research.md)) and account context. No new paid research.

## Writes and verification

- **Salesforce:** 46 Contacts updated via Deepline `salesforce_update_contact` (Vinnie's Salesforce connection), only `Dynamic_Hook__c`, `Persona_Pain__c`, `Persona_Solution__c`. Fresh readback: **46/46 exact match** on all three fields; FirstName, LastName, Title, Email and AccountId unchanged; no other H&R Block contact's fields changed. Files: `salesforce-before.json`, `salesforce-after.json`, `salesforce-write-receipts.json`, `finished-fields.csv`.
- **Nooks:** `syncProspects` on the 46 IDs returned 46 × created:false, 0 errors (`nooks-sync-receipt.json`). The prospect API does not expose the custom-field text, so the rendered draft was not verified in this session. No enrollments, sends, test sends or template edits.
- **Rob Horrobin not rewritten:** his Salesforce title now reads "Career Break | AI Exploration & Advisory", so he appears to have left H&R Block. His enrollment is finished; his fields keep the Nov 17 copy.

## Before sending

- **Bob Crawford:** the Dec 1 plan was a low-pressure reconnect *after* tax season. His step-1 email is ready now, and the new hook references the September pause. **Decided Dec 7: Vinnie chose to leave it to send now.**
- **Greeting names:** Kyle Donaldson's Salesforce FirstName is blank (LastName "Kyledonaldson"), so the template greeting may render wrong (his saved draft previously had a literal "Hi Kyle"). "John Rajan" is stored with first/last reversed; he goes by Rajan. Vin Kamat is stored as Vinayak.
- **Dated hooks:** Kevin Kelley's "congrats on the new role" relies on an Aug 31, 2026 start. Maggie Griffith's and Aubrey Holden's congratulations rely on undated Finance Forward posts. Alison Flores's pain mentions 1099-DA forms, which brokers began issuing for tax year 2025.
- Sequence steps 2–5 (calls and two Nooks AI emails, added Dec 7) do not use these fields.

## Nicole Chang revision (later Dec 7)

Vinnie rejected Nicole's first rewrite and asked for copy tailored to her and the business, explaining why she should reconnect, with Reducto updates and a16z intro results. New version (165 words assembled): a16z origin and her NDA/evaluation role; the July draft-return workflow built for Bob's team and the September bandwidth pause; r-1 mini ($1 per 1,000 pages, [launched Nov 5](https://reducto.ai/blog/reducto-r-1-mini-parse-model)), packet workflows with page citations; and an anonymized a16z result.

Evidence for the a16z claim: DHL came from the a16z Munich event ([Sept 30 thread](https://mail.google.com/mail/u/?authuser=vinnie%40reducto.ai#all/1a0f06ab7b45ae03)) and DHL Supply Chain sent its own POC success criteria on Nov 30 ([email](https://mail.google.com/mail/u/0/#all/1a22cd1674295399)). The email does not name DHL. The only other a16z intro on record, Siemens, is paused, so the email cites one example. H&R Block's a16z origin: Adit's July 6 email to Chris Linderwell and the [internal account history](../../research/internal-account.md).

Salesforce read-back matched exactly; Nooks sync created:false, 0 errors. Not sent.

Third version (Vinnie: "write it as if she knows who we are"): dropped the introduction of Reducto and a16z, opens as a familiar note picking the thread back up, keeps the July workflow, r-1 mini, packet workflows and the anonymized a16z example (now phrased as one intro, not several). 161 words. Salesforce read-back matched; Nooks sync created:false, 0 errors. Not sent.

Final Nicole version: updates moved into bullets (Document Agents, r-1 mini, a16z intro), Document Agents described as reading a client's whole packet, comparing figures across forms, flagging missing or mismatched items and writing a page-cited summary for tax-pro review; the closing asks to pick up where we left off rather than proposing a test. The bullets are stored as line breaks and "•" characters in Persona_Solution__c; how Nooks renders line breaks in a merge field was not verified. Salesforce read-back matched; Nooks sync created:false, 0 errors. Not sent. Document Agents wording rests on the [Nov 18 product evidence](../../../justworks/sources/product-updates/2026-11-18-product-capabilities.md), which notes they were not general availability as of Nov 2.
