# H&R Block Salesforce personalization — November 16, 2026

Completed the user-authorized Salesforce Contact field writeback for the researched 50-person list. Updated 14 existing Contacts and created 36 under H&R Block (`001fn00000ee0K1AAI`). All 150 requested field values were read back and compared exactly.

Fields: Dynamic Hook (`Dynamic_Hook__c`), Persona Pain (`Persona_Pain__c`) and Persona Solution (`Persona_Solution__c`). Each of the 50 values in each field is individually authored and distinct. Hooks refer to the person’s work, prior relationship or explicitly provisional role connection. Pain and solution text frame discovery or a bounded evaluation rather than asserting a confirmed unsolved workflow or purchase intent.

The first user request authorized filling these fields. A subsequent user request explicitly authorized creating the remaining 36 under H&R Block and required contact-specific tailoring.

## Source and matching coverage

Provider: Salesforce Agentforce Sales MCP. Metadata was read for Contact and Account. The three custom fields are createable/updateable text areas with 32,768-character limits. LastName was the only required createable field.

Resolved the account by exact name. An account-scoped read returned 24 existing Contacts. Exact-name and LinkedIn SOQL searches across Contacts confirmed 14 matches from the 50. Nooks CRM IDs, normalized LinkedIn URLs and the verified account association supported record matching, including Vin/Vinayak, Ben/Benjamin, Chris/Christopher and Rajan John/John Rajan.

A getRecords IN-filter attempt did not apply the intended filter and returned an unrelated bounded set. Those results were discarded and were not used for matching or writes. Correctly scoped SOQL was then used and returned a complete 14-record match set.

The Salesforce skill’s referenced provider-api-rules.md was unavailable in the installed package and repository search. Live object metadata and the exposed v2 tool contracts were used for this operation. No missing reference was treated as authorization to change other fields.

## Writes and verification

Existing records: only the three requested custom fields were changed. All were blank before the writes. New records: known first/last names, H&R Block AccountId, the three fields, confirmed profile links where available and evidence-supported title values were used. No guessed email or phone was added. Descriptive/unconfirmed formal titles were omitted for Andrew Bussone, Brian Bustos and Bruce Daise; role caveats remain in the evidence archive.

The final account read returned 60 Contacts, reflecting the initial 24 plus 36 created. All 50 target IDs are unique and assigned to H&R Block. All 150 personalization values match the prepared text. Creation identity/profile/title fields were also checked. The other ten existing Contacts retained their prior values in the three personalization fields. No validation failures remained.

No email, sequence enrollment or Agentforce Lead Nurturing assignment was performed.

## Contact records

