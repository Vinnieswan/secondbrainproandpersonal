# WPP evaluation readout — full Granola transcript

Meeting: Vinnie Vaswani - 30 mins. Event: 2026-11-17T12:30:00.000-05:00. Source: https://notes.granola.ai/d/24c72054-2e92-444d-8954-14a9d9ae6a95

Retrieved: 2026-11-17 18:17:57 UTC. Coverage: two contiguous pages, 30649 characters, matching the provider total. Transcript timestamps below are the provider's clock-style labels and have not been reinterpreted as elapsed time. Microphone includes Vinnie and Ryan; recorder ownership alone does not identify every speaker. The returned post-call tail is preserved. No recording media downloaded.

[12:30:23] Microphone: Download the Teams app.

[12:30:26] Microphone: Oh yeah, I have it, but it's so much better.

[12:30:41] Microphone: Hey Tom, how you doing?

[12:30:41] System audio (Tom Kelshaw): Hello,

[12:30:42] System audio (Tom Kelshaw): Vinnie. Doing well? Um, is there anybody else trying to get into this call? Is that just you and the note-taker?

[12:30:48] Microphone: Yeah.

[12:30:50] Microphone: And then Ryan, we got Ryan. That's it. That's just, just, just— hey, how's it going, Tom?

[12:30:53] System audio (Tom Kelshaw): G'day, Rowan.

[12:30:56] System audio (Tom Kelshaw): Good, thanks.

[12:30:58] Microphone: All right, um, how's your week coming along?

[12:31:00] System audio (Tom Kelshaw): It's doing okay. It was a rough week last week with the internet breaking and Dilali. This is a little, a little better.

[12:31:12] Microphone: All right.

[12:31:13] System audio (Tom Kelshaw): So let's see how we go. It's pretty early days yet. It's only Tuesday. Let's see. Things are going all right. So you got the files, right? The guys sent those through to you. Did I read those emails correctly?

[12:31:27] Microphone: Yep, yep, we got the files, ran some evaluations internally.

[12:31:34] Microphone: With the subset of those docs. So what I wanted to do today, Ryan is a solutions engineer. I know you spoke with Joe, so Ryan will be the point of contact moving forward on the technical side. He ran the eval, um, and there's so many questions, right? Like because the thing is, like, yes, we, we could run the eval, which we did.

[12:31:36] System audio (Tom Kelshaw): Yeah.

[12:31:42] System audio (Tom Kelshaw): Yep.

[12:31:53] Microphone: But like, frankly, we're grading our own homework, right? So I want to just be very clear, like part of today's call is to just, you know, Showcase what we've been able to accomplish, but then really aligned with like your success criteria. I know it's accuracy is very important, cost is very important. I mean, really just establish the ground truth so that like when we're running this again, it's actually indicative of what is very important to you in WPP rather than me telling you I'm like, you know, the hottest girl in the room, right?

[12:31:55] System audio (Tom Kelshaw): Yep,

[12:31:56] System audio (Tom Kelshaw): exactly.

[12:32:19] System audio (Tom Kelshaw): Yep.

[12:32:21] System audio (Tom Kelshaw): Yeah, fair enough. Yep, that all makes sense. Look, yeah, those 2 measures, it's first-pass accuracy.

[12:32:30] Microphone: Mm-hmm.

[12:32:30] System audio (Tom Kelshaw): And number one, and cost number second, right? Anytime someone has to click and correct extracted material in the interface we give them, we lose money. And so I don't care if it costs 3 times as much per page.

[12:32:46] System audio (Tom Kelshaw): If people don't need to click on that, because even our back office humans' time is worth money, right? But, you know, when we look, if you can get this cheaper than Microsoft Content Understanding or yeah, insert other vendor here. Great.

[12:33:05] Microphone: Great.

[12:33:05] System audio (Tom Kelshaw): So those are our, you know, those are the things. It's first-pass extraction of invoice detail.

[12:33:12] System audio (Tom Kelshaw): With line items accuracy on the very first time you've seen that invoice type.

[12:33:14] Microphone: Yep.

[12:33:18] Microphone: Mm-hmm.

[12:33:19] System audio (Tom Kelshaw): Is number one.

[12:33:21] System audio (Tom Kelshaw): And then cost per page really is the number 2 consideration. We'll balance that accuracy quotient versus that cost quotient, and we'll come up with some metric to say, vendors A, B, and C are, you know, like, here's how they stack up.

