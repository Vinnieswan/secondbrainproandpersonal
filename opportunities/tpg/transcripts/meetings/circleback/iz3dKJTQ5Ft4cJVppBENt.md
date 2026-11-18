# ZOOM VC : Reducto Demo || Reducto (Elliot Goldwater and Vinnie Vaswani) / TPG (Brian Goffman and Allon Katz)

Provider: Circleback · Event: 2026-07-16 · Provider retrieval: 2026-08-24T20:22:48.607Z · Separate archive: 2026-11-18T16:39:30.360353+00:00
Source: https://circleback.ai/meetings/iz3dKJTQ5Ft4cJVppBENt

Full available provider transcript returned in recovered capture; no further pagination metadata was returned. Original recording completeness is unverified.

## Full available transcript

[00:57] Elliot Goldwater: You about some of these Reducto circle backs out of here.
[01:03] Vinnie Vaswani: Uh they would need to do it. It's their zoom.
[01:05] Elliot Goldwater: Y'all it's just like s too much.
[01:11] Vinnie Vaswani: That is a bit obnoxious.
[01:28] Allon Katz: you?
[01:28] Elliot Goldwater: Not too bad. How are you doing?
[01:30] Allon Katz: I'm I'm doing okay. Freezing in my office though.
[01:33] Elliot Goldwater: It's
[01:34] Allon Katz: really cold. Yeah.
[01:37] Elliot Goldwater: It's uh I feel like we have the exact opposite issue in the new office, which is why we've got the uh the old school windows open here. So
[01:46] Allon Katz: got it. Yeah, our office for some reason my office is always freezing. I think the like the way the ductworks are designed or something. So
[01:55] Elliot Goldwater: what floor? What which floor are you on again?
[01:57] Allon Katz: I'm I'm on the 32nd floor.
[02:00] Elliot Goldwater: Okay.
[02:00] Allon Katz: And people like to mock me for wearing my jacket, but
[02:06] Elliot Goldwater: you know what
[02:07] Allon Katz: I'm too old to care.
[02:09] Elliot Goldwater: Yeah. gonna hate. So exactly. Uh good Joseph how you uh how things been.
[02:18] Allon Katz: Uh good. A little hectic with some travel. Sorry, I know that this was uh originally scheduled different time and then I I threw uh a fly in the ointment. So
[02:30] Elliot Goldwater: oh good. No, we uh totally understand these things happen and uh we're excited to chat. I think we got uh hopefully we can have a productive conversation today. Brian, how are we doing?
[02:40] Vinnie Vaswani: Yeah, well,
[02:43] Brian Goffman: thanks for asking. Good to see you
[02:45] Elliot Goldwater: guys. Um okay, cool. So maybe I can uh I know we've we've got 28 minutes. left here. I want to make good use of the time. Um maybe what I can do is just kind of kick us off and uh I'll do just a quick round of introductions on my side since Brian, I think this is the first time you've had the chance to meet Vinnie and Joseph. But um just so you know, Vinnie is an account executive on our team over here. Joseph is a solution engineer. Uh Alan and Brian, we've both had the chance to talk now. Um but uh I think we've had kind of two different conversations, very high level around what Reducto is, where we're at as a business. Um, and obviously, like conversation is focused in on a couple of use cases potentially. potentially. What we were hoping to accomplish in this call is um kind of doubling down on how we wrap the last conversation with Alan, which is actually like showing you all the a little bit about the product and talking through why is this different than some of the traditional OCR uh type tools that you know I know some of you you guys are familiar with and I'm sure are in use in some capacity in the businesses like Conservice  and potentially creative planning, et cetera. So um that's what we're aiming to accomplish on this call. That being said, is there anything else worth noting or any kind of questions you or topics you want to make sure that we talk? here a lot on Brian.
[04:23] Brian Goffman: I don't think so.
[04:25] Allon Katz: That was that was what I was hoping to just get a better sense of.
[04:29] Elliot Goldwater: Okay, cool.
[04:30] Brian Goffman: Yeah. I think the issue is going to be the differentiation and and then uh you know and then maybe once you get through the demo how you fit into the tech stack overall.
[04:40] Elliot Goldwater: Yeah. Yeah. Uh that'll be pretty straightforward. But um I'll turn it over to Vinnie and Joseph and again like we've we've set this up so that you'll get a look at the product through the lens of uh I like strong conservice use case as well as from a creative planning standpoint. So uh I'll let these guys take it away from here and then we'll go.
[05:01] Vinnie Vaswani: Yeah absolutely and I guess uh Elliot, would it be just uh better use of time just to go straight into the studio rather than go through like slides and whatnot?
[05:10] Elliot Goldwater: 100%. Yeah, let's get
[05:11] Vinnie Vaswani: right into
[05:11] Elliot Goldwater: the
[05:12] Vinnie Vaswani: great and pleasure to meet you, Brian. So let's kind of just dive deeper into this. Um so if we think about in the context of conservice, right, there are different and multiple different types of uh utility bills from all types of providers all across the country. Um and they all come in various formats and shapes and sizes with unique figures and numbers all around all throughout the entire document. Um and I think the one thing I want to highlight here is like we're looking at a dedicated dedicated pipeline for utility bills, right? Meaning like regardless of how the utility bill looks like, the intention here is not for your team to retool or reconfigure anything, but rather, you know, for any net new utility bill your this pipeline sees, it'll be able to accurately parse and extract the relevant data points. Um, so what we're looking at right now is uh Studio. Studio is a visual representation of our API endpoints that gives you the opportunity to test out the platform and understand exactly what is happening when those APIs get called. Um, so what we're looking at right now is parse. Parse is the foundation for all of our other endpoints to work successfully. Um And this is where I think our product, you know, outshines most OCR solutions today. So the first thing it does is we read documents as if a human would, right? Like, you know, when we're looking at a document or anybody on your team is looking at a utility bill, you can quickly infer that this is, you know, a text, here is a section header, here are figures, these are tables, you know. So what we're able to do is identify that A, this is a utility bill. B, take this and automatically deploy a layout model to then decompose this document like we would, right? Is this a figure? Is this text? Is this a a table and then from there each of that reach of those regions get orchestrated to a dedicated vision language model for that given region so that the semantic context and the data is um data is kept uh in high fidelity for any downstream applications that you have right and as you can see here we have tons of different um utility bills that vary in shape sizes and nuance right so for example you know here is a unique case that there's tables within tables if you will right and we're able to identify quickly that you know here are you know the charges as of you know may 2006 to you know know uh March 3rd, 31st, and understand like what are the costs associated, right? Keep the the data intact across the number of days bill, the term the therms bill, therms per day, etc. etc. Um, and I think I want to just highlight here is that like being able to keep the context and then be able to extract the data is only possible if you're able to understand the regions of the entire document. Um so before I dive into like extract, any thoughts, questions on your end, Brian?
[08:29] Brian Goffman: No, nope, this is clear. Thanks.
[08:31] Vinnie Vaswani: Okay, cool. So then typically, right, most of our customers want to remove all of the noise that gets. gets parsed from each document, right? And this is done through extract endpoint. Extract endpoint works through the use of schemas. Schemas can be built with, you know, an existing schema your team might have. And you know, you could upload that and copy and paste that into a JSON format. You can create one in natural language. Or if there is no schema rated for that given pipeline, our models will be able to quickly infer the relevant data points that that document might need to be extracted. And then over time you can make adjustments as needed. So we went from parsing the entire thing to then extracting data points that I think would be most relevant for a company like Conservice. So understanding. understanding the service type, is it a residential property? What do they pay year over year? Right? What is the generation charges for that month? Right? What's the cost? And then then you can automatically deploy this into any downstream application. So what we're seeing here is like a visual representation of that via UI. But of course, like we can deliver this via JSON. And this is where a lot of things I think miss the mark when you think about other existing solutions is that for every output that we give you, we give an associated confidence score, right? So in some cases, you know, many of our customers might say if there's like a 90% or greater confidence score, great, like let's just automatically approve that. that versus you know, if it goes less than 90%, let's have a human in the loop. I'm gonna stop here. Thoughts, questions on your end, Brian?
[10:11] Brian Goffman: No, this is uh great. Yeah. One of the things they do is they also look at things like signatures, you know, and maybe we'll get to that separately. But when they review a contract, did the person sign it? Is the signature valid? Um, and they also look at uh particular fields to see if they were completed according to certain con you know, master service agreement rules.
[10:37] Vinnie Vaswani: Like a checkbox, if you will.
[10:39] Brian Goffman: Well, like for example, you know, the master service agreement may say they can charge up to ten dollars per tenant,
[10:46] Vinnie Vaswani: but
[10:47] Brian Goffman: but then it gets filled it you know that box didn't get filled in in the contract for one reason so
[10:54] Vinnie Vaswani: yeah so and that's
[10:55] Brian Goffman: I realize that that's maybe downstream of the data extraction but the data extraction is highlighting the fact that it wasn't completed in the contract.
[11:03] Vinnie Vaswani: Yeah and that's something that's a common use case we see and in that case yes your schema would have that uh built and for whatever reason let's say someone didn't fill out that field it would come back null so then you your team would automatically know okay xyz you know client did not you know actually fill out the the form that as intended exactly
[11:25] Brian Goffman: so you're then you're not providing any kind of um logic around the data quality or criteria, you're just you're doing the extraction.
[11:35] Vinnie Vaswani: Exactly. Right. It could be a very messy handwritten note, right? Doesn't really matter. We're still able to pick up, you know, all of the data and extract the fields you need for you know your business to operate.
[11:46] Brian Goffman: Okay.
[11:46] Allon Katz: I just wanted to clarify one of the things you said. So there's a confidence interval you communicate for each element that you extract, and from the client can set the sensitivity threshold of what gets automatically accepted and what needs manual review. That's 98% or 92% or wherever.
[12:06] Vinnie Vaswani: Correct. And that's up to you, of course.
[12:08] Allon Katz: Okay.
[12:09] Vinnie Vaswani: Yes. Um, I'm curious, like uh today in consideration. Conservice, how are utility bills, you know, parsed and extracted as a manual or using an existing solution today?
[12:20] Allon Katz: There's there are a sequence of solutions um from uh uh really depending on on the source of the bill. Um and they go all the way from you know OCR to um BPO manual entry in certain cases and physical bills being scanned uh in addition to that, uh to being uh sourced through PDFs uh as well as EDI in some cases. So basically what they've tried to do is be cost effective in their solutions and and based on the efficacy, they they route. route, you know, the bills based on their historical accuracy.
[13:00] Vinnie Vaswani: Right. So it sounds like, you know, for maybe easier utility bills, for example, things that they've seen time and time and again, like they probably have a template for that. But maybe longer tail documents might need some manual intervention. Yeah. And I think
[13:13] Allon Katz: the long tail with the handwritten issues, or those those are where they really, you know, fall down today.
[13:19] Vinnie Vaswani: Yeah. And you know, companies of that size typically usually have a solution in place to handle maybe 80% of the documents. It's really the extra 20% that you know is where things start to break. And ironically, that's usually when um things start to get most expensive, right? Because you have to throw more bodies at the problem. Right. And then ultimately, right, you have to balance out do I, you know, start templatizing this for maybe an edge case, or do I continue to just start throwing more bodies at the problem and you know figure out how to manually extract this information? Um any other questions, Alan? Brian, by the way?
[13:57] Brian Goffman: No.
[13:58] Vinnie Vaswani: Okay. Um I
[13:59] Allon Katz: just I mean maybe maybe just in terms of putting together the schema for the long tail including like handwritten bills from some municipal provider. Like tell us a little bit about I I mean I get this Con Ed, it's very structured bill, like you know, highly repetitive. And so I I believe you can do that with a high degree of excellence. But
[14:22] Vinnie Vaswani: but like
[14:22] Allon Katz: where it gets messy, as we just talked about, um, you know, maybe you can talk about how you how you differentially achieve accuracy rates in in that environment versus some historical OCR tools can.
[14:37] Vinnie Vaswani: Yeah. Joseph, did you want to highlight some of the differences here?
[14:41] Joseph Hartono: So on the layout side, which is the parsing point, we specifically set out sections for our handwriting. And then on the OCR side, after we get the parsed outputs, we actually send each individual section into specialized models. So we have several VLM models working under the hood. So when it comes to handwriting or check boxes or like scan images, like when the fax machine. isn't pressed all the way down. We've seen millions or if not hundreds of millions of examples of those. So our models are really beefed up to understand and handle all the edge cases you might see.
[15:15] Vinnie Vaswani: Alan, would it be helpful for me to quickly show you like a handwritten example?
[15:19] Allon Katz: Sure. I mean, if you if you have a quick one.
[15:22] Brian Goffman: Yeah, go ahead.
[15:24] Vinnie Vaswani: Yeah, let me quickly
[15:26] Brian Goffman: say, I mean, I think the other thing that would be helpful to see is how do you let's say they because they're adding new, there's there's two complexities to this. First, they're constantly adding new residences, new buildings come online.
[15:41] Vinnie Vaswani: Yep.
[15:42] Brian Goffman: And that's when they do this setup process. And then they're also adding new utilities. So think of it like it like, and there's a lot of ins and outs going on all the time. There's rate updates, there's like tons of this data. And it's sometimes electronic, sometimes it's on the web and has to be crawled and aggregated. Sometimes it's in a contract form that has to be uploaded and dumped in a file. There's like all these inputs and outputs going on all the time. So that's that's what I would love to know because you know, like Alan said, once you get set up with PG and E, it's not that tough. But once, but we're talking about like adding more utility, small utilities, um, or the utility updates their bill format, um, or a building comes online from you know a small town in Texas and the contract's all scribbled. That's that those are the edge cases that could cause the most problems.
[16:33] Vinnie Vaswani: Yeah. Uh Joseph, did you want to quickly chat about that?
[16:37] Joseph Hartono: Yeah, absolutely. Like that's a common problem we've seen across industry. Um, but that's why our layout model is so strong. It's because no matter what type of format or template the input comes in as, our layout model will zero shot it, find the correct sections, and then send each section to specialized models. Um, so the problem you're talking about is very heard. We understand it's super huge. Um I hope this example would help you for feel more confident in our product.
[17:03] Vinnie Vaswani: Yeah, this is like a really poorly written handwritten medical note that I wrote. I can barely read my own handwriting. Nevertheless, like it's able to pick that up. It's not being extracted, but you know, the extractional. only works if the parse output is satisfactory. Um, and it was able to pick up that, you know, I should not I should rest and recover. Please do not withhold those medical benefits, Dr. Patel, right? Um, so handwritten notes are a very, very common use case, especially when we work with our insurance customers. A lot of those things do get written in hand um hand, especially with the chord forms, for example. Um, so I think this kind of illustrates the point that yes, we can do handwritten notes quite successfully. And to Joseph's point, right, when you have a schema built and you have a dedicated language model for handwritten notes, it will be able to infer and pick up like what data points need to be picked up, uh extracted from any handwritten note or any document for that matter. that's kind of why I led the conversation is like, you know, one pipeline for one document type, regardless of how that document looks.
[18:05] Brian Goffman: Yeah. Great. It's impressive. I can barely read.
[18:12] Vinnie Vaswani: I can't read my own handwriting.
[18:14] Allon Katz: You missed you miss your calling to be a doctor, Vinnie.
[18:20] Vinnie Vaswani: Yeah, I'm the only Indian guy that's not a doctor, right? I hear you, man. Um my parents would be really happy if I was. But
[18:28] Brian Goffman: um
[18:30] Vinnie Vaswani: But
[18:30] Brian Goffman: here you are. What a loser.
[18:32] Vinnie Vaswani: Exactly. All right. All vow sure. Thank you, Brian. Appreciate that. But um taking like the the technology right of document processing like we also are you know taking it two steps further right because ultimately right work is done in more often than not a manual fashion right so when we think about the context of like your you know creative planning for example um i created this workflow that you know will essentially take a corpus or set of documents split this you know you know mock client packet classify each document extract each of the values aggregate that file and I created you know a template that I think a client snapshot you know for one of the wealth managers want to see but what's unique here is that none of the schemas or anything was actually configured we were able to quickly identify all of the file types, right? Regardless of how they look, whether it's a 1040, right? Whether it's a trust agreement, a mutual mutual life insurance policy, a consolidated, you know, wealth management agreement, you know, capital partners, capital count, split that client packet and then give an output that says like there are missing documents, a K1 insurance, right? But this is really interesting here is that you're able to go back and cite everything about what happened and after all those documents got reconciled and look at exactly total payments, where did that come from? Oh, wait, it came from the 1040 document that they submitted, what's addressed gross income, rate. And even when you think about, like, for example, like a trust agreement, like who is the beneficiary? Who is ultimately right the owner of this particular policy? Right. Who is the primary beneficiary? And then this is unique because when you think about how clients get onboarded, and I'm assuming it takes several hours to actually onboard one, this can be done automatically. And then I have built this workflow to then actually take that template that I created, create a client snapshot. So imagine I'm a wealth manager at Creative Planning. I have a full snapshot based. on all the documents that could submitted within minutes, able to pull this report out for me and understand like, all right, here are the flags, right? Life life policy primary beneficiary does not align with the trust-based estate plan. Here are the missing documents, here's a policy loan, et cetera, et cetera. And this is where I think the business is ultimately going to be going towards, right? Taking the document processing intelligence that we've built and having customers like yourself build workflows around that. Um, so I'll stop here. Any thoughts, questions on your part?
[21:22] Allon Katz: This is so this this goes beyond what I understood because you're now you're taking a rules based, uh you're not just extracting the information. presented, but you've created a rules base to say this is the information we should have as an example. Some elements are missing. You've mapped them against that criteria. Um so your your um capabilities go beyond just just what I said understood pri prior to the conversation.
[21:52] Elliot Goldwater: Yeah, well, and I think it's like it's a kind of a testament to how quickly we're moving here. Like, you know, Reducto in full transparency, like last time we chatted. Like we this was this is a business that was built around kind of four critical atomic API endpoints. Uh in the last several months, we've built out this interface that is exactly that. It's designed to be able to allow folks to reason and determine uh based off those. Um Uh we're this is in the hands of several, it's still early, like it's in the hands of several design partners right now. We've got a pipeline building around it, but um it's and it's still early, but wanted to give you a glimpse given that I do think and in credit to Vinnie and Joseph here, like I think it really kind of aligns around that creative planning use case and theoretically could speed up a lot of what they're thinking, like how they're going about their day to day. So
[22:40] Brian Goffman: well it also applies at places like GNA partners. We have other companies that are providing
[22:44] Elliot Goldwater: that's true
[22:45] Brian Goffman: across our business services. I don't know, alone you know more about Trein you know, like anywhere we're sort of collecting a lot of information manually, there's various processes, a lot of it's done by hand. I mean, we were just at a company yesterday where people are literally eyeballing comparing data believable. So
[23:06] Elliot Goldwater: the genesis for this product was a large brokerage asset manager that has literally two PO boxes in the middle of the country where documents are sent. And then documents are analyzed, distributed, and sent in various directions and by done by hundreds of human beings, if not thousands. And it's like, how can we bring all of that reasoning into this tool right here? Because we have like with it, you know, with the ingestion layer that we have, like it's all there. So
[23:36] Brian Goffman: I mean, the tough thing that we it's one thing to identify, you know, this box wasn't filled out. or this
[23:41] Elliot Goldwater: right.
[23:42] Brian Goffman: But it's another just to like compare what the well it's system of record says and what the document says. There's various systems, and a lot of this is being done. There's sometimes they have a tool that extracts the data and then puts it in a table and somebody looks at it.
[23:59] Vinnie Vaswani: Right. Or
[24:00] Brian Goffman: it'll flag this is not the same as that, extracting from two different systems. And so a person then makes a judgment of like, well, this is the right one, and then they'll adapt. So it's really partially like pulling data from multiple systems that causes the disconnect on the data. The the it looks like what you're doing is saying this field wasn't completed or this is an empty
[24:23] Vinnie Vaswani: correct.
[24:25] Brian Goffman: Or or this this is um, you know, o over the maximum or whatever. It's a rules based
[24:30] Vinnie Vaswani: Yeah, exactly. Like, you know,
[24:32] Brian Goffman: okay
[24:32] Vinnie Vaswani: like just most recently I was working with um a large, you know, tax consultancy, if you will. And yes, like I created this using tax logic and it was able to spit out a rudimentary, you know, uh tax return very quickly based on just some mock documents. But nevertheless, yes, it's all rules based logic. Because as I can give you extracted data, I can parse documents, but then you know, that's just visibility at the end of the book day. It's like, what do you do with that visibility? We need to have actions taken, and this is where you know workflows come in.
[25:04] Brian Goffman: Well, what I'm saying is it's a surprise me. in my last few months of experience now. How many people are sitting between as a system checker?
[25:17] Vinnie Vaswani: Yes, exactly.
[25:18] Brian Goffman: They're extracting data from multiple systems and just basically the in their brain, they're comparing things one versus another and making a decision which one is the right one, which piece of data.
[25:29] Vinnie Vaswani: Yep.
[25:30] Brian Goffman: So if you guys that's I realize that's a little beyond where you are now, but that's that would be the thing that would help us as a next step. Now you start to bump into some other people in that case. You start to bump into Snowflake and Microsoft and you know some big vendors when you start getting into the like data beyond the extraction layer, but it's got value.
[25:52] Allon Katz: Back to Brian's first question about how you integrate in tech stack. And in this use case that you just characterized, um creative plan, I'm using creative planning as the example. They want to write this information to their systems. Yeah. So where where is the data residing? And are you doing read only or are you writing to client systems or it's only residing in your layer and then they are kind of dependent on you, you know, for this information when they need to access it.
[26:25] Joseph Hartono: So at the end of the workflow, you can add on a webhook and that can write back into whatever system you create. And it'll just be a post So it's however however you want to set up on the webhook side.
[26:40] Allon Katz: One thing we didn't talk about on the Conservice use case, which um your creative planning use case seemed to illustrate more is Conservice has an issue where sometimes they get duplicate bills from a utility provider, which causes a lot of downstream defects. It seems like would you the example you gave me made me led led me to believe you might be able to recognize that this is this is a duplicate of something that's already been captured and and therefore to flag it? Or am I taking things seriously? Yeah,
[27:11] Vinnie Vaswani: we can do that. No, that's absolutely something we could do because I'd suspect each bill. bill has like um invoice number for example right
[27:19] Allon Katz: yeah
[27:19] Vinnie Vaswani: so if there's duplicates right you can easily flag that you know invoice one two three four five it was submitted twice like ignore one and then or if you want to flag it to a human it can go down to a workflow and say if this is true have someone look at this if not don't auto approve for example
[27:41] Allon Katz: very cool
[27:42] Brian Goffman: yeah we're one other so just to put it on the radar I mean I'm working with we we acquired an accounting firm it's a regional southeastern based accounting firm called uh Smith and Howard and they use several commercial tools Um there's basically audit, tax, and wealth management in their business. Um and the it tax is probably the most resistant to change. Audit is the most open to it, and it's also more amenable to automation. So, but there's a lot of document ingestion in both areas, and wealth management is just like you were highlighting. So I think we're gonna be building a number of tools there. Um, and so I I I think we'll it's a little early to get you involved, but it's but even if the de you know the demo could get people's brains going um around some
[28:39] Elliot Goldwater: yeah. So I mean that. I I think the transparently like the goal of this call was to like build confidence within your all's eyes that like you know we can do what we purport to do. And I think um I'm curious, like what where where's your head at or where your head's at? Like, do you think that there's the opportunity to potentially like tee up some conversations with many of the folks that we
[29:02] Brian Goffman: so yeah, I mean, like I still don't know, and I don't expect you guys to show us, but like I still would we probably need one our teams to go and say, okay, well, here's where Reducto provides, here's what these other like how does it compare to the various options they could use because they're doing this work already at they may not be doing it at the So then it becomes a question of of how good is the data extraction, how good is the quality, what do you provide off the shelf that they would otherwise build? That I just I don't have that depth of knowledge yet. And
[29:34] Elliot Goldwater: yeah,
[29:35] Brian Goffman: because they are already doing some of these things, you know, in some form already.
[29:39] Elliot Goldwater: My my what I would suspect, Brian, is that a business like Conservice has, you know, they've probably, I would imagine someone within their engineering org already has uh an eval set that they are constantly running, not constantly, but like regularly running to better understand like accuracy, speed, all the various different components that we're they're typically benchmarking against. And that's essentially like a core component of our sales process. Like we will just just simply we ask people to they've got a corpus of documents that is representative of their utility bills and we simply enter into an eval against in-house solutions, third party competitors, you name it. But like that's actually like it's actually quite straightforward. I mean, because you can just you can run the sample documents against it. And you know, we work with them, we work with the product to help fine-tune it and everything like that. But um that's typically how it happens. So
[30:35] Brian Goffman: okay. All right. Well we'll we'll huddle and like I said, we have a few ideas on it on what where we can places we can introduce you. But uh let us let us get some feedback first.
[30:47] Allon Katz: I just uh I know we're at time and I have to jump but like roughly what is the cycle time in your your little wealth management example from the ingesting of the attachments to that output.
[31:01] Vinnie Vaswani: Yeah, it it took a few minutes and set and I have it set up where if I add any more documents, it'll automatically pull it every 30 minutes.
[31:09] Allon Katz: Got it. Okay. Now this is really helpful. Um yeah, let Brian and I talk and figure out where where we can try to create a conversation.
[31:22] Vinnie Vaswani: Absolutely. I hope today's conversation is productive. Yeah, thanks for
[31:24] Allon Katz: the demos. Very helpful. Thank you guys. Thank
[31:27] Vinnie Vaswani: you guys. Really appreciate it.
[31:28] Allon Katz: Good to see you guys.
[31:29] Vinnie Vaswani: Bye.
[31:29] Allon Katz: Bye. See
[31:29] Vinnie Vaswani: you guys.
[31:30] Allon Katz: Likewise.

