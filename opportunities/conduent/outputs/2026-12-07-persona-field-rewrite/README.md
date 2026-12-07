# Conduent persona field rewrite — December 7, 2026

**[Read all 44 revised emails](all-44-emails.md)** (each with the previous Nov 17 copy collapsed underneath).

## Request

Vinnie said the Dynamic Hook and Persona Solution values needed work, asked for a thorough review of the ~44 contacts he added to the Conduent Nooks sequence, and asked to revise Dynamic Hook, Persona Pain and Persona Solution in Salesforce. Goal: the recipient should want to keep talking to us.

## Cohort

[Conduent - Atlas & Document Agents](https://app2.nooks.in/workspaces/Qg6DCoFr0iccSjMI/sep/sequences/c40733bc-dd09-4da2-9024-1b8c72d56f50) has 44 enrollments, all active, all on step 1 (manual email), 0 delivered (`nooks-sequence-states-before.json`). Before this rewrite, all 44 contacts still carried the Nov 17 copy (last modified 2026-11-17).

## Review verdict: all 44 needed work

- **Hooks** recited résumés or credentials ("Your finance and accounting background includes both CPA and CFA qualifications", "You bring a CFO background", "Your application-development background includes engineering recruitment"), cited third-party listings ("The 2024 Alabama contract-review agenda names you"), or restated company capability ("Conduent's document automation already covers capture, recognition and workflow routing").
- **Pain** questions were abstract and hard to answer ("how do you distinguish an answer that looks right from one a reviewer can verify?").
- **Solutions** repeated one jargon paragraph ("Reducto Atlas can… configured checks… discrepancy list… while the decision stays with…") and never said plainly what Reducto reads and returns.

## Rules applied (same as Marsh and H&R Block today)

- **Hook:** one short, true observation about current work or an attributable activity. 19 contacts now open on their own recent Conduent article, webinar, post or video (for example Anna Sever's Nov 5 "Medicaid Y2K" piece, Denise Adaway's Oct 9 SNAP payment accuracy piece, Marco Mejía's "automation plateau", Michele Romeo's HITRUST i1 article). Executives get a hook from the Nov 5 Q3 results (AI Center of Excellence, automaker audit engagement, Gemini in Viewpoint). Where only the role is known, a concrete observation about the documents in that role.
- **Pain:** one easy question about time or manual work on named documents (amendments, pay stubs, faxed lab reports, prior authorization forms, plan documents, POs and invoices).
- **Solution:** two sentences. What Reducto reads and returns (structured data with page citations), then why it matters for that person's job, tied back to their own stated priority where possible. No "Atlas" jargon, no measured savings, no claimed existing integrations.
- Assembled emails run 85–110 words. No em dashes or semicolons.

Evidence: the [Nov 12 individual research](../2026-11-12-conduent-prospecting/conduent-50-contact-research.md) plus a fresh read on Dec 7 of 18 public Conduent pages (article titles, dates and points, and the Nov 5 Q3 2026 results release). No paid research.

## Writes and verification

- **Salesforce:** 44 Contacts updated via Deepline `salesforce_update_contact` (Vinnie's Salesforce connection), only `Dynamic_Hook__c`, `Persona_Pain__c`, `Persona_Solution__c`. Fresh readback: **44/44 exact match** on all three fields; FirstName, LastName, Title, Email and AccountId unchanged. Files: `salesforce-before.json`, `salesforce-after.json`, `salesforce-write-receipts.json`, `finished-fields.csv`, `new-fields.json`.
- **Nooks:** `syncProspects` on the 44 IDs returned 44 × created:false, 0 errors (`nooks-sync-receipt.json`). The rendered draft was not previewed in Nooks in this session. No enrollments, sends, test sends or template edits.
- Not touched: the six unenrolled Nov 17 targets (Jitender Bhatia, Mani Mangalathumadam, Anthony Joy Ajero, Vaibhav Kotangale, Steve Baker, Satyavir Singh) keep their Nov 17 copy.

## Check before sending

- **Greeting names and title labels: fixed Dec 7 at Vinnie's request.** First names set to Santhosh (last name Panchapakesan Subramanian), Livingston (Samuel Johnson) and Hem (Prakash Sharma), matching the names their work emails use. Research labels removed from five titles: Bill Nicholson "General Manager, Document Management & Automation and Health Solutions Plus", Gloree Centeno "Senior Director, Commercial Client Implementations" (title still secondary-source), Salvatore Mancuso "Vice President, eDiscovery Operations and Products", Varun Khosla "Strategy Consultant" (Conduent author page; a directory lists Director, Corporate Strategy), Vik Thakur "Senior Director, Solutions" (current event speaker page). Readback: 44/44 contacts match expected values with no other field changes; Nooks sync 8 × created:false, 0 errors; Santhosh's Nooks prospect shows the new first name. Files: `name-title-fix-receipts.json`, `salesforce-after-name-title-fix.json`, `nooks-sync-receipt-name-title-fix.json`.
- **Dated or role-dependent hooks:** Narayanan Sundaresan "Congrats on the CITO role" (effective Sept 14, 2026). Michele Romeo congratulates the July 2026 HITRUST i1 result she wrote about. Matthew Riggs references his 2024 career video (later reposted by Conduent). Elham Ashoori's hook rests on her earlier retrieval research. Shiv Desai's hook avoids his unconfirmed "CFO, Commercial Solutions" title. Livingston Samuel Johnson's PBM focus is provider-reported.
- **Prior touches:** Ericka Browne and Jim Madole received event invitations in late October with no reply recorded.
