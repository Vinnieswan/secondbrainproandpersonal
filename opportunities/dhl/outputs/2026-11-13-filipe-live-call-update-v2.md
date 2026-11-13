# November 13 — updated live-call interpretation

Source: second user-provided partial transcript, preserved verbatim in transcripts/meetings/user-provided/2026-11-13-technical-discussion-live-excerpt-v2.txt. No timestamps; ends mid-response. This is the same ongoing meeting, not another event.

## Newly clarified

- Training: Filipe means the traditional need to supply multiple example documents to train extraction, not provider use of DHL data. Ryan says no such training is needed. This resolves the ambiguity in the first excerpt; it does not remove the need for representative testing/configuration.
- Modular execution and cost: Filipe asks whether pipelines can include only required stages and whether Split adds cost. Ryan says stages may also be chained individually, referencing previous jobs. This is a seller explanation, not demonstrated recovery or verified billing behavior. Exact rates, replay costs and source correlation remain unverified.
- Overfitting: Filipe explicitly questions performance on documents beyond the samples used to tune prompts. Ryan discusses development/held-out samples and an evaluations tool, and shows a visual interface described as work in progress. No sample count, test plan or acceptance threshold is agreed. His illustrative minimum is not a statistically justified customer criterion.
- Monitoring: Filipe worries the golden dataset may cease to represent incoming documents. He then clarifies that his requested simpler signal is a trend in model confidence, ideally percentages behind high/medium/low, allowing him to see decline month to month. His 95/85/75 example is a desired illustrative signal, not measured accuracy or an established API numeric field.
- Ryan discusses possible future judging/alerting and customer-side sampled checking before Filipe clarifies the confidence-trend requirement. Do not record future product ideas as available features or agreed deliverables. The excerpt ends before a complete answer to the monitoring question.

## Interpretation

Combined with November 3 regional-DMS/shared-service discussion, these questions support the interpretation that Filipe is assessing how DHL would own an ongoing, reusable document-processing service: configure it, test unseen layouts, understand component cost, monitor quality and know when to intervene. The operating role split, funded rollout and Reducto selection remain unconfirmed.

## Best next intervention

“Filipe, it sounds like you need to establish both that this works on unseen documents and that your team can spot when performance starts slipping after deployment. Who would own that monitoring in your shared service, and what action should a warning trigger?”

Then establish:
1. Who configures/maintains the shared pipelines and whether regional teams operate them or call a central service.
2. Required monitoring grouping (pipeline, document type, region), available raw signals, where DHL wants to visualize them, who receives alerts and who reviews flagged documents. Establish alert criteria from evidence rather than inventing thresholds.
3. A frozen configuration tested on representative unseen documents with agreed expected answers; agreed ownership and refresh of the reference set. Actual accuracy needs reference answers or reviewed samples. Confidence trends can warn of change but are not measured accuracy; changing document mix can affect aggregate confidence.
4. How to validate changes before deployment and compare versions with the same cases; ask rather than assert product versioning/rollback support.
5. Whether self-service configuration, source correlation/recovery and monitoring belong in the two-use-case POC scorecard or the subsequent production-readiness discussion.

Still open: the original file-correlation and stage-recovery requirement has not been demonstrated or conclusively answered in this excerpt. Separate current capabilities from work in progress, proposed customer code and roadmap ideas.

Suggested close: “Can we document the POC pass criteria separately from the production operating requirements, then map each to what Reducto provides and what DHL owns?”

No product configuration, evaluation run, CRM mutation, email or outreach performed.