[12:33:24] Microphone: Yep.

[12:33:32] Microphone: Mm-hmm.

[12:33:42] Microphone: And remind me again, I know Azure Content Understanding is what's being evaluated against Reducto. Have you ran those tests yet with Azure Content Understanding? Okay, and

[12:33:47] System audio (Tom Kelshaw): Yeah.

[12:33:51] System audio (Tom Kelshaw): Yeah,

[12:33:52] System audio (Tom Kelshaw): yeah.

[12:33:53] System audio (Tom Kelshaw): We've got those, I'm pretty sure. I mean, I don't have them in front of me, but I know that the guys have run those. We would do a Apples to apples, pure like to like.

[12:34:07] Microphone: Okay.

[12:34:07] System audio (Tom Kelshaw): Comparison. So we could say back to the business who are like, oh, why we need to like bring a new vendor on board, blah, blah, blah, can't we just use Azure? You know, we get them for cheap, it's part of our deal, blah, blah, blah. And I can say, look, here's the like-for-like comparison. So that's the thing that we'll run.

[12:34:24] Microphone: So if the first pass accuracy is not only more accurate or better than Azure Content Understanding and is cheaper, would you say that's a no-brainer for the business?

[12:34:33] System audio (Tom Kelshaw): Yeah.

[12:34:36] System audio (Tom Kelshaw): Too much. I mean, the third part of a total cost of ownership there is like, look, are you easier to set up?

[12:34:45] Microphone: Mm-hmm.

[12:34:46] System audio (Tom Kelshaw): to get an endpoint to build a project than Azure Content Understanding, which is not.

[12:34:54] System audio (Tom Kelshaw): You know, like if you were significantly more of a pain in the ass to deal with from an operational and, you know, burden.

[12:35:02] System audio (Tom Kelshaw): Technical sense, then that's a consideration, you know. But it's not like we set these pipelines up every minute, you know, that we're going to do.

[12:35:11] Microphone: Right, it's like you'd be saying.

[12:35:14] Microphone: Twice, maybe tweak them over the course of a few.

[12:35:16] System audio (Tom Kelshaw): Yeah, or

[12:35:16] System audio (Tom Kelshaw): once

[12:35:17] System audio (Tom Kelshaw): per product instance, per country or whatever.

[12:35:20] Microphone: Yeah.

[12:35:21] System audio (Tom Kelshaw): And yeah, that's pretty much it. But that would be a low consideration on everything else.

[12:35:25] Microphone: Okay, fair enough. I guess, Ryan, did you want to showcase the eval and then walk them through exactly what this might look like? Let me share my screen with you.

[12:35:34] System audio (Tom Kelshaw): Yeah, of course.

[12:35:43] Microphone: There's some stuff. All right.

[12:35:43] System audio (Tom Kelshaw): Yeah, fine.

[12:35:45] Microphone: Cool. All right, Tom, so, um, what you can see on the screen, we built a viewer for some of the results of what we've extracted so far. Run a sample across 262 of the 1,900 invoices if you would like. You know, you have some questions answered today, I could go ahead and just run that against all 1,900 and maybe give you like an Excel. But I figured this small sample would probably be a good starting point for us to talk about accuracy and cover maybe some of the adjustments I made and some of the open questions I had to make sure we have, you know, the right results and we're doing apples to apples.

[12:35:53] System audio (Tom Kelshaw): Yep.

[12:36:07] System audio (Tom Kelshaw): Yeah.

[12:36:17] System audio (Tom Kelshaw): Yep.

[12:36:19] System audio (Tom Kelshaw): Yep.

[12:36:21] System audio (Tom Kelshaw): Yeah, I'd love to get into, I don't know if, I forget what countries we supplied you with, but I'd love to get into some of the East Asian languages as well, Thai, Chinese. Japanese, and Korean would be the one thing from these countries that I'm not seeing. I don't even know if we gave you those, but if we didn't, we will, or we should, because we're about to do a deployment to those countries.

[12:36:23] Microphone: Yeah.

[12:36:50] System audio (Tom Kelshaw): In Q1. So yeah.

[12:36:52] Microphone: Yeah.

[12:36:53] System audio (Tom Kelshaw): East Asian languages would be in the immediate.

