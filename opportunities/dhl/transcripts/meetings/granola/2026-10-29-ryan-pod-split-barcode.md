# DHL barcode extraction and split strategy with Ryan

Provider: Granola. Source ID: `bae4162c-e701-423f-bef0-a132da6365c0`.

Meeting: October 29, 2026, 2:54:10 PM EDT (2026-10-29T18:54:10.954Z). Archived: 2026-10-29T20:35:11Z.

[User source](https://notes.granola.ai/t/bae4162c-e701-423f-bef0-a132da6365c0-008umkv4) · [Structured transcript](2026-10-29-ryan-pod-split-barcode.json).

Coverage: full available transcript, 24,492 characters, one page, `truncated=false`, no continuation. Source ends mid-sentence at 19:26; audio completeness unknown. Audio-source labels do not independently establish speaker identity; Ryan is named only where Granola named him. Recorder: Vinnie Vaswani. Internal discussion, not customer testimony or independently verified test results.

## Original transcript

[0:00] Microphone: Does this thing work? Is this like a thing here?

[0:07] Microphone: Hey Ryan, one sec, let me just put this in.

[0:13] Microphone: Study group line.

[0:17] System audio: You can get Lightsman put on someone else's headphones.

[0:19] Microphone: Yeah, hey, can you hear me?

[0:21] System audio: Yeah.

[0:22] Microphone: Uh, it's not even fucking working. Oh, this piece of shit. All right, um, all right, sorry guys, my AirPods aren't working. Oh, hold on. Yeah, never mind. One second.

[0:32] Microphone: Hello, bro, can you hear me?

[0:33] System audio (Ryan Clymer): I can hear you and it sounds like it's coming from your—

[0:36] Microphone: It's coming from my Mac. All right, anywho, nevertheless, uh, All right, let's just chat. DHL. Sorry, you're going to hear our convo, guys.

[0:39] System audio (Ryan Clymer): Yeah.

[0:48] Microphone: DHL, uh, you saw that email. If I'm here, I just want to make sure I'm getting this right, but they want to just take the barcode after every separator page. Is that it?

[1:00] System audio (Ryan Clymer): It, uh, yes. I mean, Or do you mean for extraction or using as a separator? I kind of read it as, as both in that they will have barcodes every— yeah.

[1:08] Microphone: Yeah, I read it as split and extract. I want to split the pages and then extract.

[1:11] System audio (Ryan Clymer): On the— but like different than from what Philippe initially said, it does sound like there is a barcode at every point that things need to be separated. Am I correct with that? Like, that's my read on it currently.

[1:21] Microphone: Yes.

[1:23] System audio (Ryan Clymer): Yeah. Yeah. And then they want to like they, the barcode itself, like that number.

[1:28] System audio (Ryan Clymer): Is what they want to match on.

[1:30] System audio (Ryan Clymer): Right.

[1:30] Microphone: Yeah, the requirement's even simpler. It's always the barcode on the first page after the separator.

[1:36] System audio (Ryan Clymer): Yeah. So if you

[1:36] Microphone: This seems trivial, and I'm really confused as how someone couldn't figure this out.

[1:42] System audio (Ryan Clymer): I don't know if it's trivial because there's scans and they're using stuff like UiPath that's very template-driven. And they also probably just initially did some bad discovery. Like Philippe is clearly learning about this on the fly, but I wouldn't

[1:54] Microphone: Yeah.

[1:58] System audio (Ryan Clymer): I wouldn't necessarily overstate the triviality of it. Like it's, it's still pretty iffy quality documents that come in a bunch of different formats. It's just, they do have barcodes, right? So the actual split job on our end is not super hard. Like if you look at the stats I sent you. We seem to have a good rate on that. What's a little more complex is going to be pulling out the barcode number because some of those barcode numbers are pretty heavily artifacted. But even if we run into issues there, there's likely a world where they can implement like a relatively trivial barcode decoder on their ends, like in their code. That will solve for any like gaps like any solution would have, right? Like think about that number that's above the barcode, like 2 of the 39 examples, it was essentially unreadable, right? It's probably unreadable for pretty much everyone. However, barcodes,

[2:05] Microphone: Okay.

[2:15] Microphone: Yeah, let me be the staff.

[2:46] Microphone: Do you have an example pulled up by any chance?

[2:48] System audio (Ryan Clymer): I don't have an example pulled up now, but I can get you one at some point. But, but like, look at the— just look at the files, right? Like there's a number above the barcode, right?

[2:49] Microphone: Okay.

[2:51] Microphone: Yeah, yeah, okay.

[2:55] Microphone: Let me look at the files quickly. Yeah.

[2:59] Microphone: Because I sell this to Ryan as that there is nothing we can't handle no matter what.

[3:05] Microphone: You will know that about me, man. I sell dreams, man. Buddy, I sell dreams.

[3:09] System audio (Ryan Clymer): Yeah, but like we can't— I mean, like, I don't have— we can handle it, right? Like, I don't think that's the issue. I also think we can handle it pretty cheaply, right? So like, I think it's a good fit is my short of it.

[3:21] Microphone: Yeah, I

[3:24] Microphone: Let me see, case zip files. Okay.

[3:28] Microphone: Which is parse 1 here. Let's see.

[3:31] Microphone: No, this is that other use case, the tables. That's easy shit.

[3:40] Microphone: Okay, here it is. Is this it? No. Which one was it, dude?

[3:43] System audio (Ryan Clymer): All right, just give me a second.

[3:45] Microphone: Oh, I got it, I got it. All right.

[3:46] System audio (Ryan Clymer): I'll just share my screen for the sake of us being on the same page. But like, this barcode number is 72111789, right?

[3:48] Microphone: Yeah, yeah, I got it.

[3:54] Microphone: Yeah, but I have one account. That's kind of tough. No, no, it's beautiful.

[3:57] System audio (Ryan Clymer): That's on.

[3:58] System audio (Ryan Clymer): That's on all of these pages, right?

[4:00] Microphone: Yep, after the separator. Yep.

[4:02] System audio (Ryan Clymer): If there's a separator, this is a different number. Some of these numbers aren't readable, right? This one.

[4:08] Microphone: That's readable. I could read that.

[4:10] System audio (Ryan Clymer): Great. Yeah, I'm glad you can, Vinnie, but like, good, good, good eyesight. But like, this might be one that we read, right? Like, Yeah, we did. But like, it's wrong.

[4:23] System audio (Ryan Clymer): What I'm trying to tell you is that even— yes.

[4:23] Microphone: Is it wrong? Oh, let me see. Is it wrong?

[4:27] System audio (Ryan Clymer): It's the last number here, 8.

[4:30] System audio (Ryan Clymer): It doesn't matter. My point is that it's going to be like this barcode is way easier to scan and decode even if this is an issue.

[4:38] Microphone: Oh, because barcode, the barcode has no— that— yeah, yeah, yeah. So just read the fucking barcode.

[4:39] System audio (Ryan Clymer): Like the accuracy.

[4:41] System audio (Ryan Clymer): This translates to this. This number is this.

[4:45] System audio (Ryan Clymer): Right.

[4:46] System audio (Ryan Clymer): Then we can give them, we can give them the barcode and they just read the barcode.

[4:49] Microphone: So why don't we just— why don't we do Advanced Chart Agent? I'll try it.

[4:53] System audio (Ryan Clymer): No, no, no, no, no, no, no.

[4:56] System audio (Ryan Clymer): That's a— that would be silly and over-expensive. Like, literally, we just give them the image of the barcode and they just run— like, there are barcode decoders all over the internet like that. Like, that costs nothing, essentially. Like, what they need is just this.

[5:07] Microphone: So they don't want the number, they just want the barcode.

[5:11] System audio (Ryan Clymer): The barcode is the number, like if you were to decode those 6.

[5:13] Microphone: No, no, I know that. I know that. I'm saying like, what is the output, the number or the barcode?

[5:18] Microphone: Oh.

[5:18] System audio (Ryan Clymer): The output is the number, but if the number is the barcode, you just give them the barcode, then they don't even have to run like an extract. You just get the barcodes.

[5:26] Microphone: Okay, uh, so can we parse the actual barcode, not the number?

[5:33] System audio (Ryan Clymer): No, no, not in a way that would work. We don't decode agenticly. That wouldn't— that's not a thing.

[5:39] System audio (Ryan Clymer): But we also don't have to, like, don't over-solution us. Like, we literally would just give them the barcode if that's an issue.

[5:45] Microphone: Okay, so what does that look like in like JSON format exactly?

[5:49] System audio (Ryan Clymer): It doesn't look like anything. We would just be giving them the bounding boxes of this image, and then we take what it is, and then we run a decoder separately.

[6:01] System audio (Ryan Clymer): Like, this isn't code, it's just an image at that point.

[6:03] Microphone: No, no, I understand, I understand.

[6:07] Microphone: Let me ask you this then.

[6:09] Microphone: If Is it fair then to assume that the reason existing solutions cannot give the barcode is because there's— the bounding box sucks?

[6:19] System audio (Ryan Clymer): It's not their problem. I think their problem is actually splitting these, doing it extremely cost-effectively.

[6:26] System audio (Ryan Clymer): And, you know, I like, again, this, Philippe's just learning this now. And I guess because a lot of solutions aren't even identifying the barcodes well, I don't know, like he's using UiPath. I don't think it's good at this. Like it's a template-driven solution. These are all different kinds of barcodes in different orders. Right. Like, I think you're understating the parse problem to an extent.

[6:45] Microphone: I'm understanding the parse problem. Okay.

[6:48] System audio (Ryan Clymer): Right. Because like, again, look at like the complexity of these. It's not just all the separator page. It's like these barcodes are varying sizes, forms, functions. Some are readable, some are not.

[7:00] System audio (Ryan Clymer): They're in different places, right? Like we are able to find these consistently and split them out consistently, right? And we do it cheaper.

[7:09] System audio (Ryan Clymer): Like, I don't think it has to be super over-engineered here.

[7:11] Microphone: Okay, uh, okay.

[7:12] System audio (Ryan Clymer): You know, like, like we went on, we went on, we went on price and we went on consistency of extraction. It's like what we do.

[7:18] Microphone: I understand. Okay, I guess maybe I was thinking that this is going to be hard. Like, yeah, I understand the complexity of this. I, I just am— I'm a little perplexed as to how something couldn't do this. That's, that's, I guess, the question.

[7:32] System audio (Ryan Clymer): Yeah, he already said things can do this. They just do it too expensively, right? Like, we're, we're going to win on price a good chunk of the time here. Like, I don't, I don't know if it has to be, again, made the most complex thing in the world. Like, we're going to be faster and cheaper.

[7:45] Microphone: It's always fun.

[7:52] Microphone: It's always on the first page of each document pack.

[7:52] System audio (Ryan Clymer): If you want to

[7:56] Microphone: Okay, wow.

[7:58] Microphone: Okay.

[8:04] System audio (Ryan Clymer): I think our— I mean, he's been speaking about price over and over again. Our, like, win theme should not understate price is all I'm saying.

[8:14] Microphone: Hold on one second. Did you read the thread with that lady Anatella?

[8:18] System audio (Ryan Clymer): I did and my agent did, but you can repeat it if you want.

[8:21] Microphone: Yeah, she said separate a multi-document PDF file and generate one PDF for each.

[8:27] Microphone: POD, proof of delivery. Split is done according to the separator page. Number of pages might change every time, so we don't have a fixed size. Once done, extract from the first page Of each document produced. The value reported in the barcode ID represents the unique— so they want the value.

[8:44] System audio (Ryan Clymer): I, yes, but again, the barcode is the value, like If it can't be.

[8:48] Microphone: Yeah, let me ask. I guess the confusion here is like, I give you the barcode, I give it to you.

[8:55] Microphone: Perfectly.

[8:56] Microphone: So the onus is on them to do something with the barcode.

[8:59] System audio (Ryan Clymer): Not necessarily. That's their decision. We can read 37 or 39 just fine.

[9:04] System audio (Ryan Clymer): 2 of them are— I don't know which 2 offhand here, but 2 of them we think are illegible or not reliably extracted currently.

[9:11] System audio (Ryan Clymer): So if you want a perfect hit rate, we can, for ones that we frame as unreadable, we give you the actual barcode and you decode them or decode them all.

[9:20] System audio (Ryan Clymer): You have a choice basically at the end of the day.

[9:21] Microphone: Yeah, now if we want, if we want to give them every single ID with very, very good accuracy, then deep extract would be a viable method, but

[9:23] System audio (Ryan Clymer): Either.

[9:32] System audio (Ryan Clymer): No, no, no, no, no, because some are just unreadable. I mean, again, sometimes these are not going to be readable, right?

[9:42] System audio (Ryan Clymer): These are scans. Like, there are going to be instances of failure. DeepExtract doesn't solve if something is readable or unreadable. I could argue the one that you said you could read, I would personally not judge as a Perfectly readable concept. Like, this 4 is basically just a big black box.

[9:58] Microphone: Right, okay. You and I know it's a 4 though.

[10:03] System audio (Ryan Clymer): I mean, do we? Could it be an 8 that someone has sloppy handwriting? I don't know. You know what does know? The barcode.

[10:09] Microphone: Okay, got it. Uh, okay, um, I just want to understand how to present this.

[10:17] System audio (Ryan Clymer): I can present it. I don't think it's a problem.

[10:18] Microphone: Then I mean like, so let's say we speak with Felice on Monday or Tuesday, what are we going to show them?

[10:25] System audio (Ryan Clymer): We're going to show that it did everything they asked for and that it did it cheaper.

[10:31] System audio (Ryan Clymer): We split it, we extracted 37 of 39, 2 are unreadable. The unreadable ones we can show you and present out, and you could even read them with a barcode decoder if you wanted to.

[10:32] Microphone: Okay.

[10:42] Microphone: Okay.

[10:42] System audio (Ryan Clymer): It's a simple story. And like, again, his biggest thing is we haven't been able to do this cheaply.

[10:47] Microphone: Okay, and we can give them the barcode, and the barcode— okay, uh, understood.

[10:58] Microphone: My confusion, Ryan, I'm so sorry if I'm asking you this again. I'm just— maybe I'm— keep in mind I was up from 2 to 5 AM with my kid, so bear with me here. What does the barcode look like after it's parsed and split?

[11:13] System audio (Ryan Clymer): It doesn't look like anything that would be valuable to you. We're giving the area of the barcode, a.k.a. they can Essentially, we are giving the physical visual representation of the barcode. That is what a barcode decoder would do. Like, you know how like you have the machines that you scan the thing? It does that, you know, it just does it algorithmically.

[11:19] Microphone: Like the bounding box of the barcode.

[11:26] Microphone: Yes.

[11:31] Microphone: Yeah, yeah.

[11:32] Microphone: So now, is there a possibility to show this like on a UI to make this more like digestible?

[11:39] System audio (Ryan Clymer): Sure, yeah, that's not an issue. To be honest, I think it's pretty easy to understand as is, but yeah, we can build a UI.

[11:47] Microphone: Yes, because you underestimate how one, stupid I am, and then how stupid some people we work with are.

[11:56] System audio (Ryan Clymer): My concern, Vinnie, is that you're Like if we immediately, like we could be presenting legitimately R1 Mini right now if we wanted to do the cheapest option. Like I am trying to retain some value of Split. Like if you look at my options, because we parse this so well, They could just do the regex style thing we were talking about on the last call and do it for significantly less expense, right? So like, I'm trying to like retain some air of mystique here that Split is necessary because like, I think that's better for our deal and we should be selling the thing that like We call Split, but All right, I got it.

[12:11] Microphone: Yeah.

[12:32] Microphone: Yeah, because Mini might be so cheap you could just do everything. Who gives a shit? It's like pennies on the dollar, pennies on the penny, if you will.

[12:40] System audio (Ryan Clymer): Right. I mean, I don't know. I didn't run it under many, but like, it's more that like, if you know, where these barcodes are, right? And you know that they are barcodes.

[12:49] System audio (Ryan Clymer): In theory, you could find the first one of a certain type via parse and then run an algorithm that just splits this kind of like he was describing. And again, we like parse it very well. So like I kind of feel that way. Yeah.

[12:57] Microphone: Okay, maybe I'm just overcomplicating this.

[13:03] Microphone: Okay, apologies, Brian. Uh, okay, this looks good. I like this. Um, and now these numbers are list per page, 2.5 cents.

[13:19] Microphone: 2.7 cents for split.

[13:24] Microphone: Parse— what is rules exactly?

[13:26] System audio (Ryan Clymer): Rules would be their business rules that are written on their server, right? So like they use, do they use Azure, right? Are we accurate there? Do we know?

[13:36] System audio (Ryan Clymer): Like it'd be like Azure Functions. So they So basically they'd be using like Azure Functions to run some regex that splits this on their own end, right?

[13:36] Microphone: I think, yeah, they're Azure. Most European companies are Azure.

[13:47] System audio (Ryan Clymer): Instead of us giving the page ranges for the split.

[13:51] System audio (Ryan Clymer): Because again, we parse it very well. Like if you can parse it well, they might be able to just run that regex that he talked about that they were doing with the OCR and just like fill it up.

[14:01] Microphone: Yeah, what is regex? I'm so sorry.

[14:02] System audio (Ryan Clymer): Regular expression. It's basically like a find this thing type of Algorithm. I can send you a link if you want to look into it.

[14:11] Microphone: What is regex? Regular is— oh, understood. Oh, replace to— oh, because this is like a just— okay, got it. This is a syntax.

[14:18] Microphone: Ah, fuck.

[14:19] Microphone: Yeah, oh, understood, understood. Okay, okay, got it, got it, got it, got it. So when you have the syntax, you can just say this is— okay, this is all making sense to me now. So this is why you want to sell the split, because you get 2.7 cents per page versus the parse. Okay, got it.

[14:33] System audio (Ryan Clymer): And we're still cheaper than what they're doing, right? Like, I think it's worth retaining and like, There's probably still values, but like, I think it's worth retaining our story and our pitch. Like, if we start pitching like, hey, actually do this thing other than the thing that is named after what you want to achieve, I think that's a little weird.

[14:35] Microphone: Yes.

[14:49] Microphone: So then thinking out loud here, right?

[14:56] Microphone: You do parse, split, post-extract.

[14:59] Microphone: Because you can extract the barcode, correct?

[15:00] System audio (Ryan Clymer): Correct.

[15:03] Microphone: If I'm not mistaken, if not everything

[15:05] System audio (Ryan Clymer): Although to be clear, I'm extracting the number on the barcode, which we were able to do successfully 37 of 39 times. 2 out of 39, it was considered unreadable. So extract produced a field in the JSON, like the property value was titled unreadable.

[15:14] Microphone: Yes.

[15:24] System audio (Ryan Clymer): Under those 2 circumstances, they can just use a barcode decoder or technically they could use that 39 out of 39 times and we just skip the extract step.

[15:34] System audio (Ryan Clymer): But 2 times we, as in Reducto extract, found that that value was not readable, at least at a high accuracy rate.

[15:42] Microphone: Yes. Okay, that's fine. That's cool. Great.

[15:46] Microphone: Now, if I'm not mistaken, if since not every document needs to be extracted and we know very clearly what needs to be extracted and where and when in this packet, they wouldn't, they would only pay for extract for those pages, correct?

[16:03] Microphone: That framework.

[16:05] System audio (Ryan Clymer): I think currently they pay for extract for all of the pages, but because like the I think extract runs against the entire document that we pass to it. So even if they pass the individual sections, like the cordoned-off sections, it still runs on all of those pages, right? Wouldn't just run on the first page of a 3-page document.

[16:27] Microphone: Okay.

[16:29] Microphone: So this, this list per page is 2 points. It's just parse and split, correct?

[16:34] System audio (Ryan Clymer): Yeah, what I, what I sent you on the first image was

[16:41] System audio (Ryan Clymer): So if you look at the options there, Split V3 is split and extract essentially. Split V2 is just split on its own.

[16:49] System audio (Ryan Clymer): And then there's a parse-only option where they run like regex essentially on this.

[16:54] Microphone: Wait, this is split and extract, the 2.7 cents?

[16:58] System audio (Ryan Clymer): Uh, that's what my agent was telling me.

[17:02] Microphone: Dude, that's great because if they have volumes, you could probably get it down even a little cheaper. That's fucking amazing.

[17:08] System audio (Ryan Clymer): Yeah, I mean, I'm not the pricing guy, so like, that's Probably on you to work out, but like, but like what I'm saying is our win scene should definitely be around like The, I don't know, the cheaper we are too, right? Because like, this is where now

[17:11] Microphone: Yeah, yeah, yeah. Oh, that's great.

[17:21] Microphone: Yeah, it is so cheap that it doesn't even matter.

[17:25] System audio (Ryan Clymer): Right. Like we, I asked directly on one of our earlier calls. Does it matter, like essentially if we parse every page, if we're significantly cheaper, right? And he said no, like if, like, that's fine. They're just trying to get, like their biggest thing seems to be based on the cost per page essentially.

[17:41] Microphone: Cost and accuracy. Yes, got it.

[17:44] System audio (Ryan Clymer): Yeah, like total cost.

[17:45] Microphone: All right.

[17:46] System audio (Ryan Clymer): Like, I think they're probably going to be looking like when you present this as a business case, probably cost per packet would probably be a good thing to angle around instead of cost per page, because they— Philippe at least seemed slightly hung up on the idea of per-page pricing. But I think if we like take a median of like average page size and present it to them as a business case around like cost per transaction or like, because we can do some like math and say like, this is what you can present back internally.

[18:10] Microphone: Yeah, yeah, for every 10, for every packet of 10 pages, here is the cost, right?

[18:16] System audio (Ryan Clymer): Yeah, it's a fixed cost. You're not running like token-based pricing on it, right? Like that's another like value prop for us in general is that we like, you give you a very fixed cost per page and you can Over a large enough set of documents like DHL would have, you can extrapolate that out to like your median, you know, document packet or proof of direct delivery. Right. And here's like what the cost per POD is.

[18:21] Microphone: Yeah.

[18:39] System audio (Ryan Clymer): And look at how much cheaper this is than competing solution like UiPath or whatever.

[18:44] Microphone: Okay, I understand. Okay, let me set up some time with him next week then, and then he can give us details. This is

[18:48] System audio (Ryan Clymer): Yeah.

[18:50] System audio (Ryan Clymer): And I can, and to be clear, I can build out a visual representation. I just like, I think we have like many angles here and pricing should definitely be one. And I think the results are good. Like, I feel like we should feel like we're in a pretty comfortable Position, provided we tell the pricing story correctly.

[18:53] Microphone: Yeah.

[19:06] Microphone: Okay, uh, thank you so much for that, and apologies again, my brain is at like 20% today. Sorry.

[19:11] System audio (Ryan Clymer): I, you're good, man. I actually finally slept well last night, so I'm feeling energetic.

[19:14] Microphone: I'm happy for you. I did not. So yes, thank you. Someone of us has sleep.

[19:23] System audio (Ryan Clymer): All right.

[19:23] Microphone: Appreciate it. Thank you, dude.

[19:24] System audio (Ryan Clymer): Yeah, no worries.

[19:26] Microphone: Also, like, you know that we're not the only people that think of
