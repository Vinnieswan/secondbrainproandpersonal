---
name: reducto-lead-hunting
description: Hunt for AI/ML and document-processing prospects at target companies, using Deepline's role-based contact search plus an open-web evidence sweep (LinkedIn only signed out, never the seller's account). Use this skill whenever the user wants to find specific kinds of people at specific companies — phrases like "find leads at," "hunt prospects at," "build me a target list," "who at [company] works on [AI/ML/RAG/OCR/document AI]," or any time the user pastes a list of companies and asks who they should talk to. The skill walks the user through a guided menu (or skips it for fast/custom paths), finds people two ways (Deepline by title, and company sites, press, filings and case studies by evidence), runs smart post-filters, ranks contacts for Reducto ICP fit with an evidence tag on every row, and exports an audit CSV plus a seller-facing prospecting sheet. Also trigger when the user asks for the same workflow but only mentions one part of it (e.g., "find me ML engineers at these companies who work on document AI").
---

# Reducto Lead Hunting

Guide a user through finding, qualifying, ranking, and exporting Reducto-ICP contacts at a list of target companies.

The skill is opinionated by default and configurable on demand. Most users will paste a company list and want sensible defaults applied. Some will want to drill down. All paths converge on the same two outputs: an audit CSV of every contact (ICP ranking, evidence, post-filter annotations), and a person-per-row prospecting sheet of the top 5 per company that the seller works from directly.

**Banned word: "remit."** Never use it anywhere this skill writes: the audit CSV, `icp_reasoning`, the prospecting sheet, company notes, or chat. Say "what they work on," "their scope," or "their responsibilities" instead. ("Remittance" as a document type is a different word and is fine.)

**Core promise to the user:** at every stage you will see plain numbers (how many surfaced, how many passed filters, how many were ranked, what it cost and what the rest will cost). You should never have to ask "wait, how many did you find?" — that report comes automatically.

## LinkedIn rule (hard rule, applies to every subagent)

**LinkedIn: signed out only, never the seller's account.** LinkedIn is fair game for research, but no agent ever uses it as the seller.

- Read LinkedIn pages only in the built-in Claude browser (`mcp__Claude_Browser__*`), which is not signed in. Never open linkedin.com in Claude in Chrome (`mcp__claude-in-chrome__*`) — that is the seller's real Chrome, signed in to their account.
- Before the first LinkedIn page in a session, open `https://www.linkedin.com/feed/` in the built-in browser and confirm it redirects to `/login`. If a feed loads, stop and tell the seller; do not read anything.
- Never sign in, join, click "Continue with Google", or type into any LinkedIn form.
- Expect the authwall. Signed out, a direct profile URL usually lands on "Join LinkedIn" (verified 2026-10-09). That ends the attempt — do not retry, reload or work around it.
- `site:linkedin.com` web searches and their snippets are fine; they never touch the seller's account.
- Low volume, one page at a time, read-only.

The seller's LinkedIn account is a sales asset, and LinkedIn restricts accounts for automated reading, not only for automated actions — hence the line between signed-out research and their account.

Copy this section into every subagent brief — subagents do not see the seller's memory. Browser reads of LinkedIn happen in the parent session, one at a time, because there is one browser; subagents use `site:linkedin.com` searches.

## Prerequisites

1. **Deepline CLI, authenticated.** Check with `deepline auth status --json`. If the command is missing, tell the user to install it and stop — setup opens a browser sign-in that only they can complete:
   ```bash
   npm install -g deepline@latest
   deepline setup --json
   ```
   If Deepline is unavailable and the user wants to proceed anyway, offer an **open-web-only run**: Track B below, every row `sourced:`. Smaller lists, higher precision.
2. **Web search** (WebSearch / WebFetch) for Track B and company notes.
3. **Python 3 with `openpyxl >= 3.1`** for the prospecting sheet.

Clay is retired. Do not use the Clay connector even if it is still connected.

## Deepline: what this skill uses

Read each contract live before the first paid call of a run. `describe` and `check` are free; `run` and `tools execute` can spend credits.

| Job | Route | Inputs |
|---|---|---|
| People at a company by role | `prebuilt/company-to-contact` | `company_name`, `domain`, `roles` (string[]), `seniority` (string[]), `limit` (1-100) |
| Company firmographics (services-firm check, entity resolution) | "Enrich a company" prebuilt — find it with `deepline search --type prebuilts "enrich company"` | domain |

Commands you will use:

```bash
deepline plays describe prebuilt/company-to-contact --json        # inputs, outputs, provider order
deepline plays check prebuilt/company-to-contact --json           # contract available? (free)
deepline plays run prebuilt/company-to-contact --input '<json>' --watch
deepline runs get <run-id> --full --json                          # which provider hit, per-step outcomes
deepline runs export <run-id> --out <file>.csv
deepline tools describe <tool-id> --json                          # pricing unit for a tool (free)
deepline billing balance --json                                   # before and after every pilot
deepline billing limit --json                                     # workspace monthly cap
```

