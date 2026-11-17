# WPP evaluation readout — full Circleback transcript

Meeting: Vinnie Vaswani - 30 mins. Event: November 17, 2026, 12:30 PM America/New_York (provider created_at 2026-11-17T17:29:42.761Z). Source: https://circleback.ai/meetings/wAOkmXsDpeC3RWW3pyWI4

Retrieved: 2026-11-17 18:17:57 UTC. Coverage: all 165 returned segments, from 0:00 to 23:47. Timestamps are provider elapsed seconds rendered as m:ss. No recording media downloaded. Participant 1 is not silently renamed; the demo handoff and screenshot support Ryan as that speaker.

[0:00] Vinnie Vaswani: Hey, Tom. How you doing?

[0:02] Tom Kelshaw: Hello, Vinnie. Doing well. Um, is there anybody else trying to get into this call? Or is that just- Yeah ... you and the note taker?

[0:10] Vinnie Vaswani: And then Ryan. We got Ryan, that's it. It's just, just, just

[0:13] Tom Kelshaw: the

[0:13] Vinnie Vaswani: three of us. Good day, Ryan. Hey, how's it going, Tom?

[0:16] Tom Kelshaw: Good, thanks.

[0:17] Vinnie Vaswani: All right. Um, how's your week coming along?

[0:20] Tom Kelshaw: It's doing okay. It was a rough week last week with the internet breaking and Diwali. Um, this is a little, a little better.

[0:32] Vinnie Vaswani: All right.

[0:32] Tom Kelshaw: So let's see how we go. Uh, it's pretty early days yet. It's only Tuesday, let's see. Uh, things are going all right. Um- Uh- So you got the, you got the, the files, right? The guys sent those through to you. Did I read those emails correctly?

[0:47] Vinnie Vaswani: Yep, yep. We got the files. Ran some evaluations internally, um, with the, a subset of those docs.

[0:56] Tom Kelshaw: Yeah.

[0:56] Vinnie Vaswani: So what I wanted to do today, Ryan is a solutions engineer. I know you spoke with Joseph. Ryan will be the point of contact moving forward- Yep ... on the technical side. Sure. He ran the eval. Um, and there's some, like, questions, right? Like, 'cause the thing is that, yes, we, we could run the eval, which we did, but, like, frankly we're grading our own homework, right? So- Yep, exactly ... I, I, I want to just be very clear, like, part of today's call is to just, you know, showcase what we've been able to accomplish, but then really align with, like, s- your success criteria. I know it's accuracy is very important, cost is very important. Um, and really just establish the ground truth so that, like, when we're running this again, it's actually indicative of what is very important to you and WPP rather than me telling you I'm, like, you know- Yeah ... the hottest girl in the room, right?

[1:41] Tom Kelshaw: Yeah. Fair enough. Yep.

[1:43] Vinnie Vaswani: Yeah.

[1:43] Tom Kelshaw: That all makes sense. Look, uh, yeah, those two measures, it's first pass accuracy-

[1:49] Vinnie Vaswani: Mm-hmm ...

[1:50] Tom Kelshaw: and, number one, and cost number second. All right? Anytime s- someone has to click and correct extracted material in the interface we give them, we lose money, and so I don't care if it costs three times as much per page if people don't need to click on that, 'cause even our back office humans' time is worth money, right? It's, yeah. Um, but, you know, when we look, if you can get this cheaper than Microsoft Content Understanding or, you know, insert other vendor here, great. Great. So those are all... You know, th- those are the things. It's first pass extraction of invoice detail with line items- Yep ... accuracy on the very first time you've seen that invoice type-

[2:38] Vinnie Vaswani: Mm-hmm ...

[2:38] Tom Kelshaw: is number one. And then cost per page really

[2:43] Vinnie Vaswani: Yep ...

[2:44] Tom Kelshaw: is, uh, the number two consideration. We'll balance that accuracy quotient versus that cost quotient-

[2:51] Vinnie Vaswani: Mm-hmm

