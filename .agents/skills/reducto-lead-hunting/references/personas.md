# Personas

Seven personas mapped from the Reducto ICP LinkedIn Targeting Guide v2.1, derived from analysis of 1,391 Reducto users/customers. Each persona has a recommended title list, recommended keyword bundle, and recommended exclusion behavior.

When the user asks "what's in [persona]," surface the title list and the recommended pairing for that persona only — don't dump everything.

---

## 1. Title-Only Sniper

**What it is**: Highest-precision targeting. These titles are so specific that the title itself is the signal — no keyword filtering needed. Low volume, ~80% relevant in Reducto's analysis.

**Use when**: The user wants surgical, high-touch outreach. Personalized sequences. Small target list.

**Recommended keywords**: None. The titles do the work.

**Recommended exclusions**: Full list, but **academic exclusions are critical** here (University, College, Academic, Postdoc, PhD, Professor, Student, Intern) — research titles in this persona should never apply to academic researchers.

**Titles (37)**:
Applied AI Engineer, Applied AI Lead, Applied Machine Learning Engineer, Applied ML Engineer, Applied Scientist, Applied Scientist II, Founding Applied AI Engineer, Founding AI Engineer, Founding Machine Learning Engineer, Founding ML Engineer, Founding AI Lead, Head of AI, VP of AI, VP AI, Director of AI, Director AI, Chief AI Officer, CAIO, Head of Machine Learning, VP of Machine Learning, Director of Machine Learning, LLM Engineer, Generative AI Engineer, GenAI Engineer, Agentic AI Developer, AI Agent Engineer, RAG Engineer, Document AI Engineer, Document Intelligence Engineer, Document Understanding Engineer, IDP Engineer, Document Processing Engineer, AI Research Engineer, AI Research Scientist, Senior AI Research Engineer, Staff AI Research Engineer, AI/ML Researcher

**Why these work without keywords**: too specific for casual use, explicitly signal AI/ML product building (not research, not infrastructure), and have low volume but very high conversion.

**Smart exclusion handling**: when this persona is selected and "Research Scientist" appears in both the title list and the master exclusion list, drop "Research Scientist" from exclusions for this persona (the academic exclusions handle the noise).

---

## 2. AI/ML Builders *(default)*

**What it is**: The primary target — AI/ML engineers and applied scientists at companies. ~70% relevant in Reducto's analysis. This is the bread and butter.

**Use when**: The user has no strong preference, or specifically wants engineers who build AI/ML systems.

**Recommended keywords**: All 52. The keyword filter is what separates document-AI builders from generic ML engineers.

**Recommended exclusions**: Full list, including academic exclusions (this persona overlaps with industry research roles).

**Titles** (Tier 1 + Tier 2 from the guide):

*AI/ML Engineers*: AI Engineer, Senior AI Engineer, Staff AI Engineer, Lead AI Engineer, Principal AI Engineer, Sr AI Engineer, Machine Learning Engineer, Senior Machine Learning Engineer, Staff Machine Learning Engineer, Lead Machine Learning Engineer, Principal Machine Learning Engineer, ML Engineer, Senior ML Engineer, Data Scientist, Senior Data Scientist, Staff Data Scientist, Lead Data Scientist, Applied AI Engineer, Applied Scientist, Applied Scientist II, AI Developer, Senior AI Developer, AI Software Engineer, Founding AI Engineer, Founding Applied AI Engineer, Founding Machine Learning Engineer, AI/ML Engineer, Full Stack AI Engineer, AI Researcher, AI Research Engineer, AI Research Scientist, Senior ML Scientist, ML Scientist, Tech Lead of AI/ML, Senior AI Product Engineer, AI Solutions Engineer, Agentic AI Developer, Generative AI Engineer

*Industry Research Engineers*: Research Engineer, Senior Research Engineer, Staff Research Engineer, Principal Research Engineer, Research Scientist, Senior Research Scientist, AI/ML Researcher, NLP Researcher, Machine Learning Researcher

**Smart conflict handling**: this persona includes "Research Scientist," which is also in the master exclusion list. When this persona is selected, drop "Research Scientist" from exclusions and rely on academic exclusions (University, College, Academic, etc.) to filter out university researchers.

---

## 3. Founders & Co-Founders

**What it is**: Founders and technical co-founders. ~35% relevant — the keyword filter is what makes this campaign viable. Without keywords, hits are dominated by founders of unrelated companies.

**Use when**: The user is hunting at startups, wants decision-makers, or specifically asked for founders.

**Recommended keywords**: All 52. Recommended for qualification; honor an explicit title-only request and explain that fit is less certain.

**Recommended exclusions**: Full list.

**Titles**:
Founder, Co-Founder, Cofounder, Co-founder, Founder & CEO, Founder and CEO, Founder CEO, Founder, CEO, CEO & Founder, CEO/Founder, Co-Founder & CEO, Co-Founder CEO, Co-Founder and CEO, Co-Founder/CEO, Co-Founder & CTO, Co-Founder CTO, Co-Founder and CTO, Co-Founder/CTO, Co-Founder / CTO, Co-founder & CTO, Co-founder CTO, Cofounder & CTO, CTO & Co-Founder, CTO Co-Founder, Technical Co-founder, Founder & CTO, Founder CTO, Co-Founder & CPO, COO & Co-Founder, Chief Research Officer Co-Founder, CAIO & Co-founder