**Output field names are not documented publicly.** Run `plays describe` once per run and map whatever it returns onto the normalized schema below. Do not guess field names; if the describe output and this table disagree, the describe output wins.

**Cost is measured, not quoted.** Deepline prices per provider and per outcome (per request, per page, or per result — a miss can cost differently from a hit), and composed plays bill to child runs, so the parent run's billing field understates cost. The true cost of anything is the `billing balance` difference before and after. Published reference points: DropLeads Search People is free through Deepline, Icypeas Find People is 0.14 credits per returned contact. Treat these as hints and measure.

**Never remove or raise the workspace cap** (`deepline billing off` / `set-limit`) without the user's explicit yes. A budget stated in chat cannot stop provider calls already in flight, so the pilot is the real safeguard.

## What this skill does NOT do

- **No "include past experiences" toggle** — we want CURRENT employees only. Deepline's resolver targets current employer; the current-employer post-filter catches the rest.
- **Nothing on the seller's LinkedIn account.** See the LinkedIn rule above.
- **No contact enrichment.** This skill never looks up emails or mobile numbers: no Deepline email or phone waterfalls, no `person-linkedin-to-email`, no `enrich_phone_finder`, no Lead Magic or Prospeo. The output is names, titles, LinkedIn URLs and evidence. If the seller asks for emails or mobiles, say the skill no longer enriches and leave that step to them.

Deepline's `seniority` input is used, but only as a loose hint to the provider. The ICP ranking, not the seniority filter, decides who matters.

## Two tracks, one list

Every hunt finds people two ways and merges them. They replace the old keyword-on / keyword-off dual run, and they fail in opposite directions, which is why you need both:

| | Track A — Deepline by title | Track B — open-web evidence |
|---|---|---|
| Finds | people whose **title** matches a persona | people whose **work** is visible: they wrote, spoke, were quoted, were named |
| Strength | breadth; catches leaders who never publish | precision; every find comes with a source URL and date |
| Weakness | title is the whole input — no evidence they touch documents | misses quiet people; sources go stale |
| Default evidence tag | `title only:` (or `title+product:` if the title names a real product line) | `sourced:` |
| `source` value | `deepline` | `web` |

A person found by both gets `source: both` and keeps the `sourced:` evidence. In past runs the best prospect was usually a Track A title that Track B could then confirm.

## Three paths at the start

Open with this menu:

> "Great — let's hunt some Reducto prospects. Paste your target companies (names or domains, one per line or comma-separated), and pick a path:
>
> **1. Fast path** — All 7 personas, full exclusions, both tracks (Deepline by title + open-web evidence sweep). No menus. Default if you just say 'go.'
>
> **2. Custom titles** — Paste your own list of target titles and I'll run on those. Both tracks.
>
> **3. Guided** — Full menu (personas, keywords, exclusions, optional filters) in one screen and you pick across all of it in one reply."

If the user pastes companies and says "go," "fast," or doesn't specify, default to the **fast path**. If they say "guided," go to the guided menu. If they paste a title list directly, go to **custom titles**.

## Pilot and scale check (mandatory, every run)

Before searching the whole list, **pilot Track A on one or two representative companies** (one large, one mid-size if the list has both). Record `deepline billing balance --json` before and after. Then surface:

> "Pilot on [Company A] and [Company B]: [x] contacts returned, [y] passed filters, [z] credits used (~[z/2] per company).
> For **N companies**:
> - Track A (Deepline): ~[N × z/2] credits, ~N × [contacts/company] raw contacts
> - Track B (open web): free, ~1-2 min per company
> - Workspace cap: [cap and remaining, from `billing limit`]
>
> Proceed?"

For a single company the pilot *is* the run; show the credits used and carry on. The point is that no one learns the cost of a 40-company hunt after spending it.

## Path 1 — Fast path

User pastes companies, says go. Defaults applied automatically:

- Personas: **all 7**, mapped to Deepline role groups (see "Track A call shape")
- Track B: on, using the 49 searchable keywords from `references/keywords.md` plus the evidence sources listed below
- Exclusions: full list, applied as a **post-filter** (with smart conflict drops — see "Smart conflict handling")
- Location: no filter
- Per-company cap: **no cap**

Confirm once with the pilot and scale check, then run.

## Path 2 — Custom titles

User pastes companies and a title list. Defaults applied:

- Titles: user's list, grouped into Deepline `roles` arrays of 3-5 precise titles each
- Track B: on unless the user asks for titles only
- Everything else: same as fast path

Confirm once and run.

## Path 3 — Guided

Show the full menu in a single message. The user replies with their picks across all sections in one reply (no back-and-forth).

