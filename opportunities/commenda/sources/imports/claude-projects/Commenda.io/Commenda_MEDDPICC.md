# Commenda — MEDDPICC

*Owner: Vinnie Vaswani (AE) · SE: Joseph Hartono · Exec sponsor: Elliot Goldwater*
*Stage: Freemium / POC · Target ARR: ~$50K · Target close: end of July 2026 (~60% confidence)*
*As of: July 13, 2026 · Next touch: POC sync Tue July 14, 12pm EST*

> Note: filled as full **MEDDPICC** (Reducto's Attio standard). "Decision Process" is the extra "D" beyond MEDPICC.

**Deal health at a glance:** Strong pain + engaged technical POC + positive POC results, but three soft spots: economic buyer has gone quiet, success criteria/go-no-go are undefined, and paper/deployment path is unstarted. Timeline is slipping (July 9 sync already pushed to July 14).

---

## M — Metrics
**What value gets measured.**
- Core pain metric: manual entity onboarding takes **up to a year** for complex multi-entity structures today; Reducto's classify + extract collapses this.
- Volume: **~5,000 docs/mo** pilot → **15–20K/mo** at deal sizing → **15–50K/mo** at full scale (CTO estimate).
- Accuracy: target is **effectively 100% / human-level**, with confidence scores routing low-confidence extractions to human review; latency is not a concern this phase.
- Fields that matter: EIN, registered address, share classes, officer roles, incorporation dates; plus signature/government-stamp verification.
- Deal value: **~$50K ARR** (15–20K docs/mo consumption + $25K platform fee).

🔴 **Gap:** No formal, numeric POC success threshold agreed ("~100%" is directional). Define a measurable pass/fail (e.g., field-level accuracy % on the 7 schemas) before commercial.

## E — Economic Buyer
- **Yaacov Tarko (CTO)** — owns procurement and technical direction, says he can move fast, and no additional sign-off is needed beyond people already on calls. SOC 2 is sufficient to start procurement. Pricing-sensitive on behalf of SMB customers.

🔴 **Gap / risk:** Yaacov declined the June 29 slot and has been largely absent from recent working sessions (Sam & Daniel driving). Re-engage him directly — Adit to send a friendly exec note once this week's results are confirmed; get Yaacov on the July 14 sync or a dedicated pricing call.

## D — Decision Criteria
- ~100% extraction accuracy backed by **confidence scoring / human-in-the-loop**.
- **One pipeline per doc type that generalizes** across every doc of that type — not a proliferation of pipelines (the key message to land).
- Distinguish ownership relationships from third-party agreements in entity structures.
- **Reverse flow:** reuse saved field mappings to auto-fill forms (e.g., W-9) once data exists.
- **Pricing / credit efficiency** — directly influences how broadly Commenda deploys across customer tiers (upmarket vs. SMB).
- Security: **SOC 2 is sufficient.**

## D — Decision Process
- 2-week sandbox POC on the Growth plan; Sam has Studio + API access, **7 schemas loaded**, 15,000 free credits. Daniel (engineer) is independently re-running tests.
- Sequence: run POC → confirm KPIs/success criteria met → commercial proposal → close.
- July 9 sync **pushed to Tue July 14, 12pm EST**; original POC completion was July 14, target commercial close end of July.

🔴 **Gap:** No confirmed go/no-go date and no formal success-criteria sign-off; timeline is slipping. Lock the go/no-go and success bar on the July 14 call.

## P — Paper Process
- Usage-based commercial proposal covering classify / parse / extract / split endpoints + **$25K platform fee**; startup program available to drive credits-per-page down.
- Yaacov handles vendor agreements; no extra sign-off flagged. SOC 2 sufficient.

🔴 **Gap:** Deployment requirements (**SaaS vs. VPC**, security/legal review, MSA/order-form path) **not yet discussed** — explicitly flagged for July 14. Commercial proposal not yet sent (needs Commenda to confirm expected monthly volume for first 6 months).

## I — Identify Pain
- **Primary:** onboarding a large enterprise client means ingesting a massive dump of unstructured corporate docs (COIs, cap tables, org charts, board resolutions, share purchase agreements, passports, PowerPoints, scans) from messy data rooms — done manually today and a hard bottleneck to moving upmarket.
- **Expansion pains (not in POC scope):** tax-filing form mapping reuse; natural-language corporate-secretary filings; long-term vision of a structured compliance event log that auto-surfaces filing obligations against jurisdiction rules.
- Pain is **well-established and quantified** (up to a year of manual work) — the strongest part of this deal.

## C — Champion
- **Sam Suechting** — owns POC scoping/resourcing, pragmatic, primary technical POC and most engaged; best champion candidate.
- **Daniel Sifredo** — hands-on engineer running the independent eval; influencer/technical validator.

🔴 **Gap:** No champion confirmed to be *actively selling internally* to Yaacov. Test and develop Sam: ask him to co-own the mutual action plan and set up the Yaacov conversation. Champion strength currently **unvalidated**.

## C — Competition
- **Extend.ai** — actively being evaluated (reconfirmed by Daniel July 10). Reducto got on the calendar first.
- **Status quo / build-in-house / manual process** — the implicit incumbent.
- **Reducto edge:** third-party benchmark of Deep Extract at 100% coverage / 99.6% precision across 225 docs (beating GPT-5.5, Claude Opus 4, Gemini 3.1); one-pipeline-per-type generalization; confidence scoring for human-in-loop; Workflows product for mixed-batch routing.

---

## Top 3 actions to advance
1. **Lock the July 14 sync** — get Yaacov in the room (or a follow-on pricing call), and define a measurable success bar + go/no-go date.
2. **Open the paper/deployment track** — confirm SaaS vs. VPC, security review scope, and get expected monthly volume so the commercial proposal can go out.
3. **Develop Sam as champion** — have him co-own the mutual action plan and broker the economic-buyer conversation; Adit sends Yaacov a friendly exec note on positive results.