[12:36:55] Microphone: Yeah, absolutely. You sent us documents from France, the Netherlands, Spain, UK, and India. For what it's worth, no issue here doesn't actually mean that Reducto had any issues. It's more specifically that there might be like Open questions or concerns, maybe payment on them, but yeah.

[12:37:08] System audio (Tom Kelshaw): Yeah.

[12:37:10] System audio (Tom Kelshaw): Yep.

[12:37:14] Microphone: Um, what we found, just high level, right? And again, this is me grading my own work based on a rough understanding of your schema and doing some analysis of what is actually on some of these documents is For our 2 options here, if you went with our lowest kind of cost, highest Uh, or kind of lowest cost, uh, most kind of quick to perform or lowest latency option, Extract, we got over 90% accuracy essentially right out of the box with 97.6% accuracy. And again, this is grading our own work. Um, against the elements that are already in your schema, if you went one step up, which again, it is still not expensive, but you used our deep extract, that went up to

[12:37:47] System audio (Tom Kelshaw): Yep.

[12:37:55] System audio (Tom Kelshaw): Yes.

[12:37:55] System audio (Tom Kelshaw): What is that? Sorry, you might have explained it before. Could you just hit me again?

[12:38:00] Microphone: Yeah, deep extract is essentially an additional agentic pass over our extraction to just double-check and verify accuracy. It can kind of incrementally improve results, although It might run slightly longer, right, depending on complexity of document. Occasionally customers want to go with deep extract. For instance here, Tom, I built one schema for you for every one of these. countries, right? So deep extract might be performing potentially slightly better because I have one schema and a wide number of jurisdictions that I'm covering under that, as opposed to extract. You know, maybe if we split it out where you had a schema per jurisdiction, it might be loosely equivalent performance. But that does incrementally increase like the maintenance burden, right? So it might be more interesting to go the deep extract route if you just simplify and have like

[12:38:49] System audio (Tom Kelshaw): Yes.

[12:38:51] Microphone: Configuration process.

[12:38:52] System audio (Tom Kelshaw): And yeah, so

[12:38:53] System audio (Tom Kelshaw): by

[12:38:53] System audio (Tom Kelshaw): schema, that's literally looking for things like the weird tax things that we have in France and India, but we don't have in the US, etc. Like there's a different schema. That's what we're doing now. So that maintenance burden is acceptable as a schema per country because the fields are different there.

[12:39:13] Microphone: Right, yeah. So yeah, I did it as one schema, but you may split into multiple as well, which it sounds like you're doing today, right? But again, if you wanted to consolidate, We could in theory support that, but it's more like what is easier for you all administratively.

[12:39:22] System audio (Tom Kelshaw): Yeah.

[12:39:28] System audio (Tom Kelshaw): Yeah, it's like we had countries, we had countries.

[12:39:30] Microphone: So

[12:39:33] System audio (Tom Kelshaw): And divisions, and it's not like we add them every day, you know.

[12:39:35] Microphone: Yeah.

[12:39:37] Microphone: Okay, yeah, one of my take-homes from this then might even be to split out the schema per country, right? That way you have more of a distinct view that is very specific to those regions. I think also, I don't have it in front of me right now, you sent us like 2 files for maybe what I believe were 2 specific jurisdictions. Like a schema that seemingly was for the UK, the other might have been for France. But if you have them per jurisdiction or labeled, and I can double-check on that, that might be useful as well if we get into apples-to-apples comparison.

[12:39:50] System audio (Tom Kelshaw): Yeah.

[12:40:09] System audio (Tom Kelshaw): Right.

[12:40:14] System audio (Tom Kelshaw): Yeah, yeah.

[12:40:16] Microphone: Um, so the results, again based on us grading our own work, were quite good. When I send this over to you, I also built this where there's a view of every one of these invoices where you can check what we pulled out. Specifically on the documents, one of the things that we do really well in comparison to like content understanding is we also provide citations. So it should make it really easy for you to see where we pulled these concepts from and whether they're right or wrong. You can also toggle between extract and de-extract if you wanted to see.

[12:40:39] System audio (Tom Kelshaw): Yeah.

[12:40:43] System audio (Tom Kelshaw): Yeah.

[12:40:45] System audio (Tom Kelshaw): Huh. Yeah, yeah. Okay.

[12:40:47] Microphone: There's variance, if at all.

[12:40:50] Microphone: At the top here, when you're exploring this, I also have a dropdown for region.

[12:40:54] System audio (Tom Kelshaw): And

