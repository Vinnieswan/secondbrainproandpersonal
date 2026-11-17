# WPP — October 6, 2026 — Attio transcript capture

Provider: Attio get-call-recording.
Meeting ID: 6c8d5941-037b-4d77-8bf0-1634f6572254.
Recording ID: cb0709d4-b2a3-4885-b4e9-9393c794afce.
Event start: 2026-10-06T16:02:25.113Z.
Retrieved: November 17, 2026, America/New_York.
Coverage: full transcript text returned by the provider, not recording media. Same meeting as the separately archived October 6 Gong source; provider transcriptions may differ.

```text
meeting_title: Vinnie Vaswani - 30 mins
status: finished
started_at: "2026-10-06T16:02:25.113Z"
finished_at: "2026-10-06T16:40:54.531Z"

speaker|line|start|end
VINNIE|Hey, Tom. How you down?|0:00|0:03
Tom Kelshaw|Yep. G'day, Vinnie. I can see you. Hi, Joseph. Nice|0:03|0:07
Tom Kelshaw|to see you. All right.|0:07|0:08
Joseph Solutions Eng|Good to see you.|0:08|0:09
Tom Kelshaw|Um, what are we, uh, what are we talking about|0:09|0:12
Tom Kelshaw|on this, Vinnie? I gave you some invoices.|0:12|0:14
VINNIE|Yeah.|0:14|0:15
Tom Kelshaw|You were gonna see if you could read them. You|0:15|0:16
Tom Kelshaw|were gonna see how you would do on, like, a|0:16|0:18
Tom Kelshaw|one-shot, like what the pipeline could do.|0:18|0:21
VINNIE|Yep.|0:21|0:21
Tom Kelshaw|And then where we wanna move forward, I'm gonna see|0:21|0:24
Tom Kelshaw|how we plug you into our new architecture.|0:24|0:27
VINNIE|All right. Yeah, perfect. Uh, so yes, we took your|0:27|0:31
VINNIE|documents, uh, created some pipelines. As far as an agenda|0:31|0:35
VINNIE|is concerned, I was thinking we spend kinda the first|0:35|0:38
VINNIE|half... Uh, Joseph, by the way, is a solutions engineer|0:38|0:42
VINNIE|I work with on a lot of the client engagements.|0:42|0:44
VINNIE|Joseph, you wanna say hello?|0:44|0:46
Joseph Solutions Eng|Yeah, it's good to meet you. Um-|0:46|0:47
Tom Kelshaw|Yep. Good to meet you, Joseph.|0:47|0:49
Joseph Solutions Eng|That's all. Yep.|0:49|0:50
VINNIE|And so taking the first half just understanding, you know,|0:50|0:53
VINNIE|what we build, why we built it that way. Um,|0:53|0:58
VINNIE|having you review the outputs, and then the second half|0:58|1:01
VINNIE|just understanding, let's say, you know, testing what would need|1:01|1:06
VINNIE|to be true for this to be successful and any|1:06|1:09
VINNIE|remaining questions. But Tom, anything specific you wanted to talk|1:09|1:13
VINNIE|about while we're here?|1:13|1:14
Tom Kelshaw|No, just like, yeah, basically the thing that we're looking|1:14|1:18
Tom Kelshaw|at is one-shot success percentage.|1:18|1:22
VINNIE|Yep.|1:22|1:22
Tom Kelshaw|And what does it take beyond one shot? How does|1:22|1:26
Tom Kelshaw|a, like, a recursive loop, like how does a improvement|1:26|1:29
Tom Kelshaw|loop, how does a feedback loop work if and when|1:29|1:31
Tom Kelshaw|that's required? And I assume it's required in some, some|1:31|1:35
Tom Kelshaw|point. Um, but what do we need to do to,|1:35|1:40
Tom Kelshaw|one, make it be required less and less so that,|1:40|1:43
Tom Kelshaw|you know, we get better and better at, at first|1:43|1:46
Tom Kelshaw|sh- first pass extractions. So how do we work with|1:46|1:49
Tom Kelshaw|you to design our architecture, or how do we work|1:49|1:52
Tom Kelshaw|with Reducto so that what we see when we pass|1:52|1:55
Tom Kelshaw|you bunch of different PDFs of various quality, that what|1:55|2:00
Tom Kelshaw|we see is, uh, the best we can get? And|2:00|2:04
Tom Kelshaw|if it's not good enough, like if it's not 100%,|2:04|2:08
Tom Kelshaw|great, how do we get to 100%?|2:08|2:10
VINNIE|Okay. Great.|2:10|2:11
Tom Kelshaw|What do we need to do, you know?|2:11|2:13
VINNIE|And just to recap just some of the problem sets,|2:13|2:16
VINNIE|I know Joseph is being pulled in here. Um, part|2:16|2:20
VINNIE|of the reason why we're even engaging in the first|2:20|2:22
VINNIE|pa- first place is that, if I heard you correctly,|2:22|2:25
VINNIE|50% of all the invoices come in heterogeneous formats, different|2:25|2:29
VINNIE|languages, they're all over the place, and ultimately you're trying|2:29|2:32
VINNIE|to capture what every market needs so that there's less|2:32|2:37
VINNIE|manual intervention and, uh, less retooling and reconfiguration to have|2:37|2:42
VINNIE|those invoices be paid in a timely fashion. Is that|2:42|2:46
VINNIE|in a nutshell? Anything I missed, perhaps?|2:46|2:47
Tom Kelshaw|Good, yeah, pretty much. So, uh, the, the important data|2:47|2:50
Tom Kelshaw|points on any invoice are market specific, right? Like some|2:50|2:55
Tom Kelshaw|markets really care about IBAN numbers in Europe, some don't.|2:55|2:59
Tom Kelshaw|They don't use them, they don't care about them, but|2:59|3:01
Tom Kelshaw|some must have them. So we can, you know, we|3:01|3:04
Tom Kelshaw|can generate what the schema is that we need. We|3:04|3:07
Tom Kelshaw|typically do. We have a schema, we put it into|3:07|3:09
Tom Kelshaw|a JSON file, we extract stuff, we fill it, put|3:09|3:13
Tom Kelshaw|it into a database. So, you know, but the, but|3:13|3:16
Tom Kelshaw|it is different in every use case. We have, uh,|3:16|3:20
Tom Kelshaw|little copies. We have a central brain in our document|3:20|3:25
Tom Kelshaw|processing architecture.|3:25|3:27
VINNIE|Mm-hmm.|3:27|3:27
Tom Kelshaw|And then we have just copies of configs of what|3:27|3:30
Tom Kelshaw|matters in each of those use cases, which can be|3:30|3:32
Tom Kelshaw|different across media channels, so television versus digital, search versus|3:32|3:39
Tom Kelshaw|print. The invoices of those look really different, and what|3:39|3:42
Tom Kelshaw|we care about can be different.|3:42|3:44
VINNIE|Mm-hmm.|3:44|3:44
Tom Kelshaw|One market might use work order numbers. The other might|3:44|3:48
Tom Kelshaw|use a thing called a buy ID. The other might|3:48|3:50
Tom Kelshaw|use a thing called a purchase order number or a|3:50|3:52
Tom Kelshaw|PO. Some may have none of those. So the, the|3:52|3:57
Tom Kelshaw|schema of what we're trying to extract is different and|3:57|3:59
Tom Kelshaw|is defined in, you know, code when we set up|3:59|4:02
Tom Kelshaw|a new market.|4:02|4:03
VINNIE|Mm-hmm.|4:03|4:03
Tom Kelshaw|And then what we need to do is figure out|4:03|4:05
Tom Kelshaw|how we tell Reducto to extract these values, and pay|4:05|4:10
Tom Kelshaw|special attention to them because they're important.|4:10|4:13
VINNIE|Yeah.|4:13|4:14
Tom Kelshaw|Yeah.|4:14|4:14
VINNIE|Uh, perfect. Yeah.|4:14|4:16
Tom Kelshaw|So you've got the schema here. You've got, I think,|4:16|4:17
Tom Kelshaw|the idea. Yep. Cool.|4:17|4:19
VINNIE|Yep. So for today's demonstration, we simply took each of|4:19|4:24
VINNIE|those invoices and created separate pipelines for each language, partly|4:24|4:28
VINNIE|because, A, in the interest of time, um, and B,|4:28|4:32
VINNIE|I think it kinda gives you an understanding of, like,|4:32|4:34
VINNIE|you know, what the different schemas are doing. How I|4:34|4:38
VINNIE|envision this, Thomas, is you just get a set of|4:38|4:42
VINNIE|invoices probably coming in in packets, or they come ad|4:42|4:45
VINNIE|hoc. It gets parsed su- successfully.|4:45|4:47
Tom Kelshaw|Yeah. Uh, 95% of them, like... Well, 100% of the|4:47|4:52
Tom Kelshaw|ones that we need to worry about come via email-|4:52|4:57
VINNIE|Okay|4:57|4:57
Tom Kelshaw|... or booking boxes. The ones we can download via|4:57|5:01
Tom Kelshaw|portals also come with structured data like manifests, like a|5:01|5:05
Tom Kelshaw|CSV file of everything that's in there, and then we|5:05|5:08
Tom Kelshaw|don't need Reducto, right? That's fantastic.|5:08|5:09
VINNIE|Right.|5:09|5:09
Tom Kelshaw|Or we have e-invoicing starting to become more popular, but|5:09|5:13
Tom Kelshaw|not popular enough- ... in EU where there's, like, an|5:13|5:16
Tom Kelshaw|XML file or whatever that's sent along. Great, great. Sweet.|5:16|5:20
VINNIE|Exactly.|5:20|5:20
Tom Kelshaw|Don't have to... This is just for parsing of invoices.|5:20|5:23
VINNIE|Mm-hmm.|5:23|5:23
Tom Kelshaw|And then, look, we will have other use cases. We|5:23|5:25
Tom Kelshaw|will potentially talk to you separately about, like, document parsing|5:25|5:29
Tom Kelshaw|for legal, for other unstructured data, but for now, just|5:29|5:32
Tom Kelshaw|invoices is our-|5:32|5:33
VINNIE|Yep|5:33|5:34
Tom Kelshaw|... majority use cases.|5:34|5:35
VINNIE|And how it, for the invoices is it gets parsed|5:35|5:38
VINNIE|and then split based on languages, and then it gets|5:38|5:41
VINNIE|routed to the appropriate schema. But I just wanna clarify|5:41|5:44
VINNIE|today, we've created separate pipelines for each language. That's-|5:44|5:47
Tom Kelshaw|Yeah, cool. And, and typically the pipelines are attached to|5:47|5:50
Tom Kelshaw|the mailbox, right? We don't have one mailbox for the|5:50|5:52
Tom Kelshaw|world.|5:52|5:53
VINNIE|Right.|5:53|5:53
Tom Kelshaw|We've got luckily multiple mailboxes in each country for each|5:53|5:56
Tom Kelshaw|use case. So the mailbox will inform the schema. We|5:56|5:59
Tom Kelshaw|don't need to, in reality, don't really need to deduce|5:59|6:03
Tom Kelshaw|that much. Although we get, do get mailboxes that get-|6:03|6:08
Tom Kelshaw|We have some mailboxes that get different invoice types with|6:08|6:10
Tom Kelshaw|different schemas and different languages sent to them. Absolutely. Yeah.|6:10|6:13
VINNIE|Got it. I guess, Joseph, did you wanna showcase some|6:13|6:16
VINNIE|of these pipelines and just walk them through-|6:16|6:17
Joseph Solutions Eng|Yeah|6:17|6:18
VINNIE|... both?|6:18|6:18
Joseph Solutions Eng|Totally.|6:18|6:19
Tom Kelshaw|Yeah. Go for it.|6:19|6:19
Joseph Solutions Eng|So I'm showing you right now a spreadsheet where each|6:19|6:23
Joseph Solutions Eng|of these groups are different markets.|6:23|6:25
Tom Kelshaw|Yep.|6:25|6:25
Joseph Solutions Eng|And you s- you supplied us with document examples, and|6:25|6:28
Joseph Solutions Eng|I grouped them together. Um, we have a model that|6:28|6:31
Joseph Solutions Eng|can group these for you. So in production, you don't|6:31|6:34
Joseph Solutions Eng|do any, any pro- post-pro- uh, pre-processing at all. You|6:34|6:36
Joseph Solutions Eng|just drop the documents in, it does it out for|6:36|6:38
Joseph Solutions Eng|you. The way I set this up was that for|6:38|6:42
Joseph Solutions Eng|each of these studios, this applies to the USA AP|6:42|6:45
Joseph Solutions Eng|digital market.|6:45|6:47
Tom Kelshaw|Yep.|6:47|6:47
Joseph Solutions Eng|But if you want, we can just have one schema|6:47|6:49
Joseph Solutions Eng|in totality. It's totally up to you. Uh, whichever one|6:49|6:52
Joseph Solutions Eng|floats your boat better. And you'll see here that all|6:52|6:55
Joseph Solutions Eng|these PDFs look different.|6:55|6:57
Tom Kelshaw|Yep.|6:57|6:58
Joseph Solutions Eng|But the configuration looks the same.|6:58|7:01
Tom Kelshaw|Yep.|7:01|7:01
Joseph Solutions Eng|So no matter what the layout looks like, we're gonna|7:01|7:04
Joseph Solutions Eng|get the right information.|7:04|7:06
Tom Kelshaw|Yep.|7:06|7:06
Joseph Solutions Eng|So you can see here, it's like, uh, maybe pull|7:06|7:09
Joseph Solutions Eng|up a random one here. Um, yeah, there you go.|7:09|7:12
Joseph Solutions Eng|So you can see that we're getting all these different|7:12|7:14
Joseph Solutions Eng|invoice numbers. This is just a first pass, so if|7:14|7:17
Joseph Solutions Eng|you see anything wrong, like we can totally optimize-|7:17|7:19
Tom Kelshaw|Yeah, so tell me about that though|7:19|7:20
Joseph Solutions Eng|... to make we're sure getting everything with the value|7:20|7:22
Tom Kelshaw|Is, is it here in Studio? So you've put the|7:22|7:24
Tom Kelshaw|schema in. It's, it's done the bounding boxes on what|7:24|7:28
Tom Kelshaw|it thinks it's found, so it thinks it's found an|7:28|7:31
Tom Kelshaw|invoice number there. It thinks it's found a date. It|7:31|7:35
Tom Kelshaw|thinks it's found some line items. It thinks it's found|7:35|7:38
Tom Kelshaw|tax, et cetera, et cetera, right?|7:38|7:40
Joseph Solutions Eng|Yeah.|7:40|7:41
Tom Kelshaw|And this is like first pass. And then what... Let's|7:41|7:43
Tom Kelshaw|say it got it wrong. Let's say for whatever reason,|7:43|7:47
Tom Kelshaw|Skye, um, uh, you know, gets the invoice, the invoice|7:47|7:54
Tom Kelshaw|number that it found-|7:54|7:55
Joseph Solutions Eng|Sure|7:55|7:55
Tom Kelshaw|is ... wrong, and it's really that big underlined one|7:55|7:57
Tom Kelshaw|in the middle. Whatever. Let's pretend.|7:57|8:00
Joseph Solutions Eng|Sure.|8:00|8:00
Tom Kelshaw|Um, would I just change, like the same thing as|8:00|8:04
Tom Kelshaw|regular training and all, and any type of thing, I|8:04|8:06
Tom Kelshaw|could just click on the schema and change it? Is|8:06|8:09
Tom Kelshaw|that in configuration?|8:09|8:11
Joseph Solutions Eng|So there's two approaches to this. Number one is you|8:11|8:15
Joseph Solutions Eng|could just rerun it and see if that changes anything.|8:15|8:18
Joseph Solutions Eng|Um, there's no retraining whatsoever, so I can just run,|8:18|8:23
Joseph Solutions Eng|run this right now.|8:23|8:24
Tom Kelshaw|Mm-hmm.|8:24|8:24
Joseph Solutions Eng|We didn't do any training on your documents whatsoever.|8:24|8:26
Tom Kelshaw|Yeah.|8:26|8:26
Joseph Solutions Eng|Our models just have seen so many different document types-|8:26|8:30
Tom Kelshaw|Mm-hmm|8:30|8:30
Joseph Solutions Eng|... all the way from the finance industry, to architecture,|8:30|8:33
Joseph Solutions Eng|to doctors' medical handwritten notes. So even like the craziest|8:33|8:37
Joseph Solutions Eng|handwriting, we have seen and we can do very well.|8:37|8:40
Joseph Solutions Eng|Uh, and because of that, that empowers our other use|8:40|8:42
Joseph Solutions Eng|cases, like for invoice extraction, to do very strong as|8:42|8:45
Joseph Solutions Eng|well. So we'd be very actually shocked if we got|8:45|8:48
Joseph Solutions Eng|this wrong. Um, we obviously can't promise you 100% confidence,|8:48|8:52
Joseph Solutions Eng|but we very rarely find issues where it's normal plain|8:52|8:55
Joseph Solutions Eng|text like this that we're getting it wrong. In terms|8:55|8:58
Joseph Solutions Eng|of the citations, um, I mean, you can see how,|8:58|9:01
Joseph Solutions Eng|how good the citations are. Uh, let me just pull|9:01|9:04
Joseph Solutions Eng|up on a, a random one here. So that's the|9:04|9:08
Joseph Solutions Eng|date, you know, 2026 01.|9:08|9:10
Tom Kelshaw|Yep.|9:10|9:11
Joseph Solutions Eng|That's the invoice number right here. So, like, w- the|9:11|9:13
Joseph Solutions Eng|only way that we can essentially give you confidence is|9:13|9:16
Joseph Solutions Eng|if we test on your data, we showcase that we're|9:16|9:19
Joseph Solutions Eng|getting near 100% accuracy.|9:19|9:21
Tom Kelshaw|Yeah, which we can do. We can do.|9:21|9:22
Joseph Solutions Eng|Yeah.|9:22|9:22
Tom Kelshaw|We can give you 5,000 invoices with the golden set,|9:22|9:25
Tom Kelshaw|you know. Absolutely.|9:25|9:26
Joseph Solutions Eng|Sure.|9:26|9:27
Tom Kelshaw|Yeah.|9:27|9:27
Joseph Solutions Eng|Yeah, what- whatever's gonna give you the most confidence to|9:27|9:29
Joseph Solutions Eng|trust my platform.|9:29|9:31
Tom Kelshaw|Yep. Can do.|9:31|9:33
Joseph Solutions Eng|Yep. And then moving forward into, like later down the|9:33|9:36
Joseph Solutions Eng|line, like let's say the short-term goal is, let's just|9:36|9:38
Joseph Solutions Eng|implement this into your system, make sure we're getting the|9:38|9:41
Joseph Solutions Eng|right values. But separately, maybe in a couple months from|9:41|9:44
Joseph Solutions Eng|now, we have a separate product- Yeah, yeah ... that|9:44|9:46
Joseph Solutions Eng|can do a feedback loop for you to catch any|9:46|9:48
Joseph Solutions Eng|of those misses and then improve maybe the schema descriptions.|9:48|9:51
Tom Kelshaw|Yeah, that's, that's kind of like the key part for|9:51|9:53
Tom Kelshaw|us is... And maybe because we are old school and|9:53|9:57
Tom Kelshaw|run systems that get it wrong, we want the ability|9:57|10:01
Tom Kelshaw|to take where we have corrected it in a side-by-side|10:01|10:06
Tom Kelshaw|system, right?|10:06|10:07
Joseph Solutions Eng|Exactly.|10:07|10:07
Tom Kelshaw|We've got a side-by-side review system. Someone's eyeballing it. They're|10:07|10:10
Tom Kelshaw|like, "Nope, the invoice number was, for whatever reason, this,|10:10|10:13
Tom Kelshaw|not the one that you discovered." And then what we|10:13|10:17
Tom Kelshaw|currently have is we grab that JSON, and we said|10:17|10:20
Tom Kelshaw|invoice, and we grab the change log, and we say,|10:20|10:22
Tom Kelshaw|"Invoice number was actually this," and we send that back|10:22|10:25
Tom Kelshaw|currently to a bit of a... It's not the most|10:25|10:29
Tom Kelshaw|elegant way, but we send that back currently to the|10:29|10:31
Tom Kelshaw|current provider, and it sets up- Yeah ... the change,|10:31|10:34
Tom Kelshaw|the retrain, and it, it, it finds the box. Basically,|10:34|10:38
Tom Kelshaw|it says, "Well, the invoice number was actually 12345." "Oh,|10:38|10:42
Tom Kelshaw|here's a thing that says 12.235." That's the invoice, and|10:42|10:46
Tom Kelshaw|you say, "Yep," hit and hit Retrain.|10:46|10:48
Joseph Solutions Eng|Yeah.|10:48|10:48
Tom Kelshaw|Uh, we'd love not to do that. We would love|10:48|10:51
Tom Kelshaw|just to-|10:51|10:52
Joseph Solutions Eng|Mm-hmm|10:52|10:52
Tom Kelshaw|... we'd love not to hit the Retrain button. We'd|10:52|10:54
Tom Kelshaw|love just to send the feedback loop back and have|10:54|10:56
Tom Kelshaw|your system, like, get it and figure it out.|10:56|10:58
Joseph Solutions Eng|Yep. Totally.|10:58|10:59
Tom Kelshaw|Um, but that also might not even be required. Maybe|10:59|11:03
Tom Kelshaw|you don't get it wrong enough for us to have|11:03|11:04
Tom Kelshaw|a retrain loop. I don't know. We need to see,|11:04|11:07
Tom Kelshaw|right?|11:07|11:08
Joseph Solutions Eng|Yeah.|11:08|11:08
Tom Kelshaw|Yeah.|11:08|11:08
Joseph Solutions Eng|Something on the technical level, um, we do something called,|11:08|11:12
Joseph Solutions Eng|uh, speculative decoding. Basically, what that means is we actually|11:12|11:15
Joseph Solutions Eng|have multiple models running underneath on this same text string,|11:15|11:20
Joseph Solutions Eng|and then we produce 10 possibilities for what this character|11:20|11:23
Joseph Solutions Eng|is, and then an even stronger, bigger VLM choosing from|11:23|11:28
Joseph Solutions Eng|those 10 options and verifying against the actual image. So|11:28|11:32
Joseph Solutions Eng|it's very rare that we get something wrong, actually. We,|11:32|11:34
Joseph Solutions Eng|we've built a really strong inference system, uh, and also|11:34|11:37
Joseph Solutions Eng|our pre-training with from medical to lease documents to extraction|11:37|11:40
Joseph Solutions Eng|invoices.|11:40|11:42
Tom Kelshaw|Yeah.|11:42|11:42
Joseph Solutions Eng|We've done so many types of documents that we rarely|11:42|11:44
Joseph Solutions Eng|get it wrong.|11:44|11:44
Tom Kelshaw|All right.|11:44|11:44
Joseph Solutions Eng|And then to your point earlier, um, notice how we|11:44|11:47
Joseph Solutions Eng|defined invoice_number here.|11:47|11:50
Tom Kelshaw|Yep.|11:50|11:50
Joseph Solutions Eng|And in the description, we never say, like, invoice.no or|11:50|11:54
Joseph Solutions Eng|something, but on this page here it says invoice-|11:54|11:57
Tom Kelshaw|Yeah|11:57|11:57
Joseph Solutions Eng|... no.|11:57|11:58
Tom Kelshaw|Yeah. Yeah.|11:58|11:58
Joseph Solutions Eng|So we, we get that. Um-|11:58|12:00
Tom Kelshaw|Yeah|12:00|12:00
Joseph Solutions Eng|... as long as the lexical definition is the same|12:00|12:02
Joseph Solutions Eng|or we describe it in a way that-|12:02|12:04
Tom Kelshaw|Yep|12:04|12:04
Joseph Solutions Eng|... a human would understand, we'll be able to pull|12:04|12:05
Joseph Solutions Eng|it out.|12:05|12:06
Tom Kelshaw|So that's... Yeah. So that gets tricky when you get|12:06|12:09
Tom Kelshaw|into other languages. I mean, tricky for me, not tricky|12:09|12:11
Tom Kelshaw|if you're French, but, like- When you go into France,|12:11|12:15
Tom Kelshaw|right?|12:15|12:16
Joseph Solutions Eng|Yeah.|12:16|12:17
Tom Kelshaw|This, this one. Great example. All right. Do you know,|12:17|12:22
Tom Kelshaw|do you know what HT means?|12:22|12:24
Joseph Solutions Eng|No, what does that mean?|12:24|12:25
Tom Kelshaw|It means without tax, before tax, right?|12:25|12:29
Joseph Solutions Eng|Oh.|12:29|12:30
Tom Kelshaw|Or-|12:30|12:31
Joseph Solutions Eng|It's an L|12:31|12:31
Tom Kelshaw|... HOR is French for before or without or outside|12:31|12:35
Tom Kelshaw|of. So PU is per... Ugh, no price, pre-unité, unit|12:35|12:46
Tom Kelshaw|price, pre-unité, like Grand Prix. Prix, pre-unité. HT hors taxation.|12:46|12:55
Tom Kelshaw|So the pre-tax amount, subtotal amount, yeah, sure. Subtotal is|12:55|13:04
Tom Kelshaw|pre-tax, so it got it right.|13:04|13:06
Joseph Solutions Eng|Mm-hmm, mm-hmm.|13:06|13:06
Tom Kelshaw|But it is... Like, it got it right, so maybe|13:06|13:10
Tom Kelshaw|it, it understands under the hood and we don't. That's|13:10|13:12
Tom Kelshaw|fine. That's why LLMs are great, right? They-|13:12|13:14
Joseph Solutions Eng|Mm-hmm|13:14|13:14
Tom Kelshaw|... they get all this shit. So it got IBAN.|13:14|13:17
Tom Kelshaw|So HT, it's just, like, where... And then TTC means|13:17|13:22
Tom Kelshaw|something taxation comple- complete, with tax.|13:22|13:26
Joseph Solutions Eng|Okay.|13:26|13:26
Tom Kelshaw|Right?|13:26|13:27
Joseph Solutions Eng|Yeah.|13:27|13:27
Tom Kelshaw|So it... I'm ass- I assume it's gonna get it|13:27|13:29
Tom Kelshaw|right. It's just that when you get to French, 'cause|13:29|13:31
Tom Kelshaw|the words are longer than English-|13:31|13:34
Joseph Solutions Eng|Yeah|13:34|13:34
Tom Kelshaw|... the way that... I find the way that fucking|13:34|13:36
Tom Kelshaw|French people shorten a thing is random.|13:36|13:39
Joseph Solutions Eng|Yeah.|13:39|13:39
Tom Kelshaw|They have, like, 10 ways of saying number.|13:39|13:43
Joseph Solutions Eng|Okay. Yeah, yeah.|13:43|13:43
Tom Kelshaw|They can have N with a tiny little s- little|13:43|13:46
Tom Kelshaw|circle, not a zero, not a something, it's numero. And,|13:46|13:50
Tom Kelshaw|like, it's a weird little glyph for number. Pre-tax, post-tax,|13:50|13:55
Tom Kelshaw|with tax, without tax, there's, like, s- 15 different ways|13:55|13:59
Tom Kelshaw|to say it that we see.|13:59|14:00
Joseph Solutions Eng|Totally. Yeah.|14:00|14:00
Tom Kelshaw|So as long as your system under the hood is|14:00|14:02
Tom Kelshaw|smart enough to know all those- Yeah ... 'cause it's|14:02|14:04
Tom Kelshaw|been trained on multiple languages, we're good.|14:04|14:07
Joseph Solutions Eng|Yeah.|14:07|14:07
Tom Kelshaw|It's just that-|14:07|14:08
Joseph Solutions Eng|Agreed, yeah|14:08|14:09
Tom Kelshaw|... previous OCR systems, we've had to beat them into|14:09|14:12
Tom Kelshaw|submission to tell them all the different ways that-|14:12|14:15
Joseph Solutions Eng|Totally.|14:15|14:16
Tom Kelshaw|Yeah, that these things-|14:16|14:17
Joseph Solutions Eng|Yeah, yeah.|14:17|14:18
Tom Kelshaw|And I'm like, oh my God, this is why I|14:18|14:19
Tom Kelshaw|know so much about every language. I can show you|14:19|14:23
Tom Kelshaw|in Thai what purchase order looks like five different ways.|14:23|14:28
Joseph Solutions Eng|Yeah.|14:28|14:28
Tom Kelshaw|Because it's like, it's a thing we have to teach|14:28|14:30
Tom Kelshaw|the thing, but if we don't have to teach it,|14:30|14:31
Tom Kelshaw|'cause you have all these models that get it, great.|14:31|14:34
Tom Kelshaw|Fucking winners.|14:34|14:35
Joseph Solutions Eng|Yeah.|14:35|14:35
Tom Kelshaw|Excellent.|14:35|14:36
Joseph Solutions Eng|So my-|14:36|14:37
Tom Kelshaw|Yeah|14:37|14:37
Joseph Solutions Eng|... my question to you then, like, there's all... You|14:37|14:38
Joseph Solutions Eng|know, there's gonna be all these edge cases that-|14:38|14:40
Tom Kelshaw|Yep|14:40|14:41
Joseph Solutions Eng|... we want you to feel confident about.|14:41|14:43
Tom Kelshaw|Yeah.|14:43|14:43
Joseph Solutions Eng|How are you evaluating us to know that we can|14:43|14:45
Joseph Solutions Eng|do the b- the job for you?|14:45|14:47
Tom Kelshaw|The next stage after you've set these up is we|14:47|14:49
Tom Kelshaw|would want to run, like I said, thousands of invoices|14:49|14:53
Tom Kelshaw|through against a known correct set, like the, the golden|14:53|14:56
Tom Kelshaw|set, and see on first pass how you stack up.|14:56|15:03
Joseph Solutions Eng|Cool. Is there-|15:03|15:04
Tom Kelshaw|We, we, we have what, we have what good looks|15:04|15:05
Tom Kelshaw|like. We've got five years of human- human corrected invoice|15:05|15:11
Tom Kelshaw|data. So we have the supervised learning set. We have|15:11|15:14
Tom Kelshaw|a golden set of evals that we could run you|15:14|15:16
Tom Kelshaw|against next. Uh, like-|15:16|15:20
Joseph Solutions Eng|What does the evaluation look like? Is it just, is|15:20|15:22
Joseph Solutions Eng|it accuracy? Well, obviously accuracy is-|15:22|15:25
Tom Kelshaw|Yeah. Uh, uh, just accuracy. First-|15:25|15:28
Joseph Solutions Eng|Okay|15:28|15:28
Tom Kelshaw|... first-pass accuracy.|15:28|15:30
Joseph Solutions Eng|And how-|15:30|15:31
Tom Kelshaw|And then-|15:31|15:31
Joseph Solutions Eng|... do you extract the first-|15:31|15:32
Tom Kelshaw|Yeah, first-pass accuracy. Like-|15:32|15:34
Joseph Solutions Eng|Like, with the French invoice|15:34|15:35
Tom Kelshaw|... we know, we know of ours. We have a|15:35|15:38
Tom Kelshaw|mark of was it which field, we know which fields|15:38|15:41
Tom Kelshaw|were changed, right?|15:41|15:43
Joseph Solutions Eng|Mm-hmm.|15:43|15:43
Tom Kelshaw|Which were updated by a human. Now, some of them|15:43|15:46
Tom Kelshaw|were updated because of something a human knew. The PO,|15:46|15:50
Tom Kelshaw|it was extracted, right, but they put a different PO|15:50|15:53
Tom Kelshaw|in 'cause they knew something we didn't. Maybe in the|15:53|15:57
Tom Kelshaw|email it said, "Oh, uh, ignore the PO on the|15:57|16:00
Tom Kelshaw|invoice. Use this one." Fine, fine. That... You're never gonna|16:00|16:04
Tom Kelshaw|get 100%. There's always gonna be some weird shit like|16:04|16:06
Tom Kelshaw|that, that we need to come over the top. But|16:06|16:09
Tom Kelshaw|the next step here is I would get my team|16:09|16:11
Tom Kelshaw|to extract a couple of thousand invoices and a couple|16:11|16:14
Tom Kelshaw|of thousand, uh, things. We'll hold the what good looks|16:14|16:18
Tom Kelshaw|like. We'll hold one side of the golden set, and|16:18|16:21
Tom Kelshaw|you run them, and then we'll detect, and we'll say,|16:21|16:23
Tom Kelshaw|"Well, out of the box you were this accurate. What|16:23|16:26
Tom Kelshaw|would it take to get it 100%?"|16:26|16:30
Joseph Solutions Eng|That's great. I, I wanted to-|16:30|16:31
Tom Kelshaw|Hello?|16:31|16:32
Joseph Solutions Eng|... know, though, would it be possible to send us|16:32|16:35
Joseph Solutions Eng|those documents so that we can tune the schemas for|16:35|16:38
Joseph Solutions Eng|you, and then you guys can just one-shot on your|16:38|16:39
Joseph Solutions Eng|side?|16:39|16:42
Tom Kelshaw|Like send you the invoices now?|16:42|16:44
Joseph Solutions Eng|Yeah. Like, we don't know, like, TTC or HT, but|16:44|16:48
Joseph Solutions Eng|if, if we see it once, then we can put|16:48|16:50
Joseph Solutions Eng|it in the description, and then just like a human|16:50|16:52
Joseph Solutions Eng|reading it, they'd be able to understand based off of|16:52|16:54
Joseph Solutions Eng|learned examples, essentially.|16:54|16:57
Tom Kelshaw|Uh, yeah, yeah. I just need to get the team|16:57|16:59
Tom Kelshaw|to assemble that, that packet.|16:59|17:02
Joseph Solutions Eng|Yeah.|17:02|17:02
Tom Kelshaw|So-|17:02|17:02
Joseph Solutions Eng|And then we can do the, the eval for you|17:02|17:04
Joseph Solutions Eng|guys. Like, our, our systems are a little beefed up|17:04|17:07
Joseph Solutions Eng|inside, so it'll just run faster. You'll get the results|17:07|17:09
Joseph Solutions Eng|sooner. Um-|17:09|17:11
Tom Kelshaw|Yep|17:11|17:11
Joseph Solutions Eng|... and then any, like, mistakes or anything we'll catch|17:11|17:12
Joseph Solutions Eng|for you guys. Like, I'm sure your engineers have tight|17:12|17:14
Joseph Solutions Eng|bandwidth. So we can do this for you.|17:14|17:16
Tom Kelshaw|Yeah, um, well, I can get you both. I can|17:16|17:18
Tom Kelshaw|get you the CSV manifest, which is everything that's in|17:18|17:20
Tom Kelshaw|the, um, in the packet, and the packet, and you|17:20|17:24
Tom Kelshaw|run it, and you give us the evals. You're marking|17:24|17:26
Tom Kelshaw|your own homework there, but, you know, we're agreed to|17:26|17:28
Tom Kelshaw|trust you. And then, uh, yeah, and then let us|17:28|17:33
Tom Kelshaw|know how it goes. And then, I mean, the next|17:33|17:36
Tom Kelshaw|thing is there's performance, which is really important to us,|17:36|17:39
Tom Kelshaw|and then across total cost of ownership, right? Vinnie, then|17:39|17:42
Tom Kelshaw|there is, like, overall, what's it cost per page? You|17:42|17:45
Tom Kelshaw|know? 'Cause-|17:45|17:47
VINNIE|When, when you say performance-|17:47|17:48
Tom Kelshaw|I would pay more than we pay now if it|17:48|17:50
Tom Kelshaw|was 100% accurate, but I'd like to pay less than|17:50|17:52
Tom Kelshaw|we pay now.|17:52|17:54
VINNIE|When you say performance, you mean, like, latency?|17:54|17:57
Tom Kelshaw|No, no. Sorry, just accuracy, me. Accuracy.|17:57|17:59
VINNIE|Okay.|17:59|17:59
Tom Kelshaw|Like-|17:59|18:00
Joseph Solutions Eng|Got it. And, and-|18:00|18:01
Tom Kelshaw|I mean, sure, latency is a factor of performance, but|18:01|18:04
Tom Kelshaw|who cares? Like-|18:04|18:05
VINNIE|And I-|18:05|18:05
Tom Kelshaw|... accuracy|18:05|18:06
VINNIE|... I'm sorry if I may have asked this in|18:06|18:07
VINNIE|the past. Like, what is making you wanna solve this|18:07|18:10
VINNIE|problem now versus, like, six months ago?|18:10|18:12
Tom Kelshaw|Uh, we're about to bring on about s- At least|18:12|18:16
Tom Kelshaw|10 more markets for all-|18:16|18:18
VINNIE|Okay|18:18|18:18
Tom Kelshaw|... media accounts payable around the world next year.|18:18|18:21
VINNIE|Okay.|18:21|18:22
Tom Kelshaw|So that's, that's millions and millions and millions and millions|18:22|18:25
Tom Kelshaw|of invoices, and I don't wanna get 15% of them|18:25|18:27
Tom Kelshaw|wrong every time, 'cause that's-|18:27|18:30
VINNIE|What happens if you do get it wrong? Like how|18:30|18:32
VINNIE|does that-|18:32|18:32
Tom Kelshaw|A human sits there and doesn't trust the system and|18:32|18:34
Tom Kelshaw|has to correct everything, and we miss out on a|18:34|18:37
Tom Kelshaw|threshold where we can straight through process these. So the|18:37|18:41
Tom Kelshaw|moment we don't hit a reliable, consistent threshold of getting|18:41|18:45
Tom Kelshaw|it right every time, humans come in the loop. They|18:45|18:48
Tom Kelshaw|have to eyeball each field against-|18:48|18:51
VINNIE|Okay|18:51|18:51
Tom Kelshaw|... the invoice and hit submit. And if w- and|18:51|18:54
Tom Kelshaw|then we're building up our... We have a s- you|18:54|18:56
Tom Kelshaw|know, in our system we know, great, our automation threshold|18:56|18:59
Tom Kelshaw|is getting better and better and better. But right now,|18:59|19:02
Tom Kelshaw|one-shotting it on a new market, we're starting at, like,|19:02|19:05
Tom Kelshaw|40%.|19:05|19:06
VINNIE|Wow.|19:06|19:07
Tom Kelshaw|Takes us a long time to build that. I wanna|19:07|19:09
Tom Kelshaw|start at 90%, you know?|19:09|19:11
VINNIE|And you want-|19:11|19:12
Tom Kelshaw|So it's ac-|19:12|19:12
VINNIE|You to want come out accurate, building trust with the|19:12|19:15
VINNIE|business that they don't have to bring in a human-|19:15|19:17
Tom Kelshaw|Yeah|19:17|19:17
VINNIE|... into it.|19:17|19:18
Tom Kelshaw|Yeah. Yeah.|19:18|19:18
VINNIE|Okay. And if the human does get involved, what happens?|19:18|19:21
VINNIE|Is that Tom gets a call? Someone yells at Tom?|19:21|19:24
Tom Kelshaw|No, it just slows down. Like, it means that we|19:24|19:25
Tom Kelshaw|still have a human assigned to this shitty work, and|19:25|19:27
Tom Kelshaw|we wanna assign- ... Yeah that human to someone else.|19:27|19:29
Tom Kelshaw|Like, we have, like, ve- we have smart people-|19:29|19:34
VINNIE|Right|19:34|19:34
Tom Kelshaw|... eyeballing invoices, man. Like-|19:34|19:36
VINNIE|Right|19:36|19:36
Tom Kelshaw|... like, uh, it's just a shit job. But-|19:36|19:39
VINNIE|No, it's- or it's a capacity issue, right? This person-|19:39|19:42
VINNIE|Yeah ... doing X, Y, Z versus just paying a|19:42|19:44
VINNIE|vendor an hour-|19:44|19:45
Tom Kelshaw|Yeah|19:45|19:45
VINNIE|... 20 hours. Got it.|19:45|19:47
Tom Kelshaw|Yeah. Yep. Yep.|19:47|19:49
VINNIE|Okay.|19:49|19:49
Tom Kelshaw|And like, yeah, sure, we're offshoring that progressively. Those humans|19:49|19:52
Tom Kelshaw|are becoming cheaper and cheaper, but still not cheaper than|19:52|19:55
Tom Kelshaw|an API call, right? Like-|19:55|19:58
VINNIE|S-|19:58|19:58
Tom Kelshaw|No matter how cheap you get a human, there's still|19:58|20:00
Tom Kelshaw|ex- there's still a, a cost I can reduce.|20:00|20:03
VINNIE|Right now with your OCR, how much are you guys|20:03|20:05
VINNIE|paying per invoice to process?|20:05|20:07
Tom Kelshaw|Uh, paying about a cent a page.|20:07|20:10
VINNIE|A cent a page. Okay. Uh, and you're getting 40%|20:10|20:14
VINNIE|accuracy across all the-|20:14|20:17
Tom Kelshaw|Uh, s- sometimes, yeah. Sometimes we get more, but with|20:17|20:20
Tom Kelshaw|new languages, I think it was, like, Spanish, which is|20:20|20:23
Tom Kelshaw|not like the r- it's not Thai, it's not a|20:23|20:25
Tom Kelshaw|rare language. Spanish out of the box, some of that|20:25|20:28
Tom Kelshaw|was on our rules engine- ... Yeah but others, it|20:28|20:30
Tom Kelshaw|was just shit at extracting. Like, same thing, it was|20:30|20:33
Tom Kelshaw|just not... It was getting the tax line mixed up.|20:33|20:36
Tom Kelshaw|And like, to a human, it's like it's common sense.|20:36|20:38
Tom Kelshaw|How could the tax line be bigger than the unit,|20:38|20:42
Tom Kelshaw|like the unit price line? Doesn't make any sense. Like-|20:42|20:44
Tom Kelshaw|... Mm-hmm we have business rules on our side that|20:44|20:47
Tom Kelshaw|do essentially common sense validation on the way in, but|20:47|20:51
Tom Kelshaw|I'd rather it was just correct, you know? We write|20:51|20:56
Tom Kelshaw|rules such as, hey, tax should be between this amount|20:56|21:01
Tom Kelshaw|and this amount of this amount. If not, go back,|21:01|21:06
Tom Kelshaw|you're wrong. Like, you've got them wrong. So we can|21:06|21:08
Tom Kelshaw|do that as, uh, like pre or post-processing, essentially.|21:08|21:13
VINNIE|Yeah.|21:13|21:13
Tom Kelshaw|But I'd like to not have to rely on that.|21:13|21:15
Tom Kelshaw|And if we get it wrong, then it just goes|21:15|21:17
Tom Kelshaw|back and it says not n- like, we get, it|21:17|21:20
Tom Kelshaw|gets a big red mark that says n- e- extract|21:20|21:23
Tom Kelshaw|accuracy issue.|21:23|21:24
VINNIE|Mm-hmm.|21:24|21:25
Tom Kelshaw|And a human looks at it and is like, "Yep,|21:25|21:26
Tom Kelshaw|you got that wrong," and it's fucking common sense, is|21:26|21:30
Tom Kelshaw|what it seems-|21:30|21:31
VINNIE|short, In there's like a back loop here, right?|21:31|21:33
Tom Kelshaw|Yeah.|21:33|21:33
VINNIE|You get, you get it wrong, someone fix it. It|21:33|21:35
VINNIE|gets wrong again, someone comes back and fixes it.|21:35|21:37
Tom Kelshaw|Yeah, it just keeps a human in the loop on|21:37|21:39
Tom Kelshaw|a process that should be automated. So the more accurate|21:39|21:41
Tom Kelshaw|we are, the better. I wanna pay less money 'cause|21:41|21:43
Tom Kelshaw|we're about to scale, and we wanna-|21:43|21:46
VINNIE|Right|21:46|21:46
Tom Kelshaw|... make it cheap. Um, no charge.|21:46|21:49
VINNIE|And this is why you guys are entering to new|21:49|21:51
VINNIE|markets.|21:51|21:52
Tom Kelshaw|Yep.|21:52|21:52
VINNIE|And that, I suspect, correct me if I'm wrong, is,|21:52|21:54
VINNIE|is you wanna solve this before end of year? 'Cause|21:54|21:57
VINNIE|I'd imagine-|21:57|21:58
Tom Kelshaw|Uh, yeah. We, we wanna get a, a vendor in|21:58|22:00
Tom Kelshaw|place before we, uh, scale out to these new markets.|22:00|22:03
Tom Kelshaw|And we're about to re-architect our intelligent document processing platform|22:03|22:08
Tom Kelshaw|anyway.|22:08|22:09
VINNIE|Mm-hmm.|22:09|22:09
Tom Kelshaw|So it's about time. It would be a good time|22:09|22:13
Tom Kelshaw|to plug in a new essentially OCR service.|22:13|22:16
VINNIE|Okay.|22:16|22:16
Tom Kelshaw|You know, we've been, we've been on Azure Doc Intel|22:16|22:19
Tom Kelshaw|for a while. It's not great. It's manually trained. It|22:19|22:23
Tom Kelshaw|has to be pre-trained in most cases. It's old and|22:23|22:27
Tom Kelshaw|crap. Now they have Azure Content Understanding in Foundry. It's|22:27|22:32
Tom Kelshaw|a lot better. It's a lot cheaper. Is it better|22:32|22:36
Tom Kelshaw|than you guys? Dunno.|22:36|22:38
VINNIE|Are you evaluating us against your, um, Azure Doc Intelligence?|22:38|22:43
Tom Kelshaw|Just... No, not Azure Doc Intelligence, Azure Content Understanding in|22:43|22:46
Tom Kelshaw|Foundry.|22:46|22:47
VINNIE|Got it. And your-|22:47|22:47
Tom Kelshaw|That's like your, like... Azure Doc Intelligence, it wouldn't be|22:47|22:51
Tom Kelshaw|fair.|22:51|22:52
VINNIE|Fair. Okay. So that's ultimately who we're baking off against,|22:52|22:56
VINNIE|Azure Content Understanding and Azure Foundry.|22:56|22:59
Tom Kelshaw|Yeah.|22:59|22:59
VINNIE|Okay.|22:59|22:59
Tom Kelshaw|Yeah.|22:59|23:00
VINNIE|Um, so if I'm hearing you correctly, high accuracy coupled|23:00|23:04
VINNIE|with lower cost, but willing to pay more if accuracy|23:04|23:08
VINNIE|is greater than, let's say, Azure Content.|23:08|23:11
Tom Kelshaw|Correct. Yeah, yeah. And our, our Azure Foundry deal is|23:11|23:17
Tom Kelshaw|pretty good, 'cause we're a pretty big customer of theirs.|23:17|23:20
Tom Kelshaw|So, like, our rates are pretty good with Azure Content|23:20|23:23
Tom Kelshaw|Foundry, so we'd want your rates to be, you know,|23:23|23:27
Tom Kelshaw|in the ballpark, right? If you're... Like, we, we could|23:27|23:29
Tom Kelshaw|adjust, you know, we could have some metric of saying,|23:29|23:32
Tom Kelshaw|"Look, we'll, we'll have a threshold of where we could|23:32|23:35
Tom Kelshaw|pay a bit more if the accuracy was a- absolutely|23:35|23:38
Tom Kelshaw|there." But you know, how much more versus I just|23:38|23:42
Tom Kelshaw|hire engineers to hammer Azure Content Understanding- ... to- So|23:42|23:47
Tom Kelshaw|and make it work better.|23:47|23:47
VINNIE|Fair. I suspect we can be very competitive, but to|23:47|23:52
VINNIE|get a rate in which it would make-|23:52|23:56
Tom Kelshaw|Let's, let's, let's do, let's do commercials, let's do commercials-|23:56|23:59
VINNIE|Yeah|23:59|23:59
Tom Kelshaw|... after we, we, we're happy with the accuracy.|23:59|24:02
VINNIE|Fair.|24:02|24:02
Tom Kelshaw|Accuracy's the first gate.|24:02|24:03
VINNIE|Mm-hmm.|24:03|24:03
Tom Kelshaw|Let's get through that. So what I need to do|24:03|24:06
Tom Kelshaw|is I need to get a packet of, can I|24:06|24:07
Tom Kelshaw|do like 2,500 invoices? I think that's a good representative|24:07|24:11
Tom Kelshaw|sample. We'll pull, pull 2,500 with data.|24:11|24:15
VINNIE|Mm-hmm.|24:15|24:15
Tom Kelshaw|Um, we'll send those to you. You run them, you|24:15|24:18
Tom Kelshaw|see how you work, and you're like, "Look, Tom, we|24:18|24:20
Tom Kelshaw|hit this level of accuracy on first pass." In order|24:20|24:23
Tom Kelshaw|to get this to 100, here's the process we would|24:23|24:25
Tom Kelshaw|recommend.|24:25|24:26
VINNIE|Okay.|24:26|24:27
Tom Kelshaw|Great. Maybe that process is easier in Azure Content Understanding,|24:27|24:30
Tom Kelshaw|shorter, maybe it's not required or less required, great, and|24:30|24:34
Tom Kelshaw|then we can continue.|24:34|24:36
VINNIE|And this initial invoice use case was about 50,000 documents|24:36|24:39
VINNIE|a month, if I recall correctly from our conversation, give|24:39|24:43
VINNIE|or take?|24:43|24:46
Tom Kelshaw|Yeah, that's what we run. That's, uh, that's- that's a|24:46|24:48
Tom Kelshaw|couple of markets. Um-|24:48|24:52
VINNIE|And the business-|24:52|24:52
Tom Kelshaw|Let get me my, let me get my product manager|24:52|24:54
Tom Kelshaw|to, to confirm. It's, yeah, it's maybe 10 mil a|24:54|24:59
Tom Kelshaw|year it would get to.|24:59|25:01
VINNIE|10 million a year just for invoice processing?|25:01|25:04
Tom Kelshaw|Yeah.|25:04|25:05
VINNIE|Okay, and the business process is around 80 million plus,|25:05|25:08
VINNIE|if I'm not mistaken.|25:08|25:10
Tom Kelshaw|Um, sorry?|25:10|25:12
VINNIE|Across all of the use cases with intelligent document processing,|25:12|25:15
VINNIE|if I'm not mistaken-|25:15|25:16
Tom Kelshaw|Yeah|25:16|25:17
VINNIE|... 80 million or more?|25:17|25:19
Tom Kelshaw|Uh, no, it's not... It- it's, it's 80 million invoices,|25:19|25:23
Tom Kelshaw|but a lot of them don't require... Sorry, that's invoice|25:23|25:26
Tom Kelshaw|count.|25:26|25:26
VINNIE|Invoice.|25:26|25:26
Tom Kelshaw|That's not document count.|25:26|25:28
VINNIE|Okay.|25:28|25:28
Tom Kelshaw|Because we don't, uh, most of our invoices are electronic,|25:28|25:31
Tom Kelshaw|so-|25:31|25:31
VINNIE|Right|25:31|25:32
Tom Kelshaw|... like, paper... Like, paper, PDF invoices-|25:32|25:36
VINNIE|Mm-hmm|25:36|25:36
Tom Kelshaw|... it'd be between 10 and 15 million on the|25:36|25:40
Tom Kelshaw|top markets.|25:40|25:41
VINNIE|Right.|25:41|25:42
Tom Kelshaw|PDF invoices that we need to process, yeah.|25:42|25:44
VINNIE|Right.|25:44|25:45
Tom Kelshaw|PDF.|25:45|25:45
VINNIE|And that's not even... That's just invoicing, that's not even|25:45|25:48
VINNIE|considering all of the other-|25:48|25:50
Tom Kelshaw|Yeah, that's not, that's just... That's invoices in the top|25:50|25:52
Tom Kelshaw|markets that we really care about.|25:52|25:55
VINNIE|Yeah.|25:55|25:55
Tom Kelshaw|It'd be... Yeah, it'd be, like, 10... Let's call it|25:55|25:59
Tom Kelshaw|10 million. Uh, it could pr- ... Okay it could|25:59|26:01
Tom Kelshaw|probably be more, but yeah, a grand majority of the|26:01|26:04
Tom Kelshaw|invoices that we're processing are electronic-|26:04|26:07
VINNIE|Mm-hmm|26:07|26:07
Tom Kelshaw|... either structured or EDI or whatever. Um-|26:07|26:10
VINNIE|Yeah, with Google-|26:10|26:11
Tom Kelshaw|Go- Google, Meta, and Amazon are electronic invoicing coming down.|26:11|26:15
Tom Kelshaw|don't, We we don't process those. This is, like, everybody|26:15|26:17
Tom Kelshaw|else. Um, but yeah, like, I could... I can chase|26:17|26:20
Tom Kelshaw|up. I have a product manager that runs this stuff.|26:20|26:22
Tom Kelshaw|Let me get the actual count from him as we-|26:22|26:25
VINNIE|Yeah|26:25|26:25
Tom Kelshaw|... go towards figuring out what the kind of deal|26:25|26:27
Tom Kelshaw|shape might be. I'll get an accurate count of what|26:27|26:29
Tom Kelshaw|we're gonna do each year.|26:29|26:30
VINNIE|Please do.|26:30|26:31
Tom Kelshaw|Yeah.|26:31|26:31
VINNIE|I can craft, like, a, you know, first pass at|26:31|26:34
VINNIE|pricing.|26:34|26:35
Tom Kelshaw|Yeah.|26:35|26:35
VINNIE|Um, so once you send those docs over, we can|26:35|26:38
VINNIE|create the relevant pipelines, come back with you with some|26:38|26:41
VINNIE|results-|26:41|26:41
Tom Kelshaw|Cool|26:41|26:42
VINNIE|... let you test it yourself. Looking at the calendar,|26:42|26:44
VINNIE|would it be unreasonable to say we can wrap this|26:44|26:47
VINNIE|up by before Thanksgiving, uh, given the timeliness of this|26:47|26:51
VINNIE|and you're entering new markets?|26:51|26:53
Tom Kelshaw|I'm Australian, mate. When's that? Like, November what?|26:53|26:56
Joseph Solutions Eng|That's what I was to about say, Thanksgiving's an American|26:56|26:58
Joseph Solutions Eng|thing.|26:58|26:59
VINNIE|Uh, November-|26:59|26:59
Tom Kelshaw|No, I mean, I've lived in America for 14 years.|26:59|27:01
Tom Kelshaw|I still don't know- ... what Thanksgiving is. November something?|27:01|27:04
Tom Kelshaw|Yes.|27:04|27:05
VINNIE|26th. My wife's birthday, so she doesn't even know either.|27:05|27:07
Tom Kelshaw|Yeah, I've, I, I don't know when Thanksgiving is. But|27:07|27:10
Tom Kelshaw|yeah, no, that's not unreasonable. Yeah, no, need... Wanna, wanna|27:10|27:13
Tom Kelshaw|get this signed pretty quick now. And now that we|27:13|27:15
Tom Kelshaw|have this, uh, this new architecture sorted where there's just|27:15|27:19
Tom Kelshaw|a box and it says, "New OCR provider," question mark.|27:19|27:23
VINNIE|Yeah.|27:23|27:24
Tom Kelshaw|Is that you? Great. Let's, let's get moving. Let's, let's-|27:24|27:27
VINNIE|Okay|27:27|27:27
Tom Kelshaw|... get signed. So I'm gonna put an email in.|27:27|27:30
Tom Kelshaw|I'm just about to speak to one, Matt, that runs|27:30|27:32
Tom Kelshaw|the product team that- ... contains this work.|27:32|27:35
VINNIE|Mm-hmm.|27:35|27:36
Tom Kelshaw|And I'm gonna get him to get, uh, 2,500 invoices|27:36|27:38
Tom Kelshaw|of the kind of representative quality we have there, that|27:38|27:41
Tom Kelshaw|you can run some evals. That, is that a fair|27:41|27:43
Tom Kelshaw|enough amount, do you reckon?|27:43|27:44
VINNIE|That's fair.|27:44|27:45
Joseph Solutions Eng|Yeah. Could it be a diverse from the markets that|27:45|27:47
Joseph Solutions Eng|you're trying to get extraction from?|27:47|27:50
Tom Kelshaw|Do you mean, like, like, a, a, a collection from|27:50|27:53
Tom Kelshaw|the same markets?|27:53|27:55
Joseph Solutions Eng|Or, like, there are different markets you're trying to optimize|27:55|27:58
Joseph Solutions Eng|for, right? Make sure, like, there's a diverse set from|27:58|28:00
Joseph Solutions Eng|each market-|28:00|28:01
Tom Kelshaw|Yeah, yeah, yeah|28:01|28:01
Joseph Solutions Eng|... so that we can test-|28:01|28:01
Tom Kelshaw|Yeah, yeah. That's right|28:01|28:02
Joseph Solutions Eng|... against that.|28:02|28:02
Tom Kelshaw|Like, I'll, I'll, I'll get them from the, the markets|28:02|28:04
Tom Kelshaw|that we've provided there, like France-|28:04|28:06
Joseph Solutions Eng|Okay|28:06|28:06
Tom Kelshaw|... Spain, uh, France, Spain, uh, Bahasa. Yeah, yes, we|28:06|28:13
Tom Kelshaw|can. All right, I've gotta go. I'm gonna speak to|28:13|28:15
Tom Kelshaw|the team. Um, I'm gonna ride them to get these|28:15|28:17
Tom Kelshaw|in the, like the next, say, call it 72 hours|28:17|28:19
Tom Kelshaw|to run-|28:19|28:20
VINNIE|Okay|28:20|28:20
Tom Kelshaw|... those|28:20|28:20
Joseph Solutions Eng|Yeah.|28:20|28:20
VINNIE|And once you send those over- Yep ... I'll send|28:20|28:22
VINNIE|another invite for us to reconvene. Sound good?|28:22|28:24
Tom Kelshaw|Awesome. Thanks. Looks good so far.|28:24|28:25
VINNIE|See you.|28:25|28:25
Tom Kelshaw|Thanks, guys.|28:25|28:26
Joseph Solutions Eng|See you.|28:26|28:28
```
