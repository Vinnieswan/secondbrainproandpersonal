# Atlas student-loan underwriting proposal — recovered answer

Source: assistant final answer in “Outline student loan underwriting”, thread `01a17f1c-94a3-7677-9a42-fcd5f2fcd0fa`, October 27, 2026. Recovered 2026-10-28T15:13:25.423Z from the Codex app. The following answer is preserved verbatim; proposals and numerical examples are not Ascent-approved underwriting policy. No original filesystem file existed.

---

**For Ascent, I’d pitch Atlas as a workflow that turns a borrower’s documents into an underwriting recommendation—with the evidence, calculations, and outstanding issues attached.** The underwriter’s questions are: Is this applicant eligible? How much can we lend? What supports repayment? Is the information reliable?

This fits what Ascent already described: manual review of roughly 24,000–30,000+ income documents per academic year, difficult transcript formats, and interest in a student-loan version of the Atlas workflow. [September discovery notes](https://notes.granola.ai/d/72455591-9b18-4340-8cfc-89c821090ecb)

I’m treating this as U.S. private student lending. The framework below is a proposed underwriting workflow; Ascent would supply its actual credit rules and thresholds.

**First, I would identify the loan product.** That determines which documents and variables matter:

| Loan type | Main underwriting question |
|---|---|
| **Cosigned loan** | Do the student and cosigner meet the product’s requirements, and does the cosigner have sufficient creditworthiness and repayment capacity? |
| **Non-cosigned, credit-based loan** | Does the student independently have sufficient verified income, credit history, and repayment capacity? |
| **Non-cosigned, outcomes-based loan** | Does the student meet academic and program requirements, and qualify under the lender’s approved model of future repayment capacity? |

This distinction matters at Ascent: its published requirements include income tests for cosigners and credit-based borrowers, while its outcomes-based product evaluates factors including school, program, graduation date, major, GPA, and academic progress. A student with little current income can therefore require a different evaluation path. [Income requirements](https://www.ascentfunding.com/faq/308753/) · [Non-cosigned products](https://www.ascentfunding.com/college-loans/no-cosigner/)

**These are the documents and values I would want in the borrower file.** The exact document set depends on the product, applicant, and verification requirements; some evidence can arrive through verified data feeds.

| Document or source | Values to capture | What I use them to decide |
|---|---|---|
| **Loan application** | Applicant and cosigner identities; school; degree/program; academic period; requested amount; stated income; employment; housing payment; selected repayment plan | Establish the request and compare applicant statements against supporting evidence. |
| **Government ID and applicable residency documents** | Legal name; date of birth; document type; issuer; expiration; applicable residency status | Verify identity, legal capacity, and product eligibility. Match the person across documents. |
| **Academic transcript** | Student and school identifiers; degree; major; term dates; **cumulative and term GPA separately**; GPA scale; credits attempted, earned, and transferred; academic standing; graduation information if present | Verify academic qualifications and progress. Identify inconsistencies or information requiring school confirmation. |
| **Enrollment verification / school certification** | Eligible institution; current enrollment intensity; academic year; program; grade level; expected graduation; certified loan amount and disbursement dates | Confirm current enrollment and the school’s approval of the funding amount and timing. A historical transcript alone does not establish current enrollment. |
| **Cost-of-attendance statement, tuition bill, and financial-aid award** | Tuition; fees; other eligible attendance costs; scholarships; grants; other loans; relevant academic period | Calculate the remaining funding need and prevent lending above applicable limits. A tuition bill alone may omit eligible living expenses. |
| **Recent pay stubs and employment verification** | Employer; pay dates and periods; pay frequency; base gross pay; overtime/bonus/commission; year-to-date earnings; deductions; employment status and start date | Calculate qualifying recurring income and assess continuity. Separate stable earnings from variable or one-time pay. |
| **W-2s** | Tax year; employer; employee identity; wages and relevant compensation fields | Corroborate historical employment income. Reconcile differences with current earnings; taxable wages are not automatically identical to current qualifying gross income. |
| **Tax returns, schedules, and 1099s, when needed** | Tax year; wages; business revenue and expenses; net business income; recurring income sources; ownership interests | Evaluate self-employed or complex income under the lender’s rules. **1099 receipts alone do not establish net income available for repayment.** |
| **Bank statements or verified account data, when required** | Account ownership; statement dates; payroll deposits; recurring inflows; transfers; balances; overdrafts; recurring obligations | Corroborate income and assess cash flow. Avoid treating transfers, borrowed funds, or isolated deposits as recurring income. |
| **Credit-bureau report / feed** | Score and model; history length; tradelines; balances; required payments; utilization; delinquencies; defaults; collections; bankruptcy information; inquiries | Assess repayment history and existing obligations. This generally comes from a bureau integration, rather than applicant-uploaded evidence. |
| **Existing loan statements, where needed** | Balance; required payment; deferment status; expected repayment start; loan type | Clarify obligations that the bureau report does not fully describe, particularly deferred student debt. |
| **Signed self-certification and closing documents** | Cost and aid figures; signatures; accepted amount and terms; required disclosures and dates | Establish readiness to complete and fund the loan. These are separate from the credit assessment. |

For a cosigned application, I would collect the relevant identity, income, employment, and credit evidence for the cosigner as well. Private education loan self-certification is a distinct requirement before consummation for covered loans. [CFPB rule](https://www.consumerfinance.gov/rules-policy/regulations/1026/48/)

**Then I would calculate and evaluate these decision variables.**

1. **Product eligibility.** Does the applicant meet the applicable age/legal-capacity, location, residency, institution, program, enrollment, and academic requirements? Each rule needs a source and an effective date.

2. **Maximum eligible loan amount.** A useful starting calculation is:

   `Remaining funding need = school-certified cost of attendance − applicable other financial assistance`

   The amount offered must also respect the requested amount, product limits, remaining aggregate borrowing capacity, and any lower amount supported by underwriting. Reconcile aid categories to avoid counting the same award twice.

3. **Verified qualifying income.** Normalize pay frequency, evaluate variable earnings, reconcile current versus historical income, and apply the lender’s self-employment adjustments. For example, biweekly pay has 26 periods per year; twice-monthly pay has 24.

4. **Debt-to-income ratio and payment burden.** For a product that uses DTI:

   `DTI = (policy-defined monthly obligations + proposed loan payment) ÷ qualifying gross monthly income`

   Ascent must specify whose income and debts count, how housing and deferred loans are treated, and which proposed payment to use. There is no single universal student-loan DTI cutoff.

5. **Credit quality.** Evaluate credit history, missed payments, outstanding debt, utilization, and relevant adverse events against the product’s policy. A high score alone does not settle affordability.

6. **Academic progress and future repayment capacity.** For an outcomes-based product, consider verified GPA, credits toward completion, academic standing, enrollment intensity, and time to graduation. Any predicted earnings or completion probability must come from an approved model or external dataset; **a transcript does not directly establish future salary.**

7. **Loan structure.** Amount, interest rate, term, in-school payments, deferment, and potential interest capitalization affect the payment when full repayment begins. Evaluate that future obligation, including rate stress where policy requires it.

8. **Evidence quality and consistency.** Are documents current, complete, attributable to the correct person, and internally consistent? Does the application’s income agree with the supporting evidence? Do transcript totals reconcile? Suspicious formatting is a reason to investigate; extraction alone cannot authenticate a document.

**The operational result should have more detail than “approve / reject.”**

| Result | Meaning |
|---|---|
| **Recommend approval** | Required evidence is verified and applicable underwriting rules pass. Record the supported amount and terms. |
| **Conditional approval** | Credit requirements pass, with specified conditions still outstanding—for example, school certification. |
| **Pending information / manual review** | Evidence is missing, contradictory, unreadable, or requires an authorized exception decision. |
| **Recommend decline** | Verified facts fail an applicable credit or eligibility rule, with the specific reason recorded. |

A missing document or low-confidence extraction should route to an appropriate information request or review process. It should not silently become a failed credit criterion.

**For the Atlas demo, I would make the cross-document work visible.** For example:

- The application lists a **3.4 GPA**, but Atlas finds that 3.4 is the latest term GPA and **2.8 is cumulative**.
- The application requests **$25,000**, but certified attendance costs of **$40,000** less **$22,000** in applicable aid leave **$18,000** of funding need, before other limits.
- The cosigner reports **$80,000 income**, but the pay stubs support **$65,000 base pay plus variable overtime**. Atlas separates those components and applies Ascent’s qualifying-income rule.
- The packet contains an older transcript but no current enrollment confirmation. Atlas identifies the missing evidence and the next required action.

Those are illustrative examples, not Ascent policy.

Every output should preserve the **extracted value, document/page citation, normalized value, calculation, applicable rule version, and review status**. That lets an underwriter inspect why a recommendation was made.

The pitch I’d use is:

> “You already have Reducto extracting the documents. Atlas can extend that into preparing the underwriting file: reconcile the student’s and cosigner’s evidence, calculate income and funding need, check your approved policies, and produce a cited recommendation with exceptions for your team to resolve.”

I’d start with **one loan product and a representative set of complete historical application files**, alongside Ascent’s policy and recorded decisions. Their transcript backload can validate extraction; complete files are needed to demonstrate the underwriting workflow. Measure reviewer minutes per file, calculation accuracy, missed exceptions, and agreement with adjudicated decisions.
