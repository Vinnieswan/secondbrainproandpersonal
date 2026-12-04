# How to score a call

This is the procedure for one call. The backfill, the capture sweep and any one-off "score this call" request all follow it. The rubric itself is in [rubric.md](rubric.md); read that first.

## Inputs
- **Gong call ID.** Use `get_call` for the title, participants and their affiliation, and `get_transcript` for the full speaker-labelled text. For a call that has no Gong recording, use the Granola transcript: Microphone is Vinnie, System audio is everyone else.
- **Talk mechanics.** Take the call's row from `data/metrics-*.csv` if there is one; rows are keyed by call and rep, because a joint call has one row per scored person. Otherwise run `python3 scripts/call_metrics.py <transcript.md> --rep "<Rep Name>"` from the repository root.
- **Who is scored.** `rep` is one of:
  - `vinnie` for Vinnie's calls;
  - `P01`–`P11` for AE peers (P11 is a Growth AE);
  - `L01` for the sales leader;
  - `CEO` for Adit Abraham, CEO and co-founder.

  Never write a peer's or the leader's name in any committed file, including inside quotes. Replace it with the code. The name-to-code map is kept outside the repository.
- **Folders:** `scorecards/vinnie/`, `scorecards/peers/`, `scorecards/leader/` and `scorecards/ceo/`.
- **Founder lens.** Score the six [founder-lens](founder-lens.md) dimensions on every CEO call and on every Vinnie call scored from 2026-12-04 onward.

## Procedure
1. **Read the whole transcript before scoring anything.**
2. **Decide the call type** by what actually happened: discovery, evaluation, technical, commercial or expansion.
3. **Decide the rep's role** on the call:
   - `lead`: the rep ran it.
   - `shared`: the rep and another Reducto person each ran part of it.
   - `support`: someone else ran it, and the rep said little.

   If the rep's role is `support`, write only a short scorecard with a `rep_role` of `support` and null scores.
4. **Score all ten dimensions,** using the anchors in the rubric. Every score needs a timestamp and a quote of 25 words or fewer. Every score of 3 or less needs a rewrite: what a master would have said at that moment, in one or two sentences.
5. **Pick out the best moment, the one coaching moment, one habit, and a one-line verdict.**
6. **Tag patterns,** using only the tag list below.
7. **Write both files:**
   - the `.json` file, using the schema below, at `scorecards/<folder>/<YYYY-MM-DD>-<account-slug>-<call_id>.json`;
   - the matching `.md`, rendered from the JSON with `python3 scripts/render_scorecards.py <file.json>`. Don't hand-write the Markdown.

   Don't compute the weighted overall score; the aggregation script does that.

## Pattern tags
Use only these tags:

| Category | Tags |
|---|---|
| Call control | `strong-upfront-contract`, `no-upfront-contract`, `ceded-control`, `recovered-control`, `ran-out-of-time` |
| Discovery | `layered-follow-ups`, `accepted-vague-answer`, `stacked-questions`, `leading-questions`, `pitched-before-discovery`, `long-monologue` |
| Problem and impact | `root-cause-found`, `symptom-only`, `impact-quantified`, `volume-not-value` |
| Urgency | `compelling-event-found`, `no-why-now`, `success-criteria-agreed` |
| Insight | `insight-reframe`, `generic-pitch`, `tailored-to-persona`, `feature-dump` |
| Consultative | `hypothesis-led`, `strong-synthesis`, `no-synthesis` |
| Power | `decision-process-mapped`, `no-decision-process`, `economic-buyer-engaged`, `champion-tested`, `multi-threaded`, `single-threaded` |
| Tension | `explored-objection`, `answered-objection-too-fast`, `traded-concession`, `free-concession`, `candid-about-limits`, `asked-the-hard-question` |
| Close | `dated-next-step`, `vague-next-step`, `customer-owned-action`, `invite-sent-live`, `mutual-plan` |

## JSON schema
```json
{
  "call_id": "…", "rep": "vinnie | P01…P11 | L01 | CEO", "date": "YYYY-MM-DD", "account": "…",
  "title": "…", "gong_url": "…", "sample": "discovery | active",
  "call_type": "discovery | evaluation | technical | commercial | expansion",
  "rep_role": "lead | shared | support | excluded",
  "other_reducto": ["SE", "CEO", …],
  "scores": {
    "command":        {"score": 1-5 | null, "evidence": "[mm:ss] quote", "rewrite": "… | null"},
    "current_state":  {…}, "root_cause": {…}, "impact": {…}, "future_urgency": {…},
    "insight": {…}, "hypothesis_synthesis": {…}, "decision_power": {…},
    "tension_discipline": {…}, "advance": {…}
  },
  "best_moment": {"ts": "mm:ss", "quote": "…", "why": "…"},
  "coaching_moment": {"ts": "mm:ss", "said": "…", "master": "…", "why": "…"},
  "habit": "…", "verdict": "…", "tags": ["…"],
  "role_note": "who ran the call and what the rep's part was",
  "with_ceo": true | false,
  "joint_note": "joint AE + CEO calls only: how they split the call and who owned the deal",
  "founder_lens": {"narrative": {"score": 1-5 | null, "evidence": "…", "rewrite": "… | null"},
                   "credibility": {…}, "altitude": {…}, "candor": {…}, "vision_to_deal": {…}, "presence": {…}}
}
```

## Markdown layout
1. **Header table:** call, date, account, type, role, the Gong link, and the talk mechanics.
2. **Score table:** one row per dimension, with score, evidence and rewrite.
3. **Best moment.**
4. **The one coaching moment:** what was said, then what a master would have said.
5. **One habit to practice.**
6. **Verdict:** one line.

Keep it under about 120 lines. Quote no more than the evidence needs, and never copy long stretches of the transcript.
