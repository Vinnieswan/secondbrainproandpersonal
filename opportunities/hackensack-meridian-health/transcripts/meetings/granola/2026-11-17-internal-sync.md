# Full available HMHN internal-sync transcript

Provider: Granola
Meeting: e7cb2ce8-5e19-4196-bd2d-090e46c9447a
Meeting at: 2026-11-17 14:00 America/New_York
Retrieved: November 17, 2026 after sync
Source: https://notes.granola.ai/d/e7cb2ce8-5e19-4196-bd2d-090e46c9447a
Coverage: full available text, 22561 characters, truncated=false. Speaker/time labels preserved. Internal discussion, not customer call.

[14:00:54] Microphone: Hey, John.

[14:00:55] System audio (Rishi Srihari): I'm not bad.

[14:00:56] System audio (Rishi Srihari): How about you?

[14:00:57] Microphone: Not bad, brother. Not bad. Is Amar going to be joining us?

[14:01:02] System audio (Rishi Srihari): Um, I'm not

[14:01:03] System audio (Rishi Srihari): sure. I can message him, um, and check.

[14:01:25] System audio (Rishi Srihari): Hello.

[14:01:28] Microphone: Hey, Amar, how are you?

[14:01:30] System audio (Ammar Ahmed): Good, good.

[14:01:32] Microphone: Okay, thank you both for connecting. Uh, did you guys have a chance to take or like listen to the Gong call?

[14:01:37] System audio: Bye.

[14:01:41] Microphone: If not, that's okay.

[14:01:42] System audio (Rishi Srihari): Um, I kind of, I'm

[14:01:44] System audio (Rishi Srihari): kind of somewhat well acquainted with like the general use case.

[14:01:47] Microphone: Yeah.

[14:01:48] System audio (Rishi Srihari): Um, like if there's any

[14:01:49] System audio (Rishi Srihari): other color you can add there, that'd be great. Yeah.

[14:01:52] Microphone: Um, yeah, like, and I guess, Ryan, you already filled him in on the details, correct? Prior, a couple weeks ago?

[14:01:58] System audio (Ryan Clymer): Yeah, we

[14:01:58] System audio (Ryan Clymer): more or less confirmed like what was in that Claude artifact is accurate. The only other major consideration slash potential concern I would have is that they seem to be Like they're not going to have IT investment necessarily from what I can tell, which when we were talking, we were talking about like round tripping some API or bringing review outside of Reducto Atlas review, which now I have some like Concern around if that's going to be feasible since I don't think they're going to be able to like necessarily own that slash I'm not like I envision this process and again if you listen to the guy I'm talking about it's in their That like we document out of a shared folder and we write back to a shared folder, but like, I don't think they're going to have investment to do any like custom building UI.

[14:02:48] System audio (Ryan Clymer): Or even like get the data into Epic directly, right? Like that wasn't a requirement even. So I don't know, it's, it's just nuanced from that standpoint.

[14:03:00] Microphone: But at the very least, and everything you said is correct, like if they can get like a first pass at writing these orders.

[14:03:07] Microphone: And as amendments come in, like that would be in her opinion, like a pretty satisfactory win. So I guess the question is like, how do we do this given what we have today? And like, What are we building in the future to support this specific use case?

[14:03:24] System audio (Rishi Srihari): Based on my

[14:03:25] System audio (Rishi Srihari): understanding of it, it seems like a pretty good use case for document agents.

[14:03:29] Microphone: Okay.

[14:03:30] System audio (Rishi Srihari): It just kind

[14:03:31] System audio (Rishi Srihari): of mirrors some things we're already

[14:03:33] System audio (Rishi Srihari): doing more, more so on the real estate side, but it's a kind of similar thing where we have like this packet, it's like protocol, any number of amendments on there attached. We need to reconcile the most updated information and then be able to generate an end document, like DOCX file that they can pass internally, have nurses sign that, approve that as kind of like a synopsis of the very much longer protocol. So I think that is like a pretty cut and dry documented use case we're already kind of building for things like lease abstraction. But I think there's a lot of similar DNA here for this use case. The part that I think is a little bit net new for us is like I think if I remember correctly, part of it was like these amendments might come in like one at a time after the fact. Yeah, you

[14:04:14] System audio (Rishi Srihari): might generate this document. Yeah, go ahead.

