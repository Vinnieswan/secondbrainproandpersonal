**Subject:** Follow-up ahead of Friday

Hi Boyan,

Thanks again for yesterday. I’m attaching the deck and the call recordings for you to share with the team.

As you and Cuong prepare for Friday, are you leaning toward recommending Reducto, or are there still questions you need to work through before making a recommendation? Happy to help fill in anything that would be useful for the discussion.

Would Friday afternoon or Monday work for a quick 15-minute debrief? It would be good to hear the council’s feedback and talk through the next steps together.

Ryan has also put together the responses to Gary and Richard’s questions below, including the Azure connection details and setup timing. The full Azure setup steps are on the viewer’s [Deployment tab](https://apps.reducto.ai/external/servus-extraction-viewer/?tab=deploy). Gary should have access when he next signs in.

**Hybrid VPC: connecting to your Azure environment**

- **Databricks → Reducto:** Your job calls `platform.reducto.ai` over HTTPS (TLS 1.2+). This domain needs to be allowed through your outbound firewall or serverless network policy; your existing Databricks Private Link setup stays in place. Authentication can use an API key held in Databricks secrets or workload identity federation. We’ll work through the token source with your team. Polling for results avoids an inbound connection to Databricks.
- **Reducto → Azure storage:** Reducto reads documents and writes results to a dedicated container in your Canada Central storage account, using a managed identity you create. No storage key is shared. This connection uses the public blob endpoint, **not Azure Private Link**. If the storage account will be restricted to selected networks, please check with us first. We recommend keeping this container separate from your originals and data lake, with a one-day deletion rule. Removing the identity’s role assignments revokes its access; download links already issued expire within 12 hours unless the account’s delegation keys are also revoked.

**Responses to Richard’s questions**

1. **Secure ingestion:** Your Databricks job acts as the connector, using our API and SDKs. With Hybrid VPC, Reducto reads the files from your Azure container.

2. **Entra ID, Conditional Access, SCIM and roles:** Entra ID SSO is supported, with Conditional Access applied at sign-in. SAML SSO supports assigning Owner, Admin and Member roles through Entra groups. SCIM supports Entra ID; we’ll confirm availability for your organization.

3. **API authentication:** API keys and OAuth 2.0 token exchange through workload identity federation are supported. This is **not the client-credentials grant**. Federated tokens last up to an hour, avoiding a stored long-lived secret.

4. **Private connectivity and allowlisting:** Azure Private Link is not currently offered, and Reducto does not restrict API access by source IP. Your outbound policy can allow the Reducto domain, while workload identity controls which identities can obtain API tokens. If every vendor connection must be private, Full VPC would need to be scoped with engineering.

5. **Encryption:** TLS 1.2+ in transit and AES-256 at rest. Files in your Azure storage also use your storage encryption, including your own keys if configured.

6. **Canadian residency:** Hybrid VPC keeps documents, intermediate files and results in your Canadian storage, but processing and Reducto’s job records are in the US; EU processing is also available. **Canada-only processing would require Full VPC**, scoped with engineering.

7. **Retention:** Zero data retention is available account-wide on Growth and Enterprise plans. Exceptions include results you choose to persist and Studio jobs, which remain until deleted. With Hybrid VPC, you control file retention in your container; Reducto retains job metadata rather than document copies. Model-provider terms provide zero data retention and prohibit training on customer data. The DPA covers these terms for contract review.

8. **Models and training:** Parsing primarily uses Reducto’s own models; extraction and some parsing fallbacks use third-party models. Providers are listed on the [Trust Center](https://trust.reducto.ai). Reducto does not train on your data, and model-provider terms prohibit it as well.

9. **Malware and prompt injection:** Reducto does not scan for malware or filter embedded document instructions. We recommend Microsoft Defender for Storage for malware scanning. Schema-constrained output, page citations and downstream validation checks support review; output should be treated as untrusted input in downstream AI steps.

10. **Splunk ES and audit logs:** Reducto does not currently offer an audit-log export or SIEM feed. Studio records changes to Hybrid VPC storage settings. Entra sign-in logs and Azure storage diagnostic logs can feed Splunk ES through your existing Azure integration.

**Setup timing**

Once terms are agreed, hands-on setup typically takes about a week: roughly a day for your Azure resources using our Terraform, followed by a few business days for registration and testing on our side. Your internal approvals will determine the overall timeline.

Our SOC 2 Type II report can also be requested through the [Trust Center](https://trust.reducto.ai).

Thanks,
Vinnie