[2:51] Tom Kelshaw: ... and we'll come up with some metric to say vendors A, B, and C are, you know, like, here's how they stack up.

[3:02] Vinnie Vaswani: And remind me again, uh, I know Azure Content Understanding is what's being evaluated against Reducto. Yeah. Have you ran those tests yet with Azure Content Understanding?

[3:10] Tom Kelshaw: Yeah, yeah.

[3:11] Vinnie Vaswani: Okay.

[3:12] Tom Kelshaw: We've got those. And- I'm pretty sure. I mean, I don't have them in front of me, but I know that the guys have run those. Uh, we would p- we would do a apples to apples pure, um, like to like comparison- Okay ... so we could say back to the business who are like, "Ugh, why we need to, like, bring a new vendor on board? Blah, blah, blah. Can't we just use Azure? You know, we get them for cheap. It's part of our deal, blah, blah, blah." And I can say, "Look, here's the like for like comparison." Yep. So that's the thing that we'll run.

[3:44] Vinnie Vaswani: So if, if first pass accuracy is not only more accurate or better than Azure Content Understanding and is cheaper, would you say that's a no-brainer- Yeah, pretty much ... to the business?

[3:55] Tom Kelshaw: Pretty much. I mean, that third part of a total cost of ownership there is, like, look, are you easier to set up-

[4:05] Participant 1: Mm-hmm ...

[4:05] Tom Kelshaw: to get an endpoint to build a project than Azure Content Understanding? Which is not... You know, like, if you are significantly more of a pain in the ass to deal with from a operational and, you know, a technical sense, then that's a consideration, you know. But it's not like we set these pipelines up every minute, you know?

[4:31] Vinnie Vaswani: Right. And then do- It's like you set 'em-

[4:32] Tom Kelshaw: Right

[4:33] Vinnie Vaswani: ... once or twice, maybe tweak them over the course of a few months.

[4:35] Tom Kelshaw: Yeah. Yeah. Or once per product instance per country or whatever.

[4:39] Vinnie Vaswani: Yeah.

[4:40] Tom Kelshaw: Then yeah, that's pretty much it. But that would, that would be a low consideration on everything else.

[4:45] Vinnie Vaswani: Okay. Fair enough. I guess, Ryan, did you wanna showcase the eval and- Yeah ... walk them through exactly what this final product

[4:50] Participant 1: looks like? Let's do it, Tom. Let me, uh, share my screen with you. Yeah, of course. Yeah. All right, cool. All right, Tom, so, um, what you can see on the screen, we built a viewer for some of the results of, uh, what we've extracted so far. I have run a sample across 262 of the 1,900 invoices. If you would like, um, you know, 'cause we have some questions to answer today, I could go ahead and just run that against all 1,900 and maybe give you, like, a- Yeah ... excel output or something as well, but I figured this small sample would probably be a good starting point for us to talk about accuracy and cover maybe some of the adjustments I made and some of the open questions I had to make sure we have, you know, the right results, and we're doing apples to apples comparison. Yeah. I'd

[5:41] Tom Kelshaw: love, I'd love, I'd love to get into... I don't know if, I, I forget what countries we supplied you with, but I'd love to get into some of the East Asian languages as well. Thai, Chinese, um- Mm-hmm ... Thai, Chinese, Japanese, and Korean would be- Yeah ... the one thing from these countries that I'm not seeing. I don't even know if we gave you this, but if we didn't, we will or we should, 'cause it's, uh... We're about to do a deployment to those countries. Uh, in Q1. So yeah. You sent me- East Asian languages would be, um, the immediate

