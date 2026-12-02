# Reducto<> Hexware Testing Review and Next Steps

Provider: Granola · Meeting: not_q30mxfxmb1vmnp (UUID alias 70f18bd2-46e2-4532-a8f2-c7482d99a178)

Event: November 30, 2026, 10:30–11:15 a.m. Eastern calendar window. [Source](https://notes.granola.ai/d/not_q30mxfxmb1vmnp). Retrieved 2026-12-02T03:15:53.827Z.

Coverage: Complete available transcript, 43,528 characters, two exhausted pages. Labels retained verbatim; audio source is not always speaker identity. Source timestamps and labels preserved. Unidentified System audio may contain multiple people; microphone blocks include possible crosstalk/transcription artifacts. No recording media or customer sample files retrieved.

[10:31:04] Microphone: Uh, yeah, I mean, ideally what I was going to set up is, uh, hey Harshit, how are you?

[10:31:15] System audio: Hi Vinnie, I'm doing great. How about you?

[10:31:18] Microphone: Good, good. How was your weekend?

[10:31:21] System audio: Well, it was nice. Uh, how about yours? Uh, it was a Thanksgiving weekend, I think.

[10:31:26] Microphone: Yes, yes, spent some time with the family, so it was good to get a break. How are you, Santosh?

[10:31:34] System audio: Doing good, Vinnie. How are you?

[10:31:35] Microphone: I'm doing well. How was your weekend?

[10:31:42] System audio: Yeah, it was good and happy to connect now.

[10:31:47] System audio: The next steps post your Good Friday celebrations.

[10:31:48] Microphone: Yes, absolutely. So I know we have some time.

[10:31:52] System audio: It's not Black Friday.

[10:31:54] Microphone: Yes, spent a lot of money on Black Friday as we always do, right? There's nothing more American than wasting money. Um, so I— we have some time on the clock here.

[10:32:04] Microphone: So as far as an agenda is concerned, Santosh, here's what I had in mind. I brought in Abhi here, and I know, Harshit, you've been seeing great results with the testing, so I'd love to, you know, get some feedback, get understanding of, you know, in your opinion, what is missing, what's working, and if there's any remaining technical blockers so that Abhi and I can go back and resolve them in a quick manner.

[10:32:27] Microphone: And then secondly, right, I know you guys are presenting to GEE, that's excellent.

[10:32:33] Microphone: Um, I'd love to understand, you know, what is GEE looking for? What are the expectations and how best I can support you so that, you know, you're in a position Um, to look favorably in front of Jeeth. And of course, right, understanding how this fits into the broader scope of the partnership with Hexaware. Um, so Santosh and Harshit, anything specific you both wanted to discuss while we're here?

[10:33:00] System audio: Uh, yes, Vinnie.

[10:33:03] System audio: So, uh, we tested out the uh, Jit was looking on the metrics that Reducto was performing on. So we had like 2 different accuracies that we were testing Atlas on. The first one was the data extraction accuracy that the document packages uh, that the values extracted from document packages were like supposed to, uh, being supposed to be seen. And then second was the business rule validation. So for both of them, we had the ground truth prepared by our teams and like we validated them against the set of documents. So we have seen some promising and great results from Atlas.

[10:33:19] Microphone: Mm-hmm.

[10:33:36] Microphone: Okay.

[10:33:44] Microphone: Mm-hmm.

[10:33:49] System audio: Uh, in terms of data extraction accuracy, we have seen, uh, like an average of around 90% accuracies with like most of the, uh, missed Misses were present in the checkboxes and radio buttons, and that's kind of a little bit expected, but that's within our expectations. And the second one is the In the business, business rule logic implementation where like we had for the POC, we had like 91 rules, but we extended that to the entire set.

[10:34:28] Microphone: Okay.

[10:34:28] System audio: 2 of around 300 rules. We created a new workflow and tested all our documents there.

[10:34:33] Microphone: All right.

[10:34:34] System audio: So like before in the POC version, the accuracy was going around like 85%, and then when we tested it on the entire rule set, the accuracy was still close to 80%, and like that's Uh, Nate.

[10:34:50] System audio: Good and promising. So we prepared of these Test results and like and documented everything and presented them to Jit as well. So we are still waiting for his feedback from his side.

[10:35:08] System audio: I think that's most of the testing that I performed. Like, Santosh, if you like to add something, something here.

[10:35:16] System audio: Yes, yes. So Vinny, we have used your tool in terms of 2 things, like the default Platforms like extract, classify, and all.

[10:35:32] Microphone: Yep.

[10:35:33] System audio: Then we move towards the workflow.

[10:35:36] System audio: Atlas part.

[10:35:37] Microphone: Mm-hmm.

[10:35:38] System audio: And within Atlas, we were like trying to build a good user experience where we wanted to have Users to validate the fields, see side to side.

[10:35:53] System audio: And also do business rules validation.

[10:35:56] System audio: All of this were now made easy after you have given us a Customized or what you call improved way of accessing this data.

[10:36:05] Microphone: Yep.

[10:36:07] System audio: We also built our UI on top of Reducto's APIs.

[10:36:13] Microphone: Oh, wow.

[10:36:14] System audio: So that it's going to be part of our DocAI solution. So basically we wanted to use Reducto on our DocAI, which is our document processing platform for our business services and internal applications. So DocAI is now customized to use the Reducto's backend systems.

[10:36:22] Microphone: Mm-hmm.

[10:36:36] Microphone: Wow.

[10:36:38] System audio: Not, not into do extraction, now it can give us metrics like how much time it took to extract, how much time it took to do business validation, where did it go slow.

[10:36:53] System audio: For when it comes to evaluation.

[10:36:57] System audio: If we have a ground truth, so I can straight away give this application to any team, hey, you can do a self-evaluation. Like if you can first evaluate how you today give this as a ground truth and the tool first extracts and runs against the ground truth and gives you ratio. Not— you don't need to go and do manual evaluation and all. So we have built our DocAI in such a way that it, it performs the action. Also, it gives them to place where they can also evaluate the business rules that they have set, the business configuration that they have set, so that

[10:37:22] Microphone: Yeah.

[10:37:38] System audio: Initially, they can evaluate against their proven results, right? They can take Yeah.

[10:37:42] Microphone: This is really interesting. You basically built like an evaluation product on top of like our Reducto Atlas API.

[10:37:51] System audio: Yeah, because when, when we give a tool, they will ask us like, how do you measure? So what you can tell them is you will have some measured values with you.

[10:37:54] Microphone: Right.

[10:37:58] Microphone: Mm-hmm.

[10:38:00] System audio: Redo here.

[10:38:01] System audio: You can see the confidence score, or you call like the success or accuracy rate, a confidence score, everything here so that You can further, if you feel like some business rule prompts are not right, you can correct it, redo.

[10:38:13] Microphone: So let's see what's your other pick here.

[10:38:17] System audio: Improve it to the max, and then start experimenting with new documents.

[10:38:20] Microphone: Wow.

[10:38:22] System audio: So something that we want to give business users so that everybody feels like you give me a tool, how do I start using it? How do I trust it?

[10:38:22] Microphone: Okay.

[10:38:26] Microphone: Yes, Red Ball.

[10:38:32] System audio: Right, it's all in the one app that we have built, DocAI.

[10:38:35] Microphone: Wow. Powered by Reducto Atlas API. Interesting.

[10:38:39] System audio: Yes.

[10:38:40] Microphone: Okay, um, is there any way you could show us this? This is really interesting. Like, I, I thought this was simply for the mortgage underwriting use case, but it sounds like you guys went ahead and experimented with the API and ways in which I could not have imagined. That's amazing. So is there some— is there a way you could kind of demo this DocAI solution? I'd be really interested to see how this works.

[10:39:03] System audio: Harshit, is that available now? Is that up and running? Uh, yes, Santosh. Okay.

[10:39:10] System audio: Uh, but just for, uh, information that this is the, the current app that is built is currently locally hosted and it's specifically for This use case and doesn't have like other use cases integrated right now.

[10:39:23] Microphone: Yeah.

[10:39:26] System audio: I'll just show you what we have currently and then in the future it will be done.

[10:39:31] System audio: Like the integration will be done with the actual platform.

[10:39:36] System audio: So we just have a simple workflow.

[10:39:39] System audio: Like a dashboard, some simple dashboard and a place where you can build a workflow itself.

[10:39:45] System audio: So just a second to load.

[10:39:47] Microphone: It looks like former NBA player Keith Smith. What name do you use?

[10:39:53] System audio: So for your information, uh, the development instances that we use will go off host.

[10:40:01] System audio: 8 PM IST. I think he is facing some issues with that. Let him bring it up.

[10:40:05] Microphone: Yeah, no worries, no worries.

[10:40:06] System audio: Yeah, no worries.

[10:40:09] System audio: Uh, okay.

[10:40:12] System audio: Let's bring it up.

[10:40:24] Microphone: I was like, I think there's something that's— I need a guy who was Yeah, I'm thinking we do.

[10:40:39] Microphone: Keep you right here.

[10:40:51] Microphone: Yeah, I'd love to do the drink.

[10:41:03] System audio: Just give me a couple of minutes, I'll be back. Yeah, while bringing this app, so we also have similar requirements where this Reducto will be used.

[10:41:12] Microphone: Okay.

[10:41:16] System audio: So We have a requirement where you'll have emails as Inflow data input.

[10:41:25] System audio: We need to read the email attachments.

[10:41:29] System audio: And then classify the email attachments.

[10:41:32] System audio: And place it in the Data repository.

[10:41:36] Microphone: Okay.

[10:41:38] System audio: And then make, uh, Make a What do you call that? Validation against the all the attachments that were provided. Understand what is the issue reported against that particular transaction.

[10:41:53] Microphone: Okay.

[10:41:55] System audio: Then create, create an issue or a ticket.

[10:41:55] Microphone: So you're like engineering-minded campus, or are you like— you're using the— yeah, well, no, no, it's like saying something wrong. Like, oh yeah, you got

[10:42:00] System audio: And then, um, Map this summary to that ticket.

[10:42:05] System audio: So it's not— it's like a simple service desk language. It is like user sending an email to create ticket, but in banking it's like Uh, you have failed transactions or failed, uh, failures reported by the user.

[10:42:23] Microphone: Right.

[10:42:25] System audio: Coming in as email.

[10:42:27] System audio: So the email itself can have the details or it can have attachments in it.

[10:42:31] Microphone: Right.

[10:42:32] System audio: And we, we wanted to take those attachments.

[10:42:37] System audio: Read all those details in the attachments in the email and then summarize what is the issue.

[10:42:44] Microphone: Mm-hmm.

[10:42:45] System audio: And after the existing knowledge, And then map it to the right team.

[10:42:47] Microphone: Mm-hmm.

[10:42:53] System audio: And create a ticket. So this is what we have a new requirement. Basically, we are trying to explore everywhere we can use data. Passing an extraction and get a business rule run on top of it. This is one such area that we are looking at now.

[10:42:59] Microphone: Yeah, get that.

[10:43:10] Microphone: Okay.

[10:43:11] System audio (Abhi Arya): Gotcha.

[10:43:12] System audio (Abhi Arya): Santosh, one question there is, in your exploration of Atlas, did you ever get to use the agent primitive or the decision primitive that we had in the docs?

[10:43:28] System audio: Harshit.

[10:43:30] System audio: I don't believe that we have used the agent and the secondary that you have.

[10:43:36] System audio: Sorry, Abhi.

[10:43:38] System audio (Abhi Arya): Okay, gotcha. Sounds good. I was just curious if you guys were able to try that out, as it seems like that might be helpful here for this use case that Santosh walked through.

[10:43:49] System audio (Abhi Arya): Okay,

[10:43:49] System audio (Abhi Arya): we'll look into that. Uh, we only explored the, like, the workflow part that you had created and built around it.

[10:43:56] System audio: Cool.

[10:43:56] System audio (Abhi Arya): Yeah,

[10:43:57] System audio (Abhi Arya): sounds good.

[10:43:58] System audio (Abhi Arya): So right now we restricted our POC on workflows, business roles, and that scope, but we wanted to further experiment in new requirements like, uh, Getting automated ticket creation or anything that works with documents.

[10:44:15] System audio: Right, and later on this also can be extended where, uh, the insurance submission, claim submissions, and other domains. But at this point it stays with loan document processing.

[10:44:32] Microphone: Okay.

[10:44:34] Microphone: So is this a— good.

[10:44:35] System audio: Harshit? Harshit, is that feasible to bring the machine up, or do you want more time while that is on? Uh, we can discuss next item. Just a couple of minutes, and so she can continue with the discussion. I'll, I'll tell you when. Okay.

[10:44:54] Microphone: So, Santosh, this specific use case you're describing, is this something completely separate? Outside of what we've already been testing with DocAI and the loan underwriting use case?

[10:45:09] System audio: This is a new ask from one of our customers.

[10:45:11] Microphone: Okay.

[10:45:12] System audio: Uh, we, we have proposed a high-level workflow for the customer.

[10:45:18] Microphone: Yes.

[10:45:20] System audio: And we could see a potential, uh,

[10:45:21] Microphone: I think she only looks at work.

[10:45:26] System audio: Area where the Reducto and document parsing is a key Element in that workflow.

[10:45:30] Microphone: Okay.

[10:45:34] System audio: Not just, uh, see, we don't know what type of document comes in, right? We don't know what is the content in the document. Even if you have, let's say it's loan document, I know that can be, uh, W-38 or documents that are at least some standards and non-standard documents.

[10:45:35] Microphone: Understood.

[10:45:40] Microphone: Right.

[10:45:52] System audio: But when it comes to emails, it can be on known application issues or end users' side machine issues, network issue, right? So we would like to first extract the content.

[10:46:08] Microphone: Mm-hmm.

[10:46:09] System audio: But post-extracting, I can directly give the content to LLM, or if that is something that I can write rules in my workflow where This rule first validates for apps.

[10:46:24] System audio: Then next layer is services.

[10:46:26] Microphone: Right.

[10:46:28] System audio: Then, right.

[10:46:30] System audio: Or where is a problem, right? Then Accordingly, it has to move further, right? So, okay, how should it be done? Uh, let's see the app.

[10:46:34] Microphone: Yep.

[10:46:41] System audio: Uh, yes, Sandesh. Okay.

[10:46:53] System audio: So it's just a like basic application with a dashboard where we also— now we also have the option to create the workflows. So the Reducto API is being integrated here.

[10:47:04] System audio: So the simple workflow looks like, like it has a certain amount of, certain number of rules that the user wants to check.

[10:47:14] System audio: So like we have given the option to add them row by row or upload a CSV file entirely, or we also have the option to like copy from a previous workflow and like they can manually edit it.

[10:47:28] System audio: Remove certain, certain number of rules that they don't want here.

[10:47:31] System audio: So this is just the basic of the workflow creation.

[10:47:36] Microphone: Okay.

[10:47:37] System audio: Then we are giving them the option to include what documents they want, like they will have in their workflow.

[10:47:47] System audio: Actual package and they want the data extraction to be performed in them. So right now we have a total of 60 different document types that we have defined.

[10:47:56] System audio: So we are including all of them here and then we will start the mapping. So, uh, from what I believe the Reducto's actual workflow is, there we Provide all the extracted values from all the documents to process each rule.

[10:48:13] Microphone: Mm-hmm.

[10:48:14] System audio: If I'm not wrong.

[10:48:15] System audio: So here what we are trying to do is like, let's say a particular rules belong— rule belongs to, uh, let's say appraisal document.

[10:48:25] System audio: So my, like, our goal here is to use only the data extracted from the appraisal documents to validate those rules.

[10:48:32] Microphone: Um, I've seen

[10:48:34] System audio: Like, that's the, that's the goal here. So what we are doing is we will first map all of them, and then during the workflow publishing part, we will add those prompts.

[10:48:46] System audio: To specify like, hey, this is the rule, it belongs to the appraisal category, so use only the data extracted from the appraisal document.

[10:48:47] Microphone: I'm okay.

[10:48:54] System audio: That's how the mapping will work.

[10:48:56] System audio: So this mapping is currently done by an AI. So behind the scenes, an agent is doing this job.

[10:49:03] System audio: To map each of the 200+ rules to their document types. So takes a little bit of time. Oh, like this is a, like 3, for 300 rules it is doing that. So takes some time here.

[10:49:05] Microphone: Mm-hmm.

[10:49:15] Microphone: Okay.

[10:49:16] System audio: So just give it, let's give it a minute.

[10:49:19] Microphone: Oh, this is really cool. So this is for Doc AI is for internal purposes, if I heard you correctly, Harshad. Okay.

[10:49:25] System audio: Yeah, yeah.

[10:49:27] Microphone: Um,

[10:49:28] System audio: So yeah, so as you can see, like for each rule it identifies which category it belongs to and which document type is the suitable one here. So for example, this application or this rule says that those 2 different kinds of documents are required and the So The values extracted from both these documents will be included here, and the user also has the option to add multiple other document types if they want.

[10:49:54] System audio: That's— and then finally, after the user is satisfied, they can just publish this workflow.

[10:50:02] System audio: And we'll have But we'll have a new workflow created for us.

[10:50:08] System audio: So that's how I created this workflow. I have run some previous testing in here.

[10:50:16] System audio: As you can see, out of— for this is a sample package.

[10:50:21] System audio: Of like 60 pages.

[10:50:22] Microphone: Okay.

[10:50:25] System audio: It has some sample data and random values here.

[10:50:28] System audio: So like here, In the front, you can— the user would be able to see how many rules passed, failed, and needs reviewed.

[10:50:38] System audio: So all these similar to how the latest UI, a little bit similar to how the latest UI of Redacto was.

[10:50:47] System audio: Here, of course, we have the bounded box to show where exactly the values are taken from.

[10:50:54] System audio: Then we have the entire list of extracted values, which we can of course download. This was done to validate and test the accuracy of extracted values. And then there comes the ground truth comparison.

[10:51:07] System audio: To if we have any ground truth with us for the rules.

[10:51:08] Microphone: Yep.

[10:51:12] System audio: We can check here, and then we have the Ask tab. So, uh, if the user wants to know any— anything about Uh, this particular analysis of the rule logic implementation, your user can do that.

[10:51:24] Microphone: Okay.

[10:51:28] Microphone: Okay, this is really, really cool stuff.

[10:51:29] System audio: So, uh,

[10:51:34] Microphone: And just to recap what you said earlier in the discussion, right, you had mentioned that after introducing 300 rules, the accuracy as it pertains to applying the right business logic and rules to Each specific document went from 85% to 80%. Did I hear that correctly?

[10:51:54] System audio: Yeah, almost. Yeah, you can say that.

[10:51:56] Microphone: Okay.

[10:51:57] System audio: So as you can see here, for this particular document type, it went to 81.3, and actual, if you see, this is the Reducto's

[10:52:02] Microphone: Mm-hmm.

[10:52:09] Microphone: And how are you getting those numbers? Is that using an LLM as a judge?

[10:52:11] System audio: Like building.

[10:52:17] System audio: Sorry?

[10:52:17] Microphone: How are you getting those accuracy numbers? I saw like 81.3%, I believe, on the previous screen. How is— how are those numbers being calculated?

[10:52:27] System audio: So we have a subject matter expert with us, with our team. So like we gave those like packages, document packages to them like to identify their rules.

[10:52:36] Microphone: Yeah.

[10:52:38] System audio: And, uh, what should be the actual decision? We have for every rule for a document package What is the expected output in terms of pass/fail? If it is pass, what is expected in that pass? Let's say, uh, uh, In a wordings, right? So we pick the wording, we go to the, uh, results provided by Atlas, we do LLM, use LLM to make a comparison.

[10:53:10] Microphone: Understood. Got it. So LLM is a judge essentially.

[10:53:13] System audio: Yes, LLM is a jet, but not just, uh, giving the data. We give the ground truth and the data that is provided by Atlas and then make this decision out of it.

[10:53:23] Microphone: Okay, got it. Yes.

[10:53:26] Microphone: Yeah, so it's good to hear that introducing more rules only reduced the accuracy by 5%.

[10:53:37] System audio: Yeah, so this, this UI just tells us where the mismatch happened.

[10:53:43] System audio: Right, so most of it is manageable, like from what I read. So I believe if we work on the workbook publishing part, we can increase it.

[10:53:44] Microphone: We have

[10:53:52] System audio: Uh, somewhat.

[10:53:54] System audio: That's just my personal opinion, of course.

[10:53:58] System audio: Um, so that's the findings that we had for Atlas.

[10:54:04] System audio: Currently, Santosh, if you want to add anything.

[10:54:06] System audio: Yeah, so, uh, Right now.

[10:54:10] System audio: You have mentioned it is API and workflow in your response, Vinay. So what is the difference between API and workflow when you call? Let's say when I say, uh, 99% availability for API, but for workflow we have not defined so far. So how do you differentiate workflows and API when it Here, is that API you mean the extraction API, classifying API, or the Atlas API? What does it— what are the difference?

[10:54:15] Microphone: Yep.

[10:54:43] Microphone: I guess, Abhi, did you want to chime in here?

[10:54:46] System audio (Abhi Arya): Yeah, yeah, for sure.

[10:54:48] System audio (Abhi Arya): Yeah, so what we mean by that is like we have the primitives, as you mentioned, like extract API and classify API. So that's what we're kind of Calling the Reducto APIs, like the underlying primitives, and then beyond that, the Atlas API is what we mean when we say that you're like calling the workflows endpoints.

[10:55:11] System audio (Abhi Arya): Okay, so when

[10:55:13] System audio (Abhi Arya): a workflow is being

[10:55:15] System audio (Abhi Arya): executed and by some internal issues

[10:55:19] System audio (Abhi Arya): if the workflow failed So how do we rerun, or does it rescue— do we have a mechanism to pause, unpause workflows? For an example, by mistake, if I, uh, initiate a workflow with, let's say, 10,000 pages by mistake and I want to abort the operation, is that possible?

[10:55:45] System audio (Abhi Arya): Yeah,

[10:55:46] System audio (Abhi Arya): absolutely. We have a stop endpoint, so that will stop the execution just through the API.

[10:55:54] System audio (Abhi Arya): Okay, and what

[10:55:55] System audio (Abhi Arya): if, uh, the workflow fails in internal— with an internal error or something? Does it recover?

[10:56:01] System audio (Abhi Arya): Yeah,

[10:56:02] System audio (Abhi Arya): so we have durability built in there. Like, for example, if the underlying Reducto call fails for a retryable reason, then absolutely it's going to retry and keep processing. Meanwhile, if it fails for a terminal reason such as Like, let's say that the account hit like some kind of system quota or something, or there was some like non-retriable reason, then that would be surfaced and you would be able to basically re-invoke the workflow with the same inputs.

[10:56:33] System audio (Abhi Arya): Okay.

[10:56:35] System audio: And, uh, when Jit comes in, he might be interested in knowing some of this, uh, question that I'm going to discuss now. The first thing is, right now you might be using some, uh, LLM behind the scene.

[10:56:48] System audio: And if we bring in our own key, let's say Anthropic key, or since we are a partner with Anthropic and we get a discount price, will that be used and do we get an option to use our— bring our own key and get a discounted price?

[10:57:09] System audio (Abhi Arya): Yeah, that

[10:57:10] System audio (Abhi Arya): question I'm gonna have to check on with the team more broadly because it's something that, like, for example, if you were to use your own key, that would be used along with the agent node or the decision node that I mentioned. But I don't know if we've scoped out on our end a full bring your own key, though I do know this is on our roadmap, so I'll have to double-check on when the timeline for that is.

[10:57:36] System audio (Abhi Arya): Okay.

[10:57:37] Microphone: And this is Shanta, just to clarify that question, that was in response, that was questioning whether if you brought your own key for an agent node, correct?

[10:57:38] System audio (Abhi Arya): And the next one would be

[10:57:47] Microphone: Rather than like having like your own models parse and extract that. I just want to make that clarification.

[10:57:56] System audio: See, when we talk to partners, they might also use some of the models from OpenAI or Anthropic for some Validations or some, so for some business, from, for some components that work behind, and they might get charged from Anthropic and they wanted to use it as part of the

[10:57:58] Microphone: Yes.

[10:58:11] Microphone: Yes.

[10:58:23] System audio: Per call or the, what do you call that? Okay, that's part of our Pricing system, right? So if in case we bring our key, and will that cut down the overall price?

[10:58:42] System audio (Abhi Arya): Yeah, I think

[10:58:43] System audio (Abhi Arya): that's still something that we would have to check with the team on. I do think that's possible, but I want to make sure that we get you the best answer possible. So I'll follow up with them right after this call and make sure we can get you a clearer answer.

[10:58:56] System audio (Abhi Arya): Okay.

[10:58:57] System audio (Abhi Arya): Yeah.

[10:58:58] System audio (Abhi Arya): Bye.

[10:58:59] System audio: And the next thing would be like, uh, when I propose this solution, since this is going to be a SaaS model, when I propose this to my customers, what is the maximum request that can be handled? How many pages that you can process per hour?

[10:59:17] System audio (Abhi Arya): Yeah, so at least, um,

[10:59:19] System audio (Abhi Arya): like the really, the only like bottleneck I would say to this is the downstream like Reducto calls because the pages process doesn't really matter for Atlas. And downstream on Reducto, there also isn't really any limit per hour.

[10:59:37] System audio (Abhi Arya): So I think we have like a per document limit of something like, it's very high. It's around, I think, 10,000 to 15,000 pages or something along those lines. But beyond that, we don't have any other like major limits imposed per hour.

[10:59:55] System audio (Abhi Arya): I think it would be great for us to get like a representative sense of your volume. Like, I know it'll kind of vary customer to customer, but generally just knowing like how many pages you guys expect to send per hour and then how that's going to scale over time also helps us just make sure we're able to meet that and grow with that, though there's really no limits at the moment.

[11:00:20] System audio (Abhi Arya): Okay, so I don't have the numbers

[11:00:22] System audio (Abhi Arya): with me because the reason is it's usually Jit who is going to talk about max, what is the max that you can get and what is the best discount that you will give when it goes to the next year and all. So I just want to put you this question so that next time when we discuss with Jit, you will be having answers with you. Yeah, makes sense.

[11:00:45] System audio (Abhi Arya): That's right. Okay.

[11:00:45] Microphone: Yeah.

[11:00:46] System audio (Abhi Arya): Yeah, sounds good. Thank you.

[11:00:48] Microphone: I guess any other questions or thoughts on your answer? Doshi had some questions that I wanted to follow up with.

[11:00:56] System audio: Uh, yeah, 2 things.

[11:01:00] System audio: Third one is integration with Hexaware or customers.

[11:01:06] System audio: Uh, authentication system.

[11:01:09] System audio: And, uh, like a single sign-on.

[11:01:14] System audio (Abhi Arya): Multifactor authentication for users to log in. So it's like part of the organization's SAML or OAuth setup, not a

[11:01:27] System audio (Abhi Arya): Reducto-based login system.

[11:01:31] System audio (Abhi Arya): Yeah,

[11:01:31] System audio (Abhi Arya): so I guess like, for

[11:01:33] System audio (Abhi Arya): example, for your team to log into Reducto and view your credit usage and usage of Atlas, we could set up like SAML SSO, uh, with the Hexaware Auth. Okay, so when it comes to authentication,

[11:01:48] System audio (Abhi Arya): it's done.

[11:01:49] System audio: Uh, okay, APIs for integrating to my FinOps tool so that I can show all the expenditures at one place, right? So that's available, right? So I can get all this cost metrics to one place through API and keep it monitoring.

[11:02:11] System audio (Abhi Arya): Yeah, so right now, like,

[11:02:13] System audio (Abhi Arya): your cost metrics for the downstream Reducto usage is very easy to get via API. Um, and we have like a usage endpoint and you can view the usage in Reducto Studio as well, which is where you've kind of been making the API keys so far.

[11:02:30] System audio (Abhi Arya): Meanwhile, for Atlas, like, as we mentioned about the pages as well to check with the team, pricing is also something that like, or usage observability is something we're currently building out. And with that, we will have a way to get pricing easily or Like your billing state with the API. We just are still working on the shape of that system right now. Okay.

[11:02:53] System audio (Abhi Arya): In that case, if I

[11:02:55] System audio (Abhi Arya): want to show for each of the workflow execution, what are the costs that I

[11:03:01] System audio (Abhi Arya): have to incur? So it's still being

[11:03:05] System audio (Abhi Arya): built, right? Yeah, there's like, there

[11:03:08] System audio (Abhi Arya): are some hacky workarounds here. Like for example, the job IDs used by the workflow can then be grabbed and then you can check the cost of those specific jobs, but we're improving much cleaner observability and like a very clean system rather than any hacky workarounds here.

[11:03:25] System audio (Abhi Arya): Got it. So basically people will be interested

[11:03:29] System audio (Abhi Arya): to know like, uh, based on the

[11:03:31] System audio (Abhi Arya): complexity of the document, does it cost more,

[11:03:35] System audio (Abhi Arya): or any type of document the cost is going to be same? So all this can be, uh, demonstrated to my team if I can have a per-workflows cost so that I can run a complex document, 60-page document, and a simple 60-page document and show them, see, the costs are not so different, it's going to be a fixed price, or it's So how basically I want to know how this works with Reducto. So does it go like price or cost goes with complexity of the document or it's same for any type of document?

[11:04:06] System audio (Abhi Arya): Yeah, so it'll vary based on the

[11:04:08] System audio (Abhi Arya): length of the document, and I think Ryan as well, if you have any context here on like the per-page pricing and how we do that for R1, because that's what we're using for Atlas i don't remember the updated numbers here, if you know.

[11:04:25] System audio (Abhi Arya): Yeah, Vinnie can kind of handle what the

[11:04:28] System audio (Ryan Clymer): pricing numbers is, but it's a fixed price per page essentially.

[11:04:33] System audio (Abhi Arya): So I don't know if you want to drill into

[11:04:36] System audio (Ryan Clymer): specific pricing implications for R1 or Any other details here, Vinnie? But like, it is fixed, so it's not going to scale by complexity of page, purely length.

[11:04:43] Microphone: Yeah, so like all our endpoints are charged, as Ryan mentioned, like per page, and then agent usage is of course like forecasted.

[11:04:45] System audio (Ryan Clymer): Gotcha.

[11:04:54] Microphone: Um, that's like an exercise you and I will have to work on, and I think that's why Abhi asked earlier, like, what is the expected volume for this internal use case that you're referencing with DocAI? Um, and I'd imagine in the future, Santosh, on a customer-by-customer basis, like, will there be specific pricing options for each individual project and statement of work you are engaged with on a you know, on the customer side.

[11:05:20] System audio: Mm-hmm.

[11:05:23] System audio: Got it.

[11:05:25] Microphone: Um, I guess, Santosh, anything else you wanted to inquire about?

[11:05:33] System audio: Yeah, I'm good actually. I just want to— I got most of the answers. So usually when I join call with Jed, so these are some of the questions that he put in front to know, like how do he see these apps ability to put in front of customers, like does it serve million pages per hour or something like that? He tried to figure out, so what's the max capacity that you have tried so far and what's the pricing that comes? Does it give benefit when it goes with number of pages or committed commitment for a year. So this kind of questions comes in. So I just want to put you this context so that you will, you will also come prepared and, uh, it's going to have— we have one call that makes the decision.

[11:05:37] Microphone: Yep.

[11:05:48] Microphone: Yeah.

[11:06:13] Microphone: Yeah.

[11:06:18] Microphone: Understood. So, um, that then I appreciate the transparency in directing us in the right path.

[11:06:26] Microphone: Uh, so I think it makes sense for us to just reconvene internally just to put kind of a presentation together. And I'd love to run that with you so that we're putting ourselves in the best position in front of Jeeth. Um, because what Harshit showed as well, like, it looked very impressive, but there's like also other solutions we have, like DocAgents, that we haven't even discussed that I think would serve the validation use case you described earlier, Santosh. Which essentially is, you know, something we can support and something we have been supporting for some of our other customers. For this DocAI internal use case, is there anything remaining On your end that needs to be satisfied to formulate a partnership between Hexaware and Reducto?

[11:07:16] System audio: At this point, uh, oh, we are fine for Hexaware's requirement, but when it comes to customer, uh, if you have any connectors, let's say you have a connector with S3 or any other storage platforms where you can automatically pull new files and then start processing and pushing the data to a database.

[11:07:21] Microphone: Yes.

[11:07:40] Microphone: Yep.

[11:07:41] System audio: Uh, So in such cases, connectors will be really helpful. The reason is here we take the responsibility to keep monitoring data. So, and then when a new file comes in or a file changes, we are supposed to trigger the workflow but we wanted to see if there are any connectors that workflow has.

[11:08:04] System audio: So that we just build a workflow, attach the source.

[11:08:08] System audio: Then workflow runs when there is a change in the source.

[11:08:12] Microphone: Like Google Drive or an S3 bucket, for example.

[11:08:12] System audio: Directory.

[11:08:14] System audio: Yeah.

[11:08:16] Microphone: Uh, Abhi, don't we support a number of those, inclusive Google Drive?

[11:08:20] System audio: Yeah, yeah.

[11:08:22] System audio (Abhi Arya): So We

[11:08:24] System audio (Abhi Arya): support Google Drive fully. And then what we're also building out kind of on the API side is a lot of flexibility around connectors. So for example, if it was a bucket that you needed or if it was any other specific like custom connectors into your systems, we'd be easily able to build those and help support those buildouts as well. Okay, no problem. So, so this is also one of

[11:08:49] System audio (Abhi Arya): the impressive things that other vendors bring in. So not as a document parser, uh, Let's say we were evaluating a web search or a web search tool recently where they were able to bring in

[11:09:05] System audio: That.

[11:09:06] System audio: Ability to go and bring paid subscription page web pages as well. So like we want to see what are the values other than a regular parsing tool does Reducto can bring in so that that adds value when it comes Uh, when I speak to JIT, right, this is not just one other tool, so we can also do XYZ, right? So we focused the entire program so far on Doing the accuracy validation and address. Now those things are done. So as a next step, So when he comes and asks me, uh, yes, let's go, what do you think different? So I can put it up front or I can say like, yeah, they can come prepared. There's a slide presentation from Vinnie on the next call where you can see all this, uh, Roadmap for Redacto, and that has a lot of items coming up, right? So

[11:09:54] Microphone: Got it. Yeah, we have a lot of things on the roadmap. So it sounds like, Santosh, it would be helpful to come prepared with a product roadmap, what we are building, what we have built, and what we intend to build in the next 3 to 6 months.

[11:10:08] System audio: Okay.

[11:10:10] System audio: That's all I have for today. Uh, it was a nice conversation with Abhi and Andrea.

[11:10:14] Microphone: Yeah, absolutely. Now I guess from, uh, for this particular DocAI use case, it sounds like we've met the criteria. What are the remaining steps to formulate a partnership with Hexaware aside from presenting to Jeeth? I'm still kind of— Go ahead.

[11:10:22] System audio: Yes.

[11:10:31] System audio: So once, yeah, once the commercials were done, uh, we will be, uh, talking about getting the We will involve the finance and procurement team with you who will start discussing with you about the payments and subscription details and the rest of the— so Uh, so my part is done here, right? So from here it's Jit who will take a decision and involve the procurement team.

[11:11:03] System audio: Who will be dealing with you on what type of agreement you and JIT come in?

[11:11:09] Microphone: Okay, so Jeeth is ultimately the decision maker as far as commercials are concerned.

[11:11:17] Microphone: Okay.

[11:11:17] System audio: Yes.

[11:11:19] Microphone: Understood. So what I would need help from, from you, Santosh, is like the expected monthly document volume.

[11:11:29] Microphone: Or pages, I should say, for this internal use case, then I can come back with an expected, you know, price range for this particular use case.

[11:11:40] Microphone: And I guess from your experience, Santosh, working with procurement and finance, would it be unreasonable to have this finalized and have a signed agreement by December 23rd?

[11:11:59] System audio: I think it's quite difficult, but we can push, uh, citing that if we miss this window, then it might go to mid of Jan. We can get it done, but the thing is, uh, getting JIT This week is difficult. He's in US and he's in AWS Connect now.

[11:12:21] Microphone: Oh yeah, he's a read event, correct?

[11:12:23] System audio: He's in this event now, uh, so once he's back, we should be having this meeting again.

[11:12:31] Microphone: Okay.

[11:12:32] System audio: So which means we'll go with him next week.

[11:12:38] System audio: We are losing one more week now.

[11:12:40] Microphone: Okay.

[11:12:42] Microphone: Um,

[11:12:43] System audio (Abhi Arya): Do

[11:12:43] System audio (Abhi Arya): you, do you think, uh, why do you think December

[11:12:47] System audio (Abhi Arya): 23rd is a so very important date for you? Is there anything that you want to have as a launch partner or something?

[11:12:55] Microphone: Yeah, yeah, absolutely. Um, yeah, of course, right? I, you know, we value the relationship with Hexaware. Um, there's a lot of exciting things working, uh, you guys are working on. So the sooner we can get that partnership finalized, the sooner we can work on some You know, customer projects together. And secondly, it's our end of fiscal year, um, so we obviously incentivize to, you know, formulate partnerships before the end of the calendar year.

[11:13:22] System audio: Okay, then let's do one thing. You give me your questions, I will, uh, get the Answers for your number of pages and usage expectation from our side, and give me your calendar.

[11:13:35] Microphone: Yep.

[11:13:38] System audio: I'll share it with Jim and get a best slot as soon as possible.

[11:13:45] System audio: So that the commercials were discussed and we'll work towards the procurement.

[11:13:48] Microphone: Yep. Okay, let's do that if you can get a slot sometime next week. In the meantime, I'll create a presentation that I think, you know, would be appropriate to have ready for to review.

[11:14:03] Microphone: And I'd love to get your take on that so that we can make iterations and adjustments as needed.

[11:14:10] System audio: Okay, no problem.

[11:14:11] Microphone: Okay.

[11:14:12] System audio: We can work together.

[11:14:13] Microphone: Great.

[11:14:14] Microphone: Um, any other questions, Ryan, Abhi?

[11:14:18] System audio: That's all from my end.

[11:14:19] Microphone: Okay, great.

[11:14:21] Microphone: Um, yeah, and Harshit, at some point we should definitely connect. I think there's a lot of different ways we can help, you know, optimize that DocAI solution. Um, so I'm looking forward to working with you on that project.

[11:14:32] System audio: Uh, yeah, sure, Vinnie, that would be really great.

[11:14:35] Microphone: Excellent. Um, but I'm glad the results were favorable and I'm glad you guys enjoyed the experience. Um, and so I look forward to this partnership with you guys.

[11:14:45] System audio: Appreciate it. Thank you, Vinnie. Thank you all.

[11:14:47] Microphone: Take care.

[11:14:48] System audio: Thank you.