> "Pick across these. Reply with your selections in one message — anything you don't mention uses the default.
>
> **A. Personas** *(default: AI/ML Builders)*
> 1. Title-Only Sniper — surgical, ~80% relevant, no keywords needed
> 2. AI/ML Builders — engineers and applied scientists
> 3. Founders & Co-Founders — startup builders
> 4. Technical Leadership — C-suite, VPs, Directors
> 5. Technical PMs — technical and AI/ML product managers
> 6. Software Engineers — broad, needs evidence
> 7. Data Platform — high noise, evidence mandatory
> *(Say "what's in [persona]" to see titles)*
>
> **B. Title strictness** *(default: Broad)*
> - Broad — loose post-filter on the returned title
> - Strict — the post-filter demands an exact normalized title match
>
> **C. Tracks** *(default: both)*
> - Both — Deepline by title + open-web evidence sweep
> - Deepline only — faster, cheaper research, every row starts `title only:`
> - Open web only — no credits for search, fewer people, every row `sourced:`
>
> **D. Exclusions** *(default: all 130 on)*
> - All categories on (recommended)
> - Turn off specific categories: GTM/Revenue, Implementation/Services, People/HR, Marketing/Content, Academic, Operations/Admin, Other Tech, Design/QA, Finance/Legal/PM
> - All off
>
> **E. Optional filters** *(default: none)*
> - Locations include / exclude (post-filter on returned location)
> - Per-company cap *(default: no cap)*"

Read `references/personas.md`, `references/keywords.md`, and `references/exclusions.md` when the user asks to drill into any section.

User replies, you confirm the assembled plan once, then run.

## Smart conflict handling

When the persona's title list contains substrings that also appear in the master exclusion list (specifically "Research Scientist"), automatically drop those exclusions for this run and tell the user:

> "Note: dropped 'Research Scientist' from exclusions because it's part of your selected persona. Academic exclusions (University, College, etc.) still apply — university researchers are still filtered out."

At education accounts, "College" and "Student" are product words, not exclusions. Check the account's business before applying the Academic category.

## Track A — Deepline by title

### Call shape

One `prebuilt/company-to-contact` call per company per **role group**. Deepline matches best on precise title strings; a long list of loosely related titles makes it noisier. Group persona titles into arrays of 3-5:

```bash
deepline plays run prebuilt/company-to-contact --watch --input '{
  "company_name": "Acme Corp",
  "domain": "acme.com",
  "roles": ["Head of AI", "VP of AI", "Director of AI", "Chief AI Officer", "Head of Machine Learning"],
  "seniority": ["C-Level", "VP", "Head", "Director"],
  "limit": 25
}'
```

Fast-path role groups (each one call per company):

| Group | Roles | Seniority |
|---|---|---|
| AI leadership | Head of AI, VP of AI, Director of AI, Chief AI Officer, Head of Machine Learning | C-Level, VP, Head, Director |
| Document AI builders | Document AI Engineer, Applied AI Engineer, Applied Scientist, LLM Engineer, RAG Engineer | Senior, Manager, Entry |
| ML builders | Machine Learning Engineer, AI Engineer, Staff AI Engineer, Founding AI Engineer, Generative AI Engineer | Senior, Manager, Entry |
| Technical leadership | CTO, Chief Data Officer, VP Engineering, Head of Engineering, Director of Engineering | C-Level, VP, Head, Director |
| Founders | Co-Founder, Founder, CEO | Founder, C-Level |
| Technical PMs | AI Product Manager, Technical Product Manager, Director of Product | Manager, Director, Head |
| Data platform | Head of Data, Data Platform Lead, Director of Data Engineering | Head, Director, Manager |

Software Engineers (persona 6) is not in the fast path's Track A: a title-only search for "Software Engineer" at a large company returns hundreds of rows with no signal. Run it only when the user picks it, and rank its rows only with Track B evidence.

The Founders group only earns its credits at small and mid-size companies. Skip it above ~1,000 employees and say so.

**Title wording varies more than personas assume.** The best prospect in the Aug 2026 Revantage run was a "Global Head, AI Engineering" that every persona phrasing missed. When a role group comes back thin at a large company, add the variant forms ("AI Engineering", "Vice President of Engineering", "Global Head") as their own group before concluding nobody is there.

**Tune after the pilot, not before.** If a group returns mostly off-target titles at the pilot company, tighten it to the 1-3 most precise strings. If it returns nothing, try one broader title. Say what you changed.

### Wrong-entity / no-entity detection

`company-to-contact` resolves the company before searching. Compare what it resolved (the company name/domain fields in the run output — check `runs get --full`) against the user's input:

| Class | Trigger | Surface to user |
|---|---|---|
| `no_match` | 0 contacts and no resolved company | "Deepline couldn't resolve this company — check the domain, or run it open-web only?" |
| `wrong_entity` | Resolved name shares no 3+ char tokens with the input name | "Deepline resolved [returned name] for [input name] — looks like the wrong company. Skip, fix the domain, or open-web only?" |
| `merged_entity` | Resolved name matches a different company in the list | "Deepline returned [merged name] for [input domain] — possibly an acquisition. Confirm?" |

Before calling something wrong, follow the domain's redirects: the "confusable" is often the same company on its old domain, and a domain that does not redirect can be a parked lookalike of the legal name.

Surface all flagged companies in one batch after the pilot and Track A dispatch, so the user can fix or skip in one decision before ranking starts.

## Track B — open-web evidence sweep

One research subagent per company (or per few small companies). It looks for people whose work is visible, with a source URL and a date for each. Copy the LinkedIn rule into the brief.

