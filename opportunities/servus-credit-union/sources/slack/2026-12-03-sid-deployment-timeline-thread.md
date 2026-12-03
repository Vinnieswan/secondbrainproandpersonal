# Slack source: Sid on deployment timelines and Kubernetes support

## Provenance

- Provider: Slack, group DM C0CP0DRSEBT (Vinnie Vaswani, Ryan Clymer, Sid)
- Messages: 1796249317.193539 through 1796326138.309119
- Event times: 2026-12-02 17:08 to 2026-12-03 14:28 America/New_York
- Retrieved: 2026-12-03 America/New_York, read-only, full channel history from the first message onward
- Coverage: complete for this exchange. No message from Ryan appears in it.

## Original text

**Vinnie, Dec 2 17:08:**
> Sid! we have a customer who is entertaining the idea of an on-prem deployment. I will pull you in if that is the direction they decide to proceed with but when you get a chance, can you help Ryan and I answer these questions
>
> 1. Your one-week time-to-production estimate was for a Hybrid VPC deployment. Could you give us a rough timeline for a full on-prem deployment, from contract signing to production?
> 2. How about SaaS? I suspect the turn around for a SaaS solution is minimal but want to confirm.
> 3. On-prem would mean running Kubernetes (AKS), which is a new area for our team. Would you have Kubernetes engineers available to support the implementation, including hands-on knowledge transfer so our team can run it afterwards?

**Vinnie, Dec 2 17:09:** these are the questions from the customer ^

**Vinnie, Dec 2 17:12:** In an ideal world, we wouldn't want them to go on-prem for various reasons. Could you draft some talk tracks to strongly discourage on-prem adoption?

**Vinnie, Dec 3 12:02:** Hi Sid, any thoughts on the above ^

**Sid, Dec 3 13:59:**
> hey sorry for the delay here!
> 1. this depends on the customer - we've had someone stand hybrid vpc up in 15 minutes before (mostly waiting for terraform resource creation + self-serve in Studio) and if they need more paperwork/bureaucracy/security reviews then that would delay it - all our docs are designed to get them going quickly!
> 2. SaaS is the least turnaround - again this is bottlenecked on their implementation/integration overhead, but this would be the same baseline for Hybrid VPC + very little more for the extra Hybrid VPC piece
> 3. We can definitely support through the Kubernetes deployment / setup, so no worries there - *this one has the biggest cost barrier* but otherwise should be good so long as they follow along with us - continued support / maintenance is on them unless they pay us more to take care of the cluster so it does require more maintenance burden to keep the deployment up to date

**Vinnie, Dec 3 14:01:**
> thank you Sid. For number one the question was "Could you give us a rough timeline for a full on-prem deployment, from contract signing to production?"
> Are you suggesting that an on-prem deployment could be stood up in 15 mins? that seems awfully quick

**Sid, Dec 3 14:09:** your first question was about Hybrid VPC haha that one is ~15 mins extra time over SaaS

**Sid, Dec 3 14:10:** But for on-prem we've had a customer stand that up in 1 hr but this is super rare - usually it takes ~1-2 weeks for everything to be properly stood up once their infra team has all the right approvals/access

**Vinnie, Dec 3 14:11:** got it make sense. so assuming everyone on the customer side give their thumbs up, grants access, etc, should be about 1-2 weeks for an on prem deployment

**Sid, Dec 3 14:28:** yeah should be good! we can quote them 1-3 weeks to be a bit more conservative but it should be faster so long as we don't run into hurdles in their Azure env

## What this does and does not establish

- On-prem: 1–3 weeks (conservative quote) to stand up, counted from when Servus has approvals and access. This is not contract to production. Servus approvals, Databricks integration and validation, and production sign-off come on top.
- SaaS: shortest path, limited mainly by Servus's integration work. No number of days was given.
- Hybrid VPC: about 15 minutes more than SaaS for provisioning.
- Kubernetes: Reducto supports the deployment and setup with Servus's team following along. Servus owns ongoing maintenance unless it pays Reducto to manage the cluster.
- Not confirmed: a named engineer, a formal knowledge-transfer plan or runbook, the price of managed cluster support, or a response to the request for talk tracks discouraging on-prem.
