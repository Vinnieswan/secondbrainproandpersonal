# Revantage — handoff from “Review Revantage testing email”

Recovery date: October 28, 2026 (America/New_York). This handoff summarizes the October 26 drafting conversation, not a newly verified opportunity status.

## Purpose and completed work

The user was preparing an email to help Revantage evaluate Reducto independently on bills. Ryan supplied the initial proposed practices. The assistant explained each recommendation, rewrote the email in the user's preferred format (a short bold step followed by a plain-language description), incorporated Joseph's feedback, and drafted separate extraction guidance, mistakes-to-avoid, support and meeting-CTA sections. A short Slack context message for Omar was also drafted.

## Decisions and guidance retained

- Begin with five representative bills and share the schema and outputs for review; the broader suggested evaluation uses roughly 30 bills, including long bills, scans, and Danish/Dutch examples. Thirty is a directional first pass, not a validated statistical guarantee.
- Verify expected answers against source bills. Decide field meanings such as billing period and amount due before scoring. Compare values with deterministic tests; match line items by content or identifier rather than position.
- Track bills with all critical fields correct; preserve the initial score and any legitimate corrections to answer keys or scoring. Repeating a setup three times was included as consistency guidance.
- Joseph asked to mention Optimizer MCP or manual schema refinement for inconsistent results, and to use built-in citations for tracing mismatches. These are user-reported product suggestions, not features verified during this recovery.
- Explain schema fields by meaning, possible labels and exclusions. Avoid fixed page-position instructions across varied layouts; location hints only help when consistently applicable. Use allowed values when options are known; extract printed values and calculate/check totals in code.
- The drafts recommend Deep Extract for long bills and checking that it ran, plus citations. No exact activation instructions, response fields or current product documentation were supplied or checked.
- User wanted a meeting CTA for later that week or early the next. The draft proposes 30 minutes. This is draft-relative wording from October 26; no confirmed start date, meeting date or time slot was established.

## Open items and coverage limits

- No final assembled email combining all later sections appears in this chat. Preserve the last complete setup-email draft plus the later section drafts; do not present them as an approved or sent final email.
- No customer testing results, actual schemas, sample bill outputs, jobs or job IDs were supplied. There is no evidence here that testing started or that any meeting was booked.
- Omar's screenshot suggests the evals product may fit instead of “zuko mcp.” The assistant's Slack draft distinguishes evaluation/scoring from Optimizer MCP schema refinement. No product-selection decision or Devin response is available.
- Quickstart links, sample schema, customer access confirmation and agreed success thresholds were suggested but not supplied or finalized.
- No meeting transcript, meeting recording, mailbox export, sent email, or full Slack thread is available in this chat or its inspected workspace. This recovery does not assert their absence elsewhere.
- No new research, outreach, CRM update or other-chat message was performed.

## Where to continue

The shared home is `opportunities/revantage/` in the private `vinnie-reducto/reducto-sales-project` repository. Follow its root and account persistence instructions. This recovery modifies only the designated cloud-recovery folder; it does not replace the account's current context with these older drafting details.