[14:04:16] System audio (Ryan Clymer): Yeah,

[14:04:16] System audio (Ryan Clymer): there's one protocol that comes in initially that's split into any number of orders, right? Which are kind of the artifacts talking about like a particular cycle or like a treatment session, give or take, right? Those will likely be reviewed and edited by the nurses. They're not expecting perfect extraction from the, like, the protocol schedule. Or like risk factors, but they do need a way to like update those. And then for each of those orders, there might be Any number of amendments. It sounds— and I think we got a specific number. I don't remember what it is offhand, but like they might get like an amendment every like 2 weeks or so, maybe at a higher velocity than that. And those amendments might update Maybe one of X number of orders, right? It could be a relatively trivial tweak, and today they're taking the existing orders, right? And they're like versioning them in a shared folder from what I understand, but they're making almost like redlines or small changes on the existing order. They're not like net new replacing details. So we need a way essentially to take like The final orders, put them in a resting place, and then if we have an amendment, we have to like find and pull the correct order to them.

[14:05:25] System audio (Ryan Clymer): You know, potentially update it based on what's in said amending protocol. With again, the nuance being that like these nurses, even after like let's say we're getting the first protocol in, they will likely still make tweaks to these orders, right? So we would need some way to like reconcile in Story after manual edits the details.

[14:05:44] System audio (Rishi Srihari): Yeah.

[14:05:45] System audio (Rishi Srihari): Are the nurses making amendments to

[14:05:47] System audio (Ammar Ahmed): them?

[14:05:47] System audio (Ammar Ahmed): To the protocol, or is that coming from like the research? wing, and then the nurses are actually only touching the roadmaps for patients. The nurses are doing

[14:05:57] System audio (Ryan Clymer): basically all of this from what I can tell, right, Vinny? It's like a

[14:06:01] Microphone: The amendments come in from the pharmaceutical company, right? So they'll say like administer the drug in this way, not the previous way. But yes, Amar, everything you said is correct after the fact. Like they go back, revise the order, they look at it.

[14:06:09] System audio (Ammar Ahmed): Mm-hmm.

[14:06:17] Microphone: Yeah. So that's like where the manual intervention comes into play, where they're ultimately trying to remove the manual intervention.

[14:06:23] System audio (Ammar Ahmed): Okay, and

[14:06:24] System audio (Ammar Ahmed): so, Vidy, what's the thing that you— I guess, what do they know? At the end of your last conversation with them, and what is it that you need to get back to them about?

[14:06:35] Microphone: Yeah.

[14:06:37] Microphone: So they are— she's aware and they know that it is a possibility we can take a protocol, extract values, and create some form of a nursing order with the template they gave us. Like, she's aware of that, right? It's the question marks that I have and Ryan has, like, all right, amendment comes in.

[14:06:56] Microphone: You, A, have to keep that original order, and then B, take that original order somewhere else and then make a new order.

[14:07:04] Microphone: And that's like an outstanding question mark of like, all right, like how do we support these amendments? And then to Ryan's point, go back and round trip it.

[14:07:13] Microphone: And it sounds like document agents could be the path forward if we have access to their system of record, essentially. I think it's Google Drive, which will be Microsoft at some point. And then she's willing to workshop with us on what an ideal outcome looks like.

[14:07:16] System audio: Yeah.

[14:07:31] System audio (Ammar Ahmed): Yeah.

[14:07:31] Microphone: And then from there we could start, you know, running some tests with amendments.

[14:07:35] System audio (Ammar Ahmed): Yeah, I mean, I think as Rishi said, it's, I think, You know, conceptually, this is all like possible. I think it's

[14:07:46] System audio (Ammar Ahmed): a matter of like, I think figuring out

[14:07:45] Microphone: Okay.

[14:07:50] System audio (Ammar Ahmed): How much momentum we can create around this specific use case, this deal. I think just looking at the transcript that you shared, I do think that

[14:08:00] System audio (Ammar Ahmed): it touches on a

[14:08:02] System audio (Ammar Ahmed): number of ambitions that we have

[14:08:05] System audio (Rishi Srihari): for Our products. And so my pitch here

[14:08:07] System audio (Ammar Ahmed): would be to try to, you know, take a best swing at figuring out how we can actually build a use case for them. And even if that requires a little bit more kind of spiking an investment on things like the feedback and review API.