[6:15] Participant 1: Yeah, uh, absolutely. You sent us, uh, documents from France, the Netherlands, Spain, UK, and India. Uh, for what it's worth, no issue here. It doesn't actually mean that Reducto had any issues. It's more specifically that, uh, there might be- Yeah ... like open questions or concerns they do Yeah ... ping that on them, but yeah. Um, what we found, just high level, right? And again, this is me grading my own work based on a rough understanding of your schema and doing some analysis of what is actually on some of these documents is, uh, for our two options here, if you went with our, our lowest, uh, kind of cost, highest, uh, or kind of lowest cost, uh, most kind of quick to perform or lowest latency option extract, uh, we got over 90% accuracy, essentially right out of the box, with 97.6% accuracy. And again, this is grading our own work, um- Yeah ... against the elements that are already in your schema. If you went one step up, which again, it is still not expensive, but you used our deep extract that went up to- Yeah. So

[7:15] Tom Kelshaw: what, what is that, sorry? You might have explained it before. Could you just hit me again?

[7:20] Participant 1: Yeah. Deep extract is essentially an additional agentic pass over our extraction to just double check and verify accuracy, um, it ca- and kind of incrementally improve results, although it might run slightly longer, right? Depending on complexity of document. Uh, occasionally customers want to go with deep extract. Uh, for instance here, uh, Tom, uh, I built one schema for you for every one of these countries, right? So deep extract might be performing potentially slightly better because I have one schema and a wide number of jurisdictions that I'm covering under that, as opposed to extract, you know, maybe if we split it out where you had a schema per jurisdiction, it might be loosely equivalent performance. Um, but that does incrementally increase like the maintenance burden, right? So it might be more interesting to go the deep extract route if you just simplify and, uh, have like a tighter configuration process.

[8:11] Tom Kelshaw: Um, yeah. So by schema, that's literally looking for things like the weird tax things- Mm-hmm ... that we have in France and India, but we don't have in the US, et cetera. Like there's a different schema. Uh, that's what we're doing now. So that maintenance burden is acceptable as a schema per country because the fields are different, you know?

[8:33] Participant 1: Right. Yeah. Um, so again, I did it as one schema, but you may split into multiple as well- Right ... which it sounds like you're doing today, right? Yeah. But again, if you wanted to consolidate, we could in theory support that, but it ... it's more like what is easier for you all administratively-

[8:48] Tom Kelshaw: No, it's like-

[8:49] Participant 1: ... and what makes sense, so. We

[8:49] Tom Kelshaw: have countries, we had countries and divisions, and it's not like we- Yeah ... add them every day, you know?

[8:57] Participant 1: Okay. Yeah. Um, one of my take homes from this then might even be to split out the schema per- Sound like that, yeah ... region. That way you have more of a distinct view that is very specific to those regions. I think also, I don't have it in front of me right now. You sent us, um, like two files for maybe what I believed were two, uh, specific jurisdictions. I think one was, uh, like a schema that seemingly was for the UK, the other might have been for France. But, uh, if you have them per jurisdiction or labeled, and I can double check on that, that might be useful- Right ... for us to see as well as we get into apples to apples, uh, comparison.

[9:34] Tom Kelshaw: Yep. Yep.

[9:36] Participant 1: Um, so the results, again, based on us grading our own work were quite good. When I sent this over to you, I also built this where there's a view of every one of these, uh, invoices where you can check what we pulled out- Yeah ... uh, specifically on the documents. One of the things that we do really well in comparison to like content understanding is we also provide citations. So it should make it really easy for you to see where we pull these concepts from- Yeah ... and whether they're right or wrong. Uh, you can also- Yep ... toggle between extract and deep distract if you wanted to- Ah, yeah, yeah ... specifically where there's, there's variance, uh, if at all. At the top here, when you're exploring this, I also have a dropdown for region.

[10:14] Tom Kelshaw: Oh,

[10:14] Participant 1: cheers. So if you want to split across the UK and just see the UK based results versus those in France, uh, or India, uh, you could see those. And obviously these are varying quality, right? Uh, different structure. But you should hopefully- Yeah ... see that the performance is consistent across these, and if it's not, it's likely just some small tweaks we need to make to the schema as we understand more about what- Yeah ... are we grading against, what is the ground truth. Maybe some of those details that you've already run through content understanding, right?

