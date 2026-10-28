# Source snapshot

Retrieved 2026-10-22. Source: https://app.notion.com/p/3ab4a78a1c8780a383aaf889fd181b65?pvs=204

Last edited: 2026-10-21T23:44:06.053Z

Here is the result of "fetch" for the Page with URL https://app.notion.com/p/3ab4a78a1c8780a383aaf889fd181b65 as of 2026-10-21T23:44:06.053Z:
<page url="https://app.notion.com/p/3ab4a78a1c8780a383aaf889fd181b65" icon="📍">
<ancestor-path>
<parent-page url="https://app.notion.com/p/3564a78a1c8780988742fce3bc5bccc3" title="Atlas"/>
<ancestor-2-data-source url="collection://2fe4a78a-1c87-81ee-b3ad-000b1d5da381" name="Features"/>
<ancestor-3-database url="https://app.notion.com/p/2fe4a78a1c878027b4a5c84c4babe78c" title=""/>
<ancestor-4-page url="https://app.notion.com/p/2df4a78a1c8780419604d41d75789c81" title="Product Team"/>
</ancestor-path>
<properties>
{"title":"Guide to Atlas"}
</properties>
<iconMetadata>{"type":"emoji","emoji":"📍"}</iconMetadata>
<content>
This doc is a walkthrough for anyone opening Reducto Atlas for the first time. It covers what the product does, the roles involved, how to build and run workflows, the patterns that show up across use cases, and the questions that come up most.

<table-of-contents />

# What Atlas does

Atlas turns a document process that a person runs by hand into a pipeline that runs itself, with that person checking only the parts that need judgment.

You define the pipeline once as a chain of steps. Documents enter by upload, email, Google Drive, or API. Each step does one job: sort documents by type, pull out specific values, apply a rule, group related documents, ask for a human decision, send results onward. Results appear as rows in a spreadsheet, and every value carries a confidence score and a link to the exact spot in the document it came from. Anything below your confidence threshold goes to a reviewer. The rest continues automatically.

Two properties to understand before you build:

- <b>Traceability:</b> you can trace any output back through the rule that produced it to the line in the document it came from. A reviewer sees the evidence behind a value and can check it.
- <b>Determinism:</b> AI handles reading and classifying. Calculations, comparisons, and routing are fixed logic that behaves the same way on every run.

Reducto has two products:

- <b>Studio and the API:</b> for an engineer putting document parsing and extraction inside their own application
- <b>Atlas:</b> for the team that does the document work itself. No code needed, though there is an API and an MCP server when you want them.

# Roles

Atlas is used by the team that already does the document work by hand.

Three roles show up on most teams, and which one you are decides which parts of this doc you need:

- <b>Builder:</b> defines the document types, the fields, the rules, and where results go.
- <b>Reviewer:</b> works the queue. Checks flagged values against the source, corrects what is wrong, approves or denies.
- <b>Engineer, optional:</b> connects intake and results to existing systems through the API and webhooks.

<i>Only the API and webhook parts of the Getting documents in and Getting data out of Atlas sections need an engineer.</i>

# Core concepts/terminology

- <b>Workflow:</b> one document process end to end, from intake to results
- <b>Node:</b> one step in the pipeline. Each does a single job.
- <b>Field:</b> one value you ask a node to produce, such as borrower name or gross pay
- <b>Schema:</b> the full set of fields on an Extract node, each with a type and a description
- <b>Class:</b> a document type you name on a Classify node, such as pay stub or W-2
- <b>Table:</b> where rows live. The root table holds one row per document that arrives. A Split node produces a table with one row per section of a packet. An Aggregate node produces a table with one row per group, such as one row per application.
- <b>Column:</b> one value per row, owned by the node that produces it. An Extract node with 12 fields creates 12 columns.
- <b>Cell:</b> one value, with a confidence score and a citation if it came from extraction
- <b>Citation:</b> the pointer from a value back to the page and location in the document it was read from
- <b>Confidence:</b> a score on each extracted value showing how sure the model is. This is what you set review thresholds against.
- <b>Run:</b> one execution over a set of rows, tagged with the workflow version behind it
- <b>Review:</b> a row held for a person, with the values, citations, and document in one view

# What Atlas covers

Atlas takes documents in and outputs structured decisions. That includes:

