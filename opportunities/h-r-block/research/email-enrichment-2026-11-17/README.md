# H&R Block email enrichment and enrollment — November 17, 2026

**33 of the 36 approved missing-email contacts now have validated H&R Block work addresses, saved to Salesforce and Nooks, and are enrolled.** The sequence now contains 47 of the original 50 researched contacts: 46 active and Rob Horrobin finished with a skipped task. Three remain unenrolled because no valid company work email was obtained. No emails were sent.

[Open the Nooks sequence](https://app2.nooks.in/workspaces/Qg6DCoFr0iccSjMI/sep/sequences/a6cd0771-6109-4459-a325-b1216350b888) · [All 50 contact statuses, work emails and personalized fields](../../outputs/01a1d11b-073d-7b50-9eb0-a3ee1d454e40/hrblock-50-enrollment-status-2026-11-17.csv) · [Complete 36-contact enrichment result](final-36-email-results.csv)

## Held contacts

| Contact | Why no enrollment was made |
| --- | --- |
| [Aditya Thadani](https://www.linkedin.com/in/adityathadani) | H&R Block mailbox candidates failed verification. A university address was excluded. Salesforce and Nooks email fields remain blank. |
| [Jeff Herman](https://www.linkedin.com/in/jeff-herman) | The H&R Block mailbox candidate was invalid. A different-company address was excluded. Salesforce and Nooks email fields remain blank. |
| [Vivek K S](https://in.linkedin.com/in/vivek-ks) | No verified work mailbox returned from the checked sources. Salesforce and Nooks email fields remain blank. |

Do not substitute unrelated-company, university or unverified pattern addresses to reach 50. The user’s approval for work-email enrichment, validated-address writeback and enrollment of these same three remains valid if reliable new data becomes available. Enrollment still requires a valid email in Nooks.

## Evidence and verification

- Matched all 36 approved identities to their existing Salesforce Contact and Nooks prospect IDs. Before lookup, Salesforce showed 36 blank Email fields and no email opt-out flag on those contacts.
- Ran a three-person pilot with the maintained Deepline email waterfall. All three returned validated hrblock.com addresses. Ran the other 33 once, keeping the pilot identities out of the second run. It returned 29 additional validated addresses and four misses.
- Checked the misses with complementary sources. ContactOut returned an academic address for Aditya; it was excluded. A provider-returned hrblock.net candidate failed Kitt validation and was excluded. Native enrichment returned four empty person payloads; its empty-result projection issue was diagnosed from saved evidence without repeating paid calls. See [recovery details](native-fallback-recovery.md).
- FullEnrich returned David Longnecker’s profile-matched `dave@hrblock.com` address as deliverable. Kitt independently confirmed it valid with valid identity and SMTP signals. It became the 33rd accepted work address. Other out-of-company or invalid FullEnrich candidates were excluded.
- Tried the approved Nooks email-enrichment operation for the last three existing records, with no phone enrichment. Although the operation returned “updated,” subsequent Salesforce and Nooks readback still showed no primary email. None was enrolled and no unverified address remained in their Email fields.
- A targeted connected Gmail search found no correspondence supplying work addresses for the last three. The connected Salesforce Lead schema did not expose an Email field, so no Lead-email read was attempted.
- Salesforce returned the intended values for all updates; a narrow final readback confirms 33 populated Email fields and three blank among the approved 36. Nooks sync returned existing prospect IDs with no new prospect creation; address readback matched each accepted value before enrollment.
- Final Nooks sequence pagination exhausted at 25 + 22 records. The exact set matches the original researched 50 minus the held three. All 33 new enrollments are active. The sequence remains enabled and private under Vinnie Vaswani. Only its manual email step is present; delivered count is zero.
- Before David’s final enrollment, task pagination verified 45 ready manual drafts and one skipped task. David’s enrollment is active on that same manual email step. No send action was invoked.

Rob’s skipped task remains unchanged. Salesforce exposes neither an email opt-out nor a bounce flag on his Contact, and Nooks does not expose the skip reason here. No restart or suppression bypass was attempted.

The three personalized Salesforce fields were preserved. The CSV carries their previously verified November 16 values and role caveats, together with current email/enrollment status. Existing addresses for the original 14 are labelled as existing CRM addresses rather than newly validated.

## Runs, source material and spend

[Three-contact pilot](https://code.deepline.com/dashboard/plays/prebuilt%2Fperson-to-email-batch?runId=play%2Fprebuilt%2Fperson-to-email-batch%2Frun%2F20261117t201316-068-94c41c68-caller-1dec20d863b26a28cf078a19f479035e3ede9117e703c743d5fdd490b194abd2) · [33-contact main lookup](https://code.deepline.com/dashboard/plays/prebuilt%2Fperson-to-email-batch?runId=play%2Fprebuilt%2Fperson-to-email-batch%2Frun%2F20261117t201518-628-28698244-caller-010b01e693c2508bbc8f36997f7ad53181ec780ed26a293dd2341af593bab409)

The main lookup completed with all 33 result rows. The CLI’s 90-second wait ended shortly before the run completed; the existing run was inspected and exported rather than restarted. Full source outputs, provider contracts, input IDs, validation records, original lookup rows, and [final CRM/Nooks readback](final-crm-nooks-verification.json) are preserved in this folder. [Your explicit approval](approval.json) resolved the earlier automatic approval-review block.

Final Deepline spend: **6.47 credits**. [Settled breakdown](spend-summary.json). This includes 0.07 credits for the Native fallback run despite zero provider-match charges. Nooks did not expose credit usage for its own enrichment operation; that is not included in the Deepline total.

[Exception research and current-employer source checks](exception-evidence.md). Provider timestamps are UTC; user-facing date is November 17, 2026, America/New_York. Verification describes the retrieved state and provider checks, not guaranteed future delivery. No phone enrichment or email sending was requested or performed by this workflow. All files are stored in the authorized private opportunity workspace.
