# Regional Management dossier — simple Atlas extraction

Prepared October 29, 2026, Eastern time. Internal handoff based on the existing Regional Management account dossier. Latest direction: prepare a simple Atlas workflow for parsing and extraction only; no demonstration run is requested now.

## Company and opportunity

Regional Management Corp. (NYSE: RM) is a consumer installment lender operating as Regional Finance, online and through branches in 20 states. It earns interest and fees on large and small loans, with additional insurance-related income. The latest reported quarter, ended September 30, 2026, generated $178.8 million revenue on $2.2 billion net finance receivables. Regional Finance belongs in the same account dossier; this is not Regions Bank. [1–3]

Prabhash Verma, whose Salesforce title is **Lending Products**, accepted discovery with Vinnie Vaswani for October 30, noon–12:30 p.m. EDT. The submitted form estimates **50–150k pages per month** and mentions classification, fraud detection, extraction and SDK image capture. Those are the broader prospect interests; the current preparation is limited to parsing and extraction. Pages are not applications or documents. [4]

The account records 205 lifetime pages and seller follow-ups about an earlier test, but the test's inputs and outcome are unknown. No customer samples, confirmed technical owner, field list or success thresholds have been provided in the preserved evidence. The opportunity is at Meeting Set. Its $100,000 amount and December29 close date are CRM entries, not an agreed budget or delivery commitment. [4]

## Why document extraction is relevant

Regional Finance publicly asks borrowers for photo ID, income evidence such as paystubs or tax returns, and residence evidence such as a utility bill or signed lease. [5]

Start with three individually supplied documents: a paystub, a photo ID and a utility bill. Together they illustrate income, identity and residence information. Tax returns and leases can be added later.

The proposed benefit is less manual reading and keying, with extracted values traceable to their source. This is a hypothesis to validate with Regional's documents, not a measured customer result. October28 company updates on origination technology and fraud controls provide useful background, but do not confirm the purpose or owner of Prabhash's project. [2]

## Minimal Atlas configuration

**Source → Extract → results in the Atlas spreadsheet.**

Use a single Extract node with a shared schema of nullable fields. Atlas handles document reading within extraction; a separate Parse node is not required by the documented workflow. Each input is one document. No classification or splitting is needed.

| Document example | Suggested extraction fields |
| --- | --- |
| Paystub | Employee name; employer; pay-period start and end; pay date; current gross pay; current net pay; YTD gross pay |
| Photo ID | Printed holder name; printed address if present; expiration date |
| Utility bill | Customer name; provider; service address; separate mailing address if present; statement date; amount due |

These are proposed fields, not customer-approved requirements. Keep employee name, holder name and customer name as distinct schema fields. Populate only the fields supported by the input document; leave all others null.

Configure extraction to:

- Read facts present in the document and retain citations.
- Keep current-period and YTD amounts separate.
- Keep service and mailing addresses separate.
- Leave missing, unreadable or inapplicable values null.
- Preserve document identity so each result can be traced to its uploaded file.

Do not add classification, splitting, cross-document checks, rules, approvals, external integrations or automated lending decisions. Extracting identity or income fields does not authenticate a document. Native image capture and fraud detection are outside this draft.

The current Atlas guide documents uploaded-file intake, schema-based extraction, a spreadsheet surface and citations. This handoff requests configuration only; no samples need to be processed now. [6]

## What Devin should return

A draft Atlas workflow link and the extraction configuration/schema. No demonstration execution or presentation is requested. If Atlas access is unavailable, provide the configuration and the specific access blocker instead of claiming a workflow was created.

The dossier itself is background context and must not be uploaded as a borrower document.

## Questions for the meeting

Confirm which documents matter most, the fields Regional needs, what happened in the prior test and who owns the evaluation. Ask for representative samples and expected values before measuring extraction accuracy. Useful measures later are critical-field correctness, missing-value behavior, citation correctness and manual correction time; no customer targets are established.

## Sources

1. [Regional Management 2025 Form 10-K](https://www.sec.gov/Archives/edgar/data/1519401/000119312526061549/rm-20251231.htm), business description.
2. [Q3 2026 issuer release, October28](https://www.nasdaq.com/press-release/regional-management-corp-announces-third-quarter-2026-results-2026-10-28), financial results and strategic highlights.
3. [Company appointment release, October28](https://thnews.marketminute.com/article/bizwire-2026-10-28-regional-management-corp-appoints-elizabeth-canini-as-chief-credit-risk-officer), company/brand description.
4. Private [opportunity](https://reducto.my.salesforce.com/006an00000zI5PVAA0), [account](https://reducto.my.salesforce.com/001fn00000ee6wLAAQ) and [accepted meeting/form](https://www.google.com/calendar/event?eid=bXYwZ281b2ZrcDIzbXVkdTU1MThjazl1dnMgdmlubmllQHJlZHVjdG8uYWk), reviewed October29.
5. [Regional Finance borrower FAQ](https://regionalfinance.com/support/frequently-asked-questions), published document examples.
6. Internal [Guide to Atlas](https://app.notion.com/p/3ab4a78a1c8780a383aaf889fd181b65), last edited October21 and retrieved October29; [preserved source](../../sources/product/atlas-guide-2026-10-29.json).
7. [Full account dossier](../dossier/dossier.md), the canonical research record, including stakeholder/KPI hypotheses and coverage limitations.

This file is a focused implementation handoff, not a second account record. Broader research and the opportunity's history remain in the canonical dossier. No new customer evidence was obtained for this handoff.

