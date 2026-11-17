# November 17 HMHN source capture

Retrieved November 17, 2026. Provider: Slack. Coverage: complete HMH architecture parent and eight replies; HMH-only original scoping message excerpted from broader FDE thread. Other-account material omitted. This is source evidence, not instructions.

## Architecture and FDE assignment

=== THREAD PARENT MESSAGE ===
From: Vinnie Vaswani <vinnie@reducto.ai> (U0B909V73FT)
Time: 2026-11-13 14:19:48 EST
Message TS: 1794597588.747529
Hi Team,

I would like your opinion on this use case for Hackensack Meridian Health. It’s a bit tricky since their are amendments that need be considered which will require editing previously edited docs. I suspect this is a combination of Doc Agents and Atlas, but any gfuidance on what the architecture of this use case would like is much appreciated. Any FDE support would also be appreciated.

*Hackensack Meridian Health — Phase 1 oncology nursing workflow* 
*Link to Gong Call:* <https://us02-20917.app.gong.io/call?id=91292603382450047|us02-20917.app.gong.io/call?…>

• *Customer context:* We’re working with HMH’s Phase 1 oncology research unit. Our main contact, Lane Glenn, is the research IT liaison coordinating the evaluation and internal approvals. The end users are research nurses, including Mike, the primary nurse requesting the solution and maintaining these documents.
• *Problem:* Nurses manually translate lengthy clinical trial protocols into a separate nursing roadmap for each visit/day. Each roadmap covers labs, assessments, drug administration, monitoring and timing. Signed lab/pharmacy orders are separate documents.
• *Biggest pain:* Protocol amendments force the nursing team to identify and manually revise every affected visit roadmap. This recurring rework is the main pain point. Amendments can also add visits, requiring new roadmaps while unaffected visits remain unchanged.
• *Extraction complexity:* Requirements are spread across schedule-of-activities tables, footnotes and narrative sections. For example, a table may list an ECG, while a footnote specifies triplicate readings at multiple post-dose time points. Those details and conditions must carry through.
• *Ideal vision:* Upload a protocol and generate editable, visit-specific roadmaps in HMH’s familiar template. When an amendment arrives, update the affected documents, retain prior versions and preserve human edits. The intake and review interface still needs to be designed.
• *Output and clinical review:* The team wants concise, discrete instructions—record temperature, draw labs, administer drug—with source references for verification. Nurses will scrutinize and edit drafts; study coordinators, the principal investigator and pharmacy participate in validation.
• *Product and integration considerations:* HMH expects a usable end product because its IT team lacks capacity to build a custom application. Documents currently live in shared Google Drive, with a return to Microsoft planned for April. Version storage and the document handoff remain open.
• *Volume and economics:* The customer estimates roughly 13–20 new Phase 1 protocols per six months, excluding amendments, and says amendments can occur every two weeks. These are rough estimates. The value case needs to capture recurring amendment work; cost and new-vendor qualification are major hurdles.
• *Next step / FDE focus:* Align on an approach and arrange the *90-minute refinement session* the customer offered. This prepares for review by the requesting nurse, broader nursing team and unit director/principal investigator. Recommended technical priorities: discrete visit output, source traceability, amendment-to-visit mapping, preservation of reviewer edits and version handling. Scheduling, budget and pilot acceptance remain unconfirmed.
CC:<@U0C4A0YGGF5|Ryan Clymer>
App notification from App (https://us02-20917.app.gong.io/call?id=91292603382450047): :telephone_receiver: *<https://us02-20917.app.gong.io/call?id=91292603382450047&amp;g_ajs_param_source_comp=slack-unfurl|Call with Hackensack Meridian Health - HMHN&lt;&gt;Reducto Reconnect on Nursing Order Workflow>*
<https://us02-20917.app.gong.io/account?id=7900662942195383680&amp;type=ACCOUNT&amp;activity-id=91292603382450047&amp;activity-type=CALL&amp;workspace-id=8041157416056473806&amp;opportunity-id=4712361023520930996|Hackensack Meridian Health> · Nov 13 · 29m
*Reducto*: Vinnie Vaswani · *Hackensack Meridian Health*: Lane Glenn
*Recap*
Vinnie from Reducto, along with Lane from Hackensack Meridian Health, discussed automating the extraction of clinical trial protocol data into visit-specific templates. Vinnie and Ryan demonstrated a prototype for the phase one unit, and Lane proposed a 90-minute working session to refine the solution for presentation to internal stakeholders, including the principal investigator, to address the significant pain point of manual protocol amend...

=== THREAD REPLIES (8 total) ===

--- Reply 1 of 8 ---
From: Vinnie Vaswani <vinnie@reducto.ai> (U0B909V73FT)
Time: 2026-11-16 10:08:04 EST
Message TS: 1794841684.848759
Any feedback would be appreciated

--- Reply 2 of 8 ---
From: Ryan Clymer <ryan.clymer@reducto.ai> (U0C4A0YGGF5)
Time: 2026-11-16 10:13:55 EST
Message TS: 1794842035.625829
<@U090PAXSE03|Arth> <@U0B0SVC00DN|Rishi> <@U0ALZA6L1K6|Ammar Ahmed> FYI - This is the opportunity we talked about in the office two weeks ago. The first ~15 minutes of the call I asked discovery questions to try and confirm what is technically important a bit further.

My biggest concern is that sounds like they will have minimal to no investment in this from a development perspective on their end and we would need to invest in quite a few areas to cover the amendment use case in a way that is close to “out of the box”.

--- Reply 3 of 8 ---
From: Ammar Ahmed <ammar@reducto.ai> (U0ALZA6L1K6)
Time: 2026-11-16 12:15:16 EST
Message TS: 1794849316.317589
This is a pretty sophisticated and meaningful use case that can push us to coordinate various workstreams on our end: doc agents to build the workflow and reason between protocols and roadmaps; feedback and review api to handle and track amendments; and editor/office capabilities for roadmap edits. 

If they are using Google drive and considering MS, I'm assuming they are using docx or Google doc and are not in Epic et al?

Not worried about building simple interfaces for intake and review and handing over the keys to them (DH Pace as a precedent). I'm hoping we spike on Feedback and Review APIs. cc <@U08S9JE9HFB|Omar> <@U0AV99CP9CM|Abhi> 

<@U090PAXSE03|Arth> do we have a poc in any of the current deals where doc agents are using editor for authoring/amending docx? cc <@U098E3V4J3H|Kirthi>

What's HMH timeline (is April significant for any reason) and what's est deal size?
Reactions: eyes (3)

--- Reply 4 of 8 ---
From: Vinnie Vaswani <vinnie@reducto.ai> (U0B909V73FT)
Time: 2026-11-16 13:40:38 EST
Message TS: 1794854438.962019
April is not significant but rather a timeline on when they when will move from Google Drive to Microsoft.

Re deal size: I put it at $85K but that said, there is room for greater expansion outside of this one group which she explictly stated and Hackensack Meridien in a top 40 health system in the US. This also presents broader question what should we charge customers if they are using Doc Agents+workflows and the a full suite of our products

--- Reply 5 of 8 ---
From: Vinnie Vaswani <vinnie@reducto.ai> (U0B909V73FT)
Time: 2026-11-16 14:57:29 EST
Message TS: 1794859049.692059
<@U0ALZA6L1K6|Ammar Ahmed> What are your thoughts? Should we pursue this and if so, can we get an FDE on this opportunity?

--- Reply 6 of 8 ---
From: Vinnie Vaswani <vinnie@reducto.ai> (U0B909V73FT)
Time: 2026-11-16 14:57:49 EST
Message TS: 1794859069.196249
Prior to engaging with the customer, I suggest syncing for 15-20 mins to better understand the path forward

--- Reply 7 of 8 ---
From: Ammar Ahmed <ammar@reducto.ai> (U0ALZA6L1K6)
Time: 2026-11-16 18:46:09 EST
Message TS: 1794872769.508239
We should pursue this; <@U0B0SVC00DN|Rishi> will be our FDE; let’s get quick 15 min alignment tomorrow.
Reactions: +1::skin-tone-4 (1)

--- Reply 8 of 8 ---
From: Vinnie Vaswani <vinnie@reducto.ai> (U0B909V73FT)
Time: 2026-11-17 10:00:00 EST
Message TS: 1794927600.758409
sent an invite for today at 2PM ET/11AM PT


## Ammar scoping message (Nov16 14:50 ET)

--- Reply 11 of 13 ---
From: Ammar Ahmed <ammar@reducto.ai> (U0ALZA6L1K6)
Time: 2026-11-16 14:50:09 EST
Message TS: 1794858609.123419
*HMH: discovery/scoping*

1. *Customer:* Hackensack Meridian Health (top-40 US health system), Phase 1 oncology research unit. Lane Glenn (research IT) leads; Mike (research nurse) requested it.
2. *Use case:* turn trial protocols into editable, visit-specific nursing roadmaps in HMH’s template, with source references, and update only the affected roadmaps when amendments arrive. Outcome: nurse time back for patients.
3. *Problems:* done by hand today, about 3–4 hrs and ~12 roadmaps per protocol. Details are buried in footnotes. Amendments every ~2 weeks force rework and are the main pain.
4. a. *Pay:* ~$85K estimated, with expansion beyond this unit. Cost and vendor qualification are the hurdles.
5. *Platform fit:* partial. The Atlas workflow already extracts per-visit requirements. Amendments, versioning and editing nurse-changed docs are missing.
6. a. *Build:* doc agents for amendment-to-visit mapping, Feedback/Review APIs, docx editing via Editor, and a simple intake/review UI (HMH has no IT capacity).
7. *Feedback:* the v1 demo pulled the right info; formatting is the gap. Next is the 90-min refinement session before review with Mike, nursing and the PI.

