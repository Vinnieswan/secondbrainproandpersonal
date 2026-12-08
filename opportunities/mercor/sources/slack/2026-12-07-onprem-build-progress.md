# Mercor on-prem (VPC) build progress — internal Slack, Dec 7, 2026

- **Provider:** Slack (Reducto workspace), search `Mercor` after 2026-12-06, all channel types
- **Retrieved:** 2026-12-08 ~15:15 UTC by the daily-dossiers run
- **Coverage:** search-result excerpts of internal messages (not full threads). Summaries below; original wording is in Slack at the links.

| Time (ET) | Channel | What it says | Link |
|---|---|---|---|
| Dec 7, 5:29 PM | #team-fde-infra | Chotu: AWS dev install and full on-prem cluster end-to-end verification **passed** on a Reducto test account (`mercor1207-aws`, us-east-2, Helm chart v1.12.26). | #team-fde-infra (search hit; permalink not returned) |
| Dec 7, 5:31 PM | #internal-mercor | Xavier: OCR v4 image pushed to Reducto ECR; PR reductoai/api#16889 ready for review, with ECR-to-Baseten handoff steps. | #internal-mercor (C0C6FRF1G4B) |
| Dec 7, 5:33 PM | #internal-mercor | Xavier: R-1 custom image pushed to ECR; PR #16888 ready. **Still open: Mercor's AWS account ID** to grant ECR access. | #internal-mercor |
| Dec 7, 5:48–5:51 PM | #team-fde-infra | Lijie Zhou: Mercor on-prem needs OCR v4 and Parse Pro. Devin: both are currently gated to hosted US services; lists the API changes needed (standalone OCR v4 GPU container, worker HTTP client, Parse Pro plumbing). | #team-fde-infra |
| Dec 7, 5:56 PM | #team-fde-infra | Devin reviewed PR #16891, which covers a large part of the Parse Pro on-prem plumbing. | #team-fde-infra |
| Dec 7, 5:57 PM | #internal-mercor | Xavier: DeepSeek custom image PR #16890 ready; handoff guide recommends copying by digest into Mercor's own registry. | #internal-mercor |
| Dec 7, 6:10 PM | #team-fde-infra | Lijie asks who decides how the R-1 fallback decision calls should work on-prem; Devin finds no existing discussion. | #team-fde-infra |
| Dec 7, 7:48 PM | #internal-mercor | Xavier: plan to bring the figure-salvage fallback (PR #15827, merged for another path) to the R-1 call path. | #internal-mercor |

Nothing here is a customer message. Whether the Dec 7 11:00 kickoff with Mercor was held is still not shown by any source checked.

## Related email record

- **Gmail** `1a253f17c0de1841`, 2026-12-08 04:37:43 UTC (Dec 7, 11:37 PM ET): DocuSign "Completed: Order Form (Reducto Inc. and Mercor.io Corporation)", attachment `Mercor.io Corporation - Reducto Order Form.pdf`. One minute later (11:38 PM ET) Vinnie posted a file with the same name to Melissa Chin in Slack Connect ([message](https://reductoai.slack.com/archives/C0CHFH2399S/p1796704737085719)). The attachment was not downloaded or opened, so which order form it is (hosted renewal or VPC) is not verified.