[14:08:23] System audio (Rishi Srihari): Yeah, I think we, you know, even if we were, even

[14:08:26] System audio (Ammar Ahmed): if we didn't have this, we'd be looking for right customers who need like a review surface and this kind of loop. To

[14:08:34] System audio (Rishi Srihari): build that sort of

[14:07:58] Microphone: Mm-hmm.

[14:08:06] Microphone: Okay.

[14:08:30] Microphone: Yeah.

[14:08:36] System audio (Rishi Srihari): Momentum.

[14:08:37] System audio (Rishi Srihari): So

[14:08:39] System audio (Ammar Ahmed): I think that's kind of my position there.

[14:08:42] System audio (Ammar Ahmed): The piece that's going to be, I think, interesting is that if they're not like in a rush, as in like they want this in 2 weeks, I think then we would probably be okay. So that's why I was interested in hearing about the timeline.

[14:08:52] Microphone: Yeah.

[14:08:55] System audio (Ammar Ahmed): Um, But yeah, I think any way we could kind of scope it in a way that like our team has the time to like work through it and not try to, you know, have a solution by like 2 weeks or 3 weeks, I think.

[14:09:10] System audio (Ammar Ahmed): Then, then I think it'll be

[14:09:12] System audio (Ammar Ahmed): okay.

[14:09:10] Microphone: No, I don't foresee this closing in Q4 anyways. It's more like, okay, what is the solution, right? And is it document agents and Do we have the capability of going back and retrieving another file? Because I know Atlas doesn't store files today, if I'm not mistaken.

[14:09:13] System audio: Yeah.

[14:09:17] System audio: Yeah.

[14:09:27] System audio (Ammar Ahmed): Yeah, so I think

[14:09:28] System audio (Ammar Ahmed): maybe this would be a, this like a 1-minute pitch here. I think the way we can think about document agents is that currently, you know, when you use the MCP, And some agent is actually

[14:09:42] System audio (Ammar Ahmed): building a workflow.

[14:09:40] Microphone: Mm-hmm.

[14:09:43] System audio (Ammar Ahmed): It's the

[14:09:44] System audio (Ammar Ahmed): idea of a document agent is to actually make agent your sort of primary point of reference, both from the set of steps that an agent should take. Those could be deterministic steps. Those could be like reasoning steps. But the idea

[14:10:00] System audio (Ammar Ahmed): of the goal for document

[14:10:02] System audio (Ammar Ahmed): agents, which will ultimately be the kind of form that Atlas will take, is the ability to codify Like an agentic workflow, right? So in that, if you think about it that way, then the 2 entities, like the current workflows and the document agents, are not necessarily that far apart. It's just that you get more Like models are more capable now, or agents are more capable now to like land you results, especially when those results or outcomes are very

[14:09:56] Microphone: Uh-huh.

[14:09:58] Microphone: Right.

[14:10:23] Microphone: Yeah.

[14:10:29] System audio (Ammar Ahmed): Specific like this use case.

[14:10:32] System audio (Ammar Ahmed): So, um, Ultimately, because

[14:10:34] System audio (Ammar Ahmed): they're heading in the same direction, it is net beneficial to us if we take cases like this where it's heavily

[14:10:41] System audio (Ammar Ahmed): document agent related and

[14:10:43] System audio (Ammar Ahmed): therefore Everything done in Atlas comes along for the ride and, you know, provides some unlock.

[14:10:31] Microphone: Right.

[14:10:40] Microphone: Right.

[14:10:49] System audio (Ammar Ahmed): Um, and the other, the last piece here is that I think with Office SDK and editor stuff, that is like the last piece of like if somebody's doing markups and redlining on a document, how does that fold back into like an agent's work. So that's kind of another, the last piece to this.

[14:10:49] Microphone: That's fair.

[14:11:08] System audio (Ammar Ahmed): From a product perspective.

[14:11:09] System audio (Ammar Ahmed): Um, but I think the problem is specific enough.

[14:11:15] System audio (Ammar Ahmed): And document heavy enough.

[14:11:17] System audio (Ammar Ahmed): That, you know, we can kind of Take a sort of an honest swing on this.

[14:11:23] Microphone: Okay.

[14:11:25] Microphone: Now, fair. Now, I guess from a UI perspective, because to Ryan's point, they want kind of like an out-of-the-box solution, would we do something similar? That we did for DH Pace where we just create some UI and it shows you like, I don't know, a repository of these like orders that were created and the respective amendments that had taken place after, you know, amendments came in essentially.