Sources, roughly in order of yield:

1. **Vendor case studies and press.** Platform vendors (FloQast, Coupa, UiPath, ABBYY, Hyperscience, AWS, Databricks, Snowflake, Microsoft) publish customer stories that name the champion and the document problem. Check whether the page is a real case study: `/solutions/companies/<target>` pages are bulk-generated SEO and name no one.
2. **The company's own site.** Leadership and team pages, engineering blog bylines, newsroom quotes. Use the site's APIs rather than crawling (WP-JSON `/wp-json/wp/v2/users` and `/posts`, sitemaps, Greenhouse/Lever/Ashby/Workday job boards).
3. **Job postings.** AI/ML and back-office postings name the parser in use, the document volume and often the hiring manager or team lead.
4. **Filings and audits.** 10-K, proxy, annual reports and audit findings name executive officers and state document failures, dated.
5. **Conference and webinar speaker pages, papers, patents, GitHub org members.** These are good evidence of what someone works on. Outreach must not cite talks, podcasts or interviews (that is the first-email rule), but a speaker page can still establish what their job is.
6. **LinkedIn, signed out.** `site:linkedin.com/in "<company>" ("<title term>" OR "<keyword>")` snippets surface names and current titles cheaply, and confirm a current employer for an older source. A snippet that only restates a title is title-grade, not `sourced:`; one that quotes their own words about document or extraction work counts. Public profiles that render signed out can be read in the built-in browser per the LinkedIn rule; most hit the authwall.

Search phrasing that works: `"<company>" ("OCR" OR "document AI" OR "intelligent document processing" OR "extraction")`, `site:<company domain> "<keyword>"`, `"<company>" "head of AI" OR "chief AI officer"`, `"<company>" case study <vendor>`. Use the 49 searchable keywords from `references/keywords.md`; `Unstructured`, `grounding` and `context window` flood web results the same way they flooded Clay's — keep them for scoring, not for queries.

What each find must carry: name, title as the source states it, the source URL, the source date, and one line on what the source says they do.

**AI-written newswires fabricate announcements.** A press release that appears only on syndication sites (StreetInsider, EIN Presswire and similar) and not on the company's own newsroom is not evidence. Neither is a company page that is visibly AI-generated filler.

**Services firms describe clients, not themselves.** An integrator's case study or a law firm's AI page describes client work. The person named works at the vendor, not at the client account.

**Conglomerates:** the signal often lives in one division. Search the division name, not only the parent.

## Merging, dispatch and the normalized schema

### Dispatch

- **≤ 5 companies:** Track A in the parent with parallel `deepline` calls; Track B in one subagent per company.
- **> 5 companies:** a Track A dispatcher subagent (runs all `company-to-contact` calls, writes raw output to the state directory, returns counts and run IDs only) plus Track B subagents (~5 companies each, each writing its finds to its own JSON file). Never pull raw provider JSON into the parent.
- **Aggregation is a Python script** that reads every file, normalizes to the schema below, dedupes and writes one master JSON.

### Normalized contact schema (every subagent emits this exact shape)

```json
{
  "name": "<string>",
  "first_name": "<string>",
  "last_name": "<string>",
  "title": "<string>",
  "company": "<string>",
  "domain": "<string>",
  "location": "<string>",
  "linkedin_url": "<string — from Deepline output or a site:linkedin.com search result>",
  "source": "deepline | web | both",
  "source_url": "<string — the page that names them; blank for deepline-only rows>",
  "source_date": "<YYYY-MM-DD or blank>",
  "source_says": "<one line: what the source says they do>",
  "deepline_run_id": "<string or blank>",
  "currently_at_company": true | false | "unverified",
  "title_match": true | false,
  "icp_rank": 1-10 | null,
  "icp_evidence": "sourced | title+product | title_only",
  "icp_reasoning": "<string, prefixed with the matching evidence tag>"
}
```

`icp_evidence` is required on every ranked row and must agree with the prefix on `icp_reasoning`. A ranked row with `icp_evidence: title_only` and `icp_rank` 1-5 is a schema violation — fix the rank or find the evidence.

**Dedupe on normalized `first_name + last_name + domain`** (lowercase, strip accents, punctuation and middle initials; collapse "Dan"/"Daniel" only when the title also matches). Keep the earliest `deepline_run_id` and every `source_url`.

## Three post-filters always run

These are where precision comes from. All three are free.

### 1. Current-employer post-filter

- **Track A rows:** trust Deepline's resolved current company. Set `currently_at_company: false` if the returned company/domain doesn't match the target. Keep them in the data but flag — don't delete.
- **Track B rows:** a source dated within the last **12 months** counts as current. Older than that, set `currently_at_company: "unverified"` unless Track A, a second dated source, or a signed-out `site:linkedin.com` snippet showing the target as current employer confirms them. An `unverified` row cannot rank in the top 5.
- **School domains are affiliation, not employment.** A `.edu` address or a university page means alumni, faculty or a guest lecture. It does not mean they work at the target. The exception is an academic medical center, where faculty hold joint appointments: a `usf.edu` address on someone whose title names a Moffitt department is a Moffitt employee. Decide on the named employer and department, never on the domain alone.