[12:40:55] System audio (Tom Kelshaw): cheers, man.

[12:40:55] Microphone: Let's split across the UK and just see the UK-based results versus those in France or India. You could see those, and obviously these are varying quality, right? Different structure, but you should hopefully see that the performance is consistent across these. And if it's not, it's likely just some small tweaks we need to make to the schema as we understand more about what we're grading against, what is the ground truth. Maybe some of those details that you've already run through content understanding, right? Likely just small trivial changes.

[12:41:08] System audio (Tom Kelshaw): Yeah.

[12:41:17] System audio (Tom Kelshaw): Yep.

[12:41:24] System audio (Tom Kelshaw): Yeah.

[12:41:28] Microphone: Like this one's in, I believe, mostly French here, right?

[12:41:34] System audio (Tom Kelshaw): There is.

[12:41:37] Microphone: So I don't know if we need to go through these all today, but I did have— yeah, we're gonna send this as a link as a follow-up. Yeah.

[12:41:40] System audio (Tom Kelshaw): No,

[12:41:40] System audio (Tom Kelshaw): can

[12:41:41] System audio (Tom Kelshaw): you share this with me?

[12:41:46] System audio (Tom Kelshaw): Yeah, and

[12:41:47] System audio (Tom Kelshaw): those questions, are they questions for me?

[12:41:47] Microphone: I maybe— I guess that's maybe for you, Vinnie, if you think that Tom could answer them based on your

[12:41:57] System audio (Tom Kelshaw): Oh, well, I'm going to tell you, they're not— I'm not going to answer them because I'm not the guy to answer them. Our product manager.

[12:42:00] Microphone: Schema-specific questions, right?

[12:42:05] System audio (Tom Kelshaw): Yeah, so they're just questions in general, right? Cool. I can get you, I can get you someone that can answer this.

[12:42:07] Microphone: Yeah.

[12:42:09] Microphone: Correct.

[12:42:11] Microphone: Okay, perfect.

[12:42:12] System audio (Tom Kelshaw): It's not me. I don't know the answer to any of those questions, but I know what I don't know. And I know that somewhere between Lokesh and Hemant on the product Lead and the product lead and the technical PM that's working on this, they can answer those questions.

[12:42:30] Microphone: Excellent, excellent. Yeah, Neil.

[12:42:32] System audio (Tom Kelshaw): Or they can, they can find an SME that can. So if you could share this up with myself.

[12:42:38] System audio (Tom Kelshaw): With Hemant and Lokesh, who I believe run the emails to you.

[12:42:41] Microphone: Yep.

[12:42:42] System audio (Tom Kelshaw): Ryan, share it with everyone that was on the emails to you that has a WPP or WPP Media.

[12:42:50] System audio (Tom Kelshaw): I'm going to get them to mark this homework and to look at this, and I'm going to get them to answer those questions for you.

[12:42:56] Microphone: Great, excellent. So you'll see these are pretty generic. It's mostly about like how do we want to structure the output, right?

[12:43:02] System audio: Yep.

[12:43:03] System audio (Tom Kelshaw): Yep.

[12:43:03] Microphone: One of the things we always see going into any comparison with another vendor like Content Understanding is just making sure that we know exactly what you want produced. We can always reach that, but sometimes folks grade like, hey, this is missing this currency symbol, right? We could have always produced that, but they're just kind of grading it.

[12:43:14] System audio (Tom Kelshaw): Yep.

[12:43:19] System audio (Tom Kelshaw): I'll see

[12:43:20] System audio (Tom Kelshaw): who's going to— yeah, look, this is great. This is cool. If you could— yeah, if you'd share this with everyone, I will get those guys to look at it.

[12:43:31] System audio (Tom Kelshaw): I'll get them as well to run a side-by-side with the exact invoices that we gave you, but I would like them to grab you a couple of hundred East Asian languages as well.

[12:43:43] Microphone: Okay, great. That'd be, that'd be perfect. One other thing for reference here on this site, I started a template. Ideally, when we're trying to compare with like another vendor, if you have known answers, we can usually use that to evaluate our model and make sure we get good results and have it fairly well generalized. It's essentially like hill climbing, if you're familiar with that concept. Right, and then you test on a wider set from there, right? We have like a small sample we use essentially as the training set, and then you have some holdback. So ideally, if you have answers, you could use an agent to maybe fill in exactly what you want the output to be, and we could potentially use that to iterate as well. I'm not saying that's a requirement, but it's usually best practice in general.

