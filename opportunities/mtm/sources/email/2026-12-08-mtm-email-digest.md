# MTM email evidence — index and short threads

Retrieved 2026-12-08 ~4:20 PM ET from Vinnie's Gmail (connector), query `MTM OR mtm-inc.net OR "Jeff Took" OR "Amanda Roth" OR "Amanda McAtee" OR Kostovetski` (88 matching threads estimated; customer threads below, notifications/acceptances skipped). Customer wording is quoted inside code blocks; everything else is a summary.

## Full threads saved separately
- [Transit / MobilityDirect thread with Amanda McAtee (Aug 18 → Dec 2, 32 messages)](2026-08-18-mtm-connect-transit-amanda-mcatee.md)
- [Subscription Review scheduling with Jeff Took (Nov 19 → Nov 23, 10 messages)](2026-11-19-subscription-review-scheduling-jeff-took.md)

## Unsent draft — Dec 2 recap to Jeff Took (still a draft on Dec 8)
Gmail draft `r-2703187413164576820`, created 2026-12-02 19:30 UTC, To: jtook@ · Cc: aroth@, mkostovetski@, grace@. [Thread](https://mail.google.com/mail/?authuser=vinnie@reducto.ai#all/thread-f:1882311463102890475). Checked via `list_drafts` on Dec 8: **not sent**.
```text
Hi Jeffrey, Amanda, and Max,
Thanks for the time today, Amanda and Max. Jeffrey, here's a quick recap before we reconnect.
What we heard
- November is the best starting point for sizing the ambulance claims workload now that you've moved off the previous platform. Transit is still in development, so we'll keep that separate from the baseline.
- As more teams use Reducto, you want clearer controls over access, spend and budgets, plus a way to get product updates in Teams.
How we can help
- I'll put together the pricing for the current usage level and an Enterprise option that covers the access and budget controls you raised.
- Grace will check how we can get product announcements into Teams. If you can send us the right IT contact or channel details, we can coordinate with our Microsoft admins.
Next steps
- We discussed Wednesday, December 9, at 12:30 p.m. CT to review both options with Jeffrey. I'll confirm the invite separately.
Thanks,
Vinnie
```

## Dec 8 — Grace Riley → MTM: December product updates (sent)
Thread `1a25654a6774dd70`, 2026-12-08 15:45 UTC, To: aroth, mkostovetski, vndatinya, amcatee, ajammon, ereber, smcneilly (@mtm-inc.net) · Cc: Vinnie. [Open](https://mail.google.com/mail/?authuser=vinnie@reducto.ai#all/thread-f:1884023389362118000). Summary: interim product update while the Teams channel is pending (r-1 / r-1 mini, stable vs -latest endpoints, autorouter preview, ParseJudge ZDR). MTM-specific note, quoted:
```text
Quick note for MTM's setup: your current claims pipeline is already running
on r-1 stable with Extract, so you don't need to change anything today.
Because Extract bundles parsing into a single per-page rate, the autorouter
cost savings apply to standalone Parse workloads rather than Extract. We'd
recommend staying on stable in production and using -latest or ParseJudge
ZDR if your team wants to test updates in UAT or evaluate standalone Parse
for upcoming projects.
```
No MTM reply as of retrieval.

## Dec 9 invite — "MTM<>Reducto Enterprise Contract and Updated Pricing"
Wed Dec 9, 1:30–2:00 PM ET. Accepted: Amanda Roth, Max Kostovetski, K. Germano (kgermano@mtm-inc.net — new name, role unknown). Jeff Took: automatic out-of-office reply only (thread `1a23d16d77c23bb2`); no acceptance seen.

## Oct 23 → Nov 5 — Credentialing (MTM Link), Sean McNeilly
- Thread `1a1698de759380ce` ([open](https://mail.google.com/mail/?authuser=vinnie@reducto.ai#all/thread-f:1879857975696523470)): Sean (Product Owner) asked to discuss Reducto for credentialing documents uploaded into MTM Link; Aaron Ammon referred him. Call set for Tue Oct 27, 3:30 PM ET. Sean's scope, quoted:
```text
the first document we want to start with is the Driver's License document. We have roughly a monthly volume of around 2,000-3,000 it varies from month to month.
```
  Fields: first/last name, DOB, license state, DL number, expiration, effective (issue) date, gender, class.
- Thread `1a184127949257e0` ([open](https://mail.google.com/mail/?authuser=vinnie@reducto.ai#all/thread-f:1880324482679330784)): Oct 28 Sean asked for API keys (looped in Steve Preston, dev lead) and how the test license works; Nov 2 follow-up. Nov 5 Joseph replied:
```text
You should be able to sign up as is for an account at studio.reducto.ai. Since your org is already a paying customer, doing testing will invoke credits on MTM's account. You may need explicit permission from the other team who is using Reducto so they aren't surprised by extra charges.
```
  No later message in the thread. Whether the driver's-license pipeline was handed to Steve Preston is **not evidenced**.

## Aug 17 — "MD OCR — Another use case for Reducto" (Amanda Roth → Joseph, Adit)
Thread `1a0118e3407e93f9` ([open](https://mail.google.com/mail/?authuser=vinnie@reducto.ai#all/thread-f:1873806284281517049)). Amanda Roth (Director, Product Management) introduced the transit team (Aaron Ammon, Amanda McAtee, Rajkumar Farkiya, Vivens Ndatinya). Joseph brought Vinnie in to drive discovery; became the Aug 18 Connect call.

## Nov 19 — Henry Plagemann intro to Jeff Took
Jeff Took (Director, Procurement) wrote to Henry about the subscription; Henry looped in Vinnie (see the scheduling thread above). Slack the same day: Vinnie owns the account relationship and asked to be cc'd ([internal/slack/2026-11-19.md](../../../../internal/slack/2026-11-19.md)).