### 2. Normalized substring title post-filter

For each contact, normalize their current title and the include-list strings (lowercase, strip punctuation, collapse whitespace). Require the contact's normalized title to contain at least one normalized include string as a substring. Set `title_match: false` if not. Flag, don't delete.

**Anchor short terms on word boundaries — include list, exclusion list and level-only list alike.** A bare `cto` matches inside "dire**cto**r" and "se**cto**r"; in the Aug 2026 IMF run that inflated the passing count from 61 to 79, all of it senior-sounding titles a ranker promotes. Match any single-token term of five characters or fewer with `\b` boundaries (`cto`, `cio`, `caio`, `ai`, `ml`, `sdr`, `bdr`, `sre`, `pmo`, `rpa`, `phd`, `qa`, `hr`); let longer and multi-word terms match as plain substrings.

**Add the other word forms.** Substring matching under-matches on morphology: "Product Manager" does not match "Director of Product Management", and "AI Engineer" does match "AI Engineering" but "Head of AI" does not match "Global Head, AI Engineering". Put the `-ment`/`-ing` forms and spelled-out variants in the include list (`Product Management`, `AI Engineering`, `Data Science`, `Vice President`), and verify by printing the passing titles — a missing name is invisible in a total.

### 3. Exclusion post-filter

Apply all 130 exclusion terms from `references/exclusions.md` to the contact's normalized title. Set `title_match: false` and record *which* term fired in the contact's notes, so the user can audit and override a bad call.

**Normalize level-vs-function before applying it.** At services firms, BPOs, GCCs, and consultancies, titles encode *seniority*, not *job function*. EXL's ladder runs Executive → Analyst → Consultant → Assistant Manager → Lead Assistant Manager → Manager → Senior Manager → AVP → SAVP → VP → SVP → EVP, and none of those words say what the person does. Two rules follow:

- A title that is **level-only** ("Senior Manager", "Consultant II", "Assistant Vice President") has no function signal. Fail it on title-match, but don't record it as *excluded* — it's unknown, not disqualified.
- A blanket `Consultant` exclusion would delete real technical ICs. When the title carries an **AI/ML/data qualifier** — "Sr. Consultant AI", "AI Consultant", "Senior Data Engineer Consultant" — keep the contact and note the override.

The same logic applies to `Manager`, `Associate`, `Executive`, and `Analyst` at these firms. Say in the run summary that you did this.

All filter results go into the contact's row so the user can audit and override.

## ICP Analysis & Ranking

Pure reasoning, no tool call. Rank surviving contacts (those passing the post-filters) by Reducto ICP fit. Reducto sells document parsing, OCR, IDP, and RAG infrastructure.

Tier scoring:

- **Tier 0**: Document AI Engineer, Document Intelligence Engineer, IDP Engineer, Head/VP/Director of AI, CAIO, Founding/Applied AI Engineer, Staff/Lead AI Engineer
- **Tier 1**: Generic AI/ML Engineers, ML Engineers, Senior ML Scientists, Industry Research Engineers
- **Tier 2**: CTO, Chief Data Officer, VP Engineering, Head/Director of Engineering
- **Tier 3**: Founders, CEOs, CPOs (small/mid-stage companies)
- **Tier 4**: Technical PMs, AI Product Managers
- **Tier 5**: Software Engineers without explicit AI/ML title
- **Tier 6**: Data Platform / Data Engineering (high noise per the guide)
- **Tier 7**: Other miscellaneous

Within each tier, prefer:
1. Evidence (`sourced:` over `title+product:` over `title only:`)
2. Decision-making authority (VP/Head/CTO over IC)
3. Use-case fit by industry (legal-tech: contract extraction; fintech: invoice; healthcare: claims)

Quiet operations-heavy accounts often run AI out of finance. If Track B found a controller or CFO named in close-automation or AP-automation vendor press, that person is a real champion even though no persona lists their title. Rank them on the sourced evidence and say why.

Mark top 10 per company with `icp_rank` 1-10 and a one-line `icp_reasoning`. Everyone else gets `icp_rank: null`.

### Every `icp_reasoning` must declare its evidence class

This is not a style rule. In the Aug 2026 Jack Henry run, eight of ten ranked rows were written in the same confident voice ("owns the pipelines the extracted data lands in", "builds on the side where extracted fields feed SAR narratives") when the only input was a job title from the people-search provider. One row, a "Director of Data Ops" with **no** keyword evidence, was ranked 9th on a job description the model invented from the words "Data Ops". The seller caught it. The confident voice is what hid which rows had evidence and which were guesses.

**Prefix every `icp_reasoning` with one of three tags**, and let the prose that follows stay inside what the tag licenses:

| Tag | Means | What the prose may claim |
|---|---|---|
| `sourced:` | A page you READ names this person and says what they do — a signed-out LinkedIn profile or snippet counts only if it states their work, not just their title. Cite it inline (publication + date). | What the source says, quoted or closely paraphrased. |
| `title+product:` | Their title names a real product line or org you researched separately, so the title-to-product link is verified even though what they personally work on is not. | The product connection. Say "owns" only of the product line, never of a specific workflow. |
| `title only:` | The title is the entire input. | The title, restated. Nothing about what they touch, feel, or own day to day. |

