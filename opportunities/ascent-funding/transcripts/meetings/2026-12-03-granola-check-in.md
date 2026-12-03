# Ascent Funding check-in — December 3, 2026

Provider: Granola. [Source](https://notes.granola.ai/d/not_432h3julf337ou). Scheduled 4:30 p.m. ET. Retrieved December 3, 2026 at about 22:36 UTC, transcript version 4:37fbc6691c9beb445e0a1f1fa5bc675f. Both source pages were read. Machine speaker labels may be wrong. Coverage: call audio through the participants’ goodbyes, approximately 4:30:56–4:55:50 ET; unrelated post-call room audio and unverified billing-address guesses omitted. Quotes about accuracy and policy are conversation, not verified metrics or contractual terms.

[16:30:56] Microphone: Hello.

[16:30:59] Microphone: Can you guys hear me?

[16:31:01] System audio (Josh Rosenblum): Yep,

[16:31:02] System audio (Josh Rosenblum): I can hear you, Vinnie. What's up?

[16:31:04] Microphone: Hey, how you guys doing? Apologies for the mess behind me.

[16:31:09] System audio (Chris Boynton): It

[16:31:09] System audio (Chris Boynton): makes you look like You know, educated. You got books, you know, you're very studious.

[16:31:16] Microphone: Yeah, there's a lot of children's books behind me.

[16:31:20] System audio: Yeah.

[16:31:22] Microphone: Hello, how are you?

[16:31:27] System audio (Ysidro Huerta): Good afternoon,

[16:31:28] System audio (Ysidro Huerta): gentlemen.

[16:31:28] Microphone: Yeah, uh, is it Yaseedra? Am I pronouncing that right?

[16:31:32] System audio (Ysidro Huerta): Uh, yeah, you can call me Sid.

[16:31:33] Microphone: Sid. Okay, Sid. How you doing, Sid? Good. Hey, Garrett, how are you?

[16:31:35] System audio (Ysidro Huerta): Good.

[16:31:41] System audio (Chris Boynton): So, um, Sid leads our operations team in terms of the loan processors. So he is the one that is going to be leveraging what we put in place and kind of Reworking how we do things with the team and with IT. So I asked them to start joining us now that we're kind of up and running and we've got you some samples and we're here to talk. If Josh, Vinnie, if you guys want to introduce yourself real quick.

[16:32:07] Microphone: Yeah, absolutely. Pleasure to meet you, Sid. I'm on the go-to-market side. I've been working with Garrett and Chris and yeah, excited to engage further and see how we can get you guys to a point where you're automating a lot of the loan underwriting at Ascent.

[16:32:22] System audio (Josh Rosenblum): Cool. My

[16:32:23] System audio (Josh Rosenblum): name is Josh. Nice to meet you. I am one of our solutions engineers here, so I support customers. Presales, post-sales, all the way through technical go-live, ensuring that you're getting the most out of Reducto for your use case. So yeah, pleasure to meet you.

[16:32:42] System audio (Josh Rosenblum): Thank you.

[16:32:43] System audio (Ysidro Huerta): Thank you. Likewise. Pleasure to meet you both.

[16:32:45] Microphone: Awesome. So yeah, Chris, I know you sent over some files. We took a lot of the files, most of them, not quite all, but most of them, created some of these pipelines with extracted fields. Let's start. We created the schemas with some of the fields that you had mentioned in a previous email that you would like, and then there were some like W-2s and pay stubs that we inferred on what some of the values you might need given the business you guys are in. Um, so I think the intention today is to kind of just showcase like some of the pipelines and results. As you can see, we're able to extract the values, and the idea is that like Right now that we have all these files, we've created these schemas, and now Sid's involved, which is great. I'd love to get you guys just essentially like the configs we've created, have you run them on your own, right? Because you have access to the APIs. And if any tweaks need to be made, great, we can do that very quickly. And if not, then we are pretty much at the finish line, right? And then you can start running as many docs as you need. Um, but ultimately, you know, how does this compare to the ground truths? But Chris, Garrett, Sid, anything specific you wanted to chat about today?

[16:33:59] System audio (Chris Boynton): You're on

[16:34:00] System audio (Chris Boynton): mute.

[16:34:03] System audio (Garrett Galley): I had to find the

[16:34:04] System audio (Garrett Galley): right button. I have one update. You guys had sent the bill directly to my account. It's now been sent over to our accounting team, so I don't know if I can update, get it to you. I think Holly's going to reach out and see if we can update the email address to our accounting team. They're the ones that will take invoices and make the money thing happen.

[16:34:25] Microphone: Okay.

[16:34:27] Microphone: Yeah, if you want to send the email, their email in the chat, that'd be great. I'm assuming it's like what, [unverified billing address omitted]?

[16:34:35] System audio (Garrett Galley): Something like that. And I will, I'll get a back response out. I'll grab it.

[16:34:36] Microphone: Yeah.

[16:34:40] Microphone: Okay, yeah, thank you for that update.

[16:34:41] System audio (Garrett Galley): I think

[16:34:41] System audio (Chris Boynton): it's

[16:34:42] System audio (Garrett Galley): [unverified billing address omitted].

[16:34:45] System audio (Josh Rosenblum): That should

[16:34:46] System audio (Garrett Galley): be paid shortly. It's just, uh, I got a little bit delayed, so, um, mostly

[16:34:43] Microphone: Uh, cool.

[16:34:51] Microphone: All good. I, I don't— I trust your ability to pay. I know where you guys are at. No worries.

[16:34:55] System audio (Garrett Galley): Awesome. Okay, fantastic.

[16:34:59] Microphone: Um, Chris, but anything specific you wanted to chat about today?

[16:35:03] System audio (Josh Rosenblum): I was going to bring that up

[16:35:04] System audio (Chris Boynton): at the end and make a joke that Garrett wants it in my budget, even though you're an AI company.

[16:35:09] Microphone: Yeah.

[16:35:12] Microphone: Sid, anything specific? I know you've been pulled into this project.

[16:35:19] Microphone: I'm assuming Chris and Garrett has filled you in on some of the work we've done up until this point.

[16:35:23] System audio (Ysidro Huerta): Chris filled

[16:35:23] System audio (Ysidro Huerta): me in a little bit here. I still kind of want a little bit of time to play around with it, see what the capabilities are and what we've done so far. Unfortunately, I've been out sick for the last week or so, so I haven't had a chance to really play too much with it, but I definitely will give feedback as soon as I'm able to.

[16:35:37] Microphone: Okay, cool.

[16:35:39] Microphone: So Josh, your thoughts, would it make sense to just kind of just review some of these pipelines and just showcase like the diversity of documents and the values we made? Okay, got it. Did you want to quickly share your screen?

[16:35:43] System audio (Josh Rosenblum): Yep.

[16:35:48] System audio (Ysidro Huerta): Yeah, I think

[16:35:49] System audio (Josh Rosenblum): that's right.

[16:35:50] System audio (Josh Rosenblum): 100%. I'd love to. But I was hoping you guys would go over as well. So

[16:35:54] System audio (Garrett Galley): once the building was all the way, just run through kind of where we're at and how with the, the, what we sent you, how, how you guys felt it went.

[16:36:01] Microphone: How you guys Yeah.

[16:36:04] System audio (Garrett Galley): Yeah, totally.

[16:36:05] System audio (Josh Rosenblum): So I can go ahead and share my screen. I'll say, you know, when, when you sent over the docs, you had said that the values that were most important to pull out from the transcripts Uh, Were, I believe, the like credit hours, major, GPA, and school. So we're pulling those out. I think getting what will be really helpful for us Is just for both for transcripts and for other documents like the, the, like pay stubs and the You know, W-2s, etc., like just getting a clearer sense of the specific data that you want out of those because we can Get whatever data out of them that exists on the documents, right? But it's just a matter of defining the schema and then optimizing the schema so that we're getting the right values every single time. And we can expose tooling to you guys to make that optimization process as simple as possible. So, and say, is it correct that you'll be like the main person

[16:37:13] Microphone: Main first.

[16:37:15] Microphone: Getting.

[16:37:15] System audio (Josh Rosenblum): Getting kind of like hands-on with these schemas, using our endpoints, kind of configuring the pipelines? I would imagine

[16:37:24] System audio (Ysidro Huerta): so, yes.

[16:37:24] System audio (Ysidro Huerta): Okay, great. So I'll share my screen and, and I

[16:37:27] System audio (Josh Rosenblum): can kind of walk you through

[16:37:29] System audio (Ysidro Huerta): the, the platform

[16:37:30] System audio (Josh Rosenblum): and like how things are set up and then just give you kind of an orientation to what we have so far.

[16:37:36] System audio (Josh Rosenblum): Um, so can jump right in here. Um, if I

[16:37:39] System audio (Josh Rosenblum Unverified): change tabs— oh, let me, uh, sorry, let me reshare

[16:37:44] System audio (Josh Rosenblum): because I want to share my whole screen and not just one tab. So, uh, yeah, there we go.

[16:37:52] System audio (Josh Rosenblum): All

[16:37:52] System audio (Josh Rosenblum Unverified): right, can you see this?

[16:37:55] Microphone: Yes.

[16:37:56] System audio (Josh Rosenblum Unverified): Yes. Great.

[16:37:58] System audio (Josh Rosenblum): Okay,

[16:37:58] System audio (Josh Rosenblum Unverified): so what you're looking at here, and I think this view is probably familiar to, to some of you, is, is Reducto Studio. So you can think of this as like our sandbox environment. It's a visual representation

[16:38:15] System audio (Josh Rosenblum): of our API endpoints. And so what we're able to do is just use this as kind of a testing ground to test out different configurations for, in this case, our parse endpoint and our extract endpoint. So I've uploaded those documents, like all of the transcripts that you had sent over in here to just get some visuals on what they look like and how our endpoints play with those documents.

[16:38:38] System audio (Josh Rosenblum): And so first things first is I've configured a pipeline here that runs these documents first through our parse endpoint, which basically does the job of converting the raw document from just like PDF into Markdown. And so you can see what the JSON response from the API would be here on the right and you can see the bounding boxes that our parse endpoint is creating here on the left.

[16:39:11] System audio (Josh Rosenblum): Any questions about this so far? So like all of the content in the document is displayed here in the Markdown, and then you can also have it in a more formatted way over here to kind of check.

[16:39:23] System audio (Josh Rosenblum): The quality of the outputs visually.

[16:39:28] System audio (Josh Rosenblum): Very cool.

[16:39:30] System audio (Garrett Galley): OK, so this is just

[16:39:32] System audio (Josh Rosenblum): the parse endpoint. I, uh, And so then parse always runs under the hood when you're running extract, because we first— the first step is to convert the PDF into a Markdown. And the config here is super simple for parse. I'm just running it through our R1 model, which is like our flagship model.

[16:39:53] System audio (Josh Rosenblum): And this runs by default when you run extract. So in practice, you could just make a call directly to our extract endpoint, and that would handle— I would like abstract the work of parsing for you guys. So no need to worry about that really.

[16:40:07] System audio (Josh Rosenblum): Flipping over to the extract side of things, this is where we're going from having a long Markdown of the full document into having specific fields that you want. And so for in the case of transcripts, that's going to be like the school, the major, the GPA, etc. And so what I've done here is defined a schema which basically defines the fields that I want to extract. Every schema has really 2 components, and you can think of them as key-value pairs. So it's going to have the, the fields that you want to extract along with descriptions of what those fields are so that the model knows how to find them or knows what it's looking for within that Markdown representation of the PDF.

[16:40:57] System audio (Josh Rosenblum): And so yeah, you can see we've got all these field descriptions in here.

[16:41:03] System audio (Josh Rosenblum): And so you would just— again, this is just a JSON here that you'd pass to our extract endpoint, and what it returns is the filled-in schema. So we're pulling that this student was a University of Northern Colorado student.

[16:41:27] System audio (Josh Rosenblum): Graduate level.

[16:41:29] System audio (Josh Rosenblum): Majoring in mathematics.

[16:41:31] System audio (Josh Rosenblum): And then along with the cumulative GPA, etc. And so this schema, I anticipate, might be like more than what you might need to feed into your loan engine.

[16:41:49] System audio (Josh Rosenblum): And so this is phenomenal

[16:41:50] System audio (Garrett Galley): though.

[16:41:51] System audio (Garrett Galley): Great. Okay. Happy to hear

[16:41:53] System audio (Josh Rosenblum): that.

[16:41:54] System audio (Garrett Galley): Yeah, this is good. Yeah. And so you can see we've got the bounding boxes so you can

[16:41:59] System audio (Josh Rosenblum): confirm where all the information is coming from. I can pause here if you have any, any questions or comments.

[16:42:06] System audio (Josh Rosenblum): I had one clarifying question.

[16:42:08] System audio (Garrett Galley): So the parse always gets called out, parse takes a PDF and makes it a Markdown, the extract then takes the Markdown equivalent.

[16:42:19] System audio (Garrett Galley): And gives you them back.

[16:42:21] System audio (Garrett Galley): JSON, structured JSON object of the outputs that are found.

[16:42:25] System audio (Garrett Galley): That's right.

[16:42:26] System audio (Garrett Galley): Okay, that's why

[16:42:27] System audio (Josh Rosenblum): I wanted to make sure I'd

[16:42:28] System audio (Garrett Galley): ran through that one more time because I think I'd been through before, but I want to make sure I understood the workflow there.

[16:42:34] System audio (Garrett Galley): Yeah, that's exactly right.

[16:42:38] Microphone: And Josh, you want to just show me just like another transcript? Like just, just Illustrating like there's like no training required.

[16:42:38] System audio (Josh Rosenblum): Any other questions? Yep.

[16:42:41] System audio (Josh Rosenblum): Yeah, of course.

[16:42:43] System audio (Josh Rosenblum): Let's flip over to like Here's one from— yep, so this is the exact same parse and extract configuration. This time though, we're getting the, you know, University of Virginia. The like school shows up in a completely different spot. The major shows up in a completely different spot. The formatting is totally different, but yet we're still able to find all of this information within the PDF. And so, you know, we can look at another example. This time we've got, you know, the university, completely different structure again, University of Southern Florida. And so here we're still pulling off the credit hours.

[16:43:20] System audio (Josh Rosenblum): Overall GPA, etc. So I think that this will solve a lot of those extraction problems that you initially came to us with. I mean, that's the goal. What happens if

[16:43:31] System audio (Chris Boynton): someone has multiple majors? Let's say like, yeah. I'm not sure. Like, I honestly haven't looked at it. Did we submit a file where we had multiple majors? I am not sure if we did. I think there was an example

[16:43:45] System audio (Garrett Galley): in

[16:43:45] System audio (Josh Rosenblum): there where we had

[16:43:46] System audio (Ysidro Huerta): not necessarily multiple majors where somebody changed majors throughout their schooling. So there may be multiple majors listed on the transcript. Does that take the most credit hours? Current major, or will it just take the first one it sees? We can do it a bunch of different

[16:44:02] System audio (Josh Rosenblum): ways. So if you want to grab the most— I mean, is there a way that you would like it extracted?

[16:43:41] Microphone: Yeah, there's

[16:44:09] System audio (Josh Rosenblum): Whatever their most

[16:44:11] System audio (Ysidro Huerta): current major is, we

[16:44:12] System audio (Josh Rosenblum): want their most recent major. Like, yeah, so basically, so if like someone applied

[16:44:17] System audio (Chris Boynton): as an English— was an English major the first 2 years and then became an engineering major, our calculation would be different in terms of like what we expect them to make and how much we'd be willing to lend them.

[16:44:29] System audio (Chris Boynton): Yeah, totally makes sense. So the way that

[16:44:32] System audio (Josh Rosenblum): you would define that is— so here you can see— is this big enough, by the way? I can make this a little bit bigger. So you made the major an array so you could— Exactly.

[16:44:42] System audio (Josh Rosenblum): So if there were multiple majors, it would pull all of them.

[16:44:46] System audio (Josh Rosenblum): But we could make it.

[16:44:51] System audio (Josh Rosenblum): I just don't know

[16:44:52] System audio (Josh Rosenblum): which

[16:44:52] System audio (Josh Rosenblum): element— would it be the first element

[16:44:55] System audio (Garrett Galley): or the last element?

[16:44:57] System audio (Garrett Galley): Yeah, so actually, I mean, that's a good question. I'm not sure either

[16:45:01] System audio (Josh Rosenblum): at the moment, but what we could do

[16:45:03] System audio (Garrett Galley): is And Garrett, to answer that question, that would depend

[16:45:06] System audio (Ysidro Huerta): on how the transcript is formatted, right? Because schools format them differently. Sometimes they put the most current one at top, sometimes they're at the bottom. So it's really, yeah, it's getting the machine to determine. That we need to like pull the dates

[16:45:19] System audio (Garrett Galley): because a lot of times there's a date right around that same area as the— Yeah, there would be like a term date or something

[16:45:27] System audio (Ysidro Huerta): somewhere in the area.

[16:45:26] Microphone: Right.

[16:45:28] Microphone: So it sounds like another field that we want to extract then is like dates and like the respective major of when that student was actually— yeah, got it. Makes sense.

[16:45:28] System audio (Ysidro Huerta): Yeah.

[16:45:35] System audio (Garrett Galley): It

[16:45:36] System audio (Garrett Galley): occurs.

[16:45:37] System audio (Garrett Galley): Yeah, so we could, we could change

[16:45:41] System audio (Josh Rosenblum): this.

[16:45:38] Microphone: We can do that.

[16:45:42] System audio (Josh Rosenblum): In this config, we could change this array.

[16:45:45] System audio (Josh Rosenblum): To have, so we have the major.

[16:45:48] System audio (Josh Rosenblum): And then we could also add a date.

[16:45:52] System audio (Josh Rosenblum): Here that will accompany the major. So if there is a date associated with it, we can make that explicit.

[16:45:58] System audio (Josh Rosenblum): Within the, within the schema. So like, for example, Here we have, I guess, admitted to undergraduate degree program, and we see the date here from, you know, January 12th to May 7th for this particular

[16:46:16] System audio (Garrett Galley): major.

[16:46:17] System audio (Garrett Galley): And so

[16:46:18] System audio (Josh Rosenblum): we would be able to pull off that date, those dates.

[16:46:23] System audio (Josh Rosenblum): And add it to the major array here so that you could know definitively which is the most recent one.

[16:46:32] System audio (Josh Rosenblum): Yeah, that would

[16:46:33] System audio (Ysidro Huerta): be great.

[16:46:34] System audio (Ysidro Huerta): And just echoing what Garrett's been saying here, I'm loving what I see so far. Awesome. So, so again, just kind

[16:46:41] System audio (Josh Rosenblum): of echoing what I said at the beginning, I think what's going to be really helpful is I can— so I can share I guess I think that probably the most, the fastest way to iterate on this is to Maybe 2 ways.

[16:47:00] System audio (Josh Rosenblum): One

[16:47:00] System audio (Josh Rosenblum): is I could send over this schema along with the results for these PDFs, and you can take a look at

[16:47:08] System audio (Garrett Galley): them and then basically

[16:47:10] System audio (Josh Rosenblum): change Give some feedback to me or just make changes directly to the schema to adapt it to your needs. So, you know, adding an item within this major array for Uh, date.

[16:47:25] System audio (Josh Rosenblum): For the date

[16:47:26] System audio (Garrett Galley): or changing

[16:47:27] System audio (Josh Rosenblum): how

[16:47:28] System audio (Garrett Galley): we're pulling off the GPA

[16:47:30] System audio (Josh Rosenblum): or something along those lines.

[16:47:33] System audio (Garrett Galley): Quick question, if we do change the schema, I'm looking at the interface and I think the run button.

[16:47:42] System audio (Garrett Galley): Would potentially rerun on this one. Does that schema, do we do that on every file or is there, is this where we need to potentially do some APIs where we update the schema and then, you know, do a parse again on everything and then like, talk me through that process of what that looks like. Yeah, so typically our customers— so what you're

[16:48:04] System audio (Josh Rosenblum): looking at here is Studio, which is just like our testing environment. So Generally, when customers are actually in production, they will call our APIs directly in code and use the schema here. So like you could copy this schema into a JSON like that you store locally and then, um, And then send that configuration to our API, right? Into the extract.

[16:48:32] System audio (Josh Rosenblum): Exactly right.

[16:48:34] System audio (Josh Rosenblum): Exactly.

[16:48:36] System audio (Josh Rosenblum): So,

[16:48:36] System audio (Garrett Galley): but that would, that would mean then we would do, we would change that configuration and then we would go through and do the extract again on all the files as if we wanted to go and, you know, get the date filled. So We do it on a sample. Okay, perfect. That makes, that makes a lot of sense.

[16:48:47] Microphone: Right.

[16:48:53] System audio (Garrett Galley): Yep. So I think the best

[16:48:55] System audio (Josh Rosenblum): way to get this schema, because we have schemas now, I've built out schemas for the transcripts. We have them for the bank statements. So you can see here, same exact kind of idea where we have the start and end date for the, for the statement.

[16:49:15] System audio (Josh Rosenblum): Along with the beginning balance, ending balance, etc., some of these other fields. We can structure this however you'd like, add more fields, strip away fields. This is just a starting point. And so I think what we would

[16:49:31] System audio (Garrett Galley): want to do is for you

[16:49:33] System audio (Josh Rosenblum): guys to specify what information we need to pull off of each of these documents so that we can then build exactly the right schema for your use case. And then what we can do is once we have that schema, so like once we have the structure of like the fields that we want to pull off, And how we want those relative to one another. So like, for example, if we want to add dates underneath major here, As an item within the array, we

[16:50:04] System audio (Garrett Galley): can then do

[16:50:05] System audio (Josh Rosenblum): optimization on the schema to boost accuracy. So I anticipate accuracy for

[16:50:11] System audio (Garrett Galley): these is already in the,

[16:50:13] System audio (Josh Rosenblum): in the like low to mid 90s, but I think that we can get that particularly for these document types, I think we can easily get that into the high 90s, if not 100%, through optimization.

[16:50:26] System audio (Josh Rosenblum): And so we have a schema

[16:50:29] System audio (Garrett Galley): optimizer.

[16:50:30] System audio (Garrett Galley): Yep. I think I just heard something that you guys think currently with what you've ran through with the transcripts that you're in the high 90s on, on the accuracy.

[16:50:40] System audio (Garrett Galley): That exceeds my like 60% that I know, the 20% I was hoping for. That's awesome to hear. Well, I mean, I, yeah, we're trying to get you guys up to like well into the 90%

[16:50:54] System audio (Josh Rosenblum): range. Um, I've been working, I've been working with some other customers who have some really complex Account payable processing use cases. So like processing invoices and credit memos and all this stuff. And we've gotten them well into the 90% automation rate on those.

[16:51:16] System audio (Josh Rosenblum): document processing tasks. So I think for these documents, which are relatively, relative, like relatively on the simple side for some of the things we see, like no handwriting generally, like, oh yeah.

[16:51:31] System audio (Garrett Galley): Fairly reasonable scans, although

[16:51:34] System audio (Josh Rosenblum): I'm sure you get some gnarly stuff in there sometimes, I think will be very high in the accuracy here.

[16:51:40] Microphone: But so

[16:51:41] System audio (Josh Rosenblum): But so just to ensure that we're getting you the utmost accuracy, once we've aligned on the schema shape, we can then do schema optimization via our optimizing MCP in order to boost that accuracy further.

[16:51:57] System audio (Josh Rosenblum): Okay.

[16:51:59] System audio (Josh Rosenblum): Yeah,

[16:51:59] System audio (Garrett Galley): fantastic. So is there any question? Go ahead. Yeah, can we get You guys have done the legwork initially for the schema. Is we— can we get like a CSV and maybe we've already got this of the outputs that are currently captured and take a look at that? Yeah, would you like that? So by default,

[16:52:22] System audio (Josh Rosenblum): we output the results as JSON. Is that okay? Oh, that'd be fine too. Yeah, if you just gave it to us in the JSON

[16:52:30] System audio (Garrett Galley): that way. It will be what's coming back from the API and we can then take it from there, do some manipulation on it. So yeah, that makes sense. Okay, so I guess

[16:52:41] System audio (Josh Rosenblum): my action items for after this call are to send you the configs. For the extract endpoint for all of these different document types along with the outputs.

[16:52:51] System audio (Josh Rosenblum): And then what would be great is for you guys to take a look at those configs and to send over your revised configuration for, for the schema that you want to, to use for extraction. How you would like that structured. And

[16:53:10] System audio (Garrett Galley): really, if you just provide

[16:53:12] System audio (Josh Rosenblum): the fields that you need for each document, I can also help with configuring this EMR. So that it works as well as possible with our

[16:53:20] System audio (Garrett Galley): endpoints.

[16:53:16] Microphone: Yeah.

[16:53:19] Microphone: And we'll send you the schemas that we created for the W-9— sorry, the W-2s and the pay stubs. A lot of inferences were there, but I think it's in a good place given loan underwriting is kind of extracting just some basic fields.

[16:53:35] System audio: Right. Yeah.

[16:53:37] System audio (Garrett Galley): Yeah, so here's like

[16:53:39] System audio (Josh Rosenblum): for an ID.

[16:53:38] Microphone: Yeah, the IDs are my favorite because there was— I saw a bunch of various formats. Some people take it on couches sideways. It was really interesting.

[16:53:46] System audio (Josh Rosenblum): We, um, we sent you

[16:53:48] System audio (Garrett Galley): some documents that failed.

[16:53:51] System audio (Garrett Galley): Our

[16:53:52] System audio (Ysidro Huerta): processes.

[16:53:53] System audio (Chris Boynton): So it'll be interesting to— you did? All right. Well, we're looking forward to seeing these initial results. We want to see the results.

[16:53:52] Microphone: No, we picked them up. We did a really good job there.

[16:54:04] System audio (Chris Boynton): Yeah, this is all Greek to me, so hopefully Garrett understood it. Um, and yes, and in terms of accessing the site, do we— does Garrett have like a login and all that stuff? Okay. I clearly don't.

[16:54:21] System audio (Chris Boynton): And then, so we'll go through this, Sid. We'll see that you, Ryan, and I and the team will go through the results and then think about, as we've been talking about our future state, if we need like year-to-date income or other things to kind

[16:54:36] System audio (Ysidro Huerta): of supplement what we're trying to automate.

[16:54:21] Microphone: Yeah.

[16:54:35] Microphone: Yeah.

[16:54:37] Microphone: And since like we are kind of running the eval after this agreement's signed, we could send you just some best practices on like how to run an evaluation to ensure like the accuracy is meeting your thresholds. So yeah, we can send that over to you, Sid. Yeah.

[16:54:53] System audio (Josh Rosenblum): Awesome. I did get

[16:54:55] System audio (Josh Rosenblum): one

[16:54:55] System audio (Josh Rosenblum): other question in our review for InfoSec.


[16:55:00] System audio (Garrett Galley): The question came up of how long you guys retain the data, and I couldn't remember off the top of my head. I may have like 200 vendors I work with throughout the year, and so keeping track of all those details that I

[16:54:57] Microphone: Please.

[16:55:13] Microphone: Fair enough.

[16:55:14] Microphone: I think it's 24 hours, right, Josh? Correct me if I'm wrong, or 12 hours?

[16:55:18] System audio (Garrett Galley): That's right, it's 24 hours. Either

[16:55:20] System audio (Garrett Galley): one is

[16:55:21] System audio (Josh Rosenblum): better than what we quoted, so.

[16:55:21] Microphone: Okay, great.

[16:55:23] System audio (Josh Rosenblum): That was

[16:55:24] System audio (Chris Boynton): so bad.

[16:55:26] System audio (Chris Boynton): Thank you.

[16:55:27] System audio (Chris Boynton): Appreciate that.

[16:55:28] Microphone: Awesome.

[16:55:29] System audio (Chris Boynton): I will make

[16:55:30] System audio (Garrett Galley): note of that. Thank you. Okay, so how you guys will get us all that stuff kind of this week,

[16:55:35] System audio (Chris Boynton): and then hopefully next week we can review, and then we'll, we'll get back to you as soon as possible.

[16:55:37] Microphone: Yep.

[16:55:39] Microphone: Yes, perfect.

[16:55:40] System audio (Chris Boynton): Great.

[16:55:42] System audio (Chris Boynton): Awesome. And we'll get the bill

[16:55:44] System audio (Josh Rosenblum): paid. So appreciate

[16:55:45] System audio (Chris Boynton): you guys' time.

[16:55:44] Microphone: Awesome. Thank you guys.

[16:55:46] System audio (Chris Boynton): I

[16:55:46] System audio (Garrett Galley): appreciate it. Nice meeting you guys.

[16:55:49] System audio (Chris Boynton): Nice to meet

[16:55:50] System audio (Josh Rosenblum): you

[16:55:50] System audio (Garrett Galley): soon. Okay, bye-bye.
