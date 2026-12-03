# Draft reply to Boyan: deployment timelines and Kubernetes support

Status: unsent draft for Vinnie. Reply-all in thread 1a18520d16844a39 to Boyan's December 2 message (1a238bb07b4c6645).
Sources: [Boyan's Dec 2 email](../sources/email/2026-12-02-boyan-security-assessment-deployment-path.md) · [Sid's Slack answers](../sources/slack/2026-12-03-sid-deployment-timeline-thread.md)

---

**Subject:** Re: Reducto + Servus: mapping architecture, ground truth and next steps

Hi Boyan,

Thanks for the update. Great to hear the team is focused on clearing the path for Reducto. Here are answers to your three questions, which I checked with our deployment engineering team.

**1. Full on-prem (AKS), contract to production**
Plan on 1–3 weeks to stand up the deployment once your infrastructure team has the approvals and access it needs in your Azure environment. It's often faster; the range allows for issues that can come up in a customer's Azure setup. The rest of the path to production depends on your internal approvals and on finishing the Databricks integration and validation, which apply to any deployment model.

**2. SaaS**
SaaS is the fastest option. There's nothing to deploy on your side, so the timeline mostly comes down to your integration work and internal approvals. Hybrid VPC is close behind: it adds a short provisioning step in your Azure environment on top of the same integration work.

**3. Kubernetes support and knowledge transfer**
Yes. Our engineers will work through the Kubernetes deployment and setup hands-on with your team, so your people learn it as it's built. After go-live, your team would own maintaining the cluster and keeping the deployment up to date, unless you'd like us to take that on under a separate agreement. That ongoing upkeep is the main added cost of on-prem compared with SaaS or Hybrid VPC, where we run and update the processing service for you.

We're glad to help with your Security team's questions, especially on what it would take to make SaaS or Hybrid VPC acceptable. If it's useful, Ryan and I can set up a call with them before December 9.

Thanks,
Vinnie

---

## Notes for Vinnie (not for the email)

- **Timeline wording.** Sid's 1–3 weeks starts once Servus has approvals and access. It is not contract to production, so the draft says that plainly instead of promising a go-live date.
- **No number for SaaS or Hybrid.** Sid didn't give days for SaaS. His "15 minutes" for Hybrid is provisioning only and was a best case, so the draft says "short step" instead. Earlier, we told Boyan about a week of hands-on work for Hybrid; the draft doesn't contradict that.
- **Knowledge transfer.** Sid confirmed hands-on support with Servus's team following along. He did not confirm a formal knowledge-transfer plan, a runbook or a named engineer. Check with Sid before promising any of those.
- **Managed cluster support** would cost extra and has no price yet. The draft offers it only as an option.
- **"We run and update the processing service" for SaaS and Hybrid** matches Ryan's earlier Hybrid description (processing runs in Reducto's environment). Have Ryan confirm the wording if Security will read it.
- **The $125K on-prem platform fee** Boyan mentioned isn't addressed, because he didn't ask about it.
- Sid hasn't answered your request for talk tracks discouraging on-prem. The draft steers gently by pointing out the maintenance burden and offering help making SaaS or Hybrid acceptable.