Never write `owns`, `builds`, `carries`, `runs`, or `their week` under `title only:`. Under `title only:` the honest form is "title suggests X; unverified whether their work touches documents."

**A `title only:` row cannot rank above 5.** The top of the list is where the seller spends personalization effort, so it is reserved for rows with `sourced:` or `title+product:` evidence. A generic-function title (Data Ops, Data Platform, Analytics, Solutions, Operations, or any level-only grade) from Track A alone **cannot be ranked at all** — it goes to the bench. Rank fewer than 10 rather than padding to 10 with title guesses, and say in the transparency report how many slots you left empty and why.

### Evidence pass (the fix for `title only:` rows)

When more than half the ranked rows would be `title only:`, offer this before ranking is final:

> "N of the top 10 are ranked on job title alone, with no evidence their work touches documents. I can run a targeted web search on each of them — their name plus the company, LinkedIn snippets included (signed out, never your account) — for a byline, a talk listing, a quote or a case study. It's free, it takes a couple of minutes, and it replaces my guess with something they or their company published. Worth it before I build the sheet? Or ship as-is with the evidence tags visible?"

Default to offering it. For each row, one subagent search pass: `"<full name>" "<company>"`, then `"<full name>"` plus the strongest document keyword for their vertical, then `site:linkedin.com/in "<full name>" "<company>"`. Copy the LinkedIn rule into the brief. A row with a hit is upgraded to `sourced:` and its reasoning rewritten from the source. A row with nothing stays `title only:` — that is a real result, not a reason to keep searching. Re-rank if the evidence changes the order, and tell the user what moved.

## TRANSPARENCY REPORT (mandatory before the export)

Once ranking is done, surface a complete numerical breakdown. **Show all of these in one block**, then ask the exclusion question.

```
SEARCH COMPLETE — N companies processed.

  Track A (Deepline by title):   X1 contacts, Z1 credits
  Track B (open-web evidence):   X2 contacts with sources
  Found by both:                 X3
  After dedup:                   Y unique contacts

  Filter results:
    Pass current-employer filter: A   (unverified, source > 12 months: A2)
    Pass title-match filter: B
    Pass BOTH filters (high-confidence): C

  ICP ranking applied to passing contacts:
    Top-10 per company (the ranked tier): R
    Passing-but-not-in-top-10 (the bench): R2
    Failing one or both filters (audit only): F

  Evidence behind the R ranked rows:
    sourced (a page names this person):        S1
    title+product (title names a real line):   S2
    title only (title is the whole input):     S3
    Ranked slots deliberately left empty:      S4   <- padding to 10 with title guesses is not allowed

  Flagged companies (wrong/no/merged entity): W
  Companies you flagged as excluded (e.g., existing customers): E
  Credits spent so far: Z  (balance before → after)
```

Then surface the **top-tier picks per company** (rank-1 contact at each, with title, evidence tag and one-line reasoning) so the user can sanity-check the ranking before the export, and ask once:

> "Any companies to exclude (e.g., existing customers)? Otherwise I'll write the audit CSV and draft the prospecting sheet."

Don't bias by only showing rank-1 picks; the unranked bench often contains valuable contacts at companies that returned a deep team.

## Step 3 — CSV export (the audit record)

Always rebuild from the master state file, never from conversation context: re-apply post-filters and ranking from the master JSON.

**Required columns (in this order):**

| Column | Always present? | Notes |
|---|---|---|
| Company | Yes | Search target |
| Domain | Yes | |
| Name | Yes | |
| Title | Yes | Current title |
| Location | Yes | |
| Source | Yes | "deepline" / "web" / "both" |
| Source URL | Yes | The page that names them; blank for deepline-only rows |
| Source Date | Yes | YYYY-MM-DD |
| LinkedIn URL | Yes | From Deepline or a `site:linkedin.com` search result |
| Currently at Company | Yes | Yes / No / Unverified |
| Title Match | Yes | Yes/No from the title post-filters |
| ICP Rank | Yes | 1-10 for ranked, blank for bench |
| ICP Evidence | Yes | "sourced" / "title+product" / "title only" — blank for bench |
| ICP Reasoning | Yes | One-line rationale, prefixed with the evidence tag |
| Notes | Yes | Exclusion term that fired, overrides, "Existing customer - excluded", etc. |
| Deepline Run ID | Yes | For audit / re-export |

**Sanity check before declaring done:**

> "CSV: N rows.
>   Top-10 ranked: R | Bench (passing but not ranked): R2 | Failed filters: F
>   Excluded customers: E | Credits spent this run: Z"

Save to the user's working folder and surface as a clickable link.

## Step 4 — Prospecting sheet (the seller-facing export)

The Step 3 CSV is the audit record. This is the sheet the seller actually works from: **one row per person, top 5 per company**, carrying the three things they read before writing outreach — a specific pain drop written for that person, an industry-matched Reducto proof point, and dated company context.

