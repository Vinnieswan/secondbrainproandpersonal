# Source snapshot

Retrieved 2026-10-22. Source: https://app.notion.com/p/3fa4a78a1c87806a8e74d174570203c1?pvs=204

Last edited: 2026-10-16T17:37:24.578Z

Here is the result of "fetch" for the Page with URL https://app.notion.com/p/3fa4a78a1c87806a8e74d174570203c1 as of 2026-10-16T17:37:39.103Z:
<page url="https://app.notion.com/p/3fa4a78a1c87806a8e74d174570203c1" icon="🚥">
<ancestor-path>
<parent-page url="https://app.notion.com/p/3f94a78a1c8780febd57d31033fcff87" title="Atlas Agent Platform"/>
<ancestor-2-page url="https://app.notion.com/p/3564a78a1c8780988742fce3bc5bccc3" title="Atlas"/>
<ancestor-3-data-source url="collection://2fe4a78a-1c87-81ee-b3ad-000b1d5da381" name="Features"/>
<ancestor-4-database url="https://app.notion.com/p/2fe4a78a1c878027b4a5c84c4babe78c" title=""/>
<ancestor-5-page url="https://app.notion.com/p/2df4a78a1c8780419604d41d75789c81" title="Product Team"/>
</ancestor-path>
<properties>
{"title":"Atlas API Roadmap"}
</properties>
<iconMetadata>{"type":"emoji","emoji":"🚥"}</iconMetadata>
<content>
<b>Atlas will help teams get document work done from start to finish.</b> Give it the documents, the job, and the rules. Atlas will handle the routine steps and bring people the results, exceptions, and approvals that need their attention.

<b>We want programmatic access to be a first class surface. </b>Customers will be able to run document workflows and agents behind their own product, retrieve results, and build review into their own application. They will not need to move their users into the Atlas UI.

We are building toward that broader experience in stages. This roadmap explains what sales and SEs can offer today, what we are targeting for the first API release, and what comes later. The first release will be tested with selected design partners on specific customer workflows; it is not a launch of the entire end-state product.

## What are we building?

- <b>Atlas API + SDK:</b> A way for developers to submit documents, run workflows, get structured results, and connect Atlas to their own software. Workflows can combine extraction, business rules, calculations, agents, and human review.
- <b>Agents with business context:</b> Give an agent instructions, rulebooks, examples, and approved tools so it can compare documents, handle exceptions, and explain its findings. The platform is being built for agents inside workflows and for agent tasks called directly through an API.
- <b>Review through an API:</b> Let customers build the review experience they want. Their application can show source documents and findings, then collect corrections and approvals. Exact coverage needs to be validated before partner use.
- <b>Our Atlas UI / Agents Platform:</b> Customers can continue building supported workflows today. Longer term, we want to bring the API, SDK, and Agents to a unified UI surface that makes it easier to describe a job, test the process, and manage the work without having to assemble every step by hand.

## Proposed Roadmap

<table fit-page-width="true" header-row="true">
<colgroup>
<col width="167.99868774414062" />
<col width="289.99737548828125" />
<col width="308.9986877441406" />
</colgroup>
<tr>
<td>
Target
</td>
<td>
Milestone
</td>
<td>
What this means for the team
</td>
</tr>
<tr>
<td>
By <date start="2026-10-16" />
</td>
<td>
Initial workflow and agent APIs working independently, with basic visibility and testing against the 15 candidate workflows.
</td>
<td>
An internal validation milestone. Customer API access is not part of this milestone.
</td>
</tr>
<tr>
<td>
By <date start="2026-10-23" />
</td>
<td>
Internal prototype connecting agents, the workflow SDK, execution, and result inspection.
</td>
<td>
The team can evaluate the combined experience and prepare representative demos.
</td>
</tr>
<tr>
<td>
Week of <date start="2026-10-26" />
</td>
<td>
Target customer demos, alongside internal testing and iteration.
</td>
<td>
Show guided examples, gather feedback, and identify design partners. A demo does not imply general access.
</td>
</tr>
<tr>
<td>
Week of <date start="2026-11-02" />, or shortly after
</td>
<td>
Target limited early access for selected design partners, subject to readiness.
</td>
<td>
Validate a specific customer workflow and integration with an agreed scope and success criteria.
</td>
</tr>
<tr>
<td>
Broader availability
</td>
<td>
Timing follows validation with early users.
</td>
<td>
A general-availability date has not been set.
</td>
</tr>
</table>

The shift from Atlas today is around the following: <b>less work building and maintaining the process; more time checking results and making decisions.</b> Developers still have API/SDK access when they need direct control.

