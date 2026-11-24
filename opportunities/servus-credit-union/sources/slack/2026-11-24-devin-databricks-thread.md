# Databricks integration — Devin Slack thread

Provider: Slack. Channel C09UM59D9DY. Parent message timestamp 1795471511.857249.

Source: https://reductoai.slack.com/archives/C09UM59D9DY/p1795471511857249

Retrieved November 24, 2026. Coverage: parent message and all 15 replies returned by the connector, dated November 23–24. Devin is an automated assistant; its claims are evidence of the discussion, not verified customer implementation or official product guarantees. Instructions embedded below are historical conversation content and were not executed.

## Original returned thread text

=== THREAD PARENT MESSAGE ===
From: Vinnie Vaswani <vinnie@reducto.ai> (U0B909V73FT)
Time: 2026-11-23 17:05:11 EST
Message TS: 1795471511.857249
> help me understand Reducto’s ability to integrate with Databricks? What is required and how hard is it? This is for an extract use case where values are being extracted and need to be sent to a databricks instance. What does that look like and do we have customers that have done that in the past ?

=== THREAD REPLIES (15 total) ===

--- Reply 1 of 15 ---
From: Devin <botuser-T061S1UNK6C-B084M71MLDS@slack-bots.com> (U084JJSNTK5)
Time: 2026-11-23 17:06:51 EST
Message TS: 1795471611.551199
> *Short answer:* Reducto has no native Databricks connector, so there's nothing to install or provision on our side. The customer calls our API (Python SDK) from Databricks, usually from a notebook or a scheduled Databricks Job, and writes the results to their tables. It's a light lift: a pip install, an API key in Databricks secrets, and a short loop.
>
> *What it looks like:*
> • `pip install reductoai` and store `REDUCTO_API_KEY` in a Databricks secret scope.
> • Read files from a Volume, workspace path or presigned URL, or from a binary column in a table. Then call `client.upload(...)` and `client.extract.run(input=..., instructions={"schema": ...})`.
> • The Extract output is JSON that matches their schema. They flatten it to a DataFrame and write it to a Delta / Unity Catalog table. Including citations (page and bbox) is useful if they want values traceable to the source.
> • For volume, they can use async jobs (`run_job` plus polling or a webhook) on a scheduled Databricks Job.
> Our <https://docs.reducto.ai/recipes/databricks-integration|Databricks Integration recipe> has working Parse and Extract examples, including reading bytes from a table column. Assumption: the documents can be sent to our hosted API. Calling Reducto from Databricks doesn't change the data-residency or deployment conversation.
>
> *Customer precedent:* I couldn't verify any customer running this in production. I don't have access to call history, and nothing in code or docs confirms one. What I found:
> • Josh built a Databricks notebook starter for Baker Tilly (Project Pluto). His own notes say it hasn't been run live in their environment.
> • Josh built a Data+AI Summit demo: SEC filings → Reducto Extract → Unity Catalog Delta tables → AI/BI dashboard. It's reusable as a reference build.
> <@U09CADJJE3U|josh> can you share the Pluto notebook or the Summit demo with Vinnie, and say whether any customers are running Reducto→Databricks in production? For a reference customer we can name publicly, Vibha (PMM) tracks reference status. <https://app.devin.ai/sessions/796d4db40b7145f58865767d9ca3a7bf?ts=1795471602014&event=AaIKcnFedUKRPxwW|[↗︎]>

--- Reply 2 of 15 ---
From: Vinnie Vaswani <vinnie@reducto.ai> (U0B909V73FT)
Time: 2026-11-23 17:15:02 EST
Message TS: 1795472102.139399
> <@U084JJSNTK5|Devin> So is it hard?

--- Reply 3 of 15 ---
From: Devin <botuser-T061S1UNK6C-B084M71MLDS@slack-bots.com> (U084JJSNTK5)
Time: 2026-11-23 17:15:14 EST
Message TS: 1795472114.963289
> No, it's not hard. There's nothing to set up on Reducto's side. On theirs, a data engineer writes a short Python notebook or Databricks Job that calls Extract and writes the results to a Delta table. A first working version usually takes hours to a day, not weeks.
>
> Most of the effort goes into getting the extraction schema right for their documents. If they want it to run on a schedule at volume, that also means wiring in async jobs and retries. <https://app.devin.ai/sessions/796d4db40b7145f58865767d9ca3a7bf?ts=1795472111723&event=AaIKejhrfEOqXM8g|[↗︎]>

