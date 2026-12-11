# Servus: response to Security's on-prem recommendation (Dec 11, 2026)

Drafts for Vinnie's review. Both are saved as Gmail drafts (Boyan: `r-1797070214131197798` in thread `1a261fbade77b44c`; Muhammad: `r1163857094096466917`). Not sent.

**Trigger:** [Boyan's email, Dec 11, 9:15 AM ET](../sources/email/2026-12-11-boyan-security-recommends-on-prem.md). On Dec 10 Security recommended full on-prem. Boyan now has to check budget and Kubernetes resourcing. He is out today and all next week. Rajat is back Mon Dec 14, and Boyan will talk to him next week.

## Vinnie's plan

1. Reply to Boyan and tell him we'll reach out to Richard.
2. Meet Richard with Jingsong to understand how Security reached on-prem, and look at whether Hybrid could work.
3. Frame the cost: even if on-prem is right, it is small next to the value across lending, underwriting and auto financing.
4. Send Muhammad a separate status update, ask to talk about the partnership, and propose an on-site visit.

## Assessment: 7/10. Right moves, but three things need fixing first

**What's right.** Moving now while Boyan is out keeps the deal alive. Bringing in engineering to talk to Security directly is the strongest card we hold. Using Muhammad to lift this from a treasury project to a platform decision is right, and it matches Mel's request for an Alberta visit that widens the relationship beyond one champion (C-0120).

**Fix 1: approve Richard's Trust Center request before asking him for anything.** He asked on Dec 9 and it is still pending (C-0122, overdue). Inviting him to a call while his access request sits unanswered is a bad look with the person who just ruled on us.

**Fix 2: expect Hybrid to fail the gut-check, and plan the call around that.** Gary's Nov 24 questions came from Richard, the security architect. They asked about Canadian data residency, Azure Private Link, and Splunk audit logs. Our own Nov 25 written answers said Hybrid VPC has no Canada-only processing, no Private Link, no IP allowlisting, and no SIEM export ([sent message](../sources/email/2026-11-25-sent-deck-and-security-response.md)). Security's on-prem verdict likely follows straight from gaps we confirmed in writing, so Jingsong probably can't talk Richard back to Hybrid. The real opening is Boyan's actual problem, "our IT teams are new to Kubernetes":
- Ask Richard which requirements were mandatory and which tipped the decision. If one of them is soft, raise Hybrid then, not before.
- Have Jingsong come ready with an on-prem option where Reducto carries the operational load: Reducto installs and runs it in Servus's own Azure, with a runbook and a named engineer (the Full VPC path our Nov 25 email mentioned). That answers Security and Boyan's staffing worry together.
- Before the call, get internal answers to three questions that are still unconfirmed: a managed-cluster price, a named engineer, and a runbook.
- Invite Gary Leung (Information Security Risk Lead) as well as Richard. Gary sent the questions, and going to the architect alone can read as working around him.

**Fix 3: don't call the on-prem cost "minuscule" to Boyan.** Boyan quoted a $125K annual on-prem platform fee on Dec 2. That is about four times the $32,800 deal, before Servus's own Kubernetes staffing, and it comes out of a treasury budget. To him, "minuscule" sounds like we're not listening. Split the message:
- **To Boyan:** "we'll make on-prem easy to run, and the deployment isn't single-use."
- **To Muhammad and Rajat**, who own the wider view: the platform argument. On-prem is built once, and every later use case runs on it.

Before anyone repeats a figure, settle with Mel or Deal Desk how on-prem pricing could flex: for example, a ramped platform fee in year one, or a fee that covers future use cases. Our lending-volume estimate in the dossier is unconfirmed, so keep numbers out of customer emails for now.

**On being open with Boyan.** You don't have to tell him the call is to test the verdict, but don't hide the purpose either. "Understand what drove the recommendation so we can scope on-prem properly" is accurate. If you're asked, it lets you explore Hybrid without it looking like a back channel. Copy Boyan on the note to Richard.

**Also:** Dec 23 is no longer realistic, with the sponsor out until Dec 21 and budget now open. Consider moving the close date into Q1 and taking it out of Q4 Best Case. That is your call; nothing was changed in Salesforce.

## Sequence

1. Today: approve Richard's Trust Center access (C-0122).
2. Today: send the Boyan reply (below).
3. Today or Monday: send the Muhammad note (below).
4. Mon Dec 14: email Richard and Gary, cc Boyan and Cuong, proposing 30 minutes with Jingsong the week of Dec 14 or Jan 4.
5. Before that call: get Jingsong's and Mel's answers on the managed on-prem option and price.
6. Report the on-prem result to Mel and Dan (C-0001).

---

## Draft 1: reply to Boyan (in thread "quick 1/1 tomorrow?")

**To:** Boyan Marinov · **Reply to:** `1a26575ecb6edb1b` · revised again Dec 11 at Vinnie's request: introduces Jingsong Wang properly (Boyan hasn't met him) and tightens the note. **Not yet in Gmail:** the draft open in Gmail saved over this update; re-apply it once that window is closed.

