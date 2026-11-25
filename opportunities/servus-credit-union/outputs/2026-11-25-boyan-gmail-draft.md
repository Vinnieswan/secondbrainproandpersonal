Hi Boyan,

Thanks again for yesterday. I’m attaching the deck and call recordings for you to share with the team.

My takeaway is that, with the extraction results looking broadly comparable, the remaining evaluation is focused on integration, security, overall cost and how quickly each option can support your project.

A few points from our discussion:

- Cuong’s initial Databricks test showed the proposed flow working, with another pass needed to validate it.
- We discussed a reduced annual platform fee of $25K for SaaS or Hybrid VPC, plus usage.
- Deployment requirements and setup timing will be important inputs to the comparison.

As you and Cuong prepare for Friday, are you leaning toward recommending Reducto, or planning to present the options and seek the council’s direction? If there’s anything else you need from us beforehand, happy to help.

Would Friday afternoon or Monday work for a quick 15-minute debrief? We can talk through the council’s feedback, any remaining questions and the next steps from there.

I’ve included Ryan’s detailed responses to Gary and Richard below so you have everything in one place for the discussion. The full Azure setup steps are also on the viewer’s [Deployment tab](https://apps.reducto.ai/external/servus-extraction-viewer/?tab=deploy). Gary, you should have access when you next sign in.

---

**Hybrid VPC: the two connections**

**1. Databricks → Reducto — outbound**

- Your job calls one domain, `platform.reducto.ai`, over HTTPS (TLS 1.2+). Allow it on your outbound firewall or in the network policy for serverless compute. No change to your Databricks Private Link setup is needed.
- The job authenticates with an API key kept in Databricks secrets, or with workload identity federation. Federation exchanges a token from your identity platform for a Reducto token valid for up to an hour, so no long-lived secret is stored. We’ll work out the token source for Databricks with your team.
- Poll for results rather than using webhooks, so nothing needs to connect into your network.

**2. Reducto → your Azure storage — inbound**

- Reducto reads each document from, and writes results to, a container in your Azure storage in Canada Central. It signs in as a managed identity you create, so no storage key is shared.
- Use a storage account and container dedicated to Reducto, with a rule that deletes files after a day, and keep originals and your data lake separate.
- Reducto reaches the account over its public blob endpoint, not Azure Private Link. You can cut off its access by removing the managed identity’s role assignments. Download links already issued expire within 12 hours unless you also revoke the account’s delegation keys.
- If you plan to restrict the account to selected networks, please check with us first.

**What’s stored where**

- **Your container:** Documents, intermediate files and results. You decide how long they’re kept.
- **Reducto:** A record of each job, including its status, request settings and where the result is stored in your container. Reducto’s compute processes each document without keeping a copy.
- **Compared with Hosted:** With Hosted, documents and results sit in Reducto’s US storage and, with zero data retention, are typically purged within 24 hours.

**Responses to Richard’s questions**

**1. Secure ingestion**

Your Databricks job is the connector. Documents from your systems land in your storage or a Databricks volume, and the job sends them to Reducto over HTTPS through our API and SDKs. With Hybrid VPC, Reducto reads them from your container, as described above.

**2. Entra SSO, Conditional Access, SCIM and RBAC**

Entra ID SSO is supported, so your Conditional Access policies apply at sign-in. With SAML SSO, roles—Owner, Admin and Member—can be assigned from Entra groups. SCIM supports Entra ID, and we’ll confirm availability for your organization.

**3. OAuth or static API keys**

Both are supported. Besides API keys, the API supports OAuth 2.0 token exchange through workload identity federation, rather than the client-credentials grant. This issues tokens valid for up to an hour, with no long-lived secret to store.

**4. Private Link and allowlisting**

- We don’t offer Azure Private Link today.
- Outbound, you allow one domain. Inbound, Reducto uses your managed identity on a dedicated container.
- Reducto doesn’t restrict API access by IP address. With workload identity, you choose which identities can obtain Reducto API tokens. Disabling a mapping in Reducto stops the API tokens it issued within a minute.
- If every vendor connection must be private, Full VPC runs inside your Azure environment.

**5. Encryption**

TLS 1.2+ in transit and AES-256 at rest. With Hybrid VPC, your files are also covered by your own Azure storage encryption, including your own keys if you use them.

**6. Canadian storage and processing**

Hybrid VPC does not keep all storage and processing in Canada. Your documents and results are stored only in your Canadian account, but processing and Reducto’s job records are in the US; EU processing is also available.

If processing must also stay in Canada, that would require Full VPC, scoped with our engineering team.

**7. Zero data retention**

On Growth and Enterprise plans, zero data retention applies to your whole account. The exceptions are results you choose to persist, which are kept for the period set in your account, and jobs run in Studio, which are kept until you delete them.

With Hybrid VPC, documents, intermediate files and results are written only to your container, so you set their retention. Reducto keeps the job record.

Our model providers are engaged under terms that provide zero data retention and prohibit training on customer data. Our subprocessor list is on the [Trust Center](https://trust.reducto.ai), and our DPA, which you review as part of the contract, covers these terms.

**8. Models and training**

Parsing runs mainly on Reducto’s own models. Some steps, including extraction and parsing fallbacks, use third-party models, whose providers are listed as subprocessors on the Trust Center.

Reducto doesn’t train on your data, and our model providers’ terms prohibit it as well.

**9. Malware and prompt injection**

Reducto doesn’t scan files for malware, so we recommend Microsoft Defender for Storage on the container, which scans files as they land.

Reducto also doesn’t filter documents for embedded instructions. To limit their effect, output is restricted to the fields in your schema, each value is cited to its page for review, and your job can check printed totals before loading. Treat the output as untrusted input in any downstream AI step.

**10. Audit logs for Splunk ES**

Reducto doesn’t offer an audit-log export or SIEM feed today. Studio keeps an audit log of changes to your Hybrid VPC storage settings.

With Entra SSO, sign-ins appear in your Entra logs. With storage diagnostic logging enabled, Reducto’s access to your data appears in your Azure storage logs. Both can feed Splunk ES through your existing Azure integration.

**Setup timing**

Once terms are agreed, hands-on setup typically takes about a week: about a day for your Azure resources using our Terraform, and a few business days for us to register and test. Your internal approvals usually set the overall timeline.

You can also request our SOC 2 Type II report through the [Trust Center](https://trust.reducto.ai).

Thanks,  
Vinnie
