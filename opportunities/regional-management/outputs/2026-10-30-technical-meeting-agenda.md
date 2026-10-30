# Proposed technical meeting agenda

Source: [Draft follow-up email](../transcripts/codex/01a18e99-68d7-704a-b6d9-f5545065c0d0.md). Proposed agenda, not an agreed evaluation or confirmed meeting duration.

**Regional Management + Reducto: Document Validation and Technical Evaluation**  
**Proposed duration: 45 minutes**

**Objective:** Agree on how Reducto fits into Regional’s document-intake workflow and define the evaluation needed to support an architecture decision by December 2026 and a late Q1/early Q2 2027 launch.

1. **Confirm priorities and initial scope — 5 minutes**  
   Validate that we’ve captured the main goals: reduce manual review, catch unacceptable uploads early, apply document policies consistently, and give underwriters clear explanations. Choose the first document category to evaluate—proof of address is a useful starting point given the examples discussed.

2. **Walk through representative documents and expected decisions — 10 minutes**  
   Compare acceptable address evidence with a marketing mailer, an unreadable image, and a document containing a discrepancy. For each, establish what should be accepted, returned to the customer, or flagged for review—and what explanation should accompany that outcome.

3. **Review the technical approach with Reducto’s technical lead — 15 minutes**  
   Walk through classification, structured extraction, confidence scores and source citations. Evaluate document agents for policy interpretation and exceptions beyond predefined extraction fields. Clarify:
   - What feedback is needed during camera capture versus after upload, and the acceptable response time.
   - The JSON and application data required to connect with Regional’s underwriting engine.
   - Which checks belong in Reducto, Regional’s systems, or a separate authenticity-verification provider.
   - Document-agent availability and any capabilities that still need validation.

4. **Define a focused evaluation and success criteria — 10 minutes**  
   Agree on representative samples, acceptance policies and expected outputs. Set measurable targets for extraction accuracy, incorrect acceptance/rejection, response time and human-review handling. Confirm the initial workflow’s page volume and peak demand so the evaluation reflects production needs.

5. **Assign owners and work backward from December — 5 minutes**  
   Identify who supplies samples and policies, owns integration, and approves the architecture. Agree on evaluation milestones, a results-review date, and dependencies on the underwriting-engine changes.

**Preparation:** Ask Prabhash to bring a few accepted and rejected documents, the relevant acceptance policy, and an example of the required output. Brief the Reducto technical lead on the [October 30 discussion](https://notes.granola.ai/d/12d2b2c5-4217-45b5-b179-90900fd993fb), especially the SoFi mailer example and his desire to avoid maintaining exhaustive rules.
