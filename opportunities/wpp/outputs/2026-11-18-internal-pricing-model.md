# WPP — first-pass commercial model, internal only
Prepared November 18, 2026. Not a quote, approved discount, contract or customer commitment.

## Verified status
Vinnie promised first-pass pricing in his November 17 15:22 ET sent recap. No later pricing delivery was found in targeted Gmail searches through this refresh; account outputs and recent internal WPP discussion did not contain a completed proposal. This is a coverage-limited finding, not proof no work exists elsewhere. The 45-minute technical walkthrough request is already sent; do not duplicate it.

Tom accepts approximately 10M invoices / roughly 10M pages for initial modeling. The period, invoice/page conversion, rollout utilization and committed minimum remain unverified. Do not label this 10M annual committed pages. Tom prefers a paid pilot, spending against current deployment needs and roughly six-month reviews, not a five-year purchase ahead of rollout. Corporate budget: Tom; media budget: Matt; one combined agreement intended. No pilot fee, duration or signature authority established.

## New pricing input worth reviewing
Elliot's November 17 21:29 ET internal announcement describes an Extract pricing experiment:
- Regular Extract: $10 per 1k.
- Deep Extract **v4c only**: $20 per 1k.
- Other Deep Extract models: $40 per 1k, unchanged.
- Lower pricing around $6–7 per 1k requires prior escalation. Announcement names Archana and asks to include Elliot; an additional approver is literally written as "[x", so resolve that identity rather than assume approval.
These are internal announcement rates, not a WPP quote. Confirm billing units, model availability and WPP eligibility before use. Do not treat the already-presented Deep Extract evaluation as v4c: exact model/version needs Ryan's verification. The announcement's accuracy/latency claims are product-team claims, not WPP validation.

## Calculation scaffold
Assume solely for this sensitivity that 10M represents **billable pages**, and that the announcement's 1k rate is per 1,000 billable pages. Conditional extraction-only charge:
| Configuration | Rate / 1,000 pages | At 10M billable pages |
|---|---:|---:|
| Regular Extract experiment | $10 | $100,000 |
| Deep Extract v4c experiment | $20 | $200,000 |
| Other Deep Extract | $40 | $400,000 |

No annualization. No added discount. No implied minimum commitment. These figures exclude any separately charged Parse/OCR, split/classify, retries/reprocessing, platform/support, deployment, integration and taxes. Confirm whether extraction already includes any upstream processing to avoid double counting.

For each rollout period t:
- Billable pages P_t = invoice count N_t × measured average pages p_t × applicable billing multiplier b_t.
- Extraction consumption = sum(P_t × [regular share × regular rate + v4c share × v4c rate + other-deep share × other-deep rate] / 1,000). Shares must sum to 1 for mutually exclusive routing. If multiple passes are separately billed, count their units separately instead.
- Total commercial amount = approved fixed fees + applicable consumption/commit structure + separately priced services. Do not sum prepaid commitment and consumption twice.
- Stage rollout by actual market/go-live dates. Show committed base versus nonbinding upside separately.

Tom estimated Azure at about $0.04/page, to be confirmed with Shubhodeep. Conditional 10M-page arithmetic is $400,000, not a verified annual invoice or comparable all-in cost. Do not market a savings percentage until scope and billing are matched.
Total cost per accepted invoice should include processing plus manual correction/review, setup/maintenance and exception handling. Required inputs: baseline correction rate, minutes per reviewed invoice, loaded reviewer cost, model-specific correction rate, country/language mix and acceptance thresholds.

## Paid pilot proposal scaffold — decisions, not agreed terms
1. Select named markets, representative invoice/header/line-item schema and customer-ground-truth pairs; include held-out East Asian-language documents when provided.
2. Set a page cap, duration and exact model/version; measure critical-field and whole-invoice correctness, review minutes and processing cost. No promise that self-scored 262-file results generalize.
3. Confirm paid pilot fee and included usage/services; explicitly state overage, extension, expiry, exit criteria and whether any pilot fee credits toward rollout. All TBD, no invented concession.
4. Expansion uses funded current deployments and a scheduled six-month commercial review. Avoid pricing a full 10M minimum unless WPP confirms its period and commits.
5. Before external delivery: Ryan verifies endpoint/model/billing path and comparison design; Vinnie obtains the applicable commercial approval and fixed-fee/rate-card interpretation. Tom/Matt/procurement confirm buying entity, current funded scope, signer and procurement/security timing.

## Immediate next action
Review the new experiment with Ryan/commercial leadership, select validated model options and fill in pilot cap/term plus fee rules. Ask Tom/Shubhodeep for the 10M period, average pages and Azure cost scope. Then produce an explicitly nonbinding first-pass proposal. No outreach, Gmail draft edit, CRM change or pricing commitment was made.

## Sources
- Sent recap, November 17 15:22 ET: https://mail.google.com/mail/u/?authuser=vinnie%40reducto.ai#all/1a1eb2c7ad796586
- Full call transcript, 16:52–21:58 covers ACU estimate, budget, pilot and volume: ../transcripts/meetings/circleback/2026-11-17-tom-kelshaw.md
- Call synthesis: ../updates/2026-11-17-tom-call-update.md
- Elliot pricing announcement, independently read as full thread November 18: https://reductoai.slack.com/archives/C0B2A12EJUR/p1794968969032799
- Vinnie's November 17 internal WPP update: https://reductoai.slack.com/archives/C0CJFEFDCSH/p1794945806982829