## Provider meeting notes

#### Overview
* Reducto demoed parse, extract, and workflows to TPG's Brian Goffman and Allon Katz, focused on two portfolio company use cases: Conservice (utility bill processing) and Creative Planning (wealth management onboarding)
* Brian's understanding of Reducto's scope expanded significantly after the workflows demo — he came in expecting pure data extraction and left seeing rules-based document intelligence
* No firm next steps locked — Brian and Allon agreed to huddle internally and identify where they can make introductions; Brian wants portfolio company teams to run a competitive eval before going further
* Workflows feature is still early and in design partner hands, but Elliot and Vinnie walked through it given its relevance to the Creative Planning use case

#### Call goals and agenda
* Elliot framed the goal as building confidence that Reducto can do what it claims, and showing the product through the lens of Conservice and Creative Planning specifically
* Brian added that differentiation from existing tools and how Reducto fits into the broader tech stack were his main questions going in

#### Parse demo — utility bills
* Vinnie walked through Reducto's parse endpoint using a set of utility bills from providers including Con Edison and PG&E, showing how the layout model decomposes each document into regions (text, tables, figures) before routing each to a specialized vision language model
* The key point: one pipeline handles any utility bill format without reconfiguration — novel or edge-case bills don't require retooling

#### Extract demo — schemas and confidence scores
* Extract works by applying a schema to parsed output — schemas can be uploaded as JSON, built in natural language, or auto-inferred by the model
* Every extracted field comes with a confidence score, and clients set their own threshold for auto-approval vs. human review (e.g. auto-approve above **90%**, flag below)
* Fields that aren't filled in a document come back null, which is how Reducto surfaces incomplete contracts or forms — it's extraction only, not downstream logic

