# Plante Moran call prep: December 3, 2026, 3:45–4:15 p.m. ET

Prepared 3:05 p.m. ET Dec 3 for Vinnie. Internal only. This is a one-page run sheet that builds on the [full meeting brief](2026-11-24-meeting-brief.md). Hypotheses are labelled; nothing here is a customer commitment.

**Attendees (live calendar, checked 3:00 p.m. ET):** Fred De Letter (accepted), Vinnie (organizer), Arth (accepted), Omar (optional, **now accepted**). [Zoom/calendar](https://www.google.com/calendar/event?eid=Nmtlczc2bmE2b3JoM20wOWNoc3BycjBvaHAgdmlubmllQHJlZHVjdG8uYWk). No customer reply or sample document has arrived since Dec 1.

## Who Fred is, and what that means for the pitch

| What we know | Source strength | How to tailor |
| --- | --- | --- |
| Leads Plante Moran's Data, Analytics & AI function; joined in 2025 | Public [role announcement](https://www.linkedin.com/posts/freddeletter_careerupdate-activity-7341802037124218884-e1Ek) | He's a platform builder and a buyer of building blocks. Speak in terms of architecture, evaluation and unit economics, not features. |
| Before Plante Moran, a senior data/AI leader at Keller Williams; earlier at Domino's; 20+ years | **Unverified.** Search-result snippet of a conference speaker page; the page itself is blank | Glance at his LinkedIn before the call. If it holds, he has led data and AI teams at large companies outside accounting. Don't assume he knows audit or tax workflows in detail, but assume he's run vendor evaluations before. |
| Told James his current extraction is "flawless for complex documents"; open to a cost discussion | SDR readout and Nooks AI summary, not verbatim | Don't pitch accuracy fixes. Your frame: keep the quality you have, lower the total cost, and give your team reusable building blocks. |
| Rescheduled twice; most recently Dec 1, citing "an escalation" | [His email](../sources/email/1a23347d6889dded.md) | He's busy. Respect the 30 minutes, get him talking in the first two minutes, and leave with a small, easy next step. |
| His CIO, Paul Blowers, publicly stresses AI cost governance (token spend, monthly limits, central business cases) and a $500M+ multi-year technology investment | Public: [article](https://plantemoran.com/explore-our-thinking/insight/2026/06/from-ai-excitement-to-ai-value), [interview](https://www.informationweek.com/machine-learning-ai/clawing-out-of-the-ai-budgeting-bog) | Fred probably has to justify every AI use case with a business case. Give him predictable per-page pricing and a cost-per-accepted-output model he can take to the CIO. |
| Firm is hiring for Microsoft Fabric/Azure data engineering and reusable agent blueprints (Copilot Studio) | Public job postings | Present the API primitives as one reusable document layer that feeds his lakehouse and agents across audit, tax and consulting. No native Fabric connector is verified, so say "API" and avoid claiming a connector. |

**The invite title promises "1/10th the cost."** Fred will remember it. Handle it up front: "That title came from r-1 mini's list price. I'd rather show you the real math on your workflow than defend a headline."

## Run of show (30 min)

| Time | Who | What | Exit criterion |
| --- | --- | --- | --- |
| 0–2 | Vinnie | Hope the escalation got resolved. Set the agenda: 10 min on your world, 12 min demo, 5 min on whether a comparison is worth it. Introduce Arth and Omar in one line each. | He agrees to the agenda |
| 2–10 | Vinnie | Discovery (questions below). Get one concrete workflow before demoing anything. | Workflow, output type, volume, incumbent, owner |
| 10–17 | Arth | **API primitives demo**, matched to the workflow he named (see below) | He reacts to the output and the citations |
| 17–22 | Arth/Omar | **Doc agent: only if he named a tax, reconciliation or multi-document workflow.** Otherwise skip it and give him a 30-second "and here's where this goes" teaser. | He names a second use case, or you consciously skip it |
| 22–27 | Vinnie | Economics: cost per accepted output, not the page rate. Propose a bounded comparison. | He's in, or he states his reason not to be |
| 27–30 | Vinnie | Lock in the next step: owner, sample, date | A dated calendar hold before you hang up |

## Discovery questions (ask in this order; stop when you have enough to demo)

**Opening, about him and his mandate**
1. "You came in last year to build out data, analytics and AI. What does your team own versus the practices? Are you the platform that audit, tax and consulting build on?"
2. "What's on your 2027 roadmap that involves documents? Where are documents the input to something you're building?"

**The workflow (one concrete example)**
3. "James mentioned your current extraction handles complex documents really well. Which workflow is that, and what's the tool?" (Find out whether it's a packaged practice application or an API his team calls. That determines whether a swap is even possible.)
4. "Walk me through one document from arrival to the place its output gets used. Is it client work, internal delivery, or feeding an AI application?"
5. "Does the downstream step need readable text and tables, or named fields in a schema? Do reviewers need the source page and location for every value?" (This decides Parse versus Extract, and the price.)

**The bar and the economics**
6. "What makes the current tool work well, and how do you measure it? Which error is unacceptable: a wrong number, a dropped sign, a value tied to the wrong row?"
7. "Roughly how many pages a month, and how peaky is it (tax season)? What do you pay per page or per document, and how much human checking happens before an output is accepted?"
8. "When you take an AI use case to Paul's team for approval, what does the business case need to show? Unit cost, hours saved, adoption?"

**Fit and decision**
9. "Where are you building new document workflows where there's no incumbent yet?" (This is often the easier entry point than a replacement.)
10. "If we matched your quality bar at a meaningfully lower cost, who else would need to say yes (security, the practice owner, procurement), and is there a renewal date on the current tool?"

**If the conversation stalls:** "What would have to be true for this to be worth an hour of your engineer's time?"

## How to demo, tailored to Fred

**Lead with the primitives, because he's a builder.** Present Reducto as a document layer his platform calls, not as yet another point application.

- **Parse (r-1 mini, then r-1 if a page is hard):** take a dense financial statement or a scanned multi-page table. Show the layout-aware tables, the reading order and the bounding-box citations. Message: "This is what goes into your lakehouse or RAG index, with provenance back to the page."
- **Extract:** define a 5–6 field schema live (entity, period, total assets, a signed amount, a nullable field). Show the values, the nulls and each value's citation. Message: "Your reviewers check against the source in one click. That's where review minutes go down."
- **Split (if packets come up):** one PDF holding several documents, such as a K-1 packet or an audit evidence bundle, separated into typed sub-documents before extraction.
- **Cost visibility:** show the per-page credit math on screen. That speaks directly to the CIO's cost-governance agenda.

**Doc agents, conditionally.** Arth's [touchless tax-prep agent](https://share.reducto.ai/touchless-tax-prep/) compares a filing with prior years and reconciles the differences. Show it only if Fred mentions tax, reconciliation, or cross-document comparison. Frame it as "what your teams could build on the same primitives, or what Omar can stand up for one workflow." It is an outcome for a practice (Gerry Stein's tax tech group), not something to sell to Fred's platform team on day one. There's no evidence yet of a tax-prep need, and you flagged internally that this may be an API sale.

**Use synthetic documents unless he shares something.** Label them synthetic. Don't imply invoices or tax packets are confirmed Plante Moran workflows.

**Before 3:45:** agree with Arth that you run discovery and the transitions, Arth drives the screen, and Omar stays quiet unless the agent branch opens. Have both demo tabs pre-loaded.

## Economics talk track

"Our list price for r-1 mini Parse is $1 per 1,000 pages. Structured Extract is $20 per 1,000. But the page rate isn't the number your CIO cares about. It's cost per accepted output: API fees, plus reruns, plus reviewer minutes. If we hold your quality bar and lower that, it's worth doing. If not, I'll tell you."

r-1 mini does **not** process spreadsheets. If Excel schedules come up, don't quote the $1 rate. [Pricing](https://docs.reducto.ai/reference/credit-usage); contracted rates govern.

## The next step to ask for

"Would it be worth comparing one workflow side by side? About 50 approved pages from the workflow you mentioned, including the hardest ones. Your incumbent's output next to ours, scored by someone on your team against the errors you care about, plus the cost per accepted output. Who would score it, and can we put the review on the calendar now?"

Fallbacks, in order: (1) he sends one sample document by Friday for a recorded async walkthrough; (2) an intro to the owner of a new document workflow (tax tech or the AI consulting team); (3) an explicit "not now," with the cost or timing that would reopen it.

| If Fred says… | Reply |
| --- | --- |
| "Our current tool is great." | "Good, that's our bar. What saving would make a comparison worth an engineer's afternoon?" |
| "We can't share client docs." | "Fair. Start with synthetic or public filings of the same type, then your security team decides what's approved." |
| "Just send pricing." | "For parsed content or extracted fields, and at roughly what monthly volume? I'll price the equivalent configuration, not a headline." |
| "Switching costs are too high." | "Then let's look at the new workflow you're building next, where there's no switch to make." |

## Coverage

Checked Dec 3, around 3:00 p.m. ET: live calendar event, Gmail (Plante Moran/Fred since Dec 2; only Omar's acceptance and a reminder), existing account files, and two public web searches about Fred. Fred's prior-employer details come from a search-result summary of a conference speaker page whose content was blank when fetched. Treat them as unverified. Gong, Granola and Slack were covered by this morning's [refresh](../updates/dossier/2026-12-03T152600Z.md) and not rechecked.