---

## 4. Technical Leadership

**What it is**: C-suite and VP/Director-level technical leaders, plus founding/early engineers (Tier 4 + Tier 5 in the guide). ~30-35% relevant.

**Use when**: The user is selling top-down or wants budget-holders.

**Recommended keywords**: All 52.

**Recommended exclusions**: Full list.

**Titles**:

*C-Suite & Tech Leadership*: CTO, Chief Technology Officer, Chief AI Officer, CAIO, Chief Data Officer, CDO, Chief Product Officer, CPO, VP of Engineering, VP Engineering, SVP Engineering, SVP of Engineering, Head of Engineering, Director of Engineering, Director Engineering, VP of AI, VP AI, VP of Machine Learning, VP Machine Learning, Head of AI, Head of Machine Learning, Head of Data, VP of Data, Managing Director

*Founding/Early Engineers*: Founding Engineer, Founding Software Engineer, Founding Senior Software Engineer, Founding Team, Founding Member, First Engineer, Founding Head of Engineering

---

## 5. Technical PMs

**What it is**: Technical and AI/ML product managers. ~30% relevant. Different messaging than engineers — these prospects care about velocity, buy-vs-build, and roadmap.

**Use when**: The user explicitly wants product managers, or is testing a PM-targeted campaign.

**Recommended keywords**: All 52.

**Recommended exclusions**: Full list.

**Titles**:
Technical Product Manager, Senior Technical Product Manager, Lead Technical Product Manager, Staff Technical Product Manager, Principal Technical Product Manager, AI Product Manager, Senior AI Product Manager, Lead AI Product Manager, ML Product Manager, Senior ML Product Manager, Lead ML Product Manager, Machine Learning Product Manager, Head of AI Product

---

## 6. Software Engineers

**What it is**: Generalist software engineers. ~25-30% relevant *if* the keyword filter is tight; far lower without. The Reducto guide is explicit: "Keywords are critical."

**Use when**: The user wants volume and is willing to accept noise, or is targeting specific engineering teams known to do document work.

**Recommended keywords**: All 52, with the rule that contacts must match at least 2 keywords (require 2+ observed terms for high-confidence qualification; if profile evidence is unavailable, mark keyword evidence unknown and retain the contact in the review bench).

**Recommended exclusions**: Full list, plus the persona-specific extras: "Frontend, Full Stack, Mobile" (the guide explicitly notes these as disqualifying for this campaign).

**Titles**:
Software Engineer, Senior Software Engineer, Staff Software Engineer, Principal Software Engineer, Lead Software Engineer, Software Development Engineer, SDE, SDE II, SDE-1, Senior Software Development Engineer

**Warning to surface**: "Software Engineers without strict keyword filtering returns mostly irrelevant contacts. Recommended only with all 52 keywords on. If you want this persona without keywords, I'll run it but expect <15% relevance."

---

## 7. Data Platform / Data Engineering ⚠️ Very Noisy

**What it is**: Data engineers and platform leaders. **Highest noise tier in the guide.** Most people with these titles do traditional BI, analytics, or warehousing — not document AI. The guide gives a real example from Bridgewater Associates: same company, similar titles, completely different fit. Keywords are the only filter.

**Use when**: The user explicitly wants this persona and understands the tradeoff. Don't recommend it.

**Recommended keywords**: All 52, **minimum of 2 observed keyword matches per contact** for default high-confidence qualification. Missing evidence goes in the review bench. Honor an explicit user override and annotate it.

**Recommended exclusions**: Full list.

**Titles**:
Data Engineering Manager, Manager Data Engineering, Director of Data Platform, VP of Data Platform, Head of Data Platform, Data Platform Lead, Data Platform Manager, Senior Director Data Platform, Director of Data Engineering, VP of Data Engineering, Head of Data Engineering, Data Platform Engineer, Senior Data Platform Engineer, Principal Data Engineer, Staff Data Engineer

**Warning to surface**: "This persona has the highest noise potential — same company, same job family, completely different fit (BI/analytics vs. document AI). Expect 15-25% relevance even with all 52 keywords on. Worth running only if you're specifically testing this segment."

---

## Default mappings reference

| User says | Persona | Keywords | Notes |
|-----------|---------|----------|-------|
| "Just go" / nothing | AI/ML Builders | All 52 | The fast-path default |
| "All personas" | All 7 | All 52 | High volume, mixed precision |
| "Founders only" | Founders & Co-Founders | All 52 | Recommend keywords; honor explicit override |
| "Decision-makers" | Technical Leadership | All 52 | |
| "AI engineers" | AI/ML Builders | All 52 | |
| "Just AI leaders / VPs" | Title-Only Sniper *(filtered to AI Leadership category)* + Technical Leadership | None / All 52 | |
| "Highest precision" | Title-Only Sniper | None | |

When the persona choice is ambiguous, ask once. Don't guess.
