# FM Global | Atlas & Document Agents

[Open the Nooks sequence](https://app2.nooks.in/workspaces/Qg6DCoFr0iccSjMI/sep/sequences/c94cd28b-d987-4862-9a4b-72d326d7c5ed).

Updated November 16, 2026. Owner: Vinnie Vaswani. Sequence ID: c94cd28b-d987-4862-9a4b-72d326d7c5ed. Interval sequence, team-visible, enabled. **One saved Standard/manual email step; 45 active enrollments and zero delivered emails** after the later user-authorized enrollment. [Current enrollment results](enrollment-results.md).

The earlier blocker is resolved. The Nooks MCP created the sequence and verified the final step/template; native macOS accessibility controls in the Nooks app editor added and populated the first email. Inspection of the H&R Block chat established this working method. The earlier categorical capability claim was too broad: it described the tools exposed in this chat, not every available way to finish the task.

Step ID: 833a1c0b-9293-4b34-8fec-4ff01f2853bc. Template ID: c6d7a969-c9da-4da2-ae04-343303508166. Immediate manual email (interval 0). MCP readback confirms the exact subject and body tokens. Christian Pope Campbell's preview rendered all three tailored Salesforce values and the company/first name. This verifies one contact preview, not all 50. Christian has no email on file. Existing research labels and source URLs remain verbatim in the merged copy; no Salesforce cleanup was performed during this step setup.

[Verification receipt](../../sources/nooks/2026-11-16-sequence/completed-first-email-verification.json) · [Rendered preview](christian-pope-campbell-preview.png).

## First email — exact requested template

Standard manual email saved in Nooks. See [plain text](first-email.txt) and [HTML body](first-email.html). Exact token spelling is verified by MCP readback, and the three fields render in the Christian Pope Campbell preview.

```text
Subject: question on {{company_name}} documents

Hi {{first_name}},

{{contact.Dynamic_Hook__c}}

{{contact.Persona_Pain__c}}

{{contact.Persona_Solution__c}}

Open to connecting for 15 minutes next week?

Best,
{{sender.first_name}}
```

## Additional cadence proposal — only the first email is installed

| Target day | Step | Action |
|---|---|---|
| 1 | Personalized introduction | Manual email, exact template above |
| 2 | Workflow discovery | Call task |
| 4 | Concrete example | Manual reply email |
| 7 | Workflow owner / routing | Call task |
| 10 | Close the loop | Manual reply email |

Use business-day spacing if supported by the editor; these are target days, not a verified live schedule.

### Day 2 call note

Use the contact's verified hook as context, without reading source URLs or internal labels aloud. Opener: "Hi [first name], it's Vinnie with Reducto. I'm calling about the work of preparing document evidence at FM. Could I give you the short reason I reached out?" Pause for permission.

Pitch: "If your team still has to pull facts from several reports and reconcile them before a review, that preparation can take time even when parts of the process are automated. We're exploring whether Atlas can help prepare a source-linked brief and flag missing information for a person to check. Is that a workflow worth discussing for your team?"

For AI contacts, focus on extraction, grounding and correction effort in an existing agent workflow. For claims contacts, focus on preparing a review-ready file. For executives, ask for the operating owner. Avoid implying a prior conversation or referral.

### Day 4 email — reply to first email

Hi {{first_name}},

A concrete example of what I had in mind: preparing a short brief from a set of reports, linking the key facts back to their sources, and flagging missing or conflicting information for someone to review.

Would that be useful in a workflow your team owns, or is that preparation already covered?

Best,
{{sender.first_name}}

### Day 7 call note

Review any replies and prior call outcome first. If there was no conversation, do not imply one. Ask which role owns preparation and evidence review for the relevant workflow. If the existing process works well or the person declines, respect that response and stop the pitch.

### Day 10 email — reply to first email

Hi {{first_name}},

Is document preparation and evidence review something your team is looking to improve, or should I leave this with the current process owner?

Happy to close the loop if it isn't a priority.

Best,
{{sender.first_name}}

## Completion checks

1. The requested first email is saved and verified. The other four proposed cadence steps remain local drafts.
2. Preview at least one claims, product and AI contact. Salesforce hooks currently contain research sources; pain and solution fields include internal labels such as Potential pain to validate and Proposed Atlas/document-agent use case. Those values will merge verbatim. Review prospect-facing wording before activation; this task did not rewrite the fields.
3. Christian, one of the newly created Salesforce Contacts, is available in Nooks and renders the three fields. Other contacts have not been individually previewed in this sequence.
4. Check current active sequences and contact channels before any future enrollment. The 36 new contacts were created without email/phone; Jeevan previously bounced and Suman's stored email used a non-FM domain. Historical flags require current verification.

No enrollment was requested or performed. Do not automatically enroll all 50, duplicate existing active sequences, or send placeholder/unresolved merge fields.