| Contact | Action | Salesforce |
|---|---|---|
| Bob Crawford | Updated | [Open contact](https://reducto.my.salesforce.com/lightning/r/Contact/003fn00000G0H9hAAF/view) |
| Liji Thomas | Created | [Open contact](https://reducto.my.salesforce.com/lightning/r/Contact/003an000010i98jAAA/view) |
| Vin Kamat | Updated | [Open contact](https://reducto.my.salesforce.com/lightning/r/Contact/003fn00000G0NeWAAV/view) |
| Aditya Thadani | Created | [Open contact](https://reducto.my.salesforce.com/lightning/r/Contact/003an000010gIbCAAU/view) |
| Nathan Hyde | Created | [Open contact](https://reducto.my.salesforce.com/lightning/r/Contact/003an000010hGNfAAM/view) |
| Ian Campbell | Updated | [Open contact](https://reducto.my.salesforce.com/lightning/r/Contact/003fn00000G0NeRAAV/view) |
| Nicole Chang | Updated | [Open contact](https://reducto.my.salesforce.com/lightning/r/Contact/003fn00000G0IDRAA3/view) |
| Nathan Rigney | Updated | [Open contact](https://reducto.my.salesforce.com/lightning/r/Contact/003fn00000G0IFiAAN/view) |
| Subin Krishna C | Created | [Open contact](https://reducto.my.salesforce.com/lightning/r/Contact/003an000010gY00AAE/view) |
| Maggie Griffith | Created | [Open contact](https://reducto.my.salesforce.com/lightning/r/Contact/003an000010i9DZAAY/view) |
| Kyle Donaldson | Updated | [Open contact](https://reducto.my.salesforce.com/lightning/r/Contact/003fn00000G0NeBAAV/view) |
| Chris Linderwell | Updated | [Open contact](https://reducto.my.salesforce.com/lightning/r/Contact/003fn00000G0NeAAAV/view) |
| Jason Lenhart | Updated | [Open contact](https://reducto.my.salesforce.com/lightning/r/Contact/003fn00000G0NeNAAV/view) |
| Sameer Agarwal | Updated | [Open contact](https://reducto.my.salesforce.com/lightning/r/Contact/003fn00000G0NePAAV/view) |
| Rob Horrobin | Updated | [Open contact](https://reducto.my.salesforce.com/lightning/r/Contact/003fn00000G0NeYAAV/view) |
| Janae Nicholson | Created | [Open contact](https://reducto.my.salesforce.com/lightning/r/Contact/003an000010i9FBAAY/view) |
| Vijay Velusamy | Updated | [Open contact](https://reducto.my.salesforce.com/lightning/r/Contact/003fn00000G0NvqAAF/view) |
| Maria Clarissa Fionalita 房珊珊 | Created | [Open contact](https://reducto.my.salesforce.com/lightning/r/Contact/003an000010h2R7AAI/view) |
| Aditya Ajith | Created | [Open contact](https://reducto.my.salesforce.com/lightning/r/Contact/003an000010hSJuAAM/view) |
| Van Cline | Created | [Open contact](https://reducto.my.salesforce.com/lightning/r/Contact/003an000010i3gPAAQ/view) |
| David Longnecker | Created | [Open contact](https://reducto.my.salesforce.com/lightning/r/Contact/003an000010i9LdAAI/view) |
| Melissa Alger | Created | [Open contact](https://reducto.my.salesforce.com/lightning/r/Contact/003an000010gtpDAAQ/view) |
| Julia Starchevsky | Created | [Open contact](https://reducto.my.salesforce.com/lightning/r/Contact/003an000010gs5CAAQ/view) |
| Mark Darling | Created | [Open contact](https://reducto.my.salesforce.com/lightning/r/Contact/003an000010hlOCAAY/view) |
| Piritta van Rijn | Created | [Open contact](https://reducto.my.salesforce.com/lightning/r/Contact/003an000010i2oqAAA/view) |
| Scott Manuel | Created | [Open contact](https://reducto.my.salesforce.com/lightning/r/Contact/003an000010i9ThAAI/view) |
| Aubrey Holden | Created | [Open contact](https://reducto.my.salesforce.com/lightning/r/Contact/003an000010gmMMAAY/view) |
| Cheyanne Swarthout | Created | [Open contact](https://reducto.my.salesforce.com/lightning/r/Contact/003an000010hXzZAAU/view) |
| Kevin Kelley | Created | [Open contact](https://reducto.my.salesforce.com/lightning/r/Contact/003an000010hjHWAAY/view) |
| Bernard Jansen | Created | [Open contact](https://reducto.my.salesforce.com/lightning/r/Contact/003an000010i9VJAAY/view) |
| Andy Phillips | Created | [Open contact](https://reducto.my.salesforce.com/lightning/r/Contact/003an000010i9ezAAA/view) |
| Alison Flores | Created | [Open contact](https://reducto.my.salesforce.com/lightning/r/Contact/003an000010hxFeAAI/view) |
| John Towle | Created | [Open contact](https://reducto.my.salesforce.com/lightning/r/Contact/003an000010hXWXAA2/view) |
| Gina Donnici | Created | [Open contact](https://reducto.my.salesforce.com/lightning/r/Contact/003an000010hPx9AAE/view) |
| Lauren Fallon | Created | [Open contact](https://reducto.my.salesforce.com/lightning/r/Contact/003an000010hwuiAAA/view) |
| Jeff Herman | Created | [Open contact](https://reducto.my.salesforce.com/lightning/r/Contact/003an000010i9jpAAA/view) |
| Ian Thompson | Created | [Open contact](https://reducto.my.salesforce.com/lightning/r/Contact/003an000010i9yLAAQ/view) |
| Mark White | Created | [Open contact](https://reducto.my.salesforce.com/lightning/r/Contact/003an000010h4sgAAA/view) |
| Vivek K S | Created | [Open contact](https://reducto.my.salesforce.com/lightning/r/Contact/003an000010i46LAAQ/view) |
| Rajan John | Updated | [Open contact](https://reducto.my.salesforce.com/lightning/r/Contact/003fn00000G0NeXAAV/view) |
| Helen Robb | Updated | [Open contact](https://reducto.my.salesforce.com/lightning/r/Contact/003fn00000G0NwpAAF/view) |
| Andrew Bussone | Created | [Open contact](https://reducto.my.salesforce.com/lightning/r/Contact/003an000010i7lHAAQ/view) |
| Bruce Daise | Created | [Open contact](https://reducto.my.salesforce.com/lightning/r/Contact/003an000010gqJTAAY/view) |
| Dara Redler | Created | [Open contact](https://reducto.my.salesforce.com/lightning/r/Contact/003an000010hKW4AAM/view) |
| Phillip Miller | Created | [Open contact](https://reducto.my.salesforce.com/lightning/r/Contact/003an000010gacvAAA/view) |
| Monika Mehrotra | Created | [Open contact](https://reducto.my.salesforce.com/lightning/r/Contact/003an000010iA6PAAU/view) |
| Tiffany Mason | Created | [Open contact](https://reducto.my.salesforce.com/lightning/r/Contact/003an000010hrqAAAQ/view) |
| Brian Bustos | Created | [Open contact](https://reducto.my.salesforce.com/lightning/r/Contact/003an000010hSYUAA2/view) |
| Mike Halvorsen | Created | [Open contact](https://reducto.my.salesforce.com/lightning/r/Contact/003an000010gF2DAAU/view) |
| Ben Kite | Updated | [Open contact](https://reducto.my.salesforce.com/lightning/r/Contact/003fn00000G0NeVAAV/view) |

## Saved evidence

- contacts-before.json: initial 24-record account snapshot with existing values.
- identity-matches-before.json and precreate-duplicate-check.json: correctly filtered, complete target lookups.
- update-receipts.json and create-receipts.json: provider success responses and returned values.
- contacts-after.json and verification.json: complete final readback and exact comparison result.
- personalization-completed-50.json: final target IDs, tailored values, source dates and role caveats.
- planning/: original drafts and the 36 initially missing records, retained as historical planning evidence.

Final readback retrieved: 2026-11-16T17:58:09.855Z. Public-role evidence remains dated to the November 12 research and its original sources. This writeback does not independently refresh all titles or establish customer buying intent.