- Sorting, splitting, and reading documents
- Checking values against each other, against a policy, or against reference data
- Holding the uncertain cases for a person
- Sending finished rows to a sheet, an endpoint, or a file

Outside the scope of Atlas:

- <b>Task automation.</b> Steps that do not touch documents, like chasing an approval or updating a CRM field, stay in the tool that owns them today. A webhook is the handoff.
- <b>Systems of record.</b> Your case data stays where it lives. Atlas verifies the document layer and passes clean values along.
- <b>Open-ended agent work.</b> Every step is one you configured. Agent nodes only make judgment calls on the fields you scope them to.
- <b>Replacing the reviewer.</b> Atlas is great at the mechanical checking, but the decisions that need human judgment still go to a person.

## Before you build

ii

# The product surfaces you’ll use

- <b>Builder:</b> the visual editor where the pipeline is defined. It reads top to bottom, so the graph doubles as documentation of the process.
- <b>Spreadsheet:</b> where the work happens after the pipeline runs. Rows fill in as documents move through. Filter, sort, edit cells, select ranges, copy out.
- <b>Review:</b> every row assigned to you across every workflow, in one queue
- <b>Runs:</b> each run with its status, item counts, duration, credits, and version. The version stamp links to the exact builder snapshot behind that run.
- <b>Connectors:</b> Google Drive for intake, Google Sheets for export, Slack for run and review notifications

# Building your first workflow

1. <b>Add documents:</b> Every workflow opens with a Source node. Upload real files, including the messy ones. Everything you build after this is tuned against these documents, so start with the ones you actually receive.
2. <b>Classify, if more than one document type arrives:</b> A Classify node sorts each document into a class you name, and later nodes condition on that class so a W-2 and a bank statement follow different paths. Define a catch-all class so unrecognized documents get flagged instead of passing through empty.
3. <b>Split, if one file holds several documents:</b> A Split node cuts a packet into child documents, each becoming its own row.
4. <b>Extract the values you need:</b> Ask for facts that are written on the page, one field per fact. Constrain the answer with a type or an enum wherever the answer belongs to a known set, and use the field description to say what to do in ambiguous cases. Most of a workflow's accuracy is determined here.
5. <b>Add the logic:</b> Formula nodes compute and compare. Conditional nodes route rows down different branches. Aggregate nodes pull related rows into one, which is where cross-document reconciliation happens: one row per application, insured, or entity, with every value in it.
6. <b>Gate the exceptions into review:</b> Put a Review node behind a condition, usually a confidence floor or a failed check, and scope it to the fields that need checking. Clean rows pass through untouched. You can branch on the outcome so approvals and denials go different directions.
7. <b>Send results out:</b> Export to Google Sheets, post each finished row to a webhook, or pull a CSV from the spreadsheet.
8. <b>Run it and check the output:</b> Open a few rows, click into the cells, and check the citations against the document. Wrong values usually mean a field needs a sharper description. Fix and re-run.

# Quick node reference guide

| Node | What it does |
| --- | --- |
| Source | Intake. Sets which channels documents can arrive on. |
| Classify | Sorts each document into one of your classes. |
| Split | Cuts a packet into child documents, one row each. |
| Extract | Reads schema-defined fields off the document, with confidence and citations. |
| Edit | Fills or edits form fields in a document: text, checkbox, radio, dropdown, barcode. |
| Formula | Computes a value from existing columns. Instant and free per row. |
| Conditional | Sends rows down a match or no-match branch based on field criteria. |
| Aggregate | Collapses related rows into one row per key, for cross-document checks. |
| Lookup | Matches a value against another workflow's table and pulls fields in. |
| Review | Holds rows for a person to check, correct, approve, or deny. |
| Export | Writes selected columns to Google Sheets. |
| Webhook | Posts each finished row to your endpoint. |
| Agent | Makes a judgment call across a row's documents and fields using business context. |

Nodes are offered based on what exists at that point in the pipeline. Right after Source you can only add Classify, Split, or Extract, because no fields exist yet. Once an Extract node is in place, the rest become available. After an Aggregate node you are working at the case level, so document-level nodes are no longer offered.

The Agent node is in limited release at the moment. Every other node in the table is generally available.

# When to use Extract, Formula, or Agent

Extract reads facts. Formula applies fixed rules to those facts. Agent brings in business context when fixed rules cannot express the decision. Review adds a person on top of any of these.

