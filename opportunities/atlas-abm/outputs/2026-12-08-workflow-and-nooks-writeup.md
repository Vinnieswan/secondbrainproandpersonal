# Workflow + Nooks sequence fixes (Dec 8, 2026)

## What the data shows
Salesforce, last 60 days, my Nooks-logged email Tasks:
- 133 sequence emails sent: 44 FM Global (all Nov 18), 65 Squadron event invites (Oct 27-30), and 20 on Dec 7 (Marsh 6, Conduent 5, H&R Block 5, Elevance/Anthem 4).
- 0 inbound replies logged from any of those accounts (FM, Conduent, H&R Block, Anthem, Marsh, Travelers, Healthfirst, BHSI, GXO). Nooks reply-rate and open-rate data isn't in Salesforce, so I don't have those numbers.
- No step 2 was ever logged. The repo's Conduent sequence README says the sequence is a single manual email step. FM Global got one email on Nov 18 and nothing in the 3 weeks since.
- Backlog: the Dec 7 Conduent rewrite put 44 contacts on step 1 with fresh copy, but Salesforce shows only 5 sent. H&R Block has 50 finished emails from Nov 17 and 5 sent. So about 39 Conduent and about 45 H&R Block are probably still waiting on a manual send (check in Nooks).
- The emails I own, by contrast, got replies: the Kroll "CTO in NYC next week" email (Veeral replied Dec 1) and the WPP thread.

What's wrong with the sequence copy:
1. One touch and done. There are no follow-ups, call steps or breakup email, so most of the value of a sequence is lost.
2. Every email has the same subject, "question on {{company}} documents", which reads like a template and gives no reason to open.
3. Two asks in one email: a discovery question plus "Open to connecting for 15 minutes next week?" (identical on all 133).
4. The solution paragraph is a pitch full of jargon. The FM Global copy still has the old Atlas wording ("Atlas combines document preparation and exception review in one workflow"). It was never updated the way Conduent, Marsh and H&R Block were on Dec 7.
5. Length is 110-150 words, and some hooks are weak ("Given your responsibility for innovation, analytics and AI at FM...").

## 4 changes, in order of money impact
1. Clear the send queue every day. Owners: I track it, you click send. The 9:15 triage gets one line: "N contacts waiting on a manual step in Nooks." You do a 20-minute send block. Nooks has no connector for me, so only you can press send.
2. Add steps 2-6 to every ABM sequence (FM Global, Conduent, H&R Block, Elevance, Marsh). Owners: I write the copy below, Call Prep writes the call openers, and you paste each sequence into Nooks once (about 10 minutes per sequence). Extra steps give you more touches per contact, which is the only realistic way to meet the 25+ touches per ABM account per week minimum (Mel, Dec 4).
3. Weekly per-contact fields. Owner: Prospecting, with Account Research supplying hooks. Every week, 5 net-new contacts per ABM account get Dynamic_Hook / Persona_Pain / Persona_Solution written using the Dec 7 rules (one true hook, one easy question about named documents, two plain sentences, no Atlas jargon). FM Global's 44 contacts get refreshed first. You enroll them. Open item: the Dec 7 field writes ran through Deepline, and I need your OK on the route for Salesforce Contact field writes, since salesforce-update/SKILL.md covers opps and call logs.
4. Friday ABM scorecard. Owner: Forecast, folded into the 2:30 check-in, so no new app. Per ABM account: touches in the last 7 days against the 25 minimum, replies, and meetings, ready for the first 15 minutes of Monday's forecast.

## Example before and after: FM Global, Pentti Tofte, sent Nov 18
BEFORE (subject: question on FM documents, about 110 words)
> Hi Pentti, Given your responsibility for innovation, analytics and AI at FM, I wanted to ask about the document work around claims automation. Where do claims teams still spend time preparing documents or correcting results after the automation already in place? Reducto Atlas combines document preparation and exception review in one workflow. For a claims process with repetitive manual work, that means staff can review the cases needing attention instead of handling every document the same way—a concrete place to look for capacity gains after correction effort is accounted for. Open to connecting for 15 minutes next week?

AFTER (subject: {{first_name}}, claims files at {{company_name}}, about 60 words)
> Hi {{first_name}},
> {{contact.Dynamic_Hook__c}}
> {{contact.Persona_Pain__c}}
> We turn engineering and consultant reports into structured data, with every value linked to the page it came from, so an adjuster checks a highlighted value instead of reopening the report.
> Worth a quick look? I'm free Thursday or Friday.
> -Vinnie

## Full sequence, ready to paste (6 steps over 14 days)
Merge fields: {{first_name}}, {{company_name}}, {{contact.Dynamic_Hook__c}}, {{contact.Persona_Pain__c}}, {{contact.Persona_Solution__c}}. Replace [DOC] with one document noun per account (FM: engineering reports; Conduent: faxes and scanned forms; H&R Block: tax forms and statements; Elevance: faxed auth packets; Marsh: submissions and policies).

Step 1, day 1, manual email. Subject: {{first_name}}, [DOC] at {{company_name}}
> Hi {{first_name}},
> {{contact.Dynamic_Hook__c}}
> {{contact.Persona_Pain__c}}
> {{contact.Persona_Solution__c}}
> Worth 15 minutes Thursday or Friday?
> -Vinnie
(Rule: keep the Solution field to 2 sentences and the whole email under 90 words.)

Step 2, day 3, call (Nooks dialer). Opener from Call Prep:
"{{first_name}}, it's Vinnie at Reducto. I emailed you Tuesday about [DOC]. We turn PDFs and scans into structured data with a page citation for every value. Quick question: when one of those comes in today, who keys it?" Voicemail is 20 seconds: name, the one question, "I'll send a note."

Step 3, day 6, email in the same thread. Subject: re: (previous)
> {{first_name}}, one more angle. Our new r-1 mini model parses documents at $1 per 1,000 pages, which makes a full back-file affordable to run, not just new intake. Would it help to see it on a few of your own [DOC]?
> -Vinnie

Step 4, day 8, call plus a LinkedIn connect (no note).

Step 5, day 11, new-thread email. Subject: who owns [DOC] at {{company_name}}?
> Hi {{first_name}}, if [DOC] isn't on your plate, who should I talk to? A name is plenty.
> -Vinnie

Step 6, day 14, breakup email in the same thread.
> {{first_name}}, I'll stop here. If [DOC] become a priority next quarter, reply "later" and I'll check back then.
> -Vinnie

Proof points used are only ones from my own sent email (r-1 mini at $1 per 1,000 pages). Before adding numbers like "first of 21 in ParseArena", check them against the current blog.

## What I'll own starting this week
- Today: the step 2-6 copy for all 5 ABM sequences in one paste-ready doc, plus Call Prep openers.
- 9:15 triage from tomorrow: "waiting to send in Nooks" counts.
- By Thursday: Prospecting refreshes FM Global's 44 contact fields and drafts 5 new contacts per ABM account (Salesforce write route pending your OK).
- Fridays: ABM touches and replies scorecard (Forecast).

## Do this next (you, today, 20 minutes)
Open the Conduent sequence in Nooks and send the step-1 emails that are still waiting (about 39 per Salesforce). The copy was already rewritten on Dec 7.
