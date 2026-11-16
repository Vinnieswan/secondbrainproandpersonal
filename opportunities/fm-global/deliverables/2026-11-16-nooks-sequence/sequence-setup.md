# FM Global | Atlas & Document Agents

Created in Nooks on November 16, 2026. Owner: Vinnie Vaswani. Sequence ID: c94cd28b-d987-4862-9a4b-72d326d7c5ed. Interval sequence, team-visible. **Container only: zero saved steps, zero enrollments, no sends.**

The MCP create endpoint creates the container only; this session exposes no sequence-step or template write tool. The app-editor fallback failed before opening because the computer-use runtime rejected a symlinked writable root. No approval rejection occurred. The sequence is not ready to run.

## First email — exact requested template

Standard email; recommended manual review. See [plain text](first-email.txt) and [HTML body](first-email.html). Merge-token spelling follows the user's screenshot; live Nooks field mapping and rendering have not been verified.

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

## Proposed cadence — prepared, not installed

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

1. Add the five steps in the Nooks editor and save the first email as Standard with the exact requested merge fields.
2. Preview at least one claims, product and AI contact. Salesforce hooks currently contain research sources; pain and solution fields include internal labels such as Potential pain to validate and Proposed Atlas/document-agent use case. Those values will merge verbatim. Review prospect-facing wording before activation; this task did not rewrite the fields.
3. Verify custom-field sync and actual merge values. Do not assume all 36 newly created Salesforce contacts or their fields are already synced into Nooks.
4. Check current active sequences and contact channels before any future enrollment. The 36 new contacts were created without email/phone; Jeevan previously bounced and Suman's stored email used a non-FM domain. Historical flags require current verification.

No enrollment was requested or performed. Do not automatically enroll all 50, duplicate existing active sequences, or send placeholder/unresolved merge fields.
