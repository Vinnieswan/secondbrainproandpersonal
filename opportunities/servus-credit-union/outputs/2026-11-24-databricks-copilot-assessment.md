# Databricks integration: Copilot Studio assessment

Prepared November 24, 2026. Read the complete [Devin Slack thread](../sources/slack/2026-11-24-devin-databricks-thread.md), then checked the official documentation below. This is a technical assessment, not a validated estimate for Servus's environment. The thread discusses Copilot Studio / Power Automate; the phrase Azure Copilot does not independently identify the customer's exact architecture or model version.

## How difficult is it?

The basic integration is a supported, ordinary data-integration task. With an existing extraction flow, working identity/permissions and reachable Databricks resources, producing a first table write is likely straightforward for an experienced team. This is engineering judgment, not a promised schedule. Enterprise networking, governance and end-to-end human review can make deployment substantially more involved. No evidence establishes the number of engineer-days needed at Servus.

Microsoft documents a premium Power Platform connector, a connection established in Power Apps or Power Automate, SQL warehouse access, and identity configuration. Private endpoints require additional networking setup; peering is conditional on network topology. Existing licenses and resources may already meet some requirements, so do not equate prerequisites with net-new purchases. See [setup](https://learn.microsoft.com/en-us/azure/databricks/integrations/msft-power-platform/setup).

## Plausible implementation paths

1. Copilot Studio/Power Automate produces structured output; the flow validates/maps it and executes parameterized SQL through the connector to write the destination table.
2. The flow persists output in an approved shared storage location and invokes an existing Databricks job, passing a file reference or other suitable parameters. The job validates/transforms and writes Delta records. This is an architecture proposal, not a confirmed customer design. Microsoft documents both SQL statement execution and job invocation in [Power Platform usage](https://learn.microsoft.com/en-us/azure/databricks/integrations/msft-power-platform/usage) and the [connector reference](https://learn.microsoft.com/en-us/connectors/databricks/). The job route does not require every write to be a per-record SQL INSERT through a warehouse; connector connection prerequisites still need verification for the chosen route.

For either route, work remains on credentials, table permissions, type/period mapping, duplicate handling, retries, monitoring, approval states and correction audit history. Adding Databricks as a Copilot knowledge source concerns reading data and is not itself a write-back pipeline.

## Corrections to Devin's proposed slide

- **Three versus eight steps is an uneven comparison.** The Copilot list includes setup, licensing and extraction work while the Reducto list omits equivalent setup and production hardening. Since Servus already has an extraction prototype, rebuilding it should not automatically be counted as remaining work.
- **Reducto does not run entirely inside Databricks in the proposed hosted route.** The notebook/job runs there and calls the external Reducto API. Data processing location and residency remain deployment questions. [Reducto's recipe](https://docs.reducto.ai/recipes/databricks-integration) demonstrates an SDK/API workflow, not zero integration work or a no-egress deployment.
- **Custom SQL INSERTs are not the only Microsoft route.** The connector supports job triggers as well as parameterized SQL. Using a Databricks job may make the downstream write path similar on both options.
- **Net-new licensing, two separate teams and a newly provisioned warehouse are not established customer facts.** Confirm existing entitlements/resources and actual ownership. Current reviewed Microsoft pages do not label this connector public preview.
- **Same-day go-live and production-ready in days are not verified commitments.** The basic recipe does not implement the complete Servus human-validation/security workflow. Devin's thread also explicitly says production reference customers were not verified.
- **Auditability claims need evidence.** Demonstrate Reducto's available citations on the exact configuration, and inspect the internal output before asserting that it has no traceability. Schema-conforming output is not a guarantee that values are correct or production data needs no validation.

## Customer positioning and next questions

Reducto offers a documented API/SDK route that Servus can orchestrate from its Databricks jobs. Whether this saves material effort depends on their existing Power Platform deployment, network policy and the remaining review workflow. Demonstrate the actual path and obtain a comparative implementation estimate rather than presenting Copilot as prohibitively difficult.

Ask Cuong/Yichuan:

1. Is the current solution Copilot Studio + Power Automate, another Azure service, or custom code? Where is its JSON persisted?
2. Which licenses, warehouse, job compute, service identities and network routes already exist?
3. Can it invoke a Databricks job and pass an approved output-file reference?
4. What has already been proven on each option, and what remains for human review, audit history, duplicate prevention and failure recovery?
5. Who owns the remaining work and estimates it? What demonstration closes the integration acceptance gate?

No customer deployment, approved quote, verified reference customer or live integration test was performed in this task. No Slack replies or other messages were sent.