[12:43:45] System audio (Tom Kelshaw): Go.

[12:44:06] System audio (Tom Kelshaw): Yep.

[12:44:14] System audio (Tom Kelshaw): Yep.

[12:44:27] System audio (Tom Kelshaw): No, we have— I mean, always what happens, right, is we bring out document processing tool into a market, they already have an ERP, right? They've already got a stack of noises and a stack of truth. It's just that humans entered them in. So we will always have the ground truth, like Goldman said, essentially.

[12:44:47] Microphone: Awesome. Yeah.

[12:44:48] System audio (Tom Kelshaw): Yeah, well, it's very realistic that we would use that, you know, to try and— so we can provide that. That's not like, yeah, that's not an unfair advantage. That's just how we would operate.

[12:44:56] Microphone: Yeah.

[12:45:01] Microphone: Yep, exactly. And usually it's just a small sample set and you can do a blind comparison then later of things we've never seen. We just want to make sure it's very well generalized, right? Yeah, I agree.

[12:45:05] System audio (Tom Kelshaw): Yeah.

[12:45:12] System audio (Tom Kelshaw): Yeah, cool. That all makes sense.

[12:45:13] Microphone: And is him the one running the evaluation with Azure Content Understanding and comparing it against Reducto?

[12:45:14] System audio (Tom Kelshaw): All right.

[12:45:21] System audio (Tom Kelshaw): Oh.

[12:45:23] System audio (Tom Kelshaw): Probably not SuperDate, to be honest. That's the media.

[12:45:27] System audio (Tom Kelshaw): AI and then the media automation engineering lead. So I'll give that, I'll give that decide.

[12:45:34] System audio (Tom Kelshaw): Quality to Shubo. Who is— I don't know how Martin reports to me.

[12:45:41] System audio (Tom Kelshaw): He's Lokesh's boss, so he's the product lead's boss.

[12:45:44] Microphone: The reason I'm asking is like, would it make sense to do like a quick session with that person just so they understand ease of use and like what, you know, bells and whistles? Okay.

[12:45:49] System audio (Tom Kelshaw): Yep.

[12:45:51] System audio (Tom Kelshaw): Yep. Yes.

[12:45:53] System audio (Tom Kelshaw): Yep.

[12:45:54] Microphone: Got it. So you said Engineering lead, is that correct?

[12:45:55] System audio (Tom Kelshaw): Yeah, so I would love, I would love So that's Shubhadeep Mukherjee. I will put their email into the chat.

[12:46:05] Microphone: Okay.

[12:46:06] System audio (Tom Kelshaw): Uh, hold on.

[12:46:13] System audio (Tom Kelshaw): And look at

[12:46:15] System audio (Tom Kelshaw): cheese@media.com. I'm just putting the emails into the chat.

[12:46:21] System audio (Tom Kelshaw): And Lokesh Palakhati.

[12:46:29] System audio (Tom Kelshaw): Yeah.

[12:46:33] System audio (Tom Kelshaw): And then the And, um, 3 people to demo the platform and like how you set this up type thing. Like what's, again, like what's a setup process look like?

[12:46:56] Microphone: Yep, we can do that.

[12:46:58] System audio (Tom Kelshaw): Are those 3 there? So you've got Shubhadeep as the head of kind of engineering and operations for WPP Media Automation Unit. Lokesh reports to him and owns the IDP document processing product harmant is my project manager that is rolling out that product for different business divisions.

[12:47:12] Microphone: Mm-hmm.

[12:47:17] Microphone: Got it.

[12:47:20] Microphone: Okay, got it. So Shubhadeep would be the guy to, you know, to speak with about the technical implementation and, you know, how the

[12:47:28] System audio (Tom Kelshaw): He's also the

[12:47:29] System audio (Tom Kelshaw): guy that knows the most about Azure Content Understanding.

[12:47:32] Microphone: Okay, got it. So he would be able to understand— would he be able to give us kind of a rough estimate of cost per page? I think you said 4 to 5 cents per page to extract, if I'm not mistaken.

[12:47:41] System audio (Tom Kelshaw): Yeah, I think

[12:47:42] System audio (Tom Kelshaw): it's about 4 cents we're paying.

[12:47:44] Microphone: Okay, got it.

[12:47:45] System audio (Tom Kelshaw): I think, yeah.

