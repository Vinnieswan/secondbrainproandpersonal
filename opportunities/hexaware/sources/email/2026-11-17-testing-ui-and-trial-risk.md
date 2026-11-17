# Hexaware: customer testing update and trial-risk reconciliation
Retrieved November 17, 2026, 01:45 Eastern.

## Primary customer evidence
Gmail message `1a1e81472a3b361e`, thread `1a161c2f5b11ff2a`, November 17, 00:56:50 Eastern. From Harshit Maurya to Vinnie, cc Abhi, Santhosh, Deepika and Ryan.
[Email](https://mail.google.com/mail/u/?authuser=vinnie%40reducto.ai#all/1a1e81472a3b361e)
Original new-message body (quoted prior history and boilerplate omitted):
> Hi Vinnie,
> I have updated the workflow and am currently testing it with several sets of packages. The UI and outputs are much clearer now, and we are evaluating them for accuracy and other parameters.
> One issue I would like to highlight is a potential UI bug. The interface displays only the latest run for a workflow. I have executed multiple runs, but each time a run completes, the UI is updated to show only the most recent execution. This has impacted our testing, and it would be helpful if your team could look into it.
> I will provide further updates as the testing progresses.
> Best regards,
> Harshit

This supersedes the November 16 uncertainty about whether workflow updates and testing had begun: the customer now reports both. It does not establish the exact runtime version, accuracy acceptance, repeatability, or completed evaluation. Latest-run-only display is a customer-reported testing impediment, not an independently reproduced defect or confirmed data loss.

## Trial and usage evidence (secondary, not current billing verification)
Read the complete 24-message [usage discussion](https://reductoai.slack.com/archives/C0ACZKZMPUH/p1794423420741299), with no further pages. The [November 16 report](https://reductoai.slack.com/archives/C0ACZKZMPUH/p1794840284338849) from Devin says:
> No Hexaware usage yesterday or today. Their last runs were still the ones on the night of Nov 12 PT, so nothing has come in since Thursday night.
>
> Billing data covers today through 4 AM PT, and #atlas-api-usage shows no new runs either. Their balance hasn't changed: about 28,400 credits (~$426) left, and it expires this Wednesday, Nov 19.

The date and weekday conflict: November 19, 2026 is Thursday, not Wednesday. Preserve November 19 as the reported expiry DATE but verify the exact expiry timestamp/timezone in billing before treating it as definitive. This is not an exact current balance. The historical grant was reported as $1,225, about 81,700 credits; remaining 28,400/$426 was approximate, last reported November 16. New customer activity may postdate that report. Do not subtract inferred consumption or claim no current usage.

Earlier discussion reports Nov12 Pacific five workflow runs, four completed and one failed, roughly 4,250 pages and 9,090 credits. These are bot-reported execution counts, not scored business-rule validation.

Vinnie said to hold off on revoking SDK/API access in that thread. No access changes were made in this task.

## Earlier FDE context
[November 5 FDE account summary](https://reductoai.slack.com/archives/C0CE4CB1H4L/p1793918141514649), read in full (no replies), is an attributed Devin summary, not a new customer agreement. It reports a five-loan-packet/91-rule test, a 90% bar on fields and pass/fail, extraction meeting the bar but variable rule outcomes, unconfirmed purchase authority participation and hosting fit. Customer's new email supports improved usability and active testing, not closure of those risks.

## Forecast treatment and recommended next steps
Keep prior November 16 Salesforce snapshot ($100K, Best Case, Technical & Business Validation, Dec16 close) explicitly historical; no new live CRM/board read or write in this check. Preserve $150K spoken movement versus $100K Amount discrepancy. Active testing is positive engagement; UI run-history limitation and reported near-term trial expiry threaten completing evaluation. Do not promote forecast category from this email.

Recommended next steps, not assigned or completed: have Abhi reproduce the run-history issue or provide a reliable way to review all executions; confirm exact credit balance and expiry timestamp; agree how to finish scored multi-package/repeatability testing without interruption. Do not promise a fix, extension or SLA without an owner-approved plan.

## Coverage and drafting
Gmail search `after:2026/11/16 (hexaware OR Harshit)` exhausted (three results); latest Atlas thread message is Harshit's reply. Targeted Slack searches plus both full threads above found no later engineering acknowledgment/triage. This is not proof none exists elsewhere.

A useful acknowledgment is proposed below, saved here only. The explicit standing Gmail-draft request available in this worker covers post-call drafts; this is a new email-response acknowledgment, so no Gmail draft or email was created.

Hi Harshit,

Glad to hear the updated workflow is running and the UI and outputs are clearer. Thank you for flagging the issue with only the latest run being visible. I understand that makes comparing results across packages difficult.

Could you share the workflow name and a couple of affected run IDs or timestamps? That will help us narrow down what you're seeing. As you continue testing, examples of any rule outcomes that differ from your expectations would also be helpful.

Best,
Vinnie