- <b>Extract:</b> keep it to what the document says. Pulling the raw facts and deriving the conclusion downstream gives you something a reviewer can verify. Asking the extraction model to reason its way to a conclusion inside a field description gives you a conclusion with no traceable inputs.
- <b>Formula:</b> use this for anything that is a calculation, comparison, transformation, or routing rule. Effectively instant and free per row.
- <b>Agent:</b> use it when the decision depends on policy or nuance across several sources, or when the alternative is a chain of formulas nobody can follow. It is the most expensive node per row, so use it only where the judgment is needed.
- <b>A trap to avoid:</b> using an Agent to patch weak extraction. If a field is consistently wrong, the schema is wrong. Cleaning up bad values downstream hides the cause, adds cost, and makes the workflow harder to debug later.

# A working example

A lender receives a loan file over several days: an application form, pay stubs, W-2s, tax returns, and bank statements, sometimes bundled into one PDF and sometimes emailed one at a time.

The workflow that handles it:

<p />

1. <b>Source:</b> documents arrive at the workflow's email address as they come in, so nobody waits for a complete file to start
2. <b>Split:</b> a bundled PDF becomes one row per document inside it
3. <b>Classify:</b> each row is tagged as application, pay stub, W-2, tax return, or bank statement, with a catch-all class for anything unrecognized
4. <b>Extract:</b> each class gets its own field set. Names, dates, employer, gross pay, period, balances, everything read straight off the page with citations.
5. <b>Aggregate:</b> rows group by application ID, so one row now represents the whole file with every document's values in it
6. <b>Formula:</b> the cross-checks run. Does W-2 income line up with the pay stubs? Does the application match the tax return? Are all required documents present?
7. <b>Review:</b> files where everything agrees continue automatically. Any conflict or missing document routes to an analyst, who sees both numbers highlighted in their source documents and resolves it in a couple of minutes.
8. <b>Export:</b> the finished row posts to the lender's system through a webhook

The same structure works for insurance submissions, tax packets, claims, customs filings, and 401(k) onboarding. What changes is the document list, the field set, and the rules.

# Patterns that come up most

- <b>Classify then branch:</b> one intake, several document types, a separate extraction path for each. The catch-all class keeps a new document type from producing empty columns unnoticed.
- <b>Split then aggregate:</b> a packet becomes rows, the rows become one case. This is the standard setup for multi-document review.
- <b>Reconcile across documents:</b> extract the same value from two sources, compare in a Formula node, route only disagreements to a person. Use this any time the same value appears in more than one document.
- <b>Gate then review:</b> a confidence floor or a failed check decides who gets seen by a human. Set the gate once you have real scores in front of you.
- <b>Reference lookup:</b> keep rate tables, code matrices, or fee schedules in their own workflow and pull values in with a Lookup node instead of re-extracting or hardcoding them
- <b>Metadata passthrough:</b> when the sending system already knows the document type or case ID, send it as metadata on ingest and skip classification entirely

# Getting documents in

- <b>Upload:</b> drag files into the Source node
- <b>Email:</b> each workflow can take documents at its own address, in the form <code>workflows+<workflow-id-or-slug>@reducto.ai</code>. Attachments are required and the sender has to belong to your organization.
- <b>Google Drive:</b> point a workflow at a folder and new files in it become new rows
- <b>Webhook/API:</b> post a file URL to the workflow's ingest endpoint with a bearer token. Attach your own <code>metadata</code> object and it comes back on results and can drive conditions downstream, which is the simplest way to skip classification when your system already knows the document type. A <code>200</code> means accepted, not finished.

Box, Microsoft 365, Snowflake, Dropbox, and Attio appear in the connector marketplace but are not live yet.

# Running a workflow

Four ways to run:

- <b>Run workflow:</b> every node over every row, regardless of state
- <b>Run from selection:</b> only the rows you highlighted in the spreadsheet, starting at the node you pick. Use this after fixing a handful of bad rows.
- <b>Run stale only:</b> leaves up-to-date outputs alone and re-runs only the rows your edits invalidated. The default after small changes.
- <b>Run from a node:</b> every row, but starting at the node you pick instead of the top. Upstream outputs stay as they are, and that node plus everything after it re-runs. Use this after editing a single node's config, like tightening a field description or fixing a formula.

