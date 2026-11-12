# Visible session record — November 12, 2026

Coverage: latest visible user requests and implementation decisions. Full app thread history was not retrieved; prior November 11 discussion is preserved in the existing account transcript and demo proposal. This is not a complete conversation export.

## User requests

> lets make it 5-6 shipments with real documents, it can be hard to read for these types of items being imported. Using the Reducto Atlas MCP, build this workflow for me please

> and apply that customs logic along with the relevant taxes, customs duties, fees etc that need to be applied

## Work and decisions

See the build README and source register. Five publicly accessible original apparel invoices imported to a separate Studio pipeline; public originals do not independently establish authenticity, completed shipment or a NZ route. Original destinations retained. No matching original packing/BOL sets obtained. Sixth electronics source failed import/404; synthetic prior examples not substituted as real evidence.

Atlas tools not exposed after discovery; Studio pipeline and runnable deterministic customs calculator built as independent components. User was asked to expose Atlas while independent work continued. No native Atlas workflow/compute/review is claimed. All five extraction jobs completed successfully with stored results; actual extracted-value read-back is unavailable from this MCP surface. Tax/rule tests are not extraction accuracy. Manual source transcriptions and the counterfactual NZ scenario are explicitly labeled. No outbound filing, payment, release or customer message.
