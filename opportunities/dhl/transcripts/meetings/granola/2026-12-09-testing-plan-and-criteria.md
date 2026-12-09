# DHL<>Reducto Testing Plan and Criteria — Dec 09, 2026
- **Source:** [Granola](https://notes.granola.ai/d/not_2fvgpe2fkhxhxj) · ID `not_2fvgpe2fkhxhxj` · calendar event `716rq2rjhnnslhdjccusolbnht` · meeting time 2026-12-09 10:00 AM ET (recording 32 minutes) · retrieved 2026-12-09 about 11:20 AM ET · coverage: full transcript (29,025 characters, transcript version `4:91e7aa73f17996a8c99c7355e94ed22a`) plus the Granola AI summary and Vinnie's private notes
- **Attendees:** Filipe Franco (Continuous Improvement and Innovation Lead, DHL Supply Chain), Alexandre Toshio (DHL; transcript spells the name differently, Granola participant list says Toshio); Vinnie Vaswani (AE), Ryan Clymer, Arth Bohra (Reducto)
- **Labels:** the transcript is machine-generated. "Microphone" is Vinnie; "System audio" lines are call participants and unlabeled lines may be any of them. Some names are mis-transcribed (Filipe appears as "Philippe", Christine as "Kristen", Alexandre as "Alexandri/Alex"). The words "14th of February" and "18th" spoken by Vinnie are most likely December 14 and December 18.

## Summary (from the transcript, checked line by line)
- Filipe's nine mandatory gates were reviewed. He built them to find differentiators versus current vendors. About 98% accuracy is measured on outcomes, not confidence. The 30-second figure is inbound warehouse throughput.
- POD split is the differentiator; the only critical field is the POD number; delivery notes, packing lists and invoices are secondary. All European languages.
- Test documents are often poor or irrelevant; collection runs through one DHL person.
- Competitor: UiPath IXP only (ABBYY Vantage excluded). IXP classification goes to public preview "next week" (week of Dec 14).
- Testing can start the week of Dec 14; Filipe prefers a technical win decision in early January (Dec 18 is too short notice).
- Path after the decision: Filipe's value-added analysis, then Christine and Christoph, then procurement, then InfoSec; IT Services onboarding typically about 6 months; InfoSec not done by end of January.
- Pricing structure was walked through (platform fee by deployment plus per-page split and extraction). Filipe prefers SaaS and ruled out on-prem; no terms agreed. Volume basis about 1.268M pages a year.
- Filipe asked for SLA and support details. Vinnie said he will send the deck. Teams channel wanted once DHL whitelists Reducto.
- Not said on the call: the Hybrid price figure, a written-gates send, a readout date, or any signer or close date.

## Asks and commitments
- Vinnie: send the presentation (said on the call); send SLA and support documentation (Filipe asked; Vinnie said "absolutely"); get a Teams channel going ("we'll get that sorted").
- Filipe: connect with Alexandre on testing next steps; complete the value-added analysis; get a realistic onboarding timeline from his infrastructure/service-management call right after this meeting; whitelisting of Reducto for Teams (he says he already asked).
- Vinnie, later: build the 12-month cost projection after testing shows the share of pages needing extraction (Granola summary; said on the call as "then I can give you a very crystal clear understanding").

## Vinnie's private notes (Granola)
krisitn christiphe , procurement and princg internally allabout the product owner, going decision ifnormation security all the work that needs to be onboarded bedor value added analysis will be done to Filipe with out that being ready then it goes to procurement, info sec not expected by end of janiary creating authorization concepts, security concepts and that a

## Granola AI summary (condensed; may overstate)
See https://notes.granola.ai/d/not_2fvgpe2fkhxhxj. Its points on gates, POD, languages, IXP, timeline, stakeholder path and pricing match the transcript, except it lists the Hybrid price, which was not spoken on the call.

## Full transcript

Microphone: Hey, what's up, Ryan?

System audio: Hey, how you doing, Danny?

Microphone: Not bad, man. Hang in there.

Microphone: Excited to go to San Francisco.

System audio (Ryan Clymer): Um, No, I don't know. It's— I've been there once a month.

Microphone: This is true, I can imagine. Philippe, how are you, my friend?

System audio (Ryan Clymer): Yeah.

System audio (Filipe Franco): Hello,

System audio (Filipe Franco): hello, surviving, surviving.

Microphone: How was Bangalore? Tell me, how was, how was, uh, anything fun? Do anything cool?

System audio (Filipe Franco): Yeah, pretty much. I mean, the past weeks, 2 weeks ago I've been in India, right? So far offsite, so that was quite busy. And then last week I was away for 3 days. Take care of some stuff and then my mom was leaving back to Brazil. So, but yeah, so now back trying to get back on track, but then Got quite a good load in front of me, so my activities, need to plan that ahead.

Microphone: Got it.

Microphone: Well, I'm glad you're back. Hello, Alex. How are you?

System audio (Alexandre Shihonmatsu): Hello, hello, I'm

System audio (Alexandre Shihonmatsu): fine, thanks, and you?

Microphone: Good, good. Um, so Philippe, as far as an objective today, I know you sent us the success criteria.

Microphone: Um, so Ryan and I took a look at it. So I have a quick, like, kind of like slide presentation just to review, just ideally with the intention is to understand the criteria timeline, um, And, you know, ultimately get to a point to understand, like, assuming we are successful with this testing, you know, what actually happens like next, right? Um, but more importantly, understanding the criteria a bit. I'll let Ryan talk about that.

Microphone: Um, anything specific, Philippe, you wanted to chat about while we're here today?

System audio (Filipe Franco): No, I think that's majorly about it.

Microphone: Yeah, and I know that you had expressed interest to understand like the cost structure of, um, you know, what this might entail for these volumes, um, so we can also discuss that. I have some just general preliminary pricing outlined. I also included my colleague Arth. Arth is on our engineering team. He's working on a number of projects, um, specifically around document agents. So if time permits, we can actually, actually absolutely talk about that. Arth, did you want to say hello quickly?

System audio: Yep.

System audio (Arth Bohra): Hey guys, really

System audio (Arth Bohra): nice to meet you. My name is Arth, I lead the F4 deploy team here.

System audio (Arth Bohra): And yeah, it's really nice to meet you guys.

System audio (Arth Bohra): Likewise.

Microphone: Cool.

Microphone: Excellent. Um, so nothing else you wanted to chat about, right, today, Philippe?

System audio (Filipe Franco): No, no, not

System audio (Filipe Franco): really. I mean, we can jump straight into it.

Microphone: Okay, got it. Let me go ahead and share my screen here.

Microphone: One second.

Microphone: All right, so I, uh, took a look at the, uh, criteria and it appears like these are like the 9 primary, you know, mandatory gates to even like consider this a win. Um, and typically most of our customers, you know, will test this out over the course of like 2 weeks.

Microphone: Uh, I'm just kind of curious, Philippe, like, how did you come up with these criteria? What was kind of the motivation behind this, and who were you kind of, uh, evangelizing, you know? Reducto to, and yeah, how do we come up to these 9 mandatory gates that help us kind of think through how we want to approach this test?

System audio (Filipe Franco): Sure.

System audio (Filipe Franco): Evangelizing is mainly internally right now, so I think this is something that I need to talk more broadly to the organization, especially because didn't have the sufficient time. So to come up with these criteria is mainly to come up with differentiators. So because otherwise, why would I onboard a new tool if whatever I have can do the job? Right. So I know that there are reasons why I would do that, especially, okay, a better product or better pricing and so on and so forth. But when you're in a big machine, then it's always It's always easier to go and then challenge your current vendor so that they can give a better outcomes, right? So based on the criteria that you have, so I really want to push the thresholds around, okay, so what we currently can do. And then what Reducto can push over the edge on what we have right now.

Microphone: Understood. So, and Is when you think about like comparing this with the existing solutions, and I understand that different teams are using a variety of different solutions, like, are you even I guess when it comes to accuracy, are you even— is your team's— are they even hitting like 90+ percent at this point?

System audio (Filipe Franco): Of This is a good question. It's not necessarily When I, when we state, okay, 98% accuracy and so on and so forth. So I don't think it's necessarily an accuracy on confidence level. It's more an accuracy on how the outcomes are getting generated because, yeah, confidence level, it's something that it's very difficult to expect AI to deliver. Yeah. So on that sense. Um, I would say that it's come, it's coming close to that on the extraction.

System audio (Filipe Franco): Uh, but more from the More from the overall volume.

System audio (Filipe Franco): So we're not necessarily tracking every single case on the cases that we're having. So we're not getting pretty

System audio (Filipe Franco): much any exceptions on what has been extracted. So this is why I came up with these values. So any, I mean, it is shooting in the air, right? So let's be honest, everything you throw into Copilot and you come up with an

Microphone: All right, fair enough. Okay, got it. Uh, Ryan, anything else you wanted to add here? Before I ask a few more questions?

System audio (Filipe Franco): Not necessarily on all these

System audio (Ryan Clymer): details. I have a number of just general scoping questions, but we can wait till you maybe get through

System audio (Filipe Franco): the basis of your deck here, Vinnie. The 30 seconds warehouse scenario, it's more about the speed on the inbound activities that they need to do. So it's more like, okay, a threshold of how the throughput needs to fly in. That's more oriented based on how the activities happen.

Microphone: Got it.

System audio (Filipe Franco): Yep, makes, makes sense. And I

System audio (Ryan Clymer): have some clarifying questions over what you plan to test, right? And if that 30-second number varies across like proof of delivery versus like inbound delivery note versus invoices or again, some things that kind of roll off downstream of that. But we can speak to those when we get more into scoping the evaluation.

Microphone: I think it's fine if you want to ask them now. That would actually be helpful because then we could talk about timeline afterwards.

System audio (Ryan Clymer): Yeah, yeah. So I know we spent a lot

System audio (Ryan Clymer): of time focusing on proof of delivery, and I had come up with a schema for inbound delivery notes, and then I believe there was also a packing list and invoice use case floating out there as well. How are you thinking about running this evaluation, Filipe? Is it prioritizing one of those, all 3, running them in unison? Like, what was your vision for getting the best vantage point of how Reducto compares against other vendors? Prioritizing POD,

System audio (Filipe Franco): I would say.

System audio (Filipe Franco): Okay.

System audio (Ryan Clymer): Because I think it's where then

System audio (Filipe Franco): it has more dynamicity. Yeah, so the other ones are all about Accuracy on what is extracting. So this is something that I believe it will always get better and

System audio (Ryan Clymer): better, but the, the how dynamic the product

System audio (Filipe Franco): is on delivering that problem statement is so But I would see you as the differentiator. Okay, understood.

System audio (Ryan Clymer): And that makes sense for the split boundary accuracy for Let's say critical field accuracy and extractions. I know there's the kind of like barcode number, right, that we want to like extract from these PODs, but are you thinking of running

System audio (Ryan Clymer): additional extraction against them, or like, how are you considering critical fields? Like, do you have a defined schema if we're focusing on that use case, or anything in particular you're evaluating

System audio (Filipe Franco): against? No, it's, it's all about the split, I would say. So split, and then the only critical metadata is really

System audio (Ryan Clymer): the POD number. Yeah,

System audio (Filipe Franco): so we even got more samples which Well, we've got a large sample of data which I didn't send it over yet. I sent it over to Alexandri because I wanted also just to test the

System audio (Ryan Clymer): waters, right? So because you shared the

System audio (Filipe Franco): pipeline and then, okay, Alexandri, throw it in there. Let's see how it behaves so that you can have a better understanding. But Alexandre is even posing some questions back to the business because there is a lot of

System audio (Ryan Clymer): crap.

Microphone: Okay.

System audio (Ryan Clymer): And it's really like, okay, it

System audio (Filipe Franco): has nothing to do with what they have described as part of the use case, which makes it very difficult, right? So that they're just getting stuff and then assuming, okay, AI will handle it all, which I'm doing some sanity control in between. Which is

System audio (Ryan Clymer): also making the POC more difficult to

System audio (Filipe Franco): get it through because, I mean, honestly, I'll have to get to the point of putting some costs over the business, otherwise they don't necessarily take that as serious.

System audio (Ryan Clymer): Yeah.

System audio (Ryan Clymer): Yeah.

System audio (Ryan Clymer): Yeah, that's, that's fair. And as we go into testing, I mean, there's concepts like classification accuracy where maybe upfront we can run a check on some of these documents or some other process to say like, oh, what they just uploaded is crap, quote unquote, in your words, or not relevant, can't be maybe split successfully. There's also maybe, and I don't want to like over-engineer this like trial, but some of the things that Or evaluation, but some of the things ARF's team is working on are more like agentic capabilities where we could run an analysis maybe of documents when they meet certain thresholds and Then, you know, have like a written response back to the business. And again, I don't want to over-engineer this conceptually, at least for the scope of this evaluation, but it might be something interesting to think about. Longer term as like an expansion opportunity, like what is actually in these documents? What do we need to be successful in trying to take additional human steps out of the You know, the pipeline, so to speak. Does that make sense, Philippe? Yep.

System audio (Ryan Clymer): It does. It

System audio (Filipe Franco): does.

System audio (Filipe Franco): Cool. Okay.

System audio (Ryan Clymer): And the other thing, and maybe to like dig into, I know we got a number of different languages in our testing. Have you, have you kind of scoped out which regions we're going to be Testing against here? Is it mostly going to be like Spanish language documents, or how are you all thinking about that?

System audio (Ryan Clymer): Mostly Europe, so I wouldn't

System audio (Filipe Franco): rule out any possible languages that would be there. So English, Spanish, French, Italian, so anything that would be in Europe. Sure. No,

System audio (Ryan Clymer): makes sense. I just wanted to double-check on if you had expanded. I know you mentioned getting a larger test set, but I wasn't sure how successful

System audio (Filipe Franco): you were going to those different warehouses

System audio (Ryan Clymer): and trying to get quality documents.

System audio (Ryan Clymer): The challenge is that

System audio (Filipe Franco): it's centralized on one person, so she is responsible for, for driving the document management system initiative, but she is also having a hard time getting that back from the business, right? And this is where the bottleneck is happening right now.

System audio (Filipe Franco): Understood.

System audio (Ryan Clymer): Um, For the scope of what you will be evaluating us against, I know you all are, you have UiPath inside of DHL, right? Would that be one of the vendors? Are there any others that you are trying to

System audio (Ryan Clymer): scope this comp against or comparison against?

System audio: Not really. I mean, there are capabilities coming from Ebbi Vantage right now.

System audio (Filipe Franco): Which we have been notified about, but I don't want to run against Abby, so honestly, so this, yeah, so there is Lack

System audio (Filipe Franco): of structure on the team responsible for Abby, which I don't want to get involved. So I will only run it against IXP. Okay.

System audio (Filipe Franco): Yeah, makes,

System audio (Ryan Clymer): makes sense. And That isn't like you've done some testing with that, right? But it's not running in production if I'm correct, right? Like IXP, you've evaluated and maybe you're going to iterate on, but like it's not, it's not a production service today. Am I, am I accurate

System audio (Ryan Clymer): in stating that?

System audio (Filipe Franco): For this specific project, so they cannot deliver because it comes to the classification and split. Yeah. So to be fair, they informed me that they

System audio (Filipe Franco): are bringing this classification piece on public preview next week.

System audio (Filipe Franco): Yeah, which then will allow us to make a comparison. Yeah, so, but yeah.

Microphone: Okay.

System audio (Filipe Franco): Yeah, yeah, part of why

System audio (Ryan Clymer): I didn't— I, and by the way, so I didn't

System audio (Filipe Franco): mention anything about our POC. Yeah, it's all about the use case which I proposed also back to them on how we can resolve the problem. Yeah, yeah. Understood.

System audio (Ryan Clymer): The only reason why I was asking is I thought I had remembered you saying that like it wasn't possible before, so I wanted to kind of think through how we could best support apples to apples here, or if you're just evaluating Reducto against these like target metrics to justify change,

System audio (Filipe Franco): but understood and good they have something going on. Yeah, yeah. Originally it wouldn't— it would be like that, right? So can Reducto solve the problem? And then it's still about the problem

System audio (Filipe Franco): of price per transaction, right? So because otherwise I can split every single page and then push it through. So then I can kind of put boundaries around it as much as we can, but now we possibly can compare. Yeah, so I don't know yet, I don't know yet. So I saw it very high level, but I don't know yet if it's actually capable, and even from a cost and model perspective, I I kind of.

System audio (Filipe Franco): foresee more or less how it works for them. But this is why also knowing the commercial model from you for that specific case, how that looks like, then it would be also interesting. Okay, yeah, thank you.

System audio (Ryan Clymer): All right, great. I know you have a few more slides here, Vinnie, so you can jump back in it. When we wrap up, it'd be good to know how best we can support you as you start diving into this. I know we already gave you a pipeline and some general you know, maybe starting methodology, but, you know, we could set up like a Teams channel or like a Slack channel as you go through the testing to help support as well, or try and get more directly engaged as you and Alexandre dive into it. But again, I don't want to take your whole meeting here, Vinnie.

Microphone: No, no, uh, I was just gonna ask like from a timing perspective, right? Like, is this kind of aligned with when you wanted to actually begin testing? I, you know, kind of forecasted The 14th of February and then having kind of a decision by the 18th. Is that aligned with when, and when you wanted to start and complete testing?

System audio: Uh,

System audio (Filipe Franco): No, I think We can start, try starting next week.

System audio (Filipe Franco): Which I will coordinate with Alexandre, but then you can imagine, I mean, everybody In my team, including also, yeah, so Alexandre also supports the operations, but because especially when the rest of the team is on holiday, so a lot of people are on holiday on the 2 weeks after, which then yeah, I could possibly make a technical win decision around the 18th, but I think it's too short notice for me to coordinate and align with Alex. For all the criteria, I would need a little bit more time. So Alexandre is not away.

System audio (Filipe Franco): During Christmas, right, Alex? You will be working, right? Correct.

System audio (Filipe Franco): Which is

System audio (Alexandre Shihonmatsu): usually a good

System audio (Filipe Franco): time to

System audio (Filipe Franco): work. Yeah, so Then I need to coordinate with Alexandre for him to put a little bit more effort as much as possible because then it's a quieter season. And then we can come back with our win decision beginning of January, I would prefer.

Microphone: Okay.

Microphone: That's fair. Okay. Yeah, I figured. Okay. Totally understand. Alex, sorry that you have to work during the holidays, by the way.

System audio (Filipe Franco): Yeah.

System audio (Alexandre Shihonmatsu): No worries, I'm kind of

System audio (Alexandre Shihonmatsu): used to it.

Microphone: Catch up on work, right? No internal meetings. I'll be sure to send you a nice little gift.

System audio (Filipe Franco): That's the best. It's the best

System audio (Filipe Franco): time of the year to work, honestly. Yeah, so nobody's there, so, uh, So peaceful.

Microphone: All right. Okay, fair enough. Cool. And I thank you for clarifying the classification bit. That was kind of a bit of a question mark for me, I guess. Philippe, in your experience working with other vendors and partners, Like, who are the kind of some of the other stakeholders that you would ultimately have to consult with, assuming that we are able to hit all of the criteria and it meets the cost profile you were looking to achieve? Is it Kristen? Are there other folks in the business?

System audio (Filipe Franco): That goes

System audio (Filipe Franco): to a different discussion because in general for any IDP capability, We are supported by IT Services. Yeah, so on the product onboarding, and then IT Services as a division, they drive the whole Product onboarding and then capabilities comparison. Do they usually run the RFQ and everything? Which I also mentioned to them about you guys, so that would be something that it would be interesting for us to look at, potentially to introduce as well as an additional vendor.

System audio (Filipe Franco): Because if we decide to give it a go, then we need to go and align with the procurement ourselves. We need to go and then do the whole product onboarding ourselves. And this is something that I need to align internally, especially from timeline perspective. Especially because I got another product that I need to do onboarding, which will be practically impossible for me to do by myself. So I need to talk to Christine and Christoph on how we address that.

System audio (Filipe Franco): So it's mainly because of workload. I need to understand how we're going to follow about that. But in terms of stakeholders, It is Christine, then it would be a lot around procurement. Yeah, so which we would discuss with, to discuss further, yeah, on the pricing with you. And then internally, then it is all about defining product owner. Going all about the CISO. Yeah. So information security, data compliance, data privacy, everything, right? So all the work that needs to be done around onboarding a new vendor, which you can imagine that in a big, big organization.

Microphone: Yes, I've been there.

System audio (Filipe Franco): It's quite

System audio (Filipe Franco): heavy. Yeah.

Microphone: So after a decision is made between you, Kristen, and Christophe, right, it has to— if I heard you correctly, it has to go through procurement and IT where they have to evaluate this against maybe existing solutions and if this meets like the cost profile that makes sense for the business. And then after that goes through what I imagine security and then a legal review. Did I hear all of that correctly?

System audio (Filipe Franco): The value-added analysis is going to be done by myself itself. This is something that then I would not bring it up to Christine and Christoph without that being ready. And then it goes

System audio (Filipe Franco): to procurement and

Microphone: Uh-huh.

System audio (Filipe Franco): And yeah, InfoSec and everything, then it's, this is the whole shebang of getting a product onboarded.

Microphone: Understood. So given that you'll probably have a decision from your perspective by early January, would it be unreasonable to assume that InfoSec and procurement, the legal paperwork could be done by end of January.

System audio (Filipe Franco): InfoSec for

System audio (Filipe Franco): sure, not expected to have it by end of January because it comes into a whole Creating authorization concept, login concept, deletion concept. Security concept. It's a lot of concepts and a lot of stuff that we would be requesting also to you as a SaaS vendor. Including proof of penetration test and a lot of controls that need to be in place for us to evaluate. Aussie IT services is usually slower on that, and then they take 6 months to get this done. But I wouldn't say that it would be completed in a month. Procurement is something that, yeah, so if we give it a go and then they are all having the details that they need, Then especially if we go with a multi-vendor strategy, which is fine for them as well, depending on the threshold of

Microphone: Yeah.

System audio (Filipe Franco): Blended cost for the year, it is simpler. Yeah, so all the sizing of the contract and so on and so forth, it's more straightforward. The bigger challenge would be really about onboarding, onboarding you from the IT side, side of things.

Microphone: Right, got it. Um, cool. So that— so, uh, January completion would be out of the question given your experience working with onboarding other vendors. Okay.

System audio (Filipe Franco): That's the challenge, right? So I

System audio (Filipe Franco): don't have the— we in general, we don't have the experience on onboarding vendors. It's in general done by the IT services, so IT services divisions this is why I even in 4 minutes, I have a call with infrastructure and service management from the division to understand how I even need to go about it. I'll say you're going to benefit because of the other vendor that I need you to onboard. But yeah,

System audio (Filipe Franco): so, um, I will have a more realistic picture once I discuss with him. So I should get a more realistic picture based on the winning decision in January by when we could expect that should be ready.

Microphone: Got it.

Microphone: Okay, understood. Totally makes sense. And yeah, happy to help you with anything you need and any supporting materials to expedite that. But given we have a few minutes left, I think you want to understand like the cost per page. So this is the pricing is composed of 2 variables. One is like a fixed annual platform fee. That amount depends on the deployment option.

Microphone: Plus like usage fees, right? Um, and the reason I didn't give you like a, an amount for committed usage is like we don't know the percentage of those pages that come in those packets that actually need to be sent for extraction. But what we do know is all the pages actually have to be split. So each page is you know, a little less than 2 cents per page. That's USD, right, to be split. And then any corresponding pages that need to be sent for extraction is also billed at 2 cents per page, right? So what the blended rate is we don't know just yet, but we can of course come to terms with that. Um, as we complete testing and understand, all right, 10 or maybe 15% of those pages in each packet actually needs extraction, and then I can give you a very crystal clear understanding of like what this would cost in consumption fees over the next 12 months for about, you know, 1.268 million pages a year.

Microphone: Um, any questions here, Philippe?

System audio: So when you say that price per page we need to do is split for every page, so when they split When a split capability kicks in, so split the POD with the extractor or whatever. Yeah, so for that specific use case, so do I pay still per page or what is the Price per transaction, what we try to say, yeah, if I have a 4-page POD on average.

Microphone: Mm-hmm.

Microphone: Yes.

System audio: What is that value? I'm trying to understand.

Microphone: So yeah, in this 4-page POD, right, you would pay for split for all 4 pages.

System audio: Mm-hmm.

Microphone: And then let's say if one of those pages needed extraction, then you would pay another 2 cents, right? So just Napkin math, it's about like 10 cents for that transaction.

System audio: Okay.

System audio: Okay.

System audio: Understood.

System audio: Then annual platform fee. So SaaS, it's $25K. What hybrid means?

Microphone: Hybrid is the data is retained in your environment, inferencing happens in ours.

System audio: Okay.

System audio: Okay.

System audio: Okay.

Microphone: Yeah, I'm curious, Philippe. Is there a deployment option that you think the business would be most comfortable with?

System audio: For me, it would be easier with SaaS, honestly speaking. So

Microphone: Yeah.

System audio (Filipe Franco): Yeah, no, no, no, I wouldn't, I

System audio (Filipe Franco): wouldn't go on-premise.

System audio (Filipe Franco): Hybrid.

System audio (Filipe Franco): No. Yeah.

System audio (Filipe Franco): Not because of cost, it's really because of onboarding and then support fees and everything. I also don't see necessarily the need, obviously depending on data classification, but What we would need to manage for that.

Microphone: Okay, so I'll earmark $25,000, and then when we begin the testing, we can get a general understanding of like what percentage of those pages typically need to be sent to extract, and then build out, you know, the cost structure for the next 12 months based off of the volumes you provided for this particular use case.

System audio (Filipe Franco): Very good. Do you have any consulting fees

System audio (Filipe Franco): as well? So in terms of man-days for onboarding and anything, or?

Microphone: Consultant fees, we are— it's part of the service.

System audio: Okay.

Microphone: Yep.

System audio (Filipe Franco): Good.

System audio (Filipe Franco): Would be good to understand as well. So what is also involved in terms of additional support? So for instance, what is included in terms of SLAs or servers around yeah, if we have issues, right? So how this actually operates, if you have details around that and could send it over, that would help me as well.

Microphone: Absolutely, for sure. So I know you have to go. For next steps, um, you'll be working with the team to get those documents to test with. Uh, we can communicate async. Um, we've already built the pipeline. Uh, Ryan, anything else from a tactical standpoint that we would need to consider?

System audio (Ryan Clymer): Oh no, just noting what I said earlier, if we want

System audio (Ryan Clymer): to, as we go into testing, get like a Teams or Slack channel in place, sometimes that's easier for like asynchronous one-off questions that yourself or Alexander might have.

System audio (Ryan Clymer): Yeah, if we can do that

System audio (Filipe Franco): via Teams, that's easier. So I already asked Reducto to be whitelisted, but let's see. So hopefully

System audio (Filipe Franco): it will be

System audio (Filipe Franco): done.

Microphone: All right.

Microphone: Cool. Uh, so we'll get that sorted, um, and I'll send this presentation to you. Anything else, Philippe, Alex, you guys wanted to chat about?

System audio (Filipe Franco): Not for now.

Microphone: Excellent. Thank you.

System audio (Filipe Franco): I'll connect with you, Alexandre,

System audio (Filipe Franco): for next

System audio (Filipe Franco): steps.

Microphone: Thank you, guys.

System audio (Filipe Franco): Very good. Thank you. Thank you.

System audio (Ryan Clymer): Cheers. Bye-bye.