[10:43] Tom Kelshaw: Yeah.

[10:43] Participant 1: Likely just all trivial changes. Like this one's in, uh, I believe mostly French here, right?

[10:51] Tom Kelshaw: Yep. It is, yep.

[10:56] Participant 1: So I don't know if we need to go through these all today, but I did want

[11:00] Tom Kelshaw: to- No. Can you share this with me?

[11:02] Participant 1: Yeah, yeah. We're gonna- Um. We're gonna send this as a link, as a follow-up. Yeah.

[11:06] Tom Kelshaw: Yeah. And those questions, are they questions for, for me?

[11:11] Participant 1: I... Maybe, potentially. I guess that's maybe for you, Vinnie, if you think that Tom could answer them based on the-

[11:17] Tom Kelshaw: Well, well, I'm gonna tell you they're not, I'm not gonna answer them because I'm not the product lead. No, no, that's, that's...

[11:21] Vinnie Vaswani: I think they're more like sche- schema specific questions, right?

[11:24] Tom Kelshaw: Um, because- Yeah. So they're just questions in general, right?

[11:27] Vinnie Vaswani: Yeah.

[11:28] Tom Kelshaw: Cool. Correct. I can get you, I can get you someone that can answer this.

[11:31] Vinnie Vaswani: Okay. Perfect.

[11:32] Tom Kelshaw: It's not me. I don't know the answer- ... to any of those questions, but I, I know what I don't know, and I know that somewhere between Lokesh and Hemant, um, between the product lead and the, uh, the product lead and the, the, the technical PM that's working on this, they can answer those questions.

[11:50] Participant 1: Excellent. Excellent. Yeah. And they'll- Or

[11:52] Tom Kelshaw: they can, they can find an SME that can. So if you could share this out with myself, with Hemant and Lokesh, who I believe are on the emails to you.

[12:01] Participant 1: Mm-hmm. Yep.

[12:02] Tom Kelshaw: Ryan, um, share it with all, everyone that was on the emails to you that has a WPP or WPP media. I'm gonna get them to, to mark this homework and to look at this, and I'm gonna get them to answer those questions for you.

[12:16] Participant 1: Great. Uh, excellent. So you'll see these are pretty generic. It's mostly about, like, how do we wanna structure the output, right? Yeah. One of the things we always see going into any comparison with another vendor, like content understanding, is just making sure that we know exactly what you want produced. And we can always reach that, but sometimes folks grade like, "Hey, this is missing, uh, this currency symbol," right? And we could have always produced that, but they're just kind of grading and-

[12:42] Tom Kelshaw: Yeah. Look, this is great. This is cool. If you could... Yeah, if you'd share this with everyone, I will get those guys to look at it. Um, I'll get them as well to run a side by side with the exact invoices that we gave you. But I would like them to, uh, grab you a couple of hundred East Asian language just as well.

[13:02] Participant 1: Okay, great. That'd be, that'd be perfect. One other thing for reference here on this site, um, I started a template. Uh, ideally when we're trying to compare with, like, another vendor, if you have known answers- Yeah ... we can usually use that to evaluate our, our model and make sure we get good results and have it fairly well generalized, and it's essentially like hill climbing, if you're familiar with that conceptually. Yeah. Right? Uh, and then you test on a wider set from there, right? We have like a small sample we use essentially as the training set, and then you have some hold back. Yeah. Uh, so ideally, uh, if you have answers, you could use an agent to maybe fill in exactly what you want the output to be. Yeah. And we could potentially use that to iterate as well. I'm not saying that's a requirement, but it's usually best practice in general. No,

[13:47] Tom Kelshaw: we, we, look, I mean, it, it always what happens, right, is we, uh, bring out document processing tool into a market. They already have a ERP, right? They've already got a stack of invoices and a stack of truth.

[13:59] Participant 1: Yeah.

[14:00] Tom Kelshaw: It's just that humans entered them in. So we will always have the ground truth, like golden set essentially.