Rows fail one at a time, so a single bad document does not take down the batch. The Runs page lists which records failed.

Two kinds of failure:

- <b>Hard failure:</b> something on our side broke. A service was down, a model was unavailable, a request timed out. Retry, or tell us.
- <b>Soft failure:</b> the run finished and the output is not usable. A new batch drifted from the schema, confidence dropped across a column, documents got misclassified. Retrying changes nothing. The workflow needs a look.

Soft failures are easy to miss. When output looks off, check confidence across the column and the version stamp on the run.

# Working with the results

- <b>Citations:</b> click any extracted value to open the document at the exact spot it came from
- <b>Confidence:</b> every extracted cell carries one, and it is what you tune review thresholds against
- <b>Overrides:</b> edit any cell. Your value takes over, the original AI value and its confidence stay underneath, the change is recorded with your name and a timestamp, and re-running will not overwrite it.
- <b>Aggregate breakdowns:</b> a formula cell in an aggregate row shows each contributing document's input, so you can see how a total was computed
- <b>Bulk selection:</b> shift+click and shift+arrow select ranges to copy into another spreadsheet

# Review

A Review node holds a row until a person acts. States are Unassigned, Assigned, Approved, and Denied. Assignment is round-robin across the reviewers you list, conditional on a field or confidence value, or manual pickup from the spreadsheet.

Two decisions determine whether review helps or slows things down:

- <b>Scope:</b> send up the fields the decision actually turns on, not the whole row
- <b>Gate:</b> route on a threshold or a failed check. If a reviewer is touching every row, the gate needs adjusting.

# Getting data out of Atlas

- <b>Google Sheets:</b> an Export node writes the columns you choose to a sheet
- <b>Salesforce:</b> available on request. Access is gated today, so ask your Reducto contact to turn it on.
- <b>Webhooks:</b> each finished row fires a <code>row.completed</code> event with a full payload, including field values with type, confidence, and citations, plus document metadata. Requests are signed, retries happen, and a row can legitimately arrive twice: once when it passes with a warning and again after a reviewer corrects it. Key your consumer on <code>row_id</code> and treat the newest payload as the current one.
- <b>CSV:</b> download the visible rows straight from the spreadsheet
- <b>Slack:</b> run, review, and failure notifications, configurable per workflow

# Access and permissions

Two layers:

- <b>Organization role:</b> Owner, Admin, or Member
- <b>Workflow access:</b> Owner, Editor, Reviewer, or Viewer, granted per workflow or per folder. Folder grants cascade to everything inside.

So a reviewer can be given exactly one workflow and nothing else, and a builder can be given edit rights on their own workflows without touching anyone else's.

# Building faster with the MCP

The Atlas MCP puts the same building blocks in Claude, which is useful for repetitive work: standing up a first draft from a description, editing schemas in bulk, reading or downloading data, running evaluations against ground truth and reporting accuracy deltas before you accept a change. On a Claude Team or Enterprise plan an org admin has to add it.

<i><b>Build with it, then open the workflow and read what it made. The MCP can produce a workflow you don’t understand, so read it before you run it on real documents or integrate the workflow into production.</b></i>

# Where workflows tend to go wrong

Most problems stem from one of these:

- <b>A field description doing the model's thinking:</b> if a description explains a policy so the model can output a conclusion, there is nothing to audit when it is wrong. Extract the inputs, apply the policy in a node.
- <b>No catch-all class:</b> an unrecognized document type produces empty columns instead of an obvious exception
- <b>Reviewing everything:</b> an ungated review queue recreates the manual process with extra steps
- <b>An Agent covering for a weak schema:</b> costs more, hides the cause, and makes the failure harder to trace
- <b>Aggregate keys that do not match:</b> grouping on a value formatted differently across documents splits one case into several rows. Normalize the key.
- <b>Nobody looking at soft failures:</b> the run finished without errors while a new document batch drifted from the schema. Confidence and version stamps are what catch this.

# Tips