#### Conservice current state
* Conservice currently routes bills across a sequence of solutions — OCR, BPO manual entry, physical bill scanning, PDF ingestion, and EDI — based on historical accuracy and cost
* The long tail (handwritten bills, novel municipal formats) is where their current stack breaks down and requires manual intervention, which gets expensive

#### Handling messy and novel docs
* Joseph explained that the layout model zero-shots any new format — it finds the correct sections regardless of template and routes each to specialized models, including dedicated handling for handwriting, checkboxes, and degraded scans
* Vinnie demoed a handwritten medical note and the parse output captured it accurately, illustrating the point for insurance-style use cases
* Brian raised two specific edge cases for Conservice: new buildings coming online with unfamiliar utility providers, and existing utilities updating their bill formats — Joseph confirmed the layout model handles both without reconfiguration

#### Workflows demo — Creative Planning onboarding
* Vinnie demoed a workflow built for a wealth management client onboarding scenario: a client packet (1040, 1099, capital account statement, life insurance policy, trust agreement) gets split, classified, extracted, aggregated, and run through completeness checks before populating a client financial snapshot
* The output flagged missing documents (no Schedule K-1 despite Schedule E income on the 1040, no Harborview account statement), a beneficiary misalignment (life policy beneficiary doesn't align with trust-based estate plan), and a **$250,000** unfunded capital commitment against a **$12,342** bank balance
* Cycle time from document ingestion to snapshot output was a few minutes, with auto-refresh every **30** minutes when new docs are added
* Allon noted this went beyond what he understood Reducto to do — he came in thinking pure extraction, not rules-based document intelligence

#### Rules-based logic and data reconciliation
* Brian raised a broader pattern he's seeing across portfolio companies: people sitting between systems, manually comparing extracted data from multiple sources and deciding which is correct
* Vinnie confirmed workflows are rules-based — logic can be built to flag mismatches, missing fields, or out-of-range values, but Reducto isn't doing cross-system reconciliation today
* Brian acknowledged that going further into cross-system data comparison starts to overlap with vendors like Snowflake and Microsoft

#### Tech stack integration
* At the end of a workflow, a webhook can write results back to any client system via a POST request — Reducto doesn't hold the data captive
* Allon asked whether Reducto is read-only or writes to client systems — Joseph confirmed it writes via webhook, however the client configures it

#### Duplicate bill detection
* Allon raised Conservice's duplicate bill problem — the same bill sometimes gets submitted twice, causing downstream defects
* Vinnie confirmed Reducto can flag duplicates by matching on invoice number and either auto-rejecting or routing to a human review step in the workflow

#### Smith & Howard as a potential use case
* Brian flagged Smith & Howard, a southeastern accounting firm TPG recently acquired, as a future opportunity — audit is the most open to automation, tax the most resistant, and wealth management mirrors the Creative Planning use case
* Brian said it's too early to bring Reducto in but suggested the demo could get their teams thinking

#### Competitive eval and next steps
* Elliot explained Reducto's standard sales process: the client provides a representative corpus of documents and Reducto runs an eval against in-house solutions and third-party competitors on accuracy and speed
* Brian and Allon agreed to huddle and identify where they can create introductions, but want to get internal feedback first before committing to anything
