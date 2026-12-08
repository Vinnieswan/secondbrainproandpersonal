# DHL Supply Chain: POC plan and pricing deck for the Dec 9 call

Created 2026-12-08 at Vinnie's request, for the Wed Dec 9, 10:00–10:30 AM ET call with Filipe Franco. **Draft. Not shared with DHL.**

- Live deck (Reducto Office, edit it live on the call): https://office.reducto.ai/d/f19a01cb245758a45ff2034ad0517a51
- Snapshot copy: [2026-12-09-dhl-poc-plan-and-pricing.pptx](2026-12-09-dhl-poc-plan-and-pricing.pptx). The live file is the current version, and this copy is from 2026-12-08.

## Slides
1. **Agree the gates, run the test, decide by December 23.** Three panels: DHL's nine mandatory gates, a two-week plan, and proposed pricing.
2. **Mutual action plan.** An editable native table running from Dec 9 to Dec 23. DHL owner cells are highlighted to fill in live. Below it is a strip of open questions: technical-win signer, budget owner, procurement path.
3. **Appendix.** All 16 criteria from DHL's draft of Nov 30.

## Pricing shown and its provenance
- Volume: 1,268,000 pages a year (105,667 a month), Split + Extract. Source: [Filipe, Dec 1](https://mail.google.com/mail/u/0/#all/1a2326917943575e).
- Parse costs **$0.009/page** and Extract **$0.016/page**. These are Deal Desk `preview_quote` ladder rates (dry run, nothing saved) on the Growth tier and Hosted API, at 1.268M pages on each product. They are at the ladder rate, so they need level 1 approval.
- On the Enterprise tier (needed for Hybrid VPC / On-Prem), the ladder Parse-R rate is $0.0108/page. Extract stays $0.016. Holding $0.009 for Parse on those deployments would need approval.
- Split is on the ladder at $0.019/page and is not on the slide. Vinnie asked for Parse and Extract unit costs only.
- Platform fees as Vinnie set them: SaaS $25,000, Hybrid VPC $50,000, On-Prem $125,000. The Deal Desk lists the On-Prem fee floor as $350,000 and Virtual Private Cloud as $125,000, so On-Prem at $125K needs Deal Desk approval or a relabel to VPC. **Decision (Vinnie, 2026-12-08): keep On-Prem at $125K on the slide.** It still needs Deal Desk approval before it goes on an order form.
- The pricing reference page wasn't connected (NOTION_PRICING_TOKEN), so the figures come from the Quote Builder only.

## Plan dates (all proposed, none agreed with DHL)
Dec 9 gates agreed · Dec 10 test plan · Dec 11 test data and security requirements · Dec 14–16 test run · Dec 17 readout · Dec 18 technical win and choice of deployment · Dec 21–22 paper and vendor onboarding · Dec 23 signature.