[14:11:48] System audio (Ammar Ahmed): We can, it's more like,

[14:11:50] System audio (Ammar Ahmed): I think we'll, we should probably answer that question with a little bit more discovery so that we can be kind of more crisp about what that means.

[14:12:01] System audio (Ammar Ahmed): If they're putting stuff in Google Docs or sorry, Google Drive, I'm assuming they're just in like Google Docs and Google Sheets.

[14:12:10] System audio (Ammar Ahmed): Is that a, what is like the

[14:12:13] Microphone: Yeah, sure. Or it's like in a DOCX and they just dump it in Google Drive. But yes, more than likely, yes.

[14:12:17] System audio (Ryan Clymer): Yeah, yeah, I think, I think

[14:12:18] System audio (Ryan Clymer): it's Word files, but they just store them there. The caveat is that they are moving to some unknown other solution next year. So she didn't want us to like rest our hopes on like a prebuilt Google Drive integration regardless, right? Like, I'm assuming it'll be something Microsoft adjacent, probably SharePoint, but that is end of life essentially for them.

[14:12:20] Microphone: Okay.

[14:12:39] System audio (Ryan Clymer): Okay, well, I

[14:12:40] System audio (Ammar Ahmed): think at least the— it's better than like the what we were anticipating, which is like a fully locked system like Epic or something that would be its own battle to figure out how to fit in within some other

[14:12:55] System audio (Ammar Ahmed): product.

[14:12:53] Microphone: Yeah.

[14:12:55] System audio (Ammar Ahmed): Um, But yeah,

[14:12:57] System audio (Ammar Ahmed): I think, you know, I think if the real thing is like figuring out that like feedback loop, the UI piece at the end should not be that part of a lift table.

[14:13:06] System audio (Ammar Ahmed): I think for us it'll be more important to kind of figure out, like workshop what the inputs, transformations, and outputs are.

[14:13:14] System audio (Rishi Srihari): And then from there, the UI is not a

[14:13:16] System audio (Ammar Ahmed): Yeah, and Rishi can correct me on this. I don't think it's as consequential of a problem. Yeah, I

[14:13:21] System audio (Rishi Srihari): think it's also like a good, like you

[14:13:23] System audio (Rishi Srihari): mentioned, more like a good forcing function for us because I think like we thus far in the documented cases we've seen, it's like somewhere in the middle of like some parts of the iteration process they might want a UI, but eventually they want to put this in their own product. But I think this is kind of like end-to-end as they're developing the agent as well as deploying it. Both of those sort of halves of this process will, will be like a UI that we give to them. So I think it's like a

[14:13:13] Microphone: Got it.

[14:13:19] Microphone: Yeah.

[14:13:38] Microphone: Yeah.

[14:13:48] System audio (Rishi Srihari): It's a good way for us to kind of scope that out more clearly with like a concrete use case that needs it. So that'd be good.

[14:13:53] Microphone: Okay, cool. So I can get a call scheduled with her.

[14:13:59] Microphone: And then I'll structure the call like I'll even ask for an amendment, right? Like, can you give me an example of these amendments and the respective orders that changed as a result of these amendments that were introduced? We could spend like an hour with her, even an hour and a half if you need it, but essentially like us presenting like a mockup of like what these document agents might look like, how this workflow would actually work behind the scenes, and then have us have her direct us on like, all right, like during this step, you should consider this, and then the output should look like X, Y, and Z, so that like when we have these files and we have examples, like we're essentially mimicking exactly what took place.

[14:14:45] Microphone: In their day-to-day, but of course that's manual and we're doing it automatically. Does that sound like a fair next step in a set of like an agenda for a call with Lane, is her name?

[14:14:52] System audio (Ammar Ahmed): It

[14:14:53] System audio (Ammar Ahmed): would.

[14:14:54] System audio (Ammar Ahmed): Vinnie, sorry, are you saying that the demo should be close to what they're doing.

[14:15:01] Microphone: I wouldn't even call it a demonstration unless you have a demonstration, but I was going to just do like a mock-up, like a slide, like doc comes in, like I already have the Atlas demo filled out. It's like the other piece, right?

[14:15:11] System audio (Ammar Ahmed): Oh,

