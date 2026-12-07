---
name: salesforce-update
description: Keep Vinnie's Salesforce opportunities current after customer contact. Writes the Next Step and the eight MEDDPICC narrative fields automatically from evidence, reads every change back, and logs before/after values so any change can be undone. Also logs one completed call Task after each customer call. Stage, close date, amount, forecast category and closing a deal are proposed for Vinnie to confirm, never written on their own. Runs inside /debrief and the capture sweep; also use for "update Salesforce for X", "push this to SFDC", "log the next step in Salesforce".
---

# Salesforce update

Vinnie asked on 2026-12-07 for Salesforce to be updated automatically. This skill is the standing authorization and its limits. It applies to every agent that works in this repository (Claude, Codex, Grok).

## When it runs
- **/debrief** after every customer call (any agent).
- **Capture sweep** (Claude, scheduled): for each customer meeting routed to an account in that sweep.
- **On request**, for the accounts named.
Not in the weekly review: it lists proposals only (see below).

## What gets written without asking
Only on opportunities **owned by Vinnie** (OwnerId `005fn000007yK7DAAU`) that are **open**.

| Field (API name) | Label | Rule |
|---|---|---|
| `NextStep` | Next Step | `MM/DD: <action> — <owner>`, the one dated next step from the snapshot. Max 255 characters. |
| `Customer_Problem__c` | Identify Pain | |
| `Success_Measures__c` | Metrics | In the customer's own words where possible. |
| `Economic_Buyer_Notes__c` | Economic Buyer Notes | |
| `Buyer_Requirements__c` | Decision Criteria | |
| `Decision_Process__c` | Decision Process | |
| `Paper_Process__c` | Paper Process | |
| `Champion_Notes__c` | Champion Notes | |
| `Competition_Notes__c` | Competition Notes | |
| `Competitors__c` | Competitor (multi-picklist) | Add an existing picklist value only; never remove one. |

**Call-log Task.** After each customer call, create one completed Task on the opportunity: `WhatId` = the opp, `Subject` = `Call: <meeting title> MM/DD`, `Status` = Completed, `ActivityDate` = call date, `Description` = a short summary of call notes not already captured in Next Step or the MEDDPICC fields (same evidence and content rules as the narratives; line breaks allowed only if the connector accepts them). One Task per call; before creating, query for an existing Task on that opp with the same Subject and skip if found. Read it back and log the new Task Id in the auto-log. Vinnie approved this on 2026-12-07.

Narrative rules:
- One paragraph, no line breaks (the connector rejects them). Start with `As of MM/DD:`.
- Keep supported content already in the field; refine or add, don't wipe. Where something is unknown, say so plainly ("Economic buyer not identified").
- Evidence only: the customer meeting transcript, customer email, Gong, or Vinnie's own words in chat. Internal meeting readouts may set a next step Vinnie owns, but label anything else from them "per internal review".
- No pricing promises, no contact phone numbers or emails, nothing recorded after someone asked for recording to stop.

## What is proposed, never written alone
`StageName`, `CloseDate`, `Amount`, `ForecastCategoryName`, the `Champion__c` / `Economic_Buyer__c` contact links, closing a deal Won or Lost, creating or deleting any other record (the call-log Task above is the one exception), and anything on an opportunity Vinnie doesn't own.

For each, add one commitment to `commitments/open.md` (due in 2 days): `Salesforce: confirm <field> <old> → <new> on <opportunity>`, with the evidence link. In a live chat, ask in one line instead; Vinnie's "yes" in chat is the approval for that change only. Then write, read back and log it like the rest.

## Steps
1. **Find the opportunity.** SOQL on `Opportunity` by account name and `OwnerId`, open only. If there isn't exactly one match, don't guess: note it in the summary and skip.
2. **Read** the current values of the fields above.
3. **Draft** the new values. Skip any field that wouldn't change or that Salesforce already shows from the same or newer evidence (another agent may have updated it first).
4. **Write** with the Salesforce connector's update tool (one record, only the changed fields).
5. **Read back** with SOQL and compare. A change counts as done only when the readback matches.
6. **Log** every write in `shared/salesforce-updates/auto-log/YYYY-MM.md` (format below), and add one line to the account's dated log entry: `Salesforce updated: <fields> (auto-log)`.

If no Salesforce connector is available, write the drafted values into the auto-log under **Pending**, say so in the summary, and never report them as updated.

## Auto-log format
```
## 2026-12-07 16:40 ET · <agent> · <account> · <opportunity name> (<record link>)
Source: <transcript or email link>
- NextStep: "<before>" → "<after>"
- Success_Measures__c: "<full before>" → "<full after>"
Readback: matched
```
Keep the full before and after text, so any change can be undone: write the "before" value back and log that too.
