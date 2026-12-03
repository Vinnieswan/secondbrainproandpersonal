# Travelers executive gifting list (Dec 3, 2026)

Vinnie asked for 15–20 SVP / EVP / C-suite contacts at Travelers who fit Reducto Atlas and Document Agents, enriched through Deepline, for personalized ABM gifting.

- **Deliverable:** [2026-12-03-travelers-exec-gifting-contacts.csv](2026-12-03-travelers-exec-gifting-contacts.csv) (20 execs, ranked)
- **Shortlist with rationale:** [shortlist.json](shortlist.json)

## Method
1. **Search (Clay `search-contacts`, travelers.com, current employees):** title-only filters, no seniority filter. Run 1: titles containing Chief / Executive Vice President / EVP, or starting with President (3 pages). Run 2: SVP titles in claims, underwriting, operations, technology, data, AI, innovation, digital or automation (2 pages). About 60 unique execs surfaced.
2. **Ranking:** by Atlas / Document Agents fit. The top tier is the technology and operations owner, the AI owner, and claims, Business Insurance and underwriting leaders (submission and claim-file intake). P&L presidents and budget holders come next.
3. **Enrichment (Deepline):**
   - `reducto-gtm/reducto-contact-enrich` for mobiles (Apollo, then ZoomInfo, then the Deepline waterfall, with Trestle validation). `sf_push: false`, so nothing was written to Salesforce. 2-row pilot, then 18 rows.
   - `prebuilt/person-to-email-batch` (strict travelers.com, Kitt verification) for verified work emails.
   - `prebuilt/email-validation` checks on the remaining candidates. A fabricated travelers.com control address returned *invalid*, so the verifier discriminates on this domain.
4. **Spend:** about 25 Deepline credits (main run 19.49, email waterfall 2.81, pilot and validations about 3).

## Coverage
- **Emails:** 18 verified, 1 unverified (Matt Gorman, `mjgorman@`; Salesforce and Apollo agree, but the mailbox shows accept-all), 1 not found (Beth Maerz).
- **Mobiles:** 20 of 20, all line type Mobile and Trestle-valid. 7 are flagged on a Do Not Call list (from ZoomInfo), so treat those as gift-follow-up or warm use only, not cold dials.

## Excluded on purpose
- **Sri Kundur** (Sr. Director, Enterprise Innovation): has an open r-1 thread; follow up there first.
- **Mark Depalma:** in James Gashi's sequence.
- **Alan Schnitzer** (Chairman & CEO): too senior for a cold gift; kept as an alternate.

## Bench / alternates (not enriched)
Erin Rodliff (President, Small Commercial), Caleb Earnest (SVP, BI Product Management), Bill Zielinski (SVP, PI Product Mgmt & Analytics), Alexia Cruz (SVP, Claim General Counsel), Sean Ramalho (EVP, Enterprise Distribution), Mark Spohn (President, National Accounts), Raymond Reimer (SVP & Chief Corporate Actuary), Julie Joyce (SVP & BI Chief Actuary), Cara Revett (SVP & Chief Auditor), Alan Schnitzer (Chairman/CEO).

## Sources
[Deepline enrich pilot](../../sources/enrichment/2026-12-03-deepline-contact-enrich-pilot.json) · [Deepline enrich run](../../sources/enrichment/2026-12-03-deepline-contact-enrich-run.json) · [Email waterfall](../../sources/enrichment/2026-12-03-deepline-email-waterfall.csv) · [Email checks](../../sources/enrichment/2026-12-03-deepline-email-validation-checks.json). Clay task IDs: mcp-task_0tphf3tNs8kRdYf4j2G (C-suite/EVP), mcp-task_0tphf3t76qcfBFU7cqk (SVP functional).