[14:15:12] System audio (Ammar Ahmed): oh yeah.

[14:15:15] System audio (Ammar Ahmed): Yeah.

[14:15:16] Microphone: How do you illustrate that to someone without just speaking in theory, right?

[14:15:17] System audio: Well,

[14:15:20] System audio (Ammar Ahmed): I

[14:15:20] System audio (Ammar Ahmed): think the— there's 2 things there. One is like, I think maybe we should talk about like show them capabilities after we've understood After she has kind of walked

[14:15:30] System audio (Ammar Ahmed): us through like some of this stuff,

[14:15:33] System audio (Ammar Ahmed): because we can make it a little bit more, a more productive follow-up.

[14:15:29] Microphone: Okay.

[14:15:37] System audio (Ammar Ahmed): The— we don't quite have A similar use case right now that we could just say, hey, this is exactly like this, so we'll just show you that. We've done this for financial and insurance cases, but not for this type of stuff. We have an enrichment use case with PTI, but that was done in the kind of current workflows, so I don't think that's a good.

[14:16:00] System audio (Ammar Ahmed): It might just confuse her. So I would say we probably should just try to understand like what steps that she goes through and then we can kind of just like riff on it from our end and then we'll have some documents that hopefully that she can share that we can build a more directed demo.

[14:16:17] System audio (Ammar Ahmed): And then in these initial

[14:16:19] System audio (Ammar Ahmed): slides, you might just, just describe

[14:16:21] System audio (Ammar Ahmed): what a document agent can do, which is like, and we can help you with that, but not like, I think the demo should follow some discovery.

[14:16:17] Microphone: Okay.

[14:16:23] Microphone: Yeah.

[14:16:28] Microphone: Okay.

[14:16:30] Microphone: Okay, and the only outstanding question is, and perhaps you— sorry if you touched upon this and I missed it, but there is a way to retrieve it for like a file somewhere and then go back and edit that file, correct? If it's like in Google Drive?

[14:16:46] System audio (Rishi Srihari): By retrieve, do you

[14:16:47] System audio (Rishi Srihari): mean like retrieving a file that we previously outputted from the agent? Like, like essentially

[14:16:54] System audio (Rishi Srihari): like you, we've outputted

[14:16:56] System audio (Rishi Srihari): this.

[14:16:52] Microphone: Sure, yes.

[14:16:56] System audio (Rishi Srihari): Like end document that they're, they're, they're supposed to mark up and then they have a new amendment and we want to grab that document and fix it.

[14:16:56] Microphone: Yes.

[14:17:01] Microphone: Correct, yes.

[14:17:02] System audio (Rishi Srihari): Yeah, that,

[14:17:03] System audio (Rishi Srihari): that flow, I think for that

[14:17:04] System audio (Rishi Srihari): second half where amendments come in after the fact at any like not really clearly defined cadence.

[14:17:11] System audio (Rishi Srihari): I think that's something we would have to figure out anyway. So I think that's like a, that's something we can, we can work through. Yeah.

[14:17:14] Microphone: Okay.

[14:17:16] Microphone: Okay, fair enough.

[14:17:17] System audio (Rishi Srihari): Yep.

[14:17:18] Microphone: Cool.

[14:17:19] Microphone: Anything else, Ryan, that I may have missed?

[14:17:22] System audio (Ryan Clymer): No, no, no. I know there's

[14:17:24] System audio (Ryan Clymer): been 2 calls with Lane too. I don't— I just messaged you, Vinnie, but there's probably like some snippets we can pull out from Amar and Rishi to like get them familiar ahead of that call too, just so we are succinct and, you know, save any time on both ends.

[14:17:38] Microphone: Yes.

[14:17:40] Microphone: All right, cool. I'll try to get a call on the calendar sometime soon this week or early next, and yeah, I'll craft an agenda and then build a really quick slide deck and make this a very collaborative discussion with her.

[14:17:40] System audio (Ryan Clymer): Okay.

[14:17:55] System audio (Rishi Srihari): Sweet. All right,

[14:17:56] System audio (Rishi Srihari): sounds good.

[14:17:56] Microphone: Cool. Thank you for your time, guys. Appreciate it.

[14:17:57] System audio (Rishi Srihari): Thanks, thanks,

[14:17:59] System audio (Ammar Ahmed): Tim. Bye. Thanks, guys.
