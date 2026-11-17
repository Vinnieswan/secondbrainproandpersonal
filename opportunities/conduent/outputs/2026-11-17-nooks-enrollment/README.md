# Conduent sequence enrollment — November 17, 2026

44 of the researched 50 are enrolled in [Conduent - Atlas & Document Agents](https://app2.nooks.in/workspaces/Qg6DCoFr0iccSjMI/sep/sequences/c40733bc-dd09-4da2-9024-1b8c72d56f50). All 44 have active enrollments and ready, unsent manual-email drafts. No emails were sent.

Salesforce re-read confirmed all 50 target Contacts, all 150 Dynamic Hook / Persona Pain / Persona Solution values present, 45 work-email addresses (42 newly validated and saved today plus three pre-existing), and no populated do-not-contact, email-opt-out or do-not-call flags among these 50. Exact Salesforce IDs were used throughout; other account Contacts were not changed.

## Pending six

| Contact | Reason | Next action |
|---|---|---|
| Jitender Bhatia | Nooks refused ending James Gashi's existing exclusive enrollment because the authenticated user lacks ownership permission. | James or a Nooks admin must end the existing enrollment before the Conduent enrollment can proceed. User approval to move him was already provided. |
| Mani Mangalathumadam | No verified Conduent email found. Historical name/email spelling caveat retained. | Confirm identity/spelling and obtain a verified current work email. |
| Anthony Joy Ajero | No verified Conduent email found. | Obtain a verified current work email. |
| Vaibhav Kotangale | No verified Conduent email found. | Obtain a verified current work email. |
| Steve Baker | No verified Conduent email found. A provider returned a Xerox address, rejected for domain mismatch. | Confirm current role and obtain a verified Conduent work email. |
| Satyavir Singh | No verified Conduent email found. | Obtain a verified current work email. |

Nooks rejected enrollment without a valid email even when paused. These six remain Salesforce Contacts and Nooks prospects; they are not counted as enrolled.

## Changes and verification

- Ended Vinnie's two old Ericka Browne enrollments and Jim Madole's old enrollment, as explicitly approved. Their new Conduent enrollments are active. Jitender's ownership denial was not bypassed.
- Ran Deepline's person-to-email batch Play for the 47 missing-email contacts, using names, company/domain and available LinkedIn URLs. No Salesforce or Nooks IDs were sent as provider input.
- Five-contact pilot: five valid addresses, 0.72 credits. Remaining 42: 37 valid addresses, 6.97 credits. Additional explicitly approved Datagma lookup for the five misses: five NotFound outcomes, 0.04 credits, no Kitt call needed. **Total: 7.73 of the approved 20 credits.**
- Only validated conduent.com addresses were written to previously blank Salesforce Email fields. Re-read Salesforce, synced exact CRM IDs to existing Nooks prospects, verified addresses, then enrolled. Invalid candidates, former-company addresses and lookup misses were not written.
- Final Nooks verification exhausted both enrollment pages (25 + 19) and both task pages (25 + 19). All 44 states are active, have one ready manual-email draft each, and use the immediate first step. Sequence delivered count is zero.
- Each stored draft includes the screenshot's three merge fields. Stored MCP drafts retain merge tokens. The prior November 16 UI preview verified these fields render from Salesforce for Jitender; no additional UI preview of every newly enrolled contact was performed today.

## Files and evidence

- [All 50 outcomes, CRM/prospect/enrollment/task IDs](enrollment-status.csv)
- [Structured results](enrollment-status.json)
- [Full Nooks/Salesforce readback and write receipts](../../sources/nooks/2026-11-17-enrollment/final-verification.json)
- [Deepline inputs, result exports, billing and provenance](../../sources/nooks/2026-11-17-enrollment/)
- [Personalized field text, Salesforce record links and research lineage](../2026-11-16-salesforce-messaging/README.md)
- [Original 50-person research](../2026-11-12-conduent-prospecting/README.md)

The original role-confidence and account-workflow caveats remain. Provider mailbox validation supports deliverability, not confirmation of employment, remit or customer pain. The first 42-contact CLI wait timed out without cancelling its run; remaining-final.json is the complete 42-row export, and the earlier timeout/partial snapshots are retained as intermediate evidence.