Hi Boyan,

Thanks for letting me know, and enjoy the time off.

On-prem isn't difficult once approvals are in place, and we've set it up for a number of customers. The real questions are the ones you raised: what your team needs to run it, and what it costs.

To answer those properly, I'd like to bring in Jingsong Wang, our Head of Engineering. His team would stand up your deployment and support it after go-live, and he answered part of Richard's security questionnaire last week. While you're out, I'll set up 30 minutes for him with Richard and Gary to understand what drove the recommendation, and I'll copy you and Cuong. When you're back, you and Rajat will have a concrete plan: the Kubernetes footprint, how much of the setup and day-to-day running we take on, and the cost.

One question when you have a moment: the Azure Copilot option runs on Anthropic's Sonnet, which as I understand it isn't deployed on-prem. How is Security looking at that setup? Knowing what makes it acceptable would tell us whether a similar setup could work for Reducto.

On budget: once Reducto runs inside Servus, the same deployment can support lending and other teams without another build, so it isn't a treasury-only cost. Happy to help frame that for Rajat.

Thanks,
Vinnie

---

## Draft 2: Muhammad (new email)

**To:** Muhammad Shalwani · **Subject:** servus + reducto: quick update and a visit · revised Dec 11 at Vinnie's request with on-site goals drawn from the [Nov 3 Vinnie/Muhammad 1:1](../transcripts/meetings/gong/6469135871897944105.md) ([Granola](https://notes.granola.ai/d/not_xb0ksnovvx6utu))

Hi Muhammad,

A quick update on the treasury project, and a request.

**Where things stand.** Boyan's team has narrowed its focus to a Reducto implementation, and Security finished its assessment this week, recommending a full on-prem deployment. Boyan and Rajat are now working through the budget and Kubernetes resourcing, and we're setting up time with Security to scope it properly.

**How we see it.** On-prem is a bigger first step than one treasury use case would normally need. It's also a platform decision. Once Reducto runs inside Servus, the same deployment can serve the other business lines without another build. That fits what you described in November: one partner solving the shared document problem once, instead of each team tackling it separately. Seen that way, the on-prem investment is small next to what it unlocks.

**The ask.**
- Do you have 30 minutes next week to talk about the partnership from here? If you're already out for December, early January works too.
- In January, we'd like to come to Alberta with [Daniel, title] and hold the leadership session we talked about, with Rajat's treasury result as the starting point. What we'd hope to accomplish:
  - Walk Rajat and IT through what on-prem actually involves, so it's a known quantity rather than a hurdle.
  - Meet Kathleen, Robert, Thomas and Dave, and map where the same platform fits their teams.
  - Pick the next use case together: Stride equipment leasing, wire applications (the 70% that come back today), or card back-office processing.
  - Agree what a broader partnership looks like, and who needs to be part of that decision.

Would the week of Jan 11 or Jan 18 work? Happy to send a short agenda ahead of time.

Thanks,
Vinnie

---

**Before sending, confirm:** Jingsong's title ("leads our engineering team" is a placeholder) and that he can take a call with Security · Daniel's name and title for the visit · Muhammad's current address (the Oct 29 thread) · that you're comfortable telling Muhammad what Boyan shared one-on-one (it's factual and not critical of Boyan, but it is his news).
