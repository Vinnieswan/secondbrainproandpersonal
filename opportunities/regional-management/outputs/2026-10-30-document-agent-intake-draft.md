# Document agent intake — draft answers

Source: Codex conversation 01a18df2-4dae-76ce-883f-b252279980fe, October 30, 2026. User supplied form questions; assistant-authored answers. The form was not submitted. Product fit and success criteria are proposals for internal technical validation.

1. **What does the customer do, and which team are we working with?**

   Regional Management is a consumer lender that collects identity, address, income, and vehicle documentation as part of loan origination. We’re working with Prabhash Verma on automating document collection and review; the users involved are borrowers submitting documents and internal underwriters reviewing them.

2. **How do they use Reducto today?**

   Prabhash is evaluating Reducto in the sandbox using the classification and extraction APIs. Documents include driver’s licenses, passports, utility bills, bank statements, leases, pay stubs, W-2s, 1099s, and vehicle title, registration, and insurance documents.

   The intended output is normalized JSON that feeds Regional Management’s underwriting engine. Their current document review process is manual; the automated workflow is still being designed.

3. **What task could a document agent complete for them?**

   Take a customer-uploaded document, its requested category, Regional Management’s acceptance policy, and relevant application data. Determine whether the document satisfies the policy, extract the required information, and flag discrepancies or concerning details—even when those details fall outside the requested extraction fields.

   For example, recognize that a SoFi marketing mailer is not acceptable proof of address despite containing an address; assess whether a lease meets their requirements; or flag a driver’s-license date of birth that differs from the application.

   Return structured JSON containing the document type, extracted values, an acceptance or review recommendation, reasons for any flags, confidence scores, and citations to the supporting document regions. This is a strong document-agent candidate because Prabhash wants to express policy and handle many document variants without writing exhaustive if/else rules.

4. **What would a successful result look like?**

   A usable result would give the customer prompt, actionable feedback when a submission is unacceptable and provide underwriters with structured data and an evidence-backed explanation of anything requiring review.

   Acceptance checks should cover the requested document category, policy eligibility, required information, and consistency with application data. Clear failures should request a replacement document; ambiguous cases, low-confidence extractions, and unexplained discrepancies should go to human review. Regional Management retains ownership of underwriting decisions.

   An illustrative output for the SoFi example would be: **“Replacement required: marketing mailer does not satisfy proof-of-address policy,”** with the identified document type and supporting citations.

   Technical validation should establish policy adherence, response time, and review thresholds. Authenticity and AI-generated-document verification require a separate solution, as discussed on the call. The customer wants architecture and vendor direction by December 2026, targeting launch in late Q1 or early Q2 2027.