[14:07] Participant 1: Awesome. Yeah.

[14:07] Tom Kelshaw: Yeah. Well, it's very realistic that we would use that, um, you know, to, to train. So we can provide that. That's, that's not like-

[14:16] Participant 1: Yeah.

[14:17] Tom Kelshaw: Yeah.

[14:17] Participant 1: That's-

[14:17] Tom Kelshaw: That's not an unfair advantage. That's just how we would operate.

[14:21] Participant 1: Yeah, uh, exactly. And usually it's just a small sample set- Yeah ... and you can do line to comparison then later of things we've never seen. We just wanna make sure it's very well generalized, right? Yeah, agreed. The entire sample

[14:31] Tom Kelshaw: set. Yeah. Cool. That all makes sense.

[14:33] Vinnie Vaswani: And is Hemant the one running the evaluation with Azure Content Understanding and comparing it against Reducto?

[14:40] Tom Kelshaw: Uh, probably not Shubhadip, to be honest. That's the media AI, and the media automation engineering lead. So I'll give that, I'll give that decide quality to Shubho, um, who is... I don't know. Hemant reports to me. He's Lokesh's boss, so he's the product lead's boss.

[15:04] Vinnie Vaswani: The reason I'm asking is, like, would it make sense to do, like, a quick session with that person just so they understand- Yeah ... the ease of use and, like, what- Yeah ... you know, bells and whistles. Yeah. Okay. Got it. Yeah. So I would

[15:15] Tom Kelshaw: love, I

[15:15] Vinnie Vaswani: would love- So he's the media automation engineering lead. Is that

[15:17] Tom Kelshaw: correct? So that's Shubhadip. Shubhadip Mukherjee. Shubhadip. I will, uh, put their email into the chat.

[15:25] Vinnie Vaswani: Okay.

[15:26] Tom Kelshaw: Uh, hold on. Look at... See if he's at media.com. I'm just putting the emails into the chat. And Lokesh.palapati. Yeah. And then V. Hemant.Johnson. The three people to demo the platform and, like, how you set this up type thing. Like, what's, again, like, what's the setup process look like?

[16:15] Vinnie Vaswani: Yep.

[16:16] Tom Kelshaw: We

[16:16] Vinnie Vaswani: can do that.

[16:17] Tom Kelshaw: Um, th- th- those three there. So you've got Shubhadip is the head of kind of engineering and operations for WPP media automation unit. Okay. Lokesh reports to him and owns the IDP document processing product. Mm-hmm. Hemant is my project manager that is rolling out that product.

[16:36] Vinnie Vaswani: Got it.

[16:37] Tom Kelshaw: Uh, different business divisions.

[16:40] Vinnie Vaswani: Okay. Got it. So Shubhadip would be the guy to, you know, to speak with about the, uh, technical implementation and, you know, how- He's

[16:48] Tom Kelshaw: also the guy that knows, knows the most about Azure Content Understanding.

[16:52] Vinnie Vaswani: Okay. Got it. So he... Would he be able to understand... Would he be able to give us kind of a rough estimate of cost per page? I think you said four to five cents per page to extract, if I'm not mistaken.

[17:01] Tom Kelshaw: Yeah. I think it's about four cents we're paying.

[17:04] Vinnie Vaswani: Okay. Got

[17:04] Tom Kelshaw: it. Yeah.

[17:06] Vinnie Vaswani: All right. That's fair. Um, cool. Uh, so let me link up with him. We'll send you this, uh, viewer. Um, and it looks like we just honestly have to get, you know, first pass accuracy correct, and you're gonna send over some additional invoices that encompass East Lang, East Angu, East Lang- Yeah ... East Asian languages.

[17:26] Tom Kelshaw: Yeah.

[17:26] Vinnie Vaswani: Okay. Um, assuming we, you know... y- you're satisfied with the results- Yep ... everything is, you know, buttoned up in a way that it's, like, implemented, you know, production ready, if you will- Yeah ... um, I guess out of curiosity, Tom, are you the one that owns the budget or is there someone else that would ultimately sign off?