[12:47:46] Microphone: All right, that's fair. Um, cool. Uh, so let me link up with him. We'll send you this of your Um, and it looks like we just honestly have to get, you know, first-pass accuracy correct, and you're going to send over some additional invoices that encompass East Lang— East Ang— East Lang— Asian languages. Okay, um, assuming we, you know, You're satisfied with the results, everything is, you know, buttoned up in a way that it's like, you know, production ready, if you will. Um, I guess out of curiosity, Tom, are you the one that owns the budget or is there someone else that would ultimately sign off?

[12:48:04] System audio (Tom Kelshaw): Yeah.

[12:48:06] System audio (Tom Kelshaw): Yeah.

[12:48:13] System audio (Tom Kelshaw): Yep.

[12:48:19] System audio (Tom Kelshaw): Yeah.

[12:48:25] System audio (Tom Kelshaw): 2,

[12:48:25] System audio (Tom Kelshaw): currently 2 people in this budget. There's Media, which is Shupo's colleague, Matt. Owns a budget for media where the— this is a business division, right? They own the budget for media. I own the budget for corporate.

[12:48:41] System audio (Tom Kelshaw): They are the 2 sides that would use this thing. So we would look at our budgets and we would sign a singular deal.

[12:48:48] Microphone: Okay.

[12:48:48] System audio (Tom Kelshaw): And we just contribute our budgets. Now, I know that next year there's going to be more and more like we— what we don't like doing is, you know, what I don't It's cool for you is if we go and sign a 5-year gigantic deal for all this stuff. Great, great. You're golden. We don't like doing that. We like building up our spend. So what we can do is commit to what we know we need now. And then just review every 6 months. And at some point we'll bring procurement in and they'll structure that deal with you. We would love a You know, some type of paid pilot period, right? Let's just check that everything works as we like. We'll get everything set up. We'll, yeah, we'll pay for that. And then let's look at, you know, what do the prices look like if we

[12:49:18] Microphone: Yeah.

[12:49:39] System audio (Tom Kelshaw): Build out our scale because we've got more and more IDP rollouts happening next year with more consolidation of our tech products and our finance about ERPs essentially.

[12:49:45] Microphone: Yep.

[12:49:47] Microphone: Mm-hmm.

[12:49:51] System audio (Tom Kelshaw): So everyone's wanting this thing.

[12:49:53] System audio (Tom Kelshaw): So, but we don't like to buy stuff ahead of when they literally are actually launching it.

[12:49:57] Microphone: No, that's fair. Most of our clients are like this anyways, so that's not an issue. So I'll think of this.

[12:50:01] System audio (Tom Kelshaw): Yeah.

[12:50:05] Microphone: First pass at pricing for the 10 million invoices for this particular, you know, use you had referenced. So that's about 10 million pages, give or take. Okay, got it. And

[12:50:09] System audio: Yeah.

[12:50:11] System audio (Tom Kelshaw): Yeah.

[12:50:15] System audio (Tom Kelshaw): Yeah,

[12:50:16] System audio (Tom Kelshaw): yeah.

[12:50:17] System audio (Tom Kelshaw): Keep that as the first one. And when we need to improve upon that, well, you can structure some improved pricing or whatever. At that point, it'll be a discussion with procurement, you know.

[12:50:24] Microphone: Yep, no worries.

[12:50:28] Microphone: Yep, and that's fair. And it sounds like you wanted to make a decision by before Christmas. Is that an unreasonable timeline?

[12:50:35] System audio (Tom Kelshaw): No, no, I think

[12:50:36] System audio (Tom Kelshaw): that's okay for us. I mean, I'll have to confer with the product team over media. That's Shippo and Lukasz, just to check. But yeah, we'd like to make a decision before Christmas.

[12:50:46] Microphone: And, and I guess when I ask that question, is this more around like, would it be unreasonable to assume we can get a contract in place by Christmas, or did you think about this as like, we want to wrap up the evaluation and pick a vendor by December 25th?

[12:51:01] System audio (Tom Kelshaw): It's a good question.

[12:51:07] System audio (Tom Kelshaw): Don't

[12:51:08] System audio (Tom Kelshaw): know.

[12:51:09] System audio (Tom Kelshaw): Uh, Someone made it worth our while, we might be able to move faster, but that's up to procurement because depending on the deal size, procurement either lead the discussions or just sign off on the actual pricing. It's just, it's based on their capacity. So let me get back to you.