Run it by default after the audit CSV. Read **`references/prospecting-sheet.md`** for the column spec, the Priority Drop formula, and the swap mechanic, and **`references/case-studies.md`** for the industry → proof-point map.

Three things to get right, because they are where this export earns its keep:

1. **One specific example in the drop, not three.** "K-1 partner schedules come back with allocation columns flattened" beats "frustrated with tax returns, uneasy about schedules, worried about misreads." And write it to the row's seniority — a doer hears about their week, a leader hears about exposure.
2. **Never invent a proof-point stat.** `case-studies.md` is the whitelist. Legal and Real Estate have no published customer metric; use the RD-TableBench line there.
3. **Offer the swap before writing.** Surface the top 5 per company with the bench underneath and take substitutions, including names neither track found. On a swap, rewrite that row's drop for the new person — do not inherit the displaced person's.

Company Notes come from a light research pass — **one web search per company, not per person** (Track B usually already found it). If `reducto-account-pov` has already been run on the company, lift the notes and the HOT/WARM/COOL band from that dossier instead of re-searching.

**Write both files.** The CSV is the portable copy; the `.xlsx` is the one where the case-study stat is genuinely bold:

```
python3 scripts/write_prospecting_sheet.py <sheet.csv>
```

It adds the formatting a seller actually wants — bold stat, dark header, company banding, rank-1 names bold, frozen Name/Title while you scroll right to the drop, clickable source links, autofilter. Read its stdout: it warns if a case-study cell had no ` — ` separator, which means that row's stat came out plain.

Needs `openpyxl >= 3.1`; if the import fails, run `python3 -m pip install --user openpyxl` and retry.

## Step 5 — Print the top 10 per company, with sources (always, last)

Every run ends by printing the ranked top 10 at each company in chat, one table per company, whatever stage the run stopped at: after ranking or after the prospecting sheet. The files are the record; this table is what the seller reads first, so it must let them click through to the evidence behind every claim.

Rebuild the tables from the master state file, not from conversation memory, so swaps, corrections and evidence-pass upgrades are reflected.

