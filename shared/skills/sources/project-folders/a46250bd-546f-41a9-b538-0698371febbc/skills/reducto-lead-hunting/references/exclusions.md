# Exclusions

The master exclusion list — titles that almost never convert as Reducto ICP. Apply them to current titles locally, or through a provider exclusion filter only when its semantics are documented. Keep the exclusion reason in the audit row.

The list is organized into 9 categories so users can toggle whole categories on/off. Default is **everything on**, after dropping conflicts with requested roles. If the user targets automation or workflow owners, do not exclude them merely for mentioning RPA, UiPath, or another relevant tool. Current task criteria take precedence over defaults.

When the user asks to "see categories," show them this list with descriptions. When they say "turn off [category]," remove just those terms from the exclusion set for the run.

---

## Category 1: GTM / Revenue (15)

Sales, marketing, and partner-facing roles. Very high false-positive rate as ICP for engineering products.

```
Sales, Sales Engineering, Account Executive, SDR, BDR, Pre-Sales, Business Development, Partnerships, Account Manager, Customer Success, Customer Experience, Solutions Consultant, Consulting, Consultant, Professional Services
```

**When to consider turning off**: Almost never. These should stay excluded.

---

## Category 2: Implementation & Services (5)

Post-sale and services roles. Same logic as GTM.

```
Implementation, Delivery, Client Services, Advisory, Engagement Manager
```

---

## Category 3: People / HR (7)

Recruiting, HR, talent — never the buyer for technical AI products.

```
HR, HRBP, Human Resources, People Operations, Talent, Recruiter, Recruiting
```

**Note on `HRBP`**: Match short abbreviations as complete tokens. Include both HR and HRBP explicitly; an HR-only token rule does not catch HRBP. Avoid substring false positives in unrelated titles.

If you encounter other HR-adjacent abbreviations slipping through, add them here: `CHRO`, `HRIS`, `HRMS`, etc. — though we haven't seen those cause problems yet.

---

## Category 4: Marketing & Content (5)

Content, marketing, and developer-facing communications roles.

```
Marketing, Content Writer, Technical Writer, Developer Advocate, Developer Relations
```

Plus: `DevRel, Evangelist, Community Manager`

**When to consider turning off**: rarely — possibly if you're hunting at a developer-tool company where DevRel signs off on integrations. Push back before disabling.

---

## Category 5: Academic (8)

Researchers at universities, students, postdocs. The Reducto guide is explicit: industry research = 69% relevant; academic research ≈ 0%. Always exclude when doing research-titled personas.

```
Professor, PhD, Academic, Postdoc, University, College, Intern, Student
```

**When to consider turning off**: when the user is specifically targeting university research labs (rare). Otherwise always on.

---

## Category 6: Operations / Admin (15)

Back-office and document-handling clerical roles. Note: some of these *handle* documents but don't *build* document-AI systems — they're end-users at best, not buyers.

```
Accounts Payable, Claims Adjuster, Claims Processor, Loan Processor, Loan Officer, Paralegal, Medical Coder, Medical Records, Document Controller, Records Manager, Underwriter, Data Entry, Executive Assistant, Administrative Assistant, Office Manager
```

Plus: `IT Manager, System Administrator, Network Administrator, Help Desk`

---

## Category 7: Other Tech Specialties (12)

Adjacent-but-wrong technical roles — mostly mobile/frontend/embedded/Web3. The Reducto guide explicitly notes Mobile/Frontend/Design as disqualifying even with good keywords.

```
Frontend, Front-end, iOS Developer, Android Developer, Mobile Developer, Mobile Engineer, Mobile, iOS, Android, Embedded, Firmware, Robotics
```

Plus: `Hardware, Web3, Blockchain, Crypto, DevOps, Infrastructure, SRE, Site Reliability, Game Developer, Gaming`

---

## Category 8: Design & QA (8)

Designers and quality-assurance roles.

```
Graphic Designer, UX Designer, Product Designer, UI Designer, UX Researcher, Design Engineer, QA Engineer, QA, Tester
```

---

## Category 9: Finance, Legal, PM/Misc (15)

Finance, legal counsel, project managers, and other non-engineering professional roles.

```
Investor, VC, Advisor, Board Member, Auditor, Controller, Accountant, Finance Manager, Financial Analyst, Data Analyst, BI Analyst, Attorney, Lawyer, Legal Counsel, General Counsel, Project Manager, Program Manager, Scrum Master, PMO
```

Plus other excluded terms: `Freelance, Contractor, Support, Trainer, Instructor, Educator, Journalist, Reporter, Public Relations, Communications Manager, Risk Manager, Compliance Manager, Customer Service, Call Center, SharePoint, RPA, UiPath, Documentum, Research Scientist`

---

## Critical conflict to handle: "Research Scientist"

The master exclusion list contains "Research Scientist" — but the AI/ML Builders persona and Title-Only Sniper persona both include research-titled roles ("AI Research Scientist," "Senior Research Scientist," etc.).

With phrase/substring exclusions, including "Research Scientist" in the exclusions will **silently filter out everyone** whose title contains those words — including the people the user wants.

**Rule**: when the chosen persona's title list contains "Research Scientist" (or any substring conflict with the exclusion list), automatically drop that exclusion from the run and tell the user:

> "Note: dropped 'Research Scientist' from exclusions because it would conflict with your selected persona. Academic exclusions (University, College, Academic, Postdoc, PhD, Professor, Student, Intern) still apply, so university researchers will still be filtered out."

Other potential conflicts to watch for:
- "Data Analyst" / "BI Analyst" — fine to keep excluded; doesn't conflict with any persona's titles.
- "Consultant" — fine to keep excluded.
- "Research Scientist" — conflicts with Tier 1, Tier 2, and the AI Research category in Tier 0. Auto-handle.

---

## How the menu surfaces this

When a user asks to see exclusions:

> "The exclusion list (130 keywords) is in 9 categories. Default is all on:
> 1. GTM/Revenue (15) — sales, BD, AE, CS
> 2. Implementation/Services (5)
> 3. People/HR (6)
> 4. Marketing/Content (5+)
> 5. Academic (8) — universities, students, postdocs
> 6. Operations/Admin (15+) — back office, IT
> 7. Other Tech (12+) — mobile, frontend, embedded, Web3
> 8. Design & QA (8)
> 9. Finance/Legal/PM (15+)
>
> Want to turn any category off? Or see what's in a specific category?"

When they ask to drill into a category, show the items in that category and ask which to keep/drop.

When they say "turn off Academic," subtract those 8 terms from the exclusion set for this run.

When they say "all off," disable the provider and local exclusion rules for this run.
