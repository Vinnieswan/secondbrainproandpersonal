# Reducto Credentialing Touchbase (MTM Link) — Oct 27, 2026
- **Source:** [Granola](https://notes.granola.ai/d/not_d8sow59yj717vj) · ID `not_d8sow59yj717vj` · retrieved 2026-12-08 · coverage: **notes only (Granola AI summary)**. No Gong recording found by name at time of writing.
- **Attendees:** Sean McNeilly (Product Owner), Steven Preston (dev lead), Allison Hill, Laura Barton, Sharen State (MTM); Vinnie Vaswani, Joseph Hartono (Reducto). Organized by Sean McNeilly.

## Granola summary (as returned)
**Current state:** MTM Link providers submit credentials to be approved for trip claims; every field is keyed manually after upload. Types: driver's license, background check, drug screen, vehicle insurance and more. DL fields: first/last name, DOB, license state, number, expiration/effective dates, gender, class. **Volume: ~2,000–3,000 driver's licenses a month**; background checks roughly 1:1. ~80% of background checks have no flags; 20% need human review.

**Fit:** Phase 1 — DL extraction as a test, then other credentials. A Reducto pipeline was already built and tested across all 50 state licenses; Extract returns JSON; confidence scoring flags poor scans (an unreadable Maryland license scored ~0.12). Phase 2 — background-check automation via Workflows: approval logic is an Excel matrix by state and client contract; hard rejections (violent and sex crimes); soft rules by state (e.g. drug charges within 2 years). End state: extract fields, apply rules, flag exceptions, approval/rejection report via webhook. Separate API keys per environment (QA, UAT, prod).

**Next steps:** Vinnie shares the DL pipeline and API access with Steve Preston; Sean adds Steve to the thread; Vinnie continues background-check Workflows scoping (get the approval matrix).