One `###` heading per company (add the account's HOT/WARM/COOL band if a `reducto-account-pov` dossier exists), then:

```
| # | Name | Title | Evidence | Why | Source |
|---|---|---|---|---|---|
| 1 | Paul Mathews | Director of Product Management, Representation Services | sourced | Sole presenter of the Feb 2026 webinar on manual data entry for served papers | [CSC webinar, 2026-02-17](https://www.cscglobal.com/...) |
| 7 | Maureen Padgett | CTO, Corporate & Legal Solutions | title+product | CTO of the division that runs service of process | [CSC leadership page](https://...) |
| 9 | Ramsin Khoshabeh | Head of AI/ML | title only | Title suggests he leads AI/ML; division unverified | — |
```

Source column rules:

- **`sourced` rows always carry a link** to the page that names the person and states their work: `[publication or page, YYYY-MM-DD](url)`. A `sourced` row with no URL is not sourced — find the link or downgrade the row to `title+product` / `title only` and re-rank before printing.
- **Profile text returned by Deepline** (the provider's copy of their own summary) links the provider-returned `linkedin_url`, labelled `[LinkedIn summary via Deepline](url)`. Never open it on the seller's account to check it (LinkedIn rule).
- **`title+product` rows link the page that verified the product line or team**, not a page about the person. Store that URL in `source_url` when ranking.
- **`title only` rows get `—`.** Never invent or borrow a link to make a row look sourced.
- **Several facts, several links.** If the Why cell joins two sources (a webinar and a leadership page), link both, separated by ` · `.

The Why cell stays inside what the link supports, in one line. **A quoted phrase must be the person's own words in the linked source.** In the Oct 2026 CSC run a Track B agent attributed a co-presenter's "errors and rejections" line to the wrong speaker in a webinar transcript, and a paraphrase ("still runs in hand-key mode for scanned uploads") said more than the speaker did. For every row whose Why quotes the person, confirm the quote and its speaker in the source before printing, and paraphrase rather than quote when the speaker can't be confirmed.

After the tables, one line on any row the seller should check before outreach (unverified current employer, conflicting titles, a role that ended in a merger), and the path to the audit CSV and sheet.

**Refresh the POV Lookup (after the tables).** If `~/Desktop/reducto/Reducto POV Lookup/build_lookup.py` exists and the audit CSV was saved under `~/Desktop/reducto/`, run `python3 ~/Desktop/reducto/"Reducto POV Lookup"/build_lookup.py`. It picks up every audit CSV there and attaches the newest hunt's ranked top 10 to each account that has a POV, so keep the `ICP Rank` and `Domain` columns in the audit CSV. Then republish exactly as `reducto-account-pov` Step 7 describes: read `https://claude.ai/artifact/86agEwi2xiPj54FNmuUSMG`, then publish with that `url`, the absolute `build/artifact.html` as `file_path`, `files: {"data.json": <absolute build/data.json>}` and `overwrite_unread: ["data.json"]`. If the build prints "accounts need glance bullets", handle them as `GIST_STYLE.md` in that folder says. Tell the seller in one line how many accounts now show leads. A company hunted without a POV gets no lookup entry. Say so, and offer to run `reducto-account-pov` on it. Skip this step when the script is missing (a teammate's install).

## State file (resumable across sessions)

After each major stage, write to `/tmp/reducto_<run_id>/state.json`, with raw Track A output and Track B finds alongside it in the same directory:

```json
{
  "run_id": "<slug>",
  "stage": "pilot | track_a | track_b | merge | ranking | evidence_pass | csv | prospecting_sheet | final_print",
  "filter_spec": { ... },
  "credits": {"start_balance": 0, "spent": {"track_a": 0}},
  "companies": [
    {"name": "...", "domain": "...", "deepline_run_ids": ["..."],
     "entity_state": "ok|wrong_entity|no_match|merged",
     "track_b_state": "ok|partial|error",
     "rank_state": "ranked|skipped"}
  ],
  "errors": [...]
}
```

A fresh session can read this file and resume from the next stage. Deepline run IDs persist server-side, so finished runs can be re-exported with `deepline runs export` rather than re-run.

## Tone and pacing

These users are mostly not technical. Keep menu language plain, use persona names not tier numbers, never dump 156 raw titles into the chat. Always offer drill-down rather than auto-expanding.

When something fails — zero results, API error, ambiguous company — name the issue, offer two or three concrete next moves, let the user pick. Don't ask open-ended "what would you like to do?" questions.

## Failure modes

- **`deepline` not found or auth fails**: stop, give the install/setup commands, offer an open-web-only run.
- **Workspace cap reached mid-run**: stop, report what finished and what didn't, and ask. Never raise or remove the cap yourself.
- **Zero contacts at a company (Track A)**: name it, offer "broaden the role group," "rely on Track B for this one," or "skip and continue."
- **Track B finds nobody**: normal at quiet companies. Say so; do not pad with stale sources or title-only snippets.
- **LinkedIn authwall**: expected when signed out. Move on to the next source; never sign in.
- **Unknown output field from Deepline**: re-run `plays describe` and map from the live contract. Do not guess.
- **Ambiguous company name**: ask for the domain before searching. Don't guess.
- **Wrong entity returned**: surface in the entity-check flow above.

## Defaults summary

| Setting | Fast path default | Guided default |
|---|---|---|
| Personas | All 7 (Software Engineers only with evidence) | AI/ML Builders |
| Tracks | Both (Deepline + open web) | Both |
| Title matching | Broad (substring post-filter, short terms word-anchored) | Broad |
| Exclusions | All 130 (with smart conflict drops) | All 130 |
| Location | No filter | No filter |
| Per-company cap | No cap | No cap |
| Pilot before Track A | Always | Always |
| Post-filters | All three run automatically | All three run automatically |
| ICP ranking | Run automatically | Run automatically |
| ICP evidence tags | Required on every ranked row | Required on every ranked row |
| `title only:` rows | Cannot rank above 5; generic-function Track-A-only cannot rank at all | Same |
| Evidence pass | Offered when >half the ranked rows are title-only | Same |
| Enrichment | None — no email or mobile lookups | Same |
| LinkedIn | Signed out only (built-in browser, `site:` search); never the seller's account | Same |
| Subagent dispatch | Track B always; Track A when companies > 5 | Same |
| Final output | Top 10 per company printed in chat, with a source link on every `sourced` and `title+product` row | Same |

## Reference files

- `references/personas.md` — the 7 personas with title bundles, recommended keyword bundles, persona-specific exclusions
- `references/keywords.md` — the 52 keywords by tier, which 3 are kept out of searches, and how they drive Track B and scoring
- `references/exclusions.md` — the 130 exclusions in 9 categories, smart conflict rules
- `references/prospecting-sheet.md` — the person-per-row Step 4 export: columns, the Priority Drop formula, the top-5 swap mechanic
- `references/case-studies.md` — industry → Reducto proof-point map for the sheet's case-study column. Whitelist, not a starting point: no stat that isn't in here

Read these only when the user drills in. The SKILL.md body has enough to run all three paths without loading them.

## Bundled scripts

- **`scripts/write_prospecting_sheet.py`** — renders the Step 4 sheet CSV as a formatted `.xlsx` with the case-study stat in real bold. Matches columns by header name, so the sheet spec can gain a column without breaking it. Requires `openpyxl >= 3.1`.

## Implementation notes for the maintainer

- **Never load raw provider JSON into the parent.** Subagents write files; the parent reads aggregate counts.
- **Aggregation is a Python script.** Read every Track A and Track B file, normalize to the schema, dedupe, write one master JSON.
- **Write the state file after every stage.** If the user comes back next day, pick up from `state.stage`.
- **Default to opinionated paths.** Less-sophisticated users want to paste a list and get a sheet. Confirm the pilot and scale once, run, show the transparency report, confirm exclusions, offer the swap, deliver, then print the sourced top-10 tables (Step 5). Five interactions max for a typical hunt.
