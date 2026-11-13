# DHL<>Reducto Technical Discussion — November 13, 2026

Provider: Granola. Source ID: G-DHL-20261113-TECHNICAL.

Meeting: November 13, 2026, 8:00 AM America/New_York.

Source: [Granola meeting](https://notes.granola.ai/d/0a8c46aa-ca9a-49a8-aff6-b21ff7c61418). Retrieved: 2026-11-13T13:49:51.864Z.

Coverage: all 50,248 characters across two contiguous pages (offsets 0 and 27,284), pagination exhausted; last speech at 47:57. This is the full available text, not an audio/video verification. Original speaker and audio-source labels are preserved; source timestamps are not reordered. Forty-one screen attachments were listed but not inspected. Earlier live excerpts are historical partial renderings of this same event.

SHA-256 of exact returned transcript text: 2f9b1e1c805d2f8a99bfc599a7ea862e2f84f149d231d94fec5a24c31c13b988.

## Full available source text

[0:00] System audio: Recording in progress.

[1:06] System audio (Ryan Clymer): Hey, man.

[1:09] Microphone: Uh, one second.

[1:12] Microphone: Hey, what's up, man? How you doing?

[1:15] System audio (Ryan Clymer): Good. How

[1:16] System audio (Ryan Clymer): are you?

[1:17] Microphone: I'm doing well. Good morning.

[1:19] System audio (Ryan Clymer): Good

[1:20] System audio (Ryan Clymer): morning.

[1:44] System audio (Ryan Clymer): You live in

[1:44] System audio (Ryan Clymer): Jersey City, right, Vinny?

[1:46] Microphone: I do, yes.

[1:48] System audio (Ryan Clymer): What

[1:48] System audio (Ryan Clymer): part?

[1:49] Microphone: Uh, Grove Street.

[1:53] System audio (Ryan Clymer): I'll just

[1:54] System audio (Ryan Clymer): look at that on my map.

[1:54] Microphone: It's like downtown Jersey City. Just put in Grove Street PATH station. I live 2 blocks away from there.

[1:59] System audio (Ryan Clymer): Oh,

[1:59] System audio (Ryan Clymer): nice.

[2:01] System audio (Ryan Clymer): There's like 2 main sections, right? There's one Journal Square, and then I guess the one you're on.

[2:05] Microphone: Yeah, Jones Square is another stop that's not as nice, to be honest with you.

[2:11] Microphone: It's, uh, really good Indian food. It's like Indian Square. There's not, there's not much like aesthetic, right?

[2:18] System audio (Ryan Clymer): Yeah.

[2:20] Microphone: It's just a, just building.

[2:24] Microphone: Here we got nice neighborhoods. We got like, you know, like brownstones, little cute charming little streets, fall foliage, a lot of nice— you should come by. It's really nice out here.

[2:34] System audio (Ryan Clymer): Oh,

[2:35] System audio (Ryan Clymer): that's not too bad.

[2:37] System audio (Ryan Clymer): Hey, Alexandra.

[2:41] System audio (Ryan Clymer): Hey, Ryan. Hi,

[2:42] System audio (Ryan Clymer): Vinny.

[2:43] Microphone: Hey, good morning— good afternoon, I should say. How is everything?

[2:43] System audio: How are you doing? Oh, good, except from, uh,

[2:47] Microphone: Actually, wait, if you're in Brazil, is— what is it, uh, 10 o'clock, 9 o'clock right now?

[2:52] System audio: Uh, 10 o'clock.

[2:53] Microphone: 10 o'clock. All right, good morning.

[2:56] System audio: Good morning.

[2:59] System audio: And yeah, the Aside from the Outlook issue, yeah, all good.

[3:06] Microphone: Oh yes, yes, you guys were impacted as well.

[3:09] System audio: Mm-hmm.

[3:09] Microphone: Is it working now?

[3:11] System audio: Uh, kind of, uh, some accounts, some bot accounts are okay now, but, uh, yep, it's still unstable.

[3:20] Microphone: All right.

[3:20] System audio (Ryan Clymer): Crazy.

[3:21] Microphone: Hey, Philippe, good afternoon.

[3:25] System audio (Ryan Clymer): Hello, hello.

[3:27] System audio: Good afternoon, uh, good morning.

[3:29] System audio (Ryan Clymer): Good afternoon. Actually, I'm the only one in

[3:35] System audio (Ryan Clymer): CT, right? So good morning.

[3:39] System audio (Ryan Clymer): Good day. Good

[3:41] System audio (Filipe Franco): day. Very troublesome day.

[3:34] Microphone: Yes.

[3:37] Microphone: Good day, sir.

[3:43] Microphone: Yes, did you, uh, have to stop working in the middle of the day because no one could email you?

[3:51] System audio (Filipe Franco): That's the list of the problems, right? So I think it's really about the operations that we're having the challenges, right?

[4:02] Microphone: All right, well, I'm glad everything is, uh, sorted.

[4:05] Microphone: Uh, other than that, um, what I had in mind for an agenda, it sounded like, Philippe, you wanted to discuss like technicals, I guess essentially what's under the hood, uh, for lack of a better description.

[4:19] Microphone: And then I also wanted to chat about like your thoughts about success criteria and what we're measuring, but anything else, Philippe, you wanted to chat about while we're here today?

[4:28] System audio (Filipe Franco): No, not

[4:29] System audio (Filipe Franco): exactly. I think it's really about understanding better. So the whole development process of the extraction, I think unfortunately I could not join that first meeting with Ryan. And Alexandre, so kind of to put into perspective, yeah, so, and then try to understand, okay, so how we can evaluate it ourselves, right? So because there is, Once it's onboarded as a tool, right? So this is actually important that we would be able to manage it ourselves, right? So, and then in order to manage ourselves also, I just wanted to do that. And I want to have the view from all the different perspectives of how we can best explore the product. Yeah, so because there are too many

[4:36] Microphone: Yeah.

[5:18] System audio (Filipe Franco): subproducts around it, even though I'm focusing on the POC and we will focus only on these 2 cases for the POC. So how we are achieving that success. I don't want it to be a black box, right? So it works, but how exactly, right? So that will help me to establish then the success criteria because then it's more like, okay, I need to make the success criteria based on other existing tools and then the functionalities that are already defined, right? So on use case, yes. But on the technical capability, the success criteria will be pretty much on the technical capability for me. So this is what I have in mind.

[6:07] Microphone: Got it. So just to recap what you said, it's like you under— you want to understand or have the op— you want to understand how if you're able to, let's say, set up pipelines on your own Um, and how this compares with existing solutions, because ultimately that's what the business is going to ask. Like, we have all these solutions, why not just use them?

[6:27] System audio (Filipe Franco): Yeah.

[6:27] Microphone: Okay.

[6:28] System audio (Filipe Franco): Pretty much.

[6:29] Microphone: All right, understood. And is— would you say ease of use is something important to the business in your technical criteria?

[6:39] System audio (Filipe Franco): Yes.

[6:40] Microphone: Okay.

[6:42] Microphone: Understood. All right.

[6:45] Microphone: Okay.

[6:46] Microphone: Is right. Any thoughts on your end?

[6:48] System audio (Ryan Clymer): No,

[6:48] System audio (Ryan Clymer): let's just dive in and I can kind of cover how the configuration looks, Philippe. We can drill into I put together like a bit of a slide deck, which maybe we can skip mostly over if you're not interested on how we're kind of differentiated in the market, like what makes us unique, right? But we can cover maybe the like how this is owned and maintained piece first and then jump back into the how we're differentiated, or do you have a preference there?

[6:50] Microphone: Yeah.

[7:16] System audio (Ryan Clymer): No, go

[7:17] System audio (Filipe Franco): straight to the technical part and then if we can explain pretty much also the process, right? So, okay, yeah, how this is then gets consumed, right? So how this is consumed via API, if I understood, it's all via API, then the phases of the extraction itself. Yeah, so if I try to compare with the traditional extraction process, right, so you classify, then you extract, then you verify.

[7:52] System audio (Filipe Franco): Yeah, and then you, um, if you need to verify, then how you're making that verification as a separate step, and then how you kind of get the outcome. And one of the important measures for me as well is how we can, um, how we can individualize those phases with full traceability as well. Because one of the challenges, for instance, we use also ABBYY, right? But We had a lot of processes that we used the concept of hot folder where then it's waiting, the file is waiting on a hot folder, right? So, and then the file is fetched from there, then it gets processed all right, but when the file is getting fetched from the hot folder, it creates a batch ID, but it does not allow me to have a filter parameter that correlates to that specific file anymore. So it's kind of, I throw that into the engine, if everything goes fine, yeah, fine. Otherwise, Good luck on trying to find what happened.

[9:11] System audio (Filipe Franco): Yeah,

[9:11] System audio (Ryan Clymer): yeah, yeah, no, makes sense.

[9:14] System audio (Ryan Clymer): I need to

[9:15] System audio (Filipe Franco): understand, okay, so how we kind of can have visibility over the process in each part and how in the case of exceptions I can recover from that specific stage so that I don't have to reprocess anything so that I don't waste resources that I had previously done. Understood.

[9:45] System audio (Ryan Clymer): Yeah, just starting from the foundation, and I won't spend a lot of time on this, but it might be worth calling out that one of the things Reducto does different is from a parse layer, we have a unified model that we own in-house. It's one of the ways that we differentiate on both speed, accuracy, as well as cost, right? Because we bring in the OCR layer and the VLM layer into one unified model, right, before we even get an output here. So again, structurally, it's a little bit different maybe than your typical, like, OCR layout rules, then you do the extraction, right? We try and unify that into one single step here. If you look at my screen now, I'm showing Reducto Studio. For background, if you haven't gotten in here and played with this yet, Filipe, it's essentially like our configuration studio. This is typically for like backend administrators to set up a pipeline. When I say pipeline, it's using our core primitives, aka like the core steps you would build into a document processing pipeline on your end, essentially, right? Part of your code you'd call.

[10:51] System audio (Ryan Clymer): a pipeline and it run through each of these steps, you can set up as one unified concept that you just call that pipeline ID. You can also call these individually, but this gives a nicer, you know, way to own and maintain these as one singular concept. Parse should largely just work, right? If you go into Reducto today into your Studio account and you just upload some documents, right, the default settings should just work because it's just creating structure, right? Some of our customers just use this for RAG type applications, they really just want the structure, aka the bounding boxes. They want tables, they want key values, they want text, and they want it to work across a wide array of documents, right? English, Spanish, sideways in this case, upside down we try and generalize how we've post-trained our models where they can take in any variety of documents regardless of if they're a SKU, they have handwriting, right? Obviously tables have a lot of complexity. We put a lot of effort in making sure that these tables, right, this one sideways, it still has empty spaces in its array. That way when it's consumed downstream for something like split or extract, right, we have the right information up front and we have it in a very cost-effective manner, right? There are options here. I don't think for your use cases we've explored you will need to use any of these. However, it might be worth calling out that we did release a product called R1 Mini recently. I don't think it would be good for this use case because you have enough complexity around how these documents look and feel. I think you want a higher degree of accuracy and it's still not very expensive but we do have customers who process a lot of slightly less high-value documents. At like an extremely high volume and they want something that's closer to just OCR pricing, R1 Mini is just like exceedingly cheap, basically on par with a typical OCR provider. But provides like the actual layout results as well, right? So depending on the simplicity of the documents, it might be a good option in some circumstances. But for the moment, I think our base settings would be A good starting point for just getting— and again, you can see some of the, like, the JSON output here. You could click into this, see the bounding boxes, right? But this is the foundation and the first step in this pipeline.

[13:03] System audio (Filipe Franco): Proportionally, just a quick question. So proportionally, this is in comparison to R1. So R1 Mini is Half of the price or 1/10 of the price? Yeah, it's like

[13:16] System audio (Ryan Clymer): logarithmically cheaper, so it's 1/10 of the price. Again, R1 is still not particularly expensive, right?

[13:24] System audio (Filipe Franco): But it's our entry point to try and take

[13:27] System audio (Ryan Clymer): over essentially like OCR processing as well. Like, as you can imagine, there's a lot of like folks out there who process in the like hundreds of millions of just documents, but they really need to do it at like extreme scale. That's our approach to try and go down that route or for very cost-sensitive style of use cases.

[13:47] System audio (Ryan Clymer): Okay,

[13:47] System audio (Filipe Franco): and then one more question, right? So we are at the configuration, right? So, but then you are parsing.

[13:57] System audio (Filipe Franco): No matter what, you're just simply parsing in this phase, right? So it's not that it's, you're training anything, you're just parsing. Right. So there's no training associated with that. It's just how R1 is reading the document and then saying, this is a table, this is a signature, this is a text, this is a barcode. Pretty much

[14:19] System audio (Ryan Clymer): that, right? Correct. Yes. And just when you say training, just so I can understand, you mean we're not training our models, right, on any of your data, right? Or are you thinking about training as in updating like the process on your end?

[14:32] System audio (Ryan Clymer): No, more

[14:33] System audio (Filipe Franco): like traditional extraction models, right? So that you need to provide multiple documents so that then it knows how to extract the data.

[14:42] System audio (Ryan Clymer): Yeah, yeah, no training from that perspective. I'll get into the actual extraction, right, which is going to run on top of this output, but there is no training here. It just works, right? Okay, okay, good.

[14:54] System audio (Filipe Franco): And again, you feel free if you want to, to try that

[14:56] System audio (Ryan Clymer): on your own. I have a bunch of your documents floating around in here from different runs I did, but you could literally upload something into Studio, click run, and you'll be able to see how like fast that is and how it works kind of immediately.

[15:09] System audio (Ryan Clymer): Okay, okay,

[15:11] System audio (Filipe Franco): very good. All right, next

[15:13] System audio (Ryan Clymer): we got split. Split is obviously critical to your proof of delivery use case. Not an overly complex Process here, right? And this isn't exactly the same as like template-based structure you would see in something maybe like some of UiPath tools or Appy, right? It's more of like a BLM-centric or LLM-adjacent style of prompting to extract or separate, in this case, concepts.

[15:42] System audio (Ryan Clymer): If you look at what I did here, and this is all accessible via MCP, if you prefer not to like handwrite into our configuration tool, right, you can use your favorite agent. If you use Codex internally or Claude Code, you know, feel free to interact via those. But you're going to have usually a system prompt. This is generally maybe like some high-level information on what this document is or like the concepts being pulled in. Usually as you're like trying these out, I'm sure you're familiar with the concept of like hill climbing, right? And trying to get like better accuracy as you like run different test cases. You don't want to overfit though, right? So there's still like a little nuance there during setup. However, it should, you know, essentially work once you have it set up if we do this right in a fairly generalized, like universal way. I tried to make this very universalized for your 2 sets of batches. We'll talk about success criteria, but like we should probably expand that when you go into testing just to make sure that we can handle documents of other shapes, structures, jurisdictions, right? Just to have a wider degree of confidence but again, do some hill climbing. We'll talk about that maybe a little bit more later, but system prompt here. And then just how you want to separate things. This isn't, again, particularly crazy. But assuming in the 2 examples had pretty standardized separators, so this is very generic, like a one-sentence line on what a separator is, and then a little more detail on what a delivery pack is with some nuance around the 8-digit code used to within a delivery pack, separate them potentially further.

[17:14] System audio (Ryan Clymer): Okay, very

[17:15] System audio (Filipe Franco): good, very good, very

[17:17] System audio (Ryan Clymer): good.

[17:18] System audio (Ryan Clymer): Yeah, and then it looks like this, right? This is exactly what you saw on the viewer, right? So you can see the subsections of pages that were split out here conceptually.

[17:28] System audio (Ryan Clymer): And this again is a, like a JSON blob that you could consume downstream.

[17:35] System audio (Ryan Clymer): Very good. And

[17:36] System audio (Filipe Franco): you mentioned about, so how do you call the whole It parses later, exactly all of them together. So you had a name for it, sorry. Yeah, it's a pipeline.

[17:50] System audio (Ryan Clymer): You'll get a pipeline. Oh yeah, the

[17:52] System audio (Filipe Franco): pipeline. Yeah, yeah, sorry.

[17:54] System audio (Filipe Franco): Yeah, so this is where then in the pipeline you can decide if you use parse and extract only or if you would add day split as well because from the pricing model, maybe a question to Vinnie or because then I saw it at least on the portal, right? So then it defines

[18:13] System audio (Ryan Clymer): on if you're using the split, then

[18:15] System audio (Filipe Franco): you have a different additional cost component and so on and so forth. Is that correct? Is it?

[18:22] System audio (Ryan Clymer): Yeah. Okay. you can do it that way. You can also chain, um, I don't want to introduce too many options to you necessarily, Philippe, because I think the pipeline would make sense, just calling one, uh, place that you own this, right? And then it's all one API call. But you do have the option to chain things together as well, right? You could chain like parse, reference the parse job into a split job. So if you wanted to decompose this in your own codebase to run at different times or potentially based on your own like different scenarios you wanted to cover, that is technically a possibility as well, right? We don't limit you to just calling a pipeline. You can call the primitives in different orders. Okay, this is nice,

[19:03] System audio (Filipe Franco): this is nice. And I bought also for over 15 years, so this is

[18:21] Microphone: That's right.

[19:07] System audio (Filipe Franco): Completely valid, right? So because, I mean, obviously this is a question that I would like to understand it after because Yeah, it's a perspective of seeing as overfitting, right? So because depending on if I give you a set of documents that then you're performing well, but then it's my question, okay, if you, if it's that's defined based on the prompt, you will, uh, obviously overfit based on what you kind of wanted to see as outcome, right? So how it's actually well accurate that is, that's performing, but then I would assume that then there is a place for you to score if it has performed it correctly, right?

[19:45] System audio (Ryan Clymer): Yeah, but, um, so

[19:48] System audio (Ryan Clymer): Yes, there's a few different things there. One, we have a tool for evals, which essentially is what you're referencing and is accessible via MCP today, right? Where you provide, like typically 2 is too small of a sample set to really cover this either way, right? Like you're going to want at least 10, but like ideally more documents that you're going to have in the core set that you're evaluating against. You're going to want like Documents you're holding back, right? Because you're using those as like the set that you, you know, want to make sure there's no overfitting around when you like kind of evaluate against them as well, right? And then you hill climb against the initial set, make sure they're accurate, and then test against like the holdback set, right? Essentially does that with a little bit more like nuance around like the prompting and how we kind of approach that to get like a high accuracy rate for you so again, that's accessible via MCP. There's also a product that we're working on in the background, which if I Flip.

[20:48] System audio (Ryan Clymer): Over, uh, one sec, uh, to Just need to jump to a slightly different screen, but more of like a visual UI for This conceptually. I just need to get myself there.

[21:10] System audio (Ryan Clymer): As my Lovely espresso machine decides to clean itself in the background here. All right, here we go. Essentially it looks like this, right? Evaluate where it would have like an analysis of your results typically against a golden set. So this is still a work in progress, right? But it would run essentially to do this visually for you that you could interact with and set goals and rerun, right, and see where model errors potentially concentrate. Historically, we've generally found for most of our customers that using the MCP, they get in relatively good shape, that there's not a huge risk of model drift occurring just randomly as they onboard new jurisdictions. However, it is You know, something that they do want to own and have more like direct visibility into. So beyond just the MCP, right, we are looking into Handling, providing results, tracking against consistency, accuracy, right? And then a golden dataset. So if we ever update our models, although we're not planning on like deprecating any, we've got like huge advance notice, right? You're obviously going to want to retest to make sure that there's not, you know, gaps that are produced when that new model is released, etc.

[22:24] System audio (Ryan Clymer): Exactly,

[22:24] System audio (Filipe Franco): exactly. That was one of my points as well. And also eventually if the golden dataset does not become the representative set anymore,

[22:35] System audio (Ryan Clymer): right? So that we would have to, but what

[22:38] System audio (Filipe Franco): would then, Would then Reducto provide me some indication that the model is also kind of getting some deprecation on the quality. So it's like based on the files that I'm getting over time.

[23:03] System audio (Filipe Franco): Yeah,

[23:03] System audio (Ryan Clymer): yeah. So that would require us to like grade those files like as they're coming in, right? Probably like an LLM as a judge style concept because we wouldn't have a like set of You know, known like good answers for new documents, right? So I could see us releasing a product like that at some point. However, it would probably have a slightly increased expense and you'd have to like categorize what subset you want to use, right? Because unless these documents are annotated in some way, right? Like, hey, we know the answer is this grading against like accuracy is somewhat difficult. That's why like a golden set is good because, you know, like the reference answers are accurate, right? And like you can confidently grade against those when you need, whereas net new documents is slightly more nebulous. Like you usually need to like run some frontier model against it to be like, hey, read this document and just double-check our work, right? Like, kind of go against it even, like, and then alert like Felipe or Alexandre to that exception. It's something like you technically could set up in your own pipeline, I think, as well. Like if for like 1,000, and I mean, when I say that, I mean like in your own code, like for like 1,000th of records, like maybe run something that like,

[24:16] System audio (Ryan Clymer): runs against one frontier model that you have today. If you're a Microsoft shop, maybe you have an OpenAI endpoint that you run occasionally SOL or Astra against just to have it verify and keep cycling through and double-checking its work. That's still going to be somewhat non-deterministic and not perfect, right? But that would be a typical process to Insert and kind of inform. Yeah,

[24:39] System audio (Filipe Franco): no, what I was thinking, but this is very, very valuable, but it was thinking it was something maybe simpler in the sense that the model will have a, still a confidence level that on its own, right? So Okay. Yeah. So when it runs, it will have a confidence

[24:54] System audio (Ryan Clymer): level. We do have that for what it's worth. What

[24:57] System audio (Filipe Franco): if the confidence starts deprecating over time? Right. So it's kind of, Because you're categorizing high, medium, low, but most probably you still have percentages behind that, right? So if then suddenly, okay, yeah, so the more, more, more files that it's processing, then it's kind of, okay, it was 95%, but the next month is 85% and then 75%, something that, that I could visualize and say, hey, maybe it's something that I need to keep an eye on. Yeah. You get

[25:28] System audio (Ryan Clymer): what I mean?

[25:29] System audio (Ryan Clymer): Yeah, we provide it to you, right? We don't have anything that's running in the background, but like, definitely understood. Always a little bit of like slight nuance there and that like Models can sometimes be over or underconfident, right? But it might give a leading indicator to your

[25:46] System audio (Filipe Franco): point. Cool. Okay. No, makes sense. Makes sense.

[25:49] System audio (Filipe Franco): One other

[25:49] System audio (Ryan Clymer): like note on, as you see throughout here, right, we do provide bounding boxes. I'm not sure how much of a utility that is for this use case, but like if you look at any of these, we give you the exact location in the document. Probably actually relevant for the barcode in particular, right? But you can provide citations and direct references if you needed to. I don't know if that matters at all from like a My Supply Chain or like any other like areas of built-in DHL applications, like you'd want to visualize very specific elements of files. But because we give them to you, you could expose those maybe in the UI directly if you wanted to. Or again, just food for thought. I don't know if that's useful or not, but we do just provide that natively.

[26:35] System audio (Ryan Clymer): Okay, no,

[26:36] System audio (Filipe Franco): this is interesting. I mean, possibly for legal use cases, right? But

[26:46] System audio (Filipe Franco): Where are the usual use cases where then position

[26:50] System audio (Ryan Clymer): for citation is in general

[26:52] System audio (Filipe Franco): used? Yeah, a couple different— some scenarios

[26:55] System audio (Ryan Clymer): would be for applications where users are cross-referencing different documents and they're trying to validate data across like maybe 2 different documents at once. You could imagine a UI that exposes references on the files that show one and the other. Another is for quality checks, right? You could envision a scenario where, like, while we have an extremely performant and high accuracy on You know, extractions, especially once they've been hill climbed, maybe customers in the financial space like really want that extra degree of confidence. They might potentially see that our extract confidence, as an example, is below a certain threshold, like below 0.8 maybe and they might send that to a human reviewer just to have them double-check because that data is used to maybe make downstream— like they might have financial models, right? They might want to like make sure that things aren't being exposed to certain customers that shouldn't be, if there's like a couple numbers off, right? Like they kind of use that as a validating indicator to a human reviewer if found necessary.

[28:00] System audio (Ryan Clymer): Sure.

[28:01] System audio (Ryan Clymer): Okay,

[28:02] System audio (Filipe Franco): okay.

[28:03] System audio (Filipe Franco): No, makes sense, makes sense.

[28:05] Microphone: Quick question for you, Philippe. I was thinking back to our previous conversations and you'd mentioned that essentially the way you envision this is that every team regionally has their own, like, I guess, Database or document management system, but this would essentially act as the central layer. Did I hear that correctly in our previous call?

[28:25] System audio (Filipe Franco): Correct.

[28:25] System audio (Filipe Franco): Yeah, yeah, yeah.

[28:26] Microphone: So I guess when you think about configurations and implementation, would that be owned by you, or are you trying to understand like How this would be implemented and configured individually by each specific team across the world?

[28:42] System audio (Filipe Franco): That would

[28:43] System audio (Filipe Franco): depend only if it's a product that's run by us, depending on what we are actually trying to offer. But essentially, I mean, I don't see why Reducto could not be used by anyone.

[28:56] Microphone: Mm-hmm.

[28:57] System audio (Filipe Franco): Yeah, so

[28:58] System audio (Filipe Franco): that wants to build

[29:00] System audio (Filipe Franco): their own use cases, right? So essentially as a low-code One of the low-code platforms, right? So for extraction, so if we could enable that as a citizen development tool, and it would be great.

[29:16] System audio (Filipe Franco): Yeah.

[29:16] Microphone: I guess, yeah, I guess who— I guess, and then sure, like, who would own the pipelines, you or the teams across the globe?

[29:22] System audio (Filipe Franco): We would own

[29:24] System audio (Filipe Franco): the pipelines that would be held by the global team. So by us

[29:30] System audio (Filipe Franco): that we could do

[29:31] System audio (Filipe Franco): implementations for the regions as well, but not every single pipeline. So I envision at least like that, right?

[29:41] System audio (Filipe Franco): So like, okay, the

[29:43] System audio (Filipe Franco): Taiwan team wants to do some training on their own. Yeah. So they don't want anybody else to bother them. They don't want global support because they think that our global rate is expensive. Yeah. So, and we're not covering their hours. Yeah. So, okay. Yeah. So please help yourself. Yeah. So here's the product and you need to service yourself. Yeah.

[29:29] Microphone: Mm-hmm.

[29:33] Microphone: Yeah.

[29:39] Microphone: Yeah.

[29:49] Microphone: All right.

[29:59] Microphone: Yeah.

[30:07] Microphone: This is starting to make sense. This is also— and is this part of the reason why some teams, you know, start using their own fragmented solutions across the world? Because everybody has their own opinion on what they should be using, perhaps? Like, you know, there's different Unique requirements, or some people just like one tool over the other. That kind of makes sense here.

[30:26] System audio (Filipe Franco): For the

[30:27] System audio (Filipe Franco): purpose of extraction, the case that I mentioned here around DMS is also, I mean, Because we don't have a centralized approach on data management system, right? So, okay, all the documents, they kind of get processed, or all these type of documents, they get processed here, and then they are going to sit into box or they're going to sit somewhere else, right? So this is where then they would build a pipeline to cross-reference on my supply chain page. That then is fragmented, that could come from different sources according to the customer and location. But we don't need that for every single use case. There are a lot of use cases that then DMS will not matter at all, right? So they just need also a product that does extraction. So where they can work with the product.

[30:38] Microphone: Yeah.

[30:59] Microphone: Yep.

[31:05] Microphone: Right.

[31:15] Microphone: Yeah.

[31:24] Microphone: Got it.

[31:25] System audio (Filipe Franco): Yeah.

[31:29] System audio (Ryan Clymer): And yeah,

[31:29] System audio (Ryan Clymer): extractions of specific concepts are essentially the same idea split for what it's worth here, Philippe. You can see the kind of limiters. You can have arrays where you have subfields, right? You kind of define what you want output, and that is JSON as well.

[31:47] System audio (Ryan Clymer): In there,

[31:48] System audio (Filipe Franco): right? So when we configure, so if you configure as a table, right? So if you You would define it as an array. A table would be an array.

[32:03] System audio (Ryan Clymer): Yeah.

[32:04] System audio (Ryan Clymer): Yeah, it's probably a better example here specifically if you look

[32:08] System audio (Filipe Franco): at what I did for use case 2, the inbound

[32:11] System audio (Ryan Clymer): delivery notes.

[32:12] System audio (Ryan Clymer): These particular tables, right, are, I believe this might actually, yeah, handling units. And I had them labeled as items. I don't know if that's right or not, but you can see that as a table, right? And then the items under the table.

[32:27] System audio (Ryan Clymer): Okay, okay.

[32:28] System audio (Filipe Franco): And then you provide this, yeah, you provide the taxonomy for every single element and for the table itself. Okay. Yeah,

[32:37] System audio (Ryan Clymer): and that's one of those things that the hill climbing evals tool can help with as well. If you just give that Ground truth, right? So usually again, for like a subset of these documents, you annotate Excel or something like that, or in a JSON. object, like what the answers are, like what you need in a downstream system, right? And again, usually at least like 10, you provide 10 files associated with that, right? It'll try and marry the 2 to gain that degree of accuracy and craft essentially the prompts and the taxonomy on your behalf in a way that is generalizable. You could run an agent and just be like, give me the taxonomy, right? And it'll get a starting point done for you. But that tool is intended to give you a better initial first version, right? As long as you can provide what you want, because as you can imagine, right? The way, like even in this table, what you want to normalize these concepts to has a significant degree of variance sometimes customer to customer, right? What do you want numbers to be annotated as? Do you want to drop any trailing digits? Do you need dates in a certain format? Do you want to remove leading prefixes? I'm just giving like rough examples, right? But a lot of times what you want to pull out is not necessarily even exactly what's on the table. We also have the ability to do like some inference during this step as well, right? So like you could maybe like add a additional like item or subfield here that says like pull out X, Y, and Z, or if this line is this, say that, right? Or give a set of categories, enums essentially, that you want to define this as which like the most simple example is document type, right? But you could say, I don't know, really large, high-value line item. I don't know, it's a very obscure example, right? But like you can just think of the variants you

[34:38] System audio (Filipe Franco): might have there.

[34:40] System audio (Filipe Franco): Okay, okay, okay, okay.

[34:42] System audio (Filipe Franco): Okay.

[34:44] System audio (Filipe Franco): Does that make sense?

[34:46] System audio (Ryan Clymer): Yeah. And like, to be clear, you don't have to like over-engineer this. We have a generate option in the UI as well to get folks started, but at least for like the extract use cases for data that's going into another source system like a WMS, usually you want that data to be exactly what they will accept via their APIs or ingestion layer. So it's just usually worth some thought over what's the shape of that, right? So you don't have failures or delays pushing that data in.

[35:18] System audio (Ryan Clymer): Okay.

[35:21] System audio (Filipe Franco): You asked

[35:22] System audio (Ryan Clymer): earlier about following up and tracking like errors and how you, I think, call the API, right?

[35:34] System audio (Filipe Franco): Correct, yes.

[35:36] System audio (Filipe Franco): Yeah, we

[35:37] System audio (Ryan Clymer): offer an SDK. You can see some examples here of code, right? There's also examples on our Developer Center, but there's a few models for calling our API. You can do synchronous, right? Like you want to wait for the transaction to complete and we return the answer inside of the response body, right? Like the JSON answer in the response body. As you can imagine, for larger Processing that might take a little bit of time. You can also run async, and essentially you get a job ID back.

[36:10] System audio (Ryan Clymer): You can either call a GET against the job ID and poll for status, or we have webhooks where on the

[36:18] System audio (Filipe Franco): completion of the event,

[36:20] System audio (Ryan Clymer): right? Or failure, although it shouldn't fail and we wouldn't charge you for a failure. But on failure, that webhook will return and you can consume that by a handler you own in your code, like an Azure function or something. And then from there, Call back to the job and pick up the JSON body.

[36:38] System audio (Ryan Clymer): The other option you have is batch processing for things that have no specific like timeframe or like immediate timeframe that they need to be processed, we do offer batch processing. The guarantee I believe is within 12 to 24 hours we'll return a response. Those jobs are at a, I believe, 20% discount because we process them at lower load times. So we incur a lesser cost on our end. So if like, for instance, the split use case here, You don't need that immediately. You just need it within A day, right? You could technically batch those up.

[37:20] System audio (Ryan Clymer): And then we would return those to you in batch as well at a slightly lower cost threshold.

[37:25] System audio (Ryan Clymer): Okay, okay,

[37:27] System audio (Filipe Franco): that's nice, that's nice. In case, so do you have any sort of a verification station or anything where then if we define those thresholds that then the user needs to look into the document and then update that value so that then it can continue downstream, or? Yeah, we've recently

[37:50] System audio (Ryan Clymer): rolled out a product called Atlas, I think that name is going to change tentatively internally. It's not publicly released, but the idea is to expand beyond essentially just the core primitives we have, like split, extract. parse, right? And institute human actions or deterministic rules like, I want to validate this, and we run that on behalf of our customers. Think of it Kind of like equivalent maybe to like a workflow or correlated with things you might be building inside of UiPath today, maybe for the business, right? It's a very early product. But it does have a human review step. This is obviously just like a visual kind of like framing of this. We can walk through Atlas. I think I brought this up to you.

[38:36] System audio (Ryan Clymer): Alexander, on our last call. But that does have a human review action that can take— the only thing I just want to like call out is because it's a very new product, it is technically just hosted in the United States so far. So it's not necessarily available to support. EU data residency just yet, unlike our core product, which has an EU endpoint you can call. So I just want to throw that out there because that might potentially for current state be like a blocker for you all. But that is for like the human review. loop what we're moving towards, if that makes sense. And considering the time, we can maybe like do a follow-up session. I'm literally just flipping slides that are probably not that useful visually for you right now, but that is conceptually

[39:23] System audio (Filipe Franco): where we're going.

[39:24] System audio (Filipe Franco): It's fine, it's fine. I mean, eventually it would be nice, right? So, but With all the options that you already provided, right? So we can split the pipeline, we can do synchronous, asynchronous, webhook, that's already even something that, okay, if I want to put into a different shape and format. Just for the review, human review, then it's pretty much what Atlas is then doing, right? So the most important, it's already done. Maybe one last question. So what about So you mentioned about the batches, right? So which is nice as well. So, but I was wondering, so for especially for the WMS use case, right? What is the expected processing time for a document like the WMS one? Yeah, as you

[40:18] System audio (Ryan Clymer): could probably imagine, there is some variance by complexity of document and complexity of schema, right?

[40:27] System audio (Ryan Clymer): We can probably give you a rough estimate based on these documents. I think this might run for all of them, but it's pretty snappy, right? Typically it's around a second-ish per page, give or take. But again, there's a decent amount of variance here based on complexity of schema and complexity of analysis. So Again, I can likely get back to you with a rough hypothesis if you'd be interested, but we would usually beat the like standard pipeline unless you're doing something like using a very small model to run your extraction, which could maybe be faster, but then you would probably not be able to handle this use case because of the complexity of the schema, right?

[41:10] System audio (Ryan Clymer): Okay,

[41:11] System audio (Filipe Franco): okay.

[41:13] System audio (Filipe Franco): I mean, yeah, because especially from the use case perspective, right? So I need to evaluate how they perform the activities now in the warehouse.

[41:25] System audio (Filipe Franco): Because you can imagine, yeah, so they definitely would be, it would be faster to run that rather than Typing in, uh, oh yeah,

[41:35] System audio (Ryan Clymer): I mean, or actually looking into

[41:38] System audio (Filipe Franco): page line, page line, right?

[41:41] System audio (Ryan Clymer): So, but, um, As I at least

[41:43] System audio (Filipe Franco): would envision that, right? So that it's fast enough so that then it is processed in a way that, okay, I already then can call out the WMS API and then I already only identify if there are deviations, right? So then the deviations in the order, then what should actually be

[42:02] System audio (Ryan Clymer): considered all right, so that

[42:05] System audio (Filipe Franco): they are not

[41:34] Microphone: Yeah.

[42:07] System audio (Filipe Franco): Waiting, yeah, sort of.

[42:09] System audio (Filipe Franco): Because there was another use case 2 years back with Airbus, right? So where essentially they have 4 printers lined up with the 4 people that they just get packages the whole day. So they open, put in a scan, scan, and then they need to match, also save a document split already for the

[42:35] System audio (Filipe Franco): customer reference in

[42:37] System audio (Filipe Franco): SAP and then proceed which is very time-consuming, right? So, but then they were complaining, okay, I cannot be more than 30 seconds so that the whole get process, yeah, so it can process outcome, yeah,

[42:51] System audio (Ryan Clymer): so that it's relevant for them, okay.

[42:54] System audio (Ryan Clymer): Yeah, and I mean, this ran within 30 seconds, right? And it's a relatively complex schema I gave it, like there's a lot of nuance in how I wanted to pull this out, which I don't think you gave me like this granularity. I just kind of took it on myself that maybe you need all these details,

[43:11] System audio (Filipe Franco): but as you can imagine, if it's a little more

[43:13] System audio (Ryan Clymer): narrow, right, it would be potentially faster.

[43:16] System audio (Ryan Clymer): Okay,

[43:17] System audio (Filipe Franco): okay, um, and Does Alexandre have access to this pipeline that you created, or could you share a copy of this one? Because I even want to get Alexandre to— I want to give a call to the Spanish guys to show Reducto,

[43:38] System audio (Ryan Clymer): also the EMEA

[43:40] System audio (Filipe Franco): team.

[43:41] System audio (Filipe Franco): Yeah, I can share these

[43:43] System audio (Ryan Clymer): after the call. I can't remember if I put those in my last email. I'm going to assume that I didn't, so I will, I will follow up with share links, Alexander, unless you can tell me that I did, but I'm assuming I did not tentatively.

[43:58] System audio (Ryan Clymer): I'll take the silences. I didn't. So we'll ship those over after the call.

[44:03] System audio (Filipe Franco): Alexander, if you're still there, it's just like if it's not a recording video of yourself. Yeah, so yeah, and

[44:10] System audio (Alexandre Toshio Shihonmatsu): maybe I missed that. And no, I don't, I don't worry,

[44:14] System audio (Ryan Clymer): but I'm assuming I didn't, Alexander. So I'll send those over to you.

[44:06] Microphone: He used to though.

[44:18] System audio (Ryan Clymer): Oh good,

[44:19] System audio (Filipe Franco): it also would help other shadow to understand, okay, so how to get it started, right? So because looking into something done is always kind of easier, helps out to get things going, right? Okay. No, but this was very, very helpful to build up the picture better for me also. For me, it's more relevant to that than going through slides on how you're building up the outcome and then what is your line of thought, because then it's, for me, it makes more sense, right? So to understand from that

[44:54] System audio (Ryan Clymer): perspective. Yeah, yeah.

[44:56] System audio (Ryan Clymer): And I don't even know if we need to send what I build of slides here over, but I was thinking for like a POC, probably good to come up with some like objective criteria to validate against a wider sample set, Philippe. So we don't have to come to a conclusion to this today, but like what percentage filed correctly or split correctly would you like to see, right? Which are flagged for checks and, you know, obviously the negative, like any flagged wrong, like how many like bad outcomes would you accept? And then this would be something that's a little trickier because you'd have to engage with the business, right? But as you're thinking of a business case, this is slightly separate, but maybe thinking about like the time expended per human on like having to sort these or like what's the risk of having things split? Like we found some examples already that were in different orders, right? Like what's the benefit maybe of making sure that those are in the right order, right? And again, those are more things for you to think through that I thought would be worth visualizing here. But again, just some ideas.

[45:55] System audio (Ryan Clymer): That's very

[45:56] System audio (Filipe Franco): hopeful. I'll look into that in more detail.

[46:00] System audio (Filipe Franco): Yeah, so I know Christine already mentioned that. So I have many different topics on my plate right now, but at least luckily Different subject, different POC is getting over, so which will allow me to put more attention to Reducto. Important information, so the week after next I'll be in India for the offsite. Unfortunately, Alexandre will not be there, but then maybe Alexandre will have some time to play more with Reducto. But just so that you're aware. Allow me to think through the success criteria, think more broadly over the use cases, challenge more the business to get more scenarios because I think I'll consolidate what you also shared to get that information through, and then I will come back to you next week with some information alignment. Yeah. But just in terms of expectation, because the wake-up here, I'll be away, that things might go a little bit slower.

[47:10] System audio (Filipe Franco): Yeah. But I really liked how this

[47:12] System audio (Filipe Franco): session went today. So

[47:04] Microphone: Yeah.

[47:09] Microphone: Okay.

[47:13] Microphone: Excellent.

[47:14] System audio (Filipe Franco): Could give me really, yeah.

[47:16] System audio (Filipe Franco): Really nice insights.

[47:18] Microphone: Excellent. I'm glad it was valuable. And where in India are you going to be going?

[47:22] System audio (Filipe Franco): India, so

[47:24] System audio (Filipe Franco): Bangalore.

[47:25] Microphone: Bangalore. I've never been, but I hope you have a great time.

[47:28] System audio (Filipe Franco): Thanks. I've been In Bangalore, 13

[47:34] System audio (Ryan Clymer): times. Wow.

[47:34] Microphone: 13? You've been to India more than I have.

[47:36] System audio (Ryan Clymer): Picking up some frequent flyer

[47:41] System audio (Ryan Clymer): miles.

[47:38] Microphone: Yeah.

[47:40] Microphone: If you have a chance, go to Goa. Goa is a beautiful area on the coast, beautiful beaches.

[47:45] System audio (Ryan Clymer): This is what I

[47:46] System audio (Filipe Franco): hear. This is what

[47:48] System audio (Ryan Clymer): I hear. Very nice. Okay.

[47:48] Microphone: Cool, well, thank you for your time.

[47:51] System audio (Ryan Clymer): Likewise then.

[47:52] System audio (Filipe Franco): Have a nice weekend,

[47:54] System audio (Filipe Franco): guys. Yeah, absolutely. Cheers.

[47:56] System audio (Filipe Franco): Thank you

[47:57] System audio (Alexandre Toshio Shihonmatsu): all. Bye-bye. Thank you.