- <b>Tune on real documents:</b> test against the messy scans. A workflow validated on clean samples will not hold up on a real batch.
- <b>One document type first:</b> get it clean end to end, then add classification and the rest
- <b>Facts first, conclusions after:</b> extract what is on the page, derive the answer in a Formula or Agent node, keep the trail intact
- <b>Look at confidence before setting a threshold:</b> run a batch, see where the scores actually sit, then set the gate
- <b>Name nodes and fields the way your team talks:</b> the graph and the spreadsheet become the process documentation, so plain names beat clever ones
- <b>Turn citations on and use them:</b> the fastest way to find a weak field is clicking three values and seeing where the model looked

# Small things to know

- <b>Cmd+K:</b> search across workflows and their contents, jump to a recent one, see how many reviews are waiting on you
- <b>Share links:</b> a workflow has a link you can send to anyone with access, which is the fastest way to get a second opinion on a build
- <b>Favorites:</b> star the workflows you use most and filter the home page down to them
- <b>Copy as JSON:</b> copy a whole workflow and import it elsewhere, which beats rebuilding a similar pipeline from scratch
- <b>Slack notifications:</b> rules are per workflow, so a high-stakes pipeline can notify a channel without quieter ones doing the same
- <b>Credits:</b> each run reports what it consumed, and it is useful to watch the first time you add an Agent node to a large batch

# FAQs

<toggle>
How is this different from Studio and the API?

Studio and the API are for engineers building document processing into their own product. Atlas is the application your team uses directly: builder, spreadsheet, review queue. Plenty of teams use both, pushing documents in through the API and working the results in the UI.
</toggle>

<toggle>
Do I need to write code?

No. Building, running, and reviewing are all in the UI. Code only enters if you want documents pushed in or results pulled out programmatically.
</toggle>

<toggle>
What documents can it handle?

PDFs, scans, photos, Office files, and spreadsheet-style reports. Quality of the scan matters less than you would expect; a document with no consistent structure at all matters more. API ingest caps files at 100 MB.
</toggle>

<toggle>
How accurate is it?

That depends on the documents and how well the schema is written. Run a real batch, look at where the confidence scores sit, and spot-check citations on a few values. That will tell you where you stand on your own documents.
</toggle>

<toggle>
Does every row need review?

No, and if it does the setup needs work. Gate review on confidence or a failed check so clean rows pass through and people only see exceptions.
</toggle>

<toggle>
What happens when one document fails?

That row fails and the rest of the run continues. The Runs page shows which records failed so you can fix and re-run only those.
</toggle>

<toggle>
Can I correct a wrong value by hand?

Yes. Edit the cell. The correction is stored as an override with your name, a timestamp, and the original AI value kept underneath, and re-running will not overwrite it.
</toggle>

<toggle>
Can I change a workflow that is already in use?

Yes. Every run is stamped with the version that produced it, so you can jump to the builder snapshot behind any past run or restore an earlier version. Changing a schema does not rewrite history.
</toggle>

<toggle>
Can two workflows share data?

A Lookup node matches rows against another workflow's output table and pulls fields in, like a join. Useful when reference data lives on its own cadence, such as a rate or fee table that updates monthly while intake runs daily.
</toggle>

<toggle>
Can I give it our internal reference material?

Knowledge bases hold references your process depends on but that never pass through extraction: regulations, carrier guides, SOPs, glossaries. Attach a knowledge base to a workflow and it will suggest schema improvements grounded in those sources, which you accept or dismiss. Nothing changes on its own.
</toggle>

<toggle>
How long do you keep our data?

Atlas stores documents and run history on purpose, since review, correction, and audit all depend on being able to open a run from last quarter. You can delete individual records or whole workflows, turn ingest channels off, and have everything deleted at termination. The Reducto API behaves differently and deletes within 24 hours. Specific retention periods can be written into a contract.
</toggle>

<toggle>
How are connector credentials handled?

OAuth tokens and API keys are encrypted at rest with per-organization keys and decrypted only in memory, for the length of a single API call. They are never exposed to the frontend or written to logs. A connection can be scoped to one user or shared across the org, and OAuth is the better choice wherever the provider offers it.
</toggle>

<toggle>
Where do I go with a question or a bug?

Your shared Slack channel with us, or any channel of contact you have with the team. Send the workflow link and the specific run, since the run carries the version that produced the result.
</toggle>

<toggle>
Is there an audit trail?

Cell-level history is available at the field, document, and cell level, and it separates human corrections from the original extraction. On our side, employee access to customer data requires a documented reason, is time-limited, and is logged.
</toggle>
</content>
</page>
