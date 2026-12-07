# [Training] Salesforce 101: Managing Your Book of Business — Oct 15, 2026
- **Source:** [Granola](https://notes.granola.ai/d/not_av2a4cirhreisc) · ID `not_av2a4cirhreisc` · retrieved 2026-12-07 · coverage: notes
- **Attendees:** Jegen Kalimuthu (enablement, organizer), Jenny (RevOps), Elliot Goldwater (sales leader), Vinnie Vaswani (AE), AE/SE/SDR/CS teams

## Summary
- CRM cutover: Attio updates stop at 6 PM Oct 15; Salesforce becomes the live CRM Oct 16 (office hours 11 AM). Historical email backfill over the Oct 17–18 weekend. The Oct 19 forecast call runs through Gong; the Friday forecast is due in Gong by 3 PM. Nooks sequences taper over the following weeks.
- AEs update deals through Gong, Salesforce or the Claude Salesforce connector; CSMs/SEs mainly through Claude. Open and close deals in Salesforce directly (<10% of usage).
- Account pages: only Account Owner is editable; commercial, usage and contract fields sync read-only from Snowflake (eye icon) and get overwritten. New field to capture: Annual Page Volume (Gong auto-captures).
- Opportunity creation: renewals auto-created for the CSM; inbound via router; outbound/expansion via "New Deal" with five fields (owner, Source Detail, Meeting Channel, First Meeting Date, Primary Product). Defaults: $50K Growth, $100K Enterprise, close ~60 days out. Don't create accounts manually; use Nooks for new outbound accounts.
- Closing: Closed Won needs the signed contract PDF in Files first; Closed Lost needs a loss reason (free-text detail if "Other").
- Permissions: all users see everything; opportunities editable by owner, manager or account team. Claim with "Request Account"; drop by assigning to System Admin User. Account caps not enforced yet, but drop/add is tracked.
- Claude connector: use the Reducto Salesforce connector (not the generic one), Duo sign-in; writes are logged as you and sync both ways. ChatGPT and Codex connectors were in progress.

## Asks and commitments
- All reps (incl. Vinnie): stop Attio updates by 6 PM · due 2026-10-15
- All reps (incl. Vinnie): set up the Reducto Salesforce connector in Claude · due none stated
- All reps (incl. Vinnie): every open deal has owner, stage, close date, next step and forecast category · due 2026-10-16 morning
- All reps (incl. Vinnie): submit the Friday forecast in Gong · due 2026-10-16 3 PM
- All reps (incl. Vinnie): attend Nooks training the following week · due week of 2026-10-19
