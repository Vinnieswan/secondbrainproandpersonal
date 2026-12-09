# Mercor on-prem package and onsite planning — internal Slack, Dec 8, 2026

- **Provider:** Slack (search_public_and_private, keyword `Mercor`, after 2026-12-06, all channel types)
- **Retrieved:** 2026-12-09 ~14:20 UTC by the daily dossier refresh
- **Coverage:** the 20 newest keyword hits (concise view, plus the full text the search returned). Threads were not opened in full. Internal messages only; no customer message is included.
- **Summary, not a verbatim copy.** Times are ET.

| Time (ET) | Channel | Who | What it says |
|---|---|---|---|
| Dec 8 1:04 PM | #project-parse-pro | Alex Quach | API side needs on-prem for Mercor; Atlas infra not ready on-prem yet (same gap as DataSnipper). |
| Dec 8 1:54 PM | #team-fde-infra | Lijie Zhou, Chotu (bot) | Mercor would rather use Datadog, so Prometheus/Telegraf should be stripped from the on-prem package; the bot found Prometheus still enabled by default in `reducto-onprem-infra-5182e04.zip` and offered a stripped Mercor build. |
| Dec 8 1:57 PM | #team-fde-infra | Raunak Chowdhuri | Asked Lijie to share free times for an onsite in the shared Mercor channel and send the zip to Mercor's infra contact to spin up beforehand "today". |
| Dec 8 2:04 PM | #team-fde-infra | Grace Riley | Joe is the new CSM for Mercor. |
| Dec 8 2:06–2:07 PM | #team-fde-infra | Alex Quach, David Zarge | Questioned whether Mercor is getting a build that runs only in-house models; the API path without Luna Decisions / GCV is not in yet. David: "need to get this figured out for Mercor too". |
| Dec 8 2:28 PM | #team-fde-infra | Raubot | Calendars clear for Raunak, Erica, Lijie, Alex, Joe: Thu Dec 10 2:00–5:00 PM PT or 4:00–6:30 PM PT; Fri Dec 11 10:30 AM–1:30 PM PT. Proposed windows only, not a confirmed onsite. |
| Dec 8 2:29 / 3:00 PM | #team-platform-internal | Erica Hsu, Lijie Zhou | Stand-up: Parse Pro on-prem API changes; testing on dev cluster/Baseten for Mercor; "prepared the package for Mercor before onsite". |
| Dec 8 3:04 PM | #signups-in-sales-books | Devin (bot) | drewkringel@mercor.com signed up (self-serve account linked to the Mercor Salesforce account). |
| Dec 8 6:25–6:27 PM | #internal-mercor | Xavier (bot) | The earlier pushed image was the prod default OCR v4; built and pushed the newer OCR v4 1129b (direction-aware detectors, extended dictionary) as a Mercor-tagged image to Reducto's ECR. Verified offline on CPU only; GPU inference and Baseten deploy not run. |
| Dec 8 9:17 PM | #internal-mercor | Devin (bot) | The Mercor image runs plain Paddle on GPU (TensorRT off, 4 worker processes per GPU), not TensorRT/Triton. Prod uses TensorRT, which fits about 10 processes per H100 instead of 4. |

Bot answers (Devin, Xavier, Chotu, Raubot) are automated summaries and have not been checked by an engineer in this record.
