# Filipe follow-up — POD requirements received

Status: unsent draft, revised 2026-10-28T17:58:38Z. Supersedes the earlier checklist wording, which still requested POD identifiers. User requested bullets beginning with the action owners. Source: [Filipe's requirements email](../sources/email/2026-10-28-filipe-pod-requirements.md).

## Email

Hey Filipe,

Thanks for sending the files and clarifying the POD requirements. We’ve created the initial parsing pipelines, and the table results look promising.

Next Steps:

- **Filipe:** Confirm the required fields and expected WMS output for the warehouse delivery notes/invoices, and share estimated monthly volumes and typical page counts for both use cases.
- **Vinnie and Ryan:** Configure and test the POD workflow to split at separator pages and extract the barcode ID from the first page of each packet.
- **Vinnie and Ryan:** Validate the warehouse tables against the requirements, fine-tune the schemas where needed, and share sample outputs and pricing for both use cases.
- **Filipe, Vinnie and Ryan:** Review the results with the relevant operations owners, agree accuracy, completeness and processing-time criteria, and confirm how the outputs will pass into DHL’s automation.
- **Filipe:** Confirm the status of the POC agreement and any outstanding security questions.

Could you share the warehouse requirements by Friday, October 30? Would Friday or early next week work for a results review with you and Alexandre, including Antonella for the POD workflow?

Best,
Vinnie

## Scope and limits

Initial favorable parsing results are user-reported, not independently scored. The POD case is separator-based packet splitting plus first-page barcode extraction; DHL owns matching to TMS metadata. PDF/page-range output contract, failure handling and acceptance remain to be agreed. Warehouse output requirements remain open. No numeric targets or new delivery commitments are asserted. Proposed dates are requests. No email, Gmail draft, CRM record or calendar event was changed.