[12:51:27] Microphone: Got it.

[12:51:27] System audio (Tom Kelshaw): I fully understand it would be nice for you to sign deals in Q4 2026, right?

[12:51:35] Microphone: Actually, it's more for you because you mentioned you have a Q1 initiative. That's why I'm asking these questions, right? I want to add a little urgency.

[12:51:39] System audio (Tom Kelshaw): Yeah,

[12:51:40] System audio (Tom Kelshaw): okay.

[12:51:42] System audio (Tom Kelshaw): Yeah, it's a develop— like, we're developing the V4. This would be part of our version 4. Version 3.2 that we're on now has, yeah, Azure Content Understanding plugged in. So it's like, yeah, we would do the implementation in Q1 next year.

[12:51:58] System audio (Tom Kelshaw): Updates, contract.

[12:52:00] Microphone: Mm-hmm.

[12:52:00] System audio (Tom Kelshaw): Might be cooler to get it signed this year. Might be cooler.

[12:52:05] System audio (Tom Kelshaw): Yeah, let me just check with my finance guy and I'll check with Matt.

[12:52:07] Microphone: Yeah, it sounds like the MSA has been reviewed, so we have that done and dusted.

[12:52:12] System audio (Tom Kelshaw): Yeah, you've got at least that part. They're happy with that.

[12:52:13] Microphone: All right, procurement process, which would of course— I probably entails— I know we have security, but basically back and forth negotiation unless I'm messing up.

[12:52:22] System audio (Tom Kelshaw): There's a little bit more. There's a thing called a vendor security assessment. You did a security questionnaire. It's a bit lighter grade, but at the end of the day, mate, you've got whatever SOC 2 and Avanta Trust Center or some shit. That's mostly enough. Yeah, look, let me get back to you. I'll speak to Matt, who's the product guy that owns the budgets for media, and I'll just see. I'll see if he wants to sign something.

[12:52:43] Microphone: Yep, let me know.

[12:52:53] System audio (Tom Kelshaw): Sooner rather than later.

[12:52:55] Microphone: Okay, sounds good. So from a technical standpoint, we just need ground truth and we'll connect with the Subhadeep's team. Anything I'm missing here, Ryan?

[12:53:08] System audio (Tom Kelshaw): All right, let me, let me chat to him.

[12:53:10] System audio (Tom Kelshaw): Just get them kind of happy with the, you know, they're going to do, they're going to use Reducto, they're going to use the interface, they're going to set this up, right? I just want to know that we're getting the best product at the best price, then I'm out.

[12:53:21] Microphone: Yep.

[12:53:22] Microphone: Got it. We gotta let these guys know.

[12:53:25] System audio (Tom Kelshaw): Yeah, they're the ones that we're gonna Implement, and I don't want them being force-fed my really good ideas. I want them to co-own the decision.

[12:53:31] Microphone: Yep.

[12:53:33] Microphone: Okay, cool. So let me reach out to them.

[12:53:37] Microphone: Get them enabled, show them what Reducto is capable of at the first pass that we took.

[12:53:44] Microphone: It looks very, very promising. So I'm very confident that I think you'll be very happy with the results in conjunction with the Subhadeep team.

[12:53:52] System audio (Tom Kelshaw): Yeah, yeah. So have basically, if you win Shubhadeep over, we're golden.

[12:53:57] Microphone: Okay, let's do that. Cool. Anything else, Ryan? No, no, no. Awesome. That's on mine. Thank you for the catch-up, Tom. Anything planned for the rest of the week or Thanksgiving?

[12:53:59] System audio (Tom Kelshaw): Cool.

[12:54:02] System audio (Tom Kelshaw): All

[12:54:03] System audio (Tom Kelshaw): right.

[12:54:07] System audio (Tom Kelshaw): Absolutely. That happens for Thanksgiving. It's going to be nice and cold, good wine drinking weather.

[12:54:13] Microphone: All right, all right. Well, it sounds like fun.

[12:54:15] System audio (Tom Kelshaw): Let the kids entertain themselves with the cousins and the friends, and then, yeah, just enjoy Long Island. All right, see you later, guys. Bye.

[12:54:18] Microphone: I hear you on all that.

[12:54:23] Microphone: All right, cool, man. We'll be in touch.

[12:54:28] Microphone: Did they hear that? That's all.

[12:54:29] Microphone: All right, it's gonna be a fucking
