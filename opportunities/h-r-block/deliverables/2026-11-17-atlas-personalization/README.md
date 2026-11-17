# H&R Block — Atlas personalization rewrite

Completed November 17, 2026 (America/New_York). The fixed, explicitly selected cohort remains 50 researched contacts. No list expansion.

- [All 50 finished emails](all-50-finished-emails.md) · [clean HTML reading copy](all-50-finished-emails.html)
- [Individual research, business rationales, source references and caveats](contact-rationales-and-sources.md)
- [Final field CSV](final-fields.csv) · [final replacements and per-contact verification](final-replacements.json)
- [Original user request](request.txt)
- [Before values, exact IDs, current product guidance and source captures](baseline-and-sources.json)
- [Complete proposed replacements preserved before writeback](proposed-replacements.json) · [first pass](first-pass-replacements.json) · [batch refinements](copy-edits.json)
- [Quality review](quality-review.json) · [exact write plan](write-plan.json)
- [Writeback and existing-only sync receipts](writeback-and-sync-receipts.json) · [final verification](final-verification.json)
- [17 live preview checks and screenshots](live-previews/manifest.json)

## Verified result

| Check | Result |
| --- | --- |
| Existing Salesforce Contacts updated | 50 |
| Intended field values written and exactly matched on fresh readback | 150/150 |
| Field API names | `Dynamic_Hook__c`, `Persona_Pain__c`, `Persona_Solution__c` |
| Contact/field edit permission | Contact and all three fields updateable; each field length 32,768 |
| Changed-only writes | All three values differed for each selected Contact; no other fields sent |
| Other selected-contact business fields compared | 14 fields per Contact; no differences |
| Other existing account Contacts compared | 10, unchanged across all 17 queried fields |
| Current existing Nooks/CRM ID matches checked immediately before sync | 50/50, unique matches under H&R Block |
| Nooks sync results | 50 successes, each `created:false`, same prospect ID; zero errors |
| Current unsent drafts checked | 46/46 retain all three expected merge fields; subject, bodies, recipients and draft status unchanged |
| Current sequence task records | 47; task identity, action, owner, due date, status and completion state unchanged |
| Sequence enrollments | 47, comprising 46 active and Rob Horrobin finished; same membership/state as before |
| Sequence template | Subject, body and update timestamp unchanged; same one manual-email step |
| Actual Nooks sequence-template previews | 17 contacts; 51/51 complete rendered paragraphs exactly match the intended fields |
| Sequence visibility | Enabled/unarchived, still private and owned by Vinnie |
| Delivery | Zero delivered emails; no email or test-email send tool invoked |
| Prohibited mutations | No create, enroll, unenroll, draft override or template edit performed |

The 14 compared business fields were Id, AccountId, Name, FirstName, LastName, Title, Email, Phone, MobilePhone, Department, OwnerId, LinkedIn_URL__c, HasOptedOutOfEmail and IsEmailBounced. This is a comparison of the explicit baseline fields, not a claim that every unqueried Salesforce field or expected system modification timestamp stayed unchanged. The connector’s Contact schema does not expose LeadSource or Description; the first read containing them failed without a write, then the query was corrected using the schema.

## What changed in the copy

Every contact has a supported observation, one process question and a concrete explanation of useful preparation/check/review work. The copy is no longer centered on proposing evaluations. Internal research notes and ownership caveats were removed from the prospect-facing fields and retained separately.

Examples of distinct substance: Bob receives a brokerage discrepancy list after existing Azure extraction; Subin can inspect table layout versus field-selection errors through APIs before Atlas checks; Maggie’s Finance Forward angle is a common preparation standard; Aubrey’s is corporate-tax reconciliation support; Tiffany’s is visibility across review packages; David’s is a draft advisory brief; Alison’s is selected tax-form version comparison; Brian’s is the evidence-and-correction interaction.

Every full email was read with its greeting, CTA and signature. The first batch review led to refinements for 35 contacts, all reread before writing. No identical field text remains. Emails are 88–106 whitespace-counted words in the saved existing-draft/template previews; the 100–140-word request was treated as a guide, without adding filler. Kyle’s saved draft includes his existing appended signature.

## Product evidence and limits

Current first-party Reducto Atlas MCP `get_workflows_context` product and node guidance was retrieved November 17. It supports classification/extraction, grouping, configured comparisons, conditional handling, source-linked human review and Agent work over fields/source documents. This is the basis for the Atlas preparation workflows. The underlying API capability was separately checked against official [citations documentation](https://docs.reducto.ai/configs/extract/citations) and [table output documentation](https://docs.reducto.ai/configs/parse/table-output-formats). Full returned product guidance and web source results are preserved in the baseline.

The messages distinguish API-provided fields/source references from Atlas packet checks and review. They do not promise an embedded Atlas interface, native H&R Block/Azure/Fabric/Coupa integrations, retention/security guarantees, autonomous tax or banking decisions, measured savings, or automatic completeness beyond an agreed expected list. Agent-written briefs remain drafts for professional review. No private customer documents were uploaded.

## Source coverage and caveats

The original November 12 Deepline/Nooks lead research was read for each selected person, together with current account context, historical customer conversations, and every current Salesforce field value. Existing source evidence was used first; the target list was not re-enriched or expanded. A public search refreshed material gaps for Lauren Fallon and Ben Kite. Lauren’s affiliation and a secondary DIY title were corroborated, but neither individual document ownership nor Ben’s specific current document scope was established. Their copy therefore uses a role-based process question; those limitations remain in the rationale file.

Historical events are not presented as new triggers. In particular, Bob’s June/July statements and September timing pause do not establish current purchase intent, budget, customer commitments or a reopened opportunity. Older role statements retain their dates and caveats outside the email.

## Rendering scope and existing exceptions

The 50 finished emails are locally assembled using the actual existing draft text where one exists and the existing sequence template otherwise. They are not 50 live Nooks renders. Actual UI checks covered Bob, Ian Campbell, Nicole, Nathan Rigney, Kyle, Chris, Jason, Sameer, Rob, Vijay, Rajan, Helen, Ben, Liji, Subin, Nathan Hyde and Maggie. Each complete three-field paragraph matched in the Nooks accessibility output. Nine representative screenshots are saved; Maggie’s screenshot is partially scrolled, while all three complete paragraphs were checked in accessibility text.

The general sequence preview falls back to the Salesforce name `Kyledonaldson`; Kyle’s actual existing task draft was separately read via MCP and still starts `Hi Kyle,` with all three merge fields. That pre-existing override was preserved. Nooks may append the saved sender signature in the composer; signatures were not edited.

Aditya Thadani, Jeff Herman and Vivek K S still lack valid work addresses and remain unenrolled, as before. Rob remains finished/skipped with no current draft. All four still received the three Salesforce field updates and an existing-prospect sync. These pre-existing conditions did not block this rewrite; no new enrollment or suppression decision was made.

The desktop preview tool failed to initialize. Read-only macOS browser accessibility provided the live checks instead. Initial search attempts and one transient preview produced no verified capture; only the 17 successful exact matches are counted. No unsupported preview-success claim is included.

## Persistence

Deliverables and source/verification evidence are saved in this canonical private account folder. Visible active-turn conversation messages are merged into the existing chat archive; the final reply necessarily occurs after that capture and remains a documented coverage gap. The original pasted request is preserved separately. Final GitHub synchronization is reported only after the workspace script verifies its remote head.
