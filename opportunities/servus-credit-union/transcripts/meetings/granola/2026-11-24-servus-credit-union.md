# Servus Credit Union <> Reducto Presentation Review — Nov 24, 2026
- **Source:** [Granola](https://notes.granola.ai/d/not_i6as1nii5xmk2h) · ID `not_i6as1nii5xmk2h` · retrieved 2026-12-03 · coverage: notes + transcript excerpts
- **Attendees:** Boyan Marinov, Cuong Lieu, Gary Leung (IS risk analyst), Yichuan Cao (Servus); Vinnie Vaswani (AE), Ryan Clymer (SE)

## Summary
- Gary's vendor assessment looks fine; architect Richard has more security questions, to come by email for written answers.
- Residency: storage can be Canada-hosted (Azure) but processing is US-based for SaaS and hybrid VPC; full on-prem avoids this but GPUs would be Servus's responsibility.
- Hybrid VPC on Azure is supported; AWS PrivateLink is native, Azure equivalent needs confirmation. Yichuan's Databricks workspace and ADLS sit behind Private Link — Ryan to confirm with the FDE team.
- Cuong's quick POC (Databricks notebook → Reducto → bronze → manual mapping to silver) confirmed the intended architecture; more testing needed. Reducto output covers bronze and silver; gold metrics (DSCR, EBITDA) built in Databricks.
- Pricing: platform fee reduced from $50K to $25K/yr (SaaS or hybrid VPC); $0.02/page; first-year treasury processing est. $700–$800; volume discounts from ~2M pages. ~30 days from signature to processing.
- Approval: Friday (Nov 27) SGAC council requires a formal comparison — Reducto vs. Azure Document AI vs. Databricks built-ins; price likely the tiebreaker if accuracy is comparable. If Azure needs 6+ months, Boyan would lean Reducto.
- Decision-maker unclear until after the council; target signed agreement Dec 23 (Cuong sees it as reasonable if approved).

## Asks and commitments
- Gary → Reducto: email Richard's security questions for async written answers · due none stated
- Ryan → Servus: confirm Private Link compatibility with Databricks and Azure Data Lake (FDE team) · due none stated
- Vinnie/Ryan → Boyan: written follow-up incl. hybrid VPC setup timeline from other deployments · due none stated (written answers sent Nov 25 per `outputs/2026-11-30-servus-account-update.md`)
- Reducto (Ryan) → Gary: fix "organization not allowed" Studio access error and follow up by email · due none stated
- Vinnie → Boyan: send presentation deck and recordings of the Nov 23 and Nov 24 calls · due before Nov 27 council (sent Nov 25 per account update)
- Servus → Reducto: council decision; target signed agreement Dec 23 · due 2026-12-23
