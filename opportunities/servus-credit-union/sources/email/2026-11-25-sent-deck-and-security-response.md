# Gmail source — sent deck, recordings, and security response

## Provenance

- Original message ID: `1a2137db9715554f`
- Thread ID: `1a18520d16844a39`
- From: Vinnie Vaswani <vinnie@reducto.ai>
- To: Boyan Marinov <boyan.marinov@servus.ca>
- CC: Ryan Clymer, Cuong Lieu, Yichuan Cao, Gary Leung, Quamran Hasan, Richard Parnell
- Sent: 2026-11-25 11:15:34 America/New_York
- Retrieved: 2026-11-26 America/New_York
- Source system: Gmail, read-only

## Delivery evidence

The message is labeled `SENT`. It carries these original attachments, retained in Gmail:

| Filename | MIME type | Size |
| --- | --- | ---: |
| `Servus Evaluation Deck.pdf` | application/pdf | 3,575,249 bytes |
| `Servus_Evaluation_Deck (3).pptx` | application/vnd.openxmlformats-officedocument.presentationml.presentation | 22,155,048 bytes |

No Drive destination was inferred or created for those files. The message also contains two Gong share links for the November 23 and November 24 calls.

## Preserved sender text

> Hi Boyan,
>
> Thanks again for yesterday. I’m attaching the deck and call recordings for you to share with the team.
>
> My takeaway is that, with the extraction results looking broadly comparable, the remaining evaluation is focused on integration, security, overall cost and how quickly each option can support your project.
>
> A few points from our discussion:
>
> - Cuong’s initial Databricks test showed the proposed flow working, with another pass needed to validate it.
> - We discussed a reduced annual platform fee of $25K for SaaS or Hybrid VPC, plus usage.
> - Deployment requirements and setup timing will be important inputs to the comparison.
>
> If there’s anything else you need from us before your meeting with SGAC, happy to help.

The sender then included detailed written answers to Richard’s ten security questions. Material statements in those answers include:

- Hybrid VPC is described as Databricks calling Reducto over HTTPS and Reducto reading/writing a Servus-managed Azure Canada Central storage container through a Servus-created managed identity; this is seller-provided architecture, not an approved configuration.
- The email states that Azure Private Link and IP allowlisting are not offered for the API; it suggests Full VPC in Servus’s Azure environment if every vendor connection must be private.
- The email states that Hybrid VPC keeps documents/results in Servus storage but has processing and Reducto job records in the US; Canada-only processing would require a separately scoped Full VPC.
- The email states that Reducto does not scan incoming files for malware, does not filter embedded document instructions, and does not offer an audit-log export/SIEM feed; it suggests Servus-side Defender, schema/citation controls, Azure logs and Entra logs.
- The email states support for Entra SSO, SAML group-based roles, API keys and workload-identity token exchange; SCIM availability is stated as needing confirmation for Servus.
- The email says the $25K annual SaaS/Hybrid VPC fee is a discussed reduced fee, and says hands-on setup is typically about a week once terms are agreed.

## Interpretation boundary

Everything under “Preserved sender text” and the detailed-answer bullets is a Reducto seller statement. It is not an executed term, a documented product commitment, a customer acceptance, an approved fee, an implementation plan, or security approval. No attachment was opened, uploaded, routed to Drive, or altered by this refresh; no message was sent.