# DHL Supply Chain — November 13, 2026 technical discussion

**Status:** technical walkthrough completed; DHL will consolidate the two-use-case POC criteria and explore the shared pipelines. No formal acceptance, numeric pass thresholds, paid deployment, rollout authorization or buying decision established.

[Full available transcript](../transcripts/meetings/granola/2026-11-13-technical-discussion.md) · [Granola source](https://notes.granola.ai/d/0a8c46aa-ca9a-49a8-aff6-b21ff7c61418) · [Provenance and coverage](../sources/2026-11-13-granola-technical-discussion-evidence.json). Source ID: **G-DHL-20261113-TECHNICAL**. Meeting scheduled 8:00 AM EST. Participants named in source metadata and dialogue: Vinnie Vaswani, Ryan Clymer, Filipe Macias Franco and Alexandre Toshio Shihonmatsu. Native source/audio labels are preserved in the transcript rather than mechanically treating every microphone block as one identified speaker.

This completed source supersedes the coverage limits of the four earlier live excerpts for this same meeting. It does not turn the earlier coaching questions into customer commitments. DHL Supply Chain remains separate from DGF/iCAP and the NZ customs demonstration.

## Customer needs and intended implementation

- **Independent ownership and fair evaluation (4:29–9:45):** Filipe wants DHL to understand, configure and manage the tool rather than operate a black box. Criteria must cover the technical capabilities and comparison with existing tools; ease of use matters. The POC remains the two existing cases: POD splitting/indexing and inbound delivery-note extraction.
- **Traceability and recovery (7:52–9:45):** Filipe cites an ABBYY hot-folder workflow where the created batch ID loses easy correlation to the originating file. He wants visibility into each stage and recovery from the failed stage without repeating successful work. Ryan later describes chained jobs, job IDs, polling and webhooks (18:22–19:03; 35:37–37:25). Those explanations partly address orchestration; full source-file correlation, stage recovery and retry/billing behavior were not demonstrated.
- **Training clarification (13:47–15:13):** Filipe means the traditional requirement to supply multiple examples to train extraction. Ryan says this is not needed for the described approach. This is distinct from an agreed data-use policy and does not remove the need to configure and evaluate on representative examples.
- **Overfitting and ongoing quality (19:07–25:46):** Filipe questions how prompt configuration generalizes beyond the supplied samples and what happens if the golden dataset ceases to represent production input. He specifically wants confidence trends to flag declining quality. Ryan says confidence is provided but there is no background monitoring running; he notes that model confidence can be wrong. Held-out ground truth, dataset refresh and monitored production samples need an owner and method. Confidence is an indicator, not measured accuracy. Percentage examples and review thresholds are illustrative, not accepted DHL criteria.
- **Global plus regional ownership (28:05–31:25):** Filipe confirms the common-layer vision alongside regional document systems. His team would own its global pipelines and can implement them for regions, but would not own every pipeline. He also envisions regional teams using Reducto independently as a low-code/citizen-development tool. His Taiwan example illustrates global support cost and hours as reasons for local self-service; it is not a new committed Taiwan deployment. DMS/My Supply Chain integration is relevant to some workflows; other teams need extraction alone. From November 3: DHL Link is the integration engine and My Supply Chain is the end-user interface, not the WMS.
- **Review path (37:27–40:18):** Filipe asks for a verification station where a person corrects values before downstream continuation. After Ryan describes Atlas, Filipe indicates that modular API execution and webhooks already offer options for DHL to shape a review flow. No final design, review owner, residency exception or Atlas adoption was agreed.
- **Warehouse response time (40:18–43:17):** Filipe wants to understand current warehouse activities and get extracted output quickly enough for DHL to call the WMS API and surface deviations without workers waiting. His prior Airbus example's 30-second whole-process requirement is historical, not a target for this POC. Ryan's rough processing estimate and single-demo timing are not an agreed end-to-end SLA. Actual scan/upload-to-WMS-result timing, page/line mix and peak concurrency remain unqualified. The November 3 boundary—Reducto supplies extracted output, DHL performs WMS comparison—was not explicitly expanded into a bespoke integration project.

## Follow-through and timing from the closing discussion

| Owner | Stated action | Evidence and status |
| --- | --- | --- |
| Ryan | Send share links for the configured Studio pipelines to Alexandre after the call. | 43:17–44:19. Explicit commitment; sending/access not verified. Filipe wants Alexandre to have a working example and help show Reducto to the Spanish/EMEA team. No regional demo was booked in this source. |
| Ryan | Offer a rough processing-time estimate based on the inbound/WMS documents and schema. | 40:27–41:10. Offer, no delivery deadline or validated benchmark established. |
| Filipe | Think through success criteria, consider broader use cases, challenge the business for more scenarios, consolidate the material and return next week with information/alignment. | 45:56–47:16. Customer-stated next step; next week is November 16–20, 2026. Criteria remain unfinalized and delivery is not yet verified. |
| Alexandre | Potentially spend more time exploring Reducto while Filipe is away. | 46:00–47:10. Filipe's expectation, not a separately accepted Alexandre deadline or completed test. |

Filipe said another POC winding down should let him give Reducto more attention. He will be in Bangalore for an offsite the week after next (November 23–27, 2026), and warned progress may slow around that absence. He described this technical walkthrough as very helpful and said he liked the session. Positive feedback is not technical/commercial acceptance.

## Scorecard: proposed, not agreed

At 44:56–45:56 Ryan proposes wider-sample testing and distinguishing correctly filed/split outcomes, cases flagged for review, and bad outcomes, alongside business time/risk/cost considerations. Filipe says he will examine it and consolidate criteria. No numeric rates, formal test volume, fixed duration, site count or next review date were accepted in the spoken transcript.

The generated Granola notes mention **100–200 PODs, 1–2 sites, roughly two weeks and a zero-unflagged-error target**. Those exact parameters are not spoken in the returned transcript; retain them as summary-only/unaccepted suggestions, not customer commitments. Likewise, notes/screen-derived pack sizes, confidence values and the unrelated Zuko evaluation metrics were not visually inspected and are not measured DHL pilot results.

## Recommended next actions

These are recommendations unless explicitly assigned above:

1. Verify Ryan's pipeline links and Alexandre's access; clarify the intended Spanish/EMEA audience and whether a session is wanted. Do not assume a send or schedule a meeting from this archive.
2. Review Filipe's expected November 16–20 alignment when received; separate POD and inbound criteria, use unseen representative documents and customer-reviewed expected answers, and name each acceptance owner. Agree a review date before the Bangalore absence if useful and feasible; no date is booked yet.
3. Obtain warehouse operations participation, current time/review baseline, acceptable end-to-end wait, typical/large files and peak arrivals. Benchmark a defined minimal required schema and preserve both quality and latency evidence. Keep extraction timing separate from upload, routing, WMS comparison and review.
4. Demonstrate original-file correlation and recovery from an intentionally failed stage; document reuse of completed outputs, state visibility and retry cost. Decide who owns exception review and confidence monitoring in both global-managed and regional self-service paths.
5. Qualify the first deploying operation, intended regional builder, central/regional funding, monthly documents/pages, total current cost, technical/business approvers, remaining legal/security/residency steps, the decision after success and target production timing. None was resolved by this call.

## Seller explanations and product boundaries

Ryan described Parse/Split/Extract, schema-driven JSON, native bounding boxes, synchronous/asynchronous calls, job polling and webhooks; he also discussed MCP-assisted evaluations and a visual evaluation interface as work in progress. He gave tentative R1 Mini pricing ratios, batch 12–24-hour timing and an approximately 20% discount, and said failed jobs are not charged. These are dated seller statements, not independently checked pricing, billing terms, throughput guarantees or current product documentation.

At 38:36–39:23 Ryan described Atlas as early and US-hosted, without EU residency, while the core APIs have an EU endpoint. This is the call's explanation, not independently verified present deployment status or a customer waiver. Proposed future LLM judging/alerting is not an available-feature commitment. The call did not authorize product changes or processing runs.

## Source coverage

Granola returned **50,248 characters across two contiguous pages**, offsets 0 and 27,284, with matching totals and exhausted pagination. Final source speech is at **47:57**. Exact text and pages are saved in JSON; Markdown retains all source text and labels. Forty-one screen attachments are listed but were not inspected; recording media was not fetched. Generated notes are preserved separately and do not replace the transcript. The custom Gong archive returned no matching November 13 DHL call at this check; this is not proof that no Gong recording exists.

No email/Slack, CRM, calendar or source-meeting changes were performed. Changes are private project persistence only.
