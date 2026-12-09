# DHL Supply Chain: POC plan and pricing deck for the Dec 9 call

Created 2026-12-08 at Vinnie's request, for the Wed Dec 9, 10:00–10:30 AM ET call with Filipe Franco. **Draft. Not shared with DHL.**

- **Current deck (Claude Slides, Reducto Design System):** https://claude.ai/artifact/Daa7zfZ3Tj2LThuDGHfdt4. It's private to Vinnie until he shares it. Open it to edit the mutual action plan table live on the call. It downloads as PPTX or PDF.
- **Full deck at a glance:** [all six slides in one image](2026-12-09-dhl-deck-all-slides.png) and [PDF](2026-12-09-dhl-poc-plan-and-pricing.pdf), printed locally from the deck files on 2026-12-08 (table styling is a little plainer than in Claude Slides).
- **Deck source:** [slides, CSS and index](2026-12-09-dhl-deck-source/), copied from the live Claude Slides deck on 2026-12-08 (pricing slide without the "What it covers" column). Fonts and the design system tokens are not copied; they come from the Reducto Design System.
- **Superseded:** the earlier Reducto Office version (office.reducto.ai file f19a01cb…) and its exported .pptx, which priced Parse and Extract. Don't use them.

## Slides
1. **Title page.** DHL Supply Chain × Reducto: success criteria, mutual action plan and proposed pricing.
2. **Nine gates, two weeks, one decision.** DHL's nine mandatory gates and a short two-week plan, ending in a target signature whose date DHL sets.
3. **Two weeks to a signed order form.** Above the table, the shared goal to fill in live: "Shared goal: European POD processing live in EU production by ____ because ____." Then the mutual action plan, Dec 9 to Dec 18 plus a target signature. Open items (owners and dates) are shown in plum, for DHL to fill in on the call. Rows:
   - Wed Dec 9: Agree gates, scorer, ground truth, P95 timer · Filipe + Vinnie · Gates accepted in writing
   - Thu Dec 10: Send written test plan mapped to each gate · Reducto: Vinnie, Ryan · DHL confirms it covers every gate
   - Fri Dec 11: Deliver test batch, ground truth, page mix · DHL: Antonella (via Filipe) · Dev set and blind holdout received
   - Fri Dec 11: Share EU residency and security requirements · DHL: ____ · Requirements and reviewer named
   - ____: Security, DPA and EU data-residency review · DHL Security + Reducto · Review complete, DPA agreed
   - Dec 14–16: Run the test: dev set, then blind holdout · Reducto: Ryan · Per-attempt log shared
   - Thu Dec 17: Results readout · DHL + Reducto · Pass / fail against all 9 success gates; cost per document
   - Thu Dec 17: Budget owner confirmed · DHL: ____ · Budget owner joins the Dec 17 readout or confirms budget in writing
   - Fri Dec 18: Technical win decision; deployment chosen · DHL: ____ · Written go / no-go
   - ____ (DHL sets the date): Target signature · DHL signer: ____ · Signed order form
   Below it: who signs the technical win, who owns the budget, and how procurement onboards a vendor.
4. **Proposed pricing.** Split $0.019 per page and Extract $0.020 per page (unit costs only). No product descriptions ("What it covers" column removed at Vinnie's request, 2026-12-08). Underneath, one annual platform fee by deployment, each card listing what it includes in Vinnie's wording:
   - **SaaS, $25,000:** Zero Data Retention Agreement; Premium Rate Limits and Priority Requests; Priority Slack/Teams and Email Support; EU/AU Data Residency Endpoints; Unlimited Studio Seats.
   - **Hybrid VPC, $50,000:** Everything in SaaS plus VPC Deployments only; Role-Based Access Control; SSO and SAML Authentication.
   - **On-Prem, $250,000:** Everything in SaaS plus VPC and On-Prem Deployments; Role-Based Access Control; SSO and SAML Authentication.
   The two separate "What's included" slides were removed on 2026-12-08 at Vinnie's request.
5–6. **Appendix.** DHL's 16 draft criteria (Nov 30), split 8 per slide.

Source for slide 2 and the appendix: Filipe's Nov 30 "Reducto Success Criteria - POC.docx" ([original](../sources/email/2026-11-30-reducto-success-criteria-poc.docx), [full text](../sources/email/2026-11-30-reducto-success-criteria-poc.md)). Its "POC gates" section lists the nine mandatory pass/fail conditions "regardless of the overall score"; the 16 capabilities feed an overall score the document doesn't define. Critical capabilities #1 (parsing) and #10 (evaluation and regression) are not among the gates.

## Pricing provenance
- Unit prices: set by Vinnie on 2026-12-08 (1.9 cents a page to split, 2 cents a page to extract). They replace the earlier Parse/Extract ladder figures.
- Platform fees: set by Vinnie. On-Prem was $125K, then raised to $250K at his request on 2026-12-08. That is still below the Deal Desk floor of $350K, so it needs Deal Desk approval before it goes on an order form.
- Volume basis: 1,268,000 pages a year (105,667 a month), Split + Extract, from [Filipe, Dec 1](https://mail.google.com/mail/u/0/#all/1a2326917943575e).
- Not yet checked: the rates against the Quote Builder ladder (the Split ladder rate seen on Dec 8 was $0.019 on Growth; Extract was $0.016, so $0.020 is above the ladder).

## Plan dates (all proposed, none agreed with DHL)
Dec 9 gates agreed · Dec 10 test plan · Dec 11 test data (Antonella, via Filipe) and security requirements · security, DPA and EU data-residency review (date open) · Dec 14–16 test run · Dec 17 readout (pass / fail on all 9 gates) and budget owner confirmed · Dec 18 technical win and choice of deployment · target signature (DHL sets the date). The Dec 21–22 paper and Dec 23 signature rows were replaced on 2026-12-08 by the single target-signature row.