[17:44] Tom Kelshaw: Two, two, two... Currently two people own this budget. There's media, which is Shubho's colleague. Matt owns a budget for media where the... This is a business division, right? They own the budget for media. I own the budget for corporate. They are the two sides that would use this thing. So we would look at our budgets, and we would sign a singular deal, and we- Okay ... just contribute our, our budgets. Now, I know that next year there's going to be more and more... Like, w- we, what we- What we don't like doing is, you know, what I know is cool for you, is if we go and sign a five-year gigantic deal for all this stuff, great, great. You're golden. We don't like doing that. We like building up- Yep ... our ca- you know, our spend. So what we can do is commit to what we know we need now, and then just review every six months. And at, at some point- Yeah ... we'll bring procurement in, and they'll structure that deal with you. We would love a, you know, some type of paid, paid pilot period, right? Let's just check that everything works as we like. We'll get everything set up. We'll, yeah, we'll, we'll pay for that, and then let's look at, you know, what do the prices look like if we build out our scale. 'Cause we've got more and more IDP rollouts happening next year with more consolidation- Yep ... in our tech products, and our finance and our ERPs essentially. So everyone's wanting this thing, so... But we don't like to buy stuff ahead of when they literally

[19:17] Vinnie Vaswani: are- No, that's fair

[19:18] Tom Kelshaw: ... actually

[19:18] Vinnie Vaswani: launching it. Most of our customers purchase like this anyways- Yeah ... so it's not an issue. So I'll, I'll think of this first pass at pricing for the 10 million invoices for this particular, you know- Yeah ... use case you had referenced.

[19:31] Tom Kelshaw: Yeah.

[19:31] Vinnie Vaswani: Um, so that's about 10 million pages, give or take. Okay. Got it.

[19:35] Tom Kelshaw: Yeah,

[19:35] Vinnie Vaswani: yeah. And, um- We

[19:36] Tom Kelshaw: keep that as the first one, and when we need to improve upon that, we'll... You can res- you could structure some improved pricing or whatever.

[19:43] Vinnie Vaswani: Yeah, no worries.

[19:45] Tom Kelshaw: At that point it'll be a discussion with procurement, you know?

[19:47] Vinnie Vaswani: Yep, and that's fair. And it sounds like you wanted to make a decision by before Christmas. Is that a unreasonable timeline?

[19:55] Tom Kelshaw: No. No, I think that's okay for us. I mean, I, I'll, I'll have to confirm with the product team over in media. That's Shubho or Lokesh, just, just to check. But yeah, we, we, we'd like to make a decision before Christmas.

[20:06] Vinnie Vaswani: And, and, and I guess when I ask that question, is this is more around like, would it be unreasonable to assume we can get a contract in place by Christmas? Or did you think about this as like we wanna wrap up the evaluation and pick a vendor by December 25th?

[20:21] Tom Kelshaw: That's a good question. Um, don't know. Uh, if someone made it worth our while, we might be able to move faster, but that's up to procurement, 'cause, uh, depending on the deal size, procurement either, either lead the discussions or just sign off on the actual pricing. Absolutely. And it's just, it's based on their capacity. So let me get back to you.

[20:47] Vinnie Vaswani: Got

[20:47] Tom Kelshaw: it. I, I, I, I, I fully understand it would be nice for you to sign deals in Q4 2026, right? No, it...

[20:54] Vinnie Vaswani: But- It, actually it's more for you, 'cause you mentioned you have a Q1 initiative, that's why I'm asking these questions- Yeah, yeah ... right? I wanna match your level of urgency.

[21:01] Tom Kelshaw: Yeah. It's a develop- Like we're developing V4. This would be part of our version four. Version 3.2 that we're on now has, you know, Azure content understanding plugged in. So it's like we, yeah, we would do the implementation in Q1 next year of this co- contract.

