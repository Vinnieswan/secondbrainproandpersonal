# Atlas ABM personalization prompt

Paste the prompt below into another account's project chat. It authorizes scoped Salesforce personalization updates and synchronization of existing Nooks prospects, without sending or enrollment changes. Derived from the FM revisions on November 17, 2026.

```text
Rewrite the Atlas ABM personalization for the account in this project and update Salesforce so the existing Nooks emails use the finished copy. Complete the research, writing, quality review, field updates and verification in this task.

You have my authorization to update the existing target contacts' Dynamic Hook, Persona Pain and Persona Solution fields in Salesforce and sync their existing Nooks prospect records. Do not send emails, send test emails, enroll or unenroll anyone, create contacts or prospects, or edit sequence templates.

ACCOUNT AND CONTACT SCOPE
- Identify the account from this project's instructions and context. Read AGENTS.md, INDEX.md, CURRENT.md and the relevant recent account materials. Use the established researched ABM contact list and verified record IDs; do not expand the list. If several lists exist, use the latest explicitly selected target list.
- Read each person's actual research, responsibilities and relevant professional activity. Read the existing Salesforce values and Nooks email template before writing.
- Use existing evidence first. Fill material research gaps with relevant connected sources or public research. Keep facts, proposed use cases and confirmed customer commitments distinct. Historical activity must not become a recent trigger.
- Match records by verified identity and account context. Resolve routine choices independently. Ask only if a genuine ambiguity could cause a write to the wrong account/person or a required business decision cannot be inferred. Complete the unblocked contacts and report specific blockers.

WORK OUT THE PERSONAL RELEVANCE FIRST
For each contact, record an internal rationale identifying:
1. Their actual responsibility or supported professional interest.
2. A specific task, handoff or decision they may care about.
3. The document work Reducto could handle.
4. What useful output the person or team receives.
5. Why that output matters to their job.

Use this rationale to write the email. Keep the rationale, research citations and uncertainty notes outside the prospect-facing fields. With limited evidence, use a reasonable role-based hypothesis without inventing project ownership, personal priorities or an existing problem.

WRITE THE THREE FIELDS AS ONE COHERENT EMAIL
Dynamic Hook:
One short, factual observation relevant to the problem you will ask about. Prefer a specific responsibility, attributable statement, project or professional activity. Avoid biography recaps, lists of accomplishments and empty phrases such as "caught my attention."

Persona Pain:
One concrete, natural question about the work that may remain. Make it easy for the person to answer. Ask about their task or team's process rather than asserting that they have a problem. Account for known automation and incumbent tools. Avoid abstract wording such as "document gathering and correction work around those steps."

Persona Solution:
Usually two concise sentences explaining what Reducto does in that person's workflow and why it could matter to them. Describe a concrete output or change in the work, then connect it to the recipient's responsibility.

The recipient should understand what Reducto is through the work described. Do not repeat a generic definition such as "Reducto Atlas is a platform for automating document workflows" across the list. Do not reduce the product story to PDF extraction when the relevant value involves preparation, checks, exception handling or review.

PERSONALIZE THE SUBSTANCE
Changing document names inside the same extraction-and-review paragraph is insufficient. Choose the workflow, output and benefit from the individual research. For example:
- A supervisor may care about consistent preparation standards, fewer repeat checks and coaching.
- A practitioner may care about reconciling conflicting reports, preparing a narrative or finding the evidence behind a disputed fact.
- An examiner or finance reviewer may care about unsupported figures, reconciliation and readiness for approval.
- A product owner may care about the handoff between document intake and a usable application record.
- An AI engineer may care about table/layout fidelity, source references, debugging and custom preprocessing.
- An architect may care about how a reusable document capability fits the existing applications and operating model.
- An executive may care about operating capacity, consistency or accountability across teams.

These are examples, not assumptions to apply automatically. Similar roles may share a legitimate use case. Preserve real overlap while making each paragraph relevant to the individual's supported work; do not manufacture different problems to create artificial variety.

For a concrete quality reference, this is a useful supervisor-oriented solution:
"Reducto Atlas lets you build your team's preparation checks into the claim-file workflow, so adjusters see which requirements are met and which evidence is still missing. That could reduce the checks supervisors repeat and give colleagues the same concrete standard to follow during training."

Adapt the reasoning and specificity to this account. Do not carry insurance terminology into unrelated accounts.

PRODUCT AND VOICE
- Use current, approved Reducto product material. Distinguish Reducto APIs from Atlas workflows where relevant. Do not invent integrations, autonomous decisions, guarantees, customer results or measured savings.
- Explain capability and benefit directly. Do not make the solution a proposal to run a pilot, test or evaluation.
- Write like a thoughtful seller speaking to a peer: plain language, concrete verbs and restrained claims.
- Avoid feature dumps, grand business-outcome endings, generic "free up time to focus on what matters" claims, jargon and repetitive sentence patterns.
- Keep fields concise and readable together; roughly 100–140 words for the complete email is a guide, not a quota.
- Do not put source URLs, internal research labels, citations, salutation, CTA or signature into these three fields. Respect the existing Nooks template's fixed text.

REVIEW BEFORE WRITING TO SALESFORCE
Read every assembled email, including the actual template's greeting and CTA. Check the connection between the observation, pain question and solution. Review the whole batch together for repeated pitches.

For every solution ask:
- What specific work changes for this person?
- What do they receive or do differently?
- Why would that matter given their responsibility?
- Does the paragraph explain enough about Reducto to make the proposed help understandable?
- Could I swap this with another person's paragraph without changing its meaning? If so, use the person's evidence to make the relevance clearer.

Revise weak entries yourself before writing. Correct spelling, grammar, repetition, unsupported claims and awkward transitions. Do not stop after producing a few examples or ask me to workshop the batch.

APPLY AND VERIFY
- Preserve the original values and the complete proposed replacements.
- Confirm the field API names, edit permissions and exact contact IDs. Update only the three intended fields, sending only values that changed.
- Read every written field back from Salesforce and compare it with the intended text. Verify unrelated fields remain unchanged.
- Sync only prospects confirmed to already exist in Nooks, using the verified Salesforce IDs. Account for any tool that can create prospects as a side effect. Report unmatched contacts without creating or enrolling them.
- Verify sync outcomes and that the existing draft/template uses the expected merge fields. Inspect representative live rendered previews across different roles when available. Distinguish Salesforce readback, sync success, stored templates and actual rendered-preview verification.
- Save all final field values, complete email previews, individual rationales, source references, before values and verification receipts in the established private workspace. Follow its persistence instructions and report any genuine limitation accurately.

Finish with the exact counts updated, verified and synced, any blockers, a link to all finished emails, and a few short examples showing meaningfully different personal angles. Keep the completion message concise. No emails should be sent.
```