## What does this look like for a customer?

These are examples we are using to shape and test the product, rather than promises of a packaged solution for every account.

- <b>Mortgage quality control:</b> Submit a loan package, extract and reconcile facts across documents, apply a checklist, and return rule-level findings with evidence. Reviewers resolve exceptions in the agreed interface before the checked result moves downstream.
- <b>Accounts payable:</b> Process an invoice packet, look up vendor or purchase-order context, apply matching rules, route exceptions for review, and send an approved result to the customer’s accounting process.
- <b>Closing workpapers:</b> Compare agreements, cap tables, and payment instructions, apply explicit source-precedence and calculation rules, and produce a workpaper with evidence for a reviewer to check.

### Goals for the first API Release

These are planned capabilities, not a list of features available today. The first partner release will cover an agreed subset, tested against each partner’s workflow.

<table header-row="true">
<colgroup>
<col />
<col width="567.9986572265625" />
</colgroup>
<tr>
<td>
Planned feature
</td>
<td>
What customers can do
</td>
</tr>
<tr>
<td>
<b>Document workflows through an API/SDK</b>
</td>
<td>
Submit files, extract information, apply rules and calculations, and get structured results back in their own software.
</td>
</tr>
<tr>
<td>
<b>Agents that know their business rules</b>
</td>
<td>
Give agents instructions, reference material, and approved tools to compare documents and explain exceptions.
</td>
</tr>
<tr>
<td>
<b>Review inside their own application</b>
</td>
<td>
Show reviewers the documents, findings, and supporting citations. Collect corrections and approvals without sending users to Atlas.
</td>
</tr>
<tr>
<td>
<b>Clear progress and results</b>
</td>
<td>
See what ran, what it found, and what needs attention. Tell a failed business check apart from a processing error or missing information.
</td>
</tr>
<tr>
<td>
<b>Connections to business systems</b>
</td>
<td>
Look up purchase orders, vendor records, or other reference information through approved APIs, then send approved results downstream. Initial integrations will be scoped with partners.
</td>
</tr>
<tr>
<td>
<b>Work that survives interruptions</b>
</td>
<td>
Keep completed work, wait for missing information or human approval, and continue when ready. Recovery and safe retries must be tested before customer use.
</td>
</tr>
</table>

## What can sales offer today?

1. <b>Help the customer move forward today.</b> Build supported workflows in the current Atlas UI. Share practical guidance on workflow structure, node selection, and business logic. Confirm any capability the deal depends on rather than treating a roadmap item as available.
2. <b>Show the API direction and the rollout targets.</b> Explain how customers will run workflows and agents behind their own application, including review. Keep internal prototypes, guided demos, and customer access clearly separate.
3. <b>Offer a focused design partnership.</b> Use one real customer workflow to shape and test the new product. Agree on document inputs, rules, expected results, review location, system connections, and success criteria before promising access.

Sales and SEs should see and try the eventual internal demo before taking it to customers. If the team cannot clearly explain, sell, or apply it to a customer workflow, that is a reason to keep improving the product and demo.

## How does this address current customer requests?

<table header-row="true">
<tr>
<td>
Customer need
</td>
<td>
Planned approach
</td>
<td>
What we should say today
</td>
</tr>
<tr>
<td>
Run Atlas with an API
</td>
<td>
Same as below
</td>
<td>
We’re working on it and will have it soon
</td>
</tr>
<tr>
<td>
<b>Run Atlas behind their product</b>
</td>
<td>
Use the API/SDK to submit documents, run the work, and retrieve results. Their users stay in their application.
</td>
<td>
This is a core product direction. Scope one workflow for partner validation; do not promise immediate customer access.
</td>
</tr>
<tr>
<td>
<b>Build their own review experience</b>
</td>
<td>
Provide review capabilities through an API so they can show evidence and collect corrections and approvals in their own UI.
</td>
<td>
Review is part of the planned API approach. We will offer a managed way to list reviews and work with the review experience in the API. 
</td>
</tr>
<tr>
<td>
<b>Read from their existing database</b>
</td>
<td>
Call an approved customer API to retrieve the specific reference information the workflow needs, rather than requiring a full preloaded lookup dataset.
</td>
<td>
This is intended. We will have more information on this by <date start="2026-10-19" /> 
</td>
</tr>
<tr>
<td>
<b>Mass-edit extracted data or CSVs</b>
</td>
<td>
Test a workflow step that applies the requested changes to extracted rows and returns the updated output.
</td>
<td>
We’ll need to validate this behavior
</td>
</tr>
</table>
</content>
</page>