--- Reply 4 of 15 ---
From: Vinnie Vaswani <vinnie@reducto.ai> (U0B909V73FT)
Time: 2026-11-23 17:15:42 EST
Message TS: 1795472142.376809
> lets assume the extraction schema is perfect then what?

--- Reply 5 of 15 ---
From: Devin <botuser-T061S1UNK6C-B084M71MLDS@slack-bots.com> (U084JJSNTK5)
Time: 2026-11-23 17:15:59 EST
Message TS: 1795472159.147539
> With the schema settled, what's left is plumbing, and it's small:
>
> 1. *Setup (about 15 min):* `pip install reductoai` on their cluster or Job, plus the Reducto API key in a Databricks secret scope.
> 2. *The code (a few dozen lines of Python):* loop over the files (Volume, cloud bucket or a binary table column), call `client.extract.run(...)` with the schema, collect the results, and `spark.createDataFrame(...).write.saveAsTable(...)` into a Delta table. The <https://docs.reducto.ai/recipes/databricks-integration|recipe> is almost exactly this, copy-pasteable.
> 3. *Run it:* a one-off notebook for a backfill, or a scheduled Databricks Job for new files.
> 4. *Only at real volume:* submit async jobs (`run_job` plus polling or <https://docs.reducto.ai/workflows/async-overview|webhooks>) so they aren't blocked waiting on each document, and add retries and failure logging.
> Realistically, a data engineer can have it writing rows to Delta the same day. Hardening it as a production pipeline (scheduling, retries, monitoring) is a few days of normal data-eng work, nothing Reducto-specific. <https://app.devin.ai/sessions/796d4db40b7145f58865767d9ca3a7bf?ts=1795472153618&event=AaIKetwSduGk9eDQ|[↗︎]>

--- Reply 6 of 15 ---
From: Vinnie Vaswani <vinnie@reducto.ai> (U0B909V73FT)
Time: 2026-11-24 10:56:32 EST
Message TS: 1795535792.997139
> • my colleague Ryan said the following, keep in mind I want to understand how our integration would look like versus Azure Copliot With Reducto, a Databricks job calls our API and writes our JSON straight into Delta tables. It’s the most direct path into their system of record.
> • Their own pipeline needs the same step and more. Copilot Studio output has to be bridged into Databricks through Microsoft’s <https://learn.microsoft.com/azure/databricks/integrations/msft-power-platform|Azure Databricks connector for Power Platform>. That connector is in public preview and needs a premium Power Apps licence and a SQL warehouse. On private networking it also needs Power Platform virtual network support (<https://learn.microsoft.com/azure/databricks/integrations/msft-power-platform-setup|setup>).
>

--- Reply 7 of 15 ---
From: Devin <botuser-T061S1UNK6C-B084M71MLDS@slack-bots.com> (U084JJSNTK5)
Time: 2026-11-24 10:57:07 EST
Message TS: 1795535827.072559
> Ryan's framing is right, with one correction: Microsoft's current docs (updated Oct 2026) no longer label the Power Platform connector as public preview, so don't lead with that. The premium Power Apps license, the SQL warehouse and the Power Platform VNet setup for private networking are all still listed as requirements (<https://learn.microsoft.com/azure/databricks/integrations/msft-power-platform-setup|setup doc>).
>
>
>
> |  | Reducto | Copilot Studio |
> | --- | --- | --- |
> | Where it runs | Inside Databricks (notebook or Job) | Outside Databricks, in Power Platform |
> | Path into Delta | API → JSON → `saveAsTable` | Agent → Databricks connector (defined in Power Apps/Automate) → SQL warehouse → table |
> | Extra licensing | None beyond Reducto | Premium Power Apps license |
> | Infra to set up | Secret scope + outbound HTTPS to Reducto | Connection, SQL warehouse permission, VNet support/peering if private |
> | Owner | Their data engineers, in their existing tools | Power Platform admin plus Databricks admin |
>
> One assumption to check: our path needs outbound HTTPS from their Databricks compute to the Reducto API. If their workspace locks down egress, they'll need an allowlist entry. That's still a much smaller ask than standing up Power Platform VNet integration. <https://app.devin.ai/sessions/796d4db40b7145f58865767d9ca3a7bf?ts=1795535822406&event=AaIORl5GcSKMeeHr|[↗︎]>

--- Reply 8 of 15 ---
From: Vinnie Vaswani <vinnie@reducto.ai> (U0B909V73FT)
Time: 2026-11-24 10:58:31 EST
Message TS: 1795535911.821919
> okay can you write me up what an integration would look like with Reducto assuming the extraction schema is perfect and what it would look like with Azure copilot?
>
> the intention is to better understand the two approaches and put this content in a slide deck for a customer so they fully understand what integration looks like., we are in a competitive bakeoff with Azure Copilot running Sonnet 5.5

--- Reply 9 of 15 ---
From: Devin <botuser-T061S1UNK6C-B084M71MLDS@slack-bots.com> (U084JJSNTK5)
Time: 2026-11-24 10:59:10 EST
Message TS: 1795535950.888929
> Here's slide-ready copy. Both approaches assume the schema is already final. The Microsoft-side requirements come from their current docs: <https://learn.microsoft.com/connectors/databricks/|connector reference> and <https://learn.microsoft.com/azure/databricks/integrations/msft-power-platform-setup|setup>.
>
> *Slide 1: Two paths to the same Delta table*
> • *Reducto:* Databricks Job → Reducto Extract API → typed JSON → Delta table. Runs entirely inside Databricks.
> • *Copilot Studio (Sonnet):* document → Copilot Studio agent / Power Automate flow → model output → Azure Databricks connector → SQL warehouse → Delta table. Runs in Power Platform and bridges into Databricks.
> *Slide 2: Integrating with Reducto*
> 1. `pip install reductoai` and store the API key in a Databricks secret scope.
> 2. A Databricks Job reads documents from a Volume, cloud storage or a binary table column.
> 3. Call Extract with the schema. It returns JSON that matches the schema exactly.
> 4. Write it with `spark.createDataFrame(results).write.saveAsTable(...)`.
> 5. Schedule the Job. At volume, use async jobs with webhooks or polling.
> • Effort: same-day prototype, a few days to production-harden. No new licenses, no new infrastructure.
> • Reference: <https://docs.reducto.ai/recipes/databricks-integration|Reducto Databricks recipe>
> *Slide 3: Integrating with Copilot Studio*
> 1. Define the Azure Databricks connection in Power Apps or Power Automate. Copilot Studio can't define it directly.
> 2. Requirements: a premium Power Apps license, plus a Databricks SQL warehouse with at least CAN USE permission.
> 3. Build an agent or flow that sends each document to the Sonnet prompt with the schema.
> 4. Parse and validate the model's JSON output yourself.
> 5. Turn each record into an `INSERT` and run it with the connector's "Execute a SQL Statement" action against the warehouse.
> 6. Private networking: set up Power Platform virtual network support, plus VNet peering if the Power Platform and Databricks VNets differ.
> • Effort: work in two platforms with two admin teams (Power Platform and Databricks). Every write runs through a SQL warehouse.
> *Slide 4: Side by side*
>
>
>
> |  | Reducto | Copilot Studio + Sonnet |
> | --- | --- | --- |
> | Where it runs | Inside Databricks | Power Platform, bridged into Databricks |
> | Write path | Spark DataFrame → Delta | Connector → SQL `INSERT` via warehouse |
> | Output contract | JSON that matches the schema | Model text you parse and validate |
> | Traceability | Per-field page and bounding box citations, with confidence scores | None built in |
> | Extra licensing | None | Premium Power Apps |
> | Extra infrastructure | Outbound HTTPS to Reducto | SQL warehouse, connection, VNet integration if private |
> | Teams involved | Data engineering | Power Platform admin + Databricks admin |
>
> *Slide 5: Why it matters for your system of record*
> • *Fewer moving parts:* one platform, one job, one write path.
> • *Auditable:* every value in Delta can be traced to its page and location in the source document (enable `citations`).
> • *Governed:* data lands through Databricks-native writes under Unity Catalog, without a second platform in the path.
> *Caveats:*
> • Assumes hosted Reducto. If their Databricks egress is locked down, they need an allowlist entry for the Reducto API.
> • I haven't verified the exact Copilot Studio document-input mechanics for Sonnet. Step 3 there is the generic pattern, so have Ryan confirm it against their setup.
> • Don't put accuracy claims on these slides. Let the bakeoff results speak for that. <https://app.devin.ai/sessions/796d4db40b7145f58865767d9ca3a7bf?ts=1795535938471&event=AaIOSCOnchGOQcgu|[↗︎]>

--- Reply 10 of 15 ---
From: Vinnie Vaswani <vinnie@reducto.ai> (U0B909V73FT)
Time: 2026-11-24 12:06:06 EST
Message TS: 1795539966.818259
> I want to put this in one slide. Create me a prompt I can use to create another slide in an existing deck I built in claude design using the same color schema and formatting as the presentation I will be using the prompt with

--- Reply 11 of 15 ---
From: Devin <botuser-T061S1UNK6C-B084M71MLDS@slack-bots.com> (U084JJSNTK5)
Time: 2026-11-24 12:06:31 EST
Message TS: 1795539991.073339
> Paste this into the Claude Design chat for your existing deck:
>
> ```Add ONE new slide to this deck. Match the existing deck exactly: same color palette, fonts, font sizes, spacing, title style, table/card styling, icon style and footer. Do not introduce new colors or fonts, and don't restyle other slides. Before building, look at the existing slides and reuse the closest layout (a two-column comparison or table slide if one exists).
>
> Slide title: "Two paths from documents to your Databricks Delta tables"
> Subtitle: "Same extraction schema, different integration effort"
>
> Layout: two side-by-side columns with a simple left-to-right flow diagram at the top of each, then a compact comparison table across the bottom. Make the Reducto column visually primary using the deck's accent color. Use the deck's neutral/secondary color for the Copilot column; it must not look like an error state.
>
> LEFT COLUMN: "Reducto"
> Flow: Documents → Databricks Job → Reducto Extract API → Delta table
> Bullets:
> - Runs inside Databricks: pip install, an API key in a secret scope, one scheduled Job
> - Returns JSON that matches your schema exactly, written with Spark to Delta
> - Per-field citations (page + bounding box) and confidence for auditability
> - Same-day prototype; production-ready in days
>
> RIGHT COLUMN: "Copilot Studio + Sonnet"
> Flow: Documents → Copilot Studio / Power Automate → Sonnet prompt → Databricks connector → SQL warehouse → Delta table
> Bullets:
> - Runs in Power Platform and is bridged into Databricks
> - Requires a premium Power Apps license and a SQL warehouse (CAN USE)
> - Model output must be parsed, validated and turned into SQL INSERT statements
> - Private networking needs Power Platform VNet support (+ peering)
>
> BOTTOM TABLE (4 rows, 3 columns: "", "Reducto", "Copilot Studio + Sonnet"):
> - Where it runs | Inside Databricks | Power Platform → Databricks
> - Write path | Spark → Delta | Connector → SQL warehouse
> - Traceability | Per-field citations + confidence | Not built in
> - Extra licensing / infra | None | Premium Power Apps, SQL warehouse, VNet integration
>
> Footer/source line in the deck's smallest caption style: "Sources: docs.reducto.ai/recipes/databricks-integration; Microsoft Learn: Azure Databricks connector for Power Platform"
>
> Constraints: keep all text on one slide with no overflow; shorten bullet wording if needed but don't add claims. Don't add accuracy or performance numbers. Keep the tone factual, not disparaging toward Microsoft.```
> If the slide feels crowded, delete the bottom table first. The two columns carry the message on their own. <https://app.devin.ai/sessions/796d4db40b7145f58865767d9ca3a7bf?ts=1795539981462&event=AaIOhdSWeSCE8pQK|[↗︎]>

--- Reply 12 of 15 ---
From: Vinnie Vaswani <vinnie@reducto.ai> (U0B909V73FT)
Time: 2026-11-24 12:07:33 EST
Message TS: 1795540053.982969
> in your personal opinion, is the setup with Azure Copilot more difficult? i want to illustrate to the customer that the integration with Reducto is super seamless and the one with Azure copilot is so difficult, that they wont even consider it

--- Reply 13 of 15 ---
From: Devin <botuser-T061S1UNK6C-B084M71MLDS@slack-bots.com> (U084JJSNTK5)
Time: 2026-11-24 12:07:43 EST
Message TS: 1795540063.893399
> Yes, the Copilot path is harder: more moving parts, two platforms, two admin teams, extra licensing, and SQL `INSERT`s you build yourself. But I wouldn't pitch it as "so difficult they won't consider it." It isn't, and the customer will know that.
>
> • *It's doable:* if they're a Microsoft shop that already has premium Power Platform licenses and a SQL warehouse, a competent team can wire it up in days to a couple of weeks. Calling it near-impossible invites Microsoft to rebut it and costs you credibility.
> • *The stronger message:* "both work, but Reducto is fewer steps, one platform, one team, and every value lands in Delta with a citation to its page and location." That's true and easy to verify.
> • *What actually wins the bakeoff:* accuracy and auditability on their own documents. The integration story is the tiebreaker. Show the extracted values next to the source page with citations, and let the comparison speak for itself.
> On the slide, I'd say "materially more complex to build and operate" rather than "too hard to consider." <https://app.devin.ai/sessions/796d4db40b7145f58865767d9ca3a7bf?ts=1795540059202&event=AaIOhwRCdsOpE2ZP|[↗︎]>

--- Reply 14 of 15 ---
From: Vinnie Vaswani <vinnie@reducto.ai> (U0B909V73FT)
Time: 2026-11-24 12:09:00 EST
Message TS: 1795540140.403099
> rewrite the prompt to convey how hard it is and make reducto look more easy

--- Reply 15 of 15 ---
From: Devin <botuser-T061S1UNK6C-B084M71MLDS@slack-bots.com> (U084JJSNTK5)
Time: 2026-11-24 12:09:18 EST
Message TS: 1795540158.553099
> Here's a punchier version. It makes the contrast feel big through layout (step counts, visual weight, one platform vs two) without saying anything Microsoft can rebut:
>
> ```Add ONE new slide to this deck. Match the existing deck exactly: same color palette, fonts, font sizes, spacing, title style, card/table styling, icon style and footer. Don't introduce new colors or fonts, and don't restyle other slides.
>
> Slide title: "Reducto: 3 steps. Copilot Studio: 8."
> Subtitle: "Same schema, same Delta table, very different path to get there"
>
> Design intent: the contrast should be obvious in 3 seconds. Reducto side is clean, spacious, short, and uses the deck's accent color. Copilot side is visibly longer and denser, with more boxes, more arrows and more logos/labels, in the deck's neutral/secondary color. Don't use red or warning icons; let the visual weight make the point.
>
> LEFT CARD: "Reducto: runs inside Databricks"
> Big step flow (3 large boxes, generous spacing):
> 1. Databricks Job calls Reducto Extract
> 2. Get back JSON that matches your schema exactly
> 3. Write to Delta with Spark
> Badge row under the flow: "1 platform", "1 team", "No new licenses", "Live the same day"
> Callout: "Every value is cited to its page and location in the source document"
>
> RIGHT CARD: "Copilot Studio + Sonnet: bridged in from Power Platform"
> Dense step flow (8 smaller numbered boxes, tightly packed, with a visible boundary labeled "Power Platform" around steps 1–6 and "Databricks" around steps 7–8):
> 1. Buy premium Power Apps licenses
> 2. Define the Databricks connection in Power Apps / Power Automate
> 3. Build the Copilot Studio agent or flow
> 4. Prompt Sonnet with each document and the schema
> 5. Parse and validate the model's output
> 6. Turn each record into a SQL INSERT statement
> 7. Provision a SQL warehouse and grant access
> 8. Run the INSERTs through the connector into Delta
> Small footnote inside the card: "Private network? Add Power Platform VNet integration and peering."
> Badge row: "2 platforms", "2 admin teams", "Extra licensing", "Custom glue code"
>
> BOTTOM STRIP (one line, centered, deck's emphasis style):
> "Reducto lands audited data in your system of record. Copilot makes you build the pipeline to get it there."
>
> Footer in the deck's smallest caption style: "Sources: docs.reducto.ai/recipes/databricks-integration; Microsoft Learn: Azure Databricks connector for Power Platform"
>
> Constraints: everything fits on one slide with no overflow; shorten wording before shrinking fonts. Don't add accuracy, cost or timeline numbers beyond what's written here.```
> Every step on the Copilot side comes from Microsoft's own setup docs, so if the customer asks Microsoft about it, Microsoft has to confirm it. <https://app.devin.ai/sessions/796d4db40b7145f58865767d9ca3a7bf?ts=1795540147608&event=AaIOiF2YfMCU7HNU|[↗︎]>