[21:20] Vinnie Vaswani: Mm-hmm.

[21:20] Tom Kelshaw: It might be cooler to get it signed this year. Might be cooler... Yeah. Let me, let me just check with my finance guy and-

[21:27] Vinnie Vaswani: Yeah ... put you through to him. I'll check with Matt. 'Cause it sounds like the MSA has been reviewed, so we have that done and dusted.

[21:31] Tom Kelshaw: Yeah, you've got at least that part.

[21:33] Vinnie Vaswani: Yeah. All right. So then there's the procurement process, which would, of course, uh, prob- probably entails... I know we have security, but basically back and forth negotiation, unless I'm missing something

[21:42] Tom Kelshaw: here. There's a, there's a little bit more. There's a thing called a vendor security assessment. You did a security questionnaire- Okay ... to get lighter grade, but at the end of the day, mate, you've got whatever SOC 2 and a Vantage Trust Center or some shit, that's mostly enough. Um-

[21:57] Vinnie Vaswani: Okay.

[21:58] Tom Kelshaw: Yeah, look, uh, just let me get back to you. I'll speak to Matt, um-

[22:02] Vinnie Vaswani: Yep. Let me know ...

[22:04] Tom Kelshaw: about who's just a product guy that owns the budgets for media. Um, and I'll just see. I'll see if he, if he wants to sign something sooner rather than later.

[22:15] Vinnie Vaswani: Okay. Sounds good. So from a technical standpoint, uh, we just need ground truth, and we'll connect with the, the Shubhadip's team. Anything I'm missing here, Ryan, Tom?

[22:26] Tom Kelshaw: No. No. Uh, let me, let me check with them. Just get them kind of happy with the... You know, they, they're gonna do... They're gonna use Reducto. They're gonna use the interface. They're gonna set this up. Right? I just wanna know that we're giving the best product at the best price.

[22:40] Vinnie Vaswani: Yep.

[22:40] Tom Kelshaw: Then I'm out. No, I don't-

[22:42] Vinnie Vaswani: Got it. So we gotta win these guys over.

[22:44] Tom Kelshaw: Yeah. They're the ones that are gonna implement, and I don't want them being force-fed my really good ideas.

[22:50] Vinnie Vaswani: Yep.

[22:51] Tom Kelshaw: I want them to co-own the decision.

[22:53] Vinnie Vaswani: Okay, cool. So let me reach out to them, get them enabled, show them what Reducto's capable of. At the first pass that we took, it looks very, very promising, so I'm very confident that I think you'll be very happy with the results in con- in conjunction- Yeah ... with Shubhadip's team.

[23:11] Tom Kelshaw: Yeah. Yeah. So have... Basically if you win Shubhadip over, we're, we're golden.

[23:16] Vinnie Vaswani: Okay. Let's do that. Cool. Anything else, Ryan?

[23:19] Participant 1: Cool. No, no,

[23:20] Vinnie Vaswani: no. Awesome.

[23:20] Participant 1: No, not mine.

[23:21] Vinnie Vaswani: Thank you for the catch-up, Tom. All right. Anything planned, uh, for the rest of the week or Thanksgiving?

[23:27] Tom Kelshaw: Absolutely pumping to Thanksgiving. It's gonna be nice and cold. Good wine-drinking weather.

[23:33] Vinnie Vaswani: All right. All right. Well, it sounds like fun. Let, let the

[23:36] Tom Kelshaw: kids entertain themselves-

[23:38] Vinnie Vaswani: I hear you on those, man ...

[23:39] Tom Kelshaw: with cousins and friends, and then- ... yeah, just enjoy Long Island.

[23:43] Vinnie Vaswani: All right.

[23:44] Tom Kelshaw: All right.

[23:44] Vinnie Vaswani: Cool, man. We'll be in touch.

[23:46] Tom Kelshaw: See you later, guys. Bye.

[23:47] Vinnie Vaswani: Take care.

[23:47] Tom Kelshaw: That's all
