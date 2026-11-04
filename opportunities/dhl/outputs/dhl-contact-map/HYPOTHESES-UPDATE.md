# Update the deployed app: executive business hypotheses

The original deployment is user-reported. This package updates its top section; applying and verifying it on the internal platform remains Devin’s step.

## What changes

An executive POV now leads into a role-to-KPI table and four ranked business cases. Global Forwarding shows all four; GPAM focuses on Customs adoption and second-country economics; Customs focuses on the strongest operating case. This replaces the twelve generic cards. The same four hypotheses are reused across lenses, with no duplicated savings.

Each case contains an owner, KPI direction, specific document workflow, evidence versus assumptions, business impact, Reducto intervention, causal chain, dependencies, value formulas, validation and disconfirmation criteria, and a two-sentence executive message. Expandable sections explain ranking, current primary sources, product proof (including Atlas), rejected ideas and unknowns. No DHL volumes, savings rates or budgets are invented.

## Apply to the existing app

Runtime files: `src/App.tsx`, `src/HypothesisPanel.tsx`, `src/hypotheses.ts`, `src/hypotheses-data.json`, `src/hypotheses.css`. The JSON file is new and required. App.tsx has the same component placement as the previous hypotheses update.

The focused ZIP includes two app-relative patches:
- `hypotheses-update.patch` is cumulative from the original contact-map app before the first hypotheses panel.
- `from-previous-hypotheses.patch` updates the earlier twelve-card version.

Use `git apply --check <selected-patch>` from the app root before applying the matching patch. If Devin customized the deployment, merge these files into that source instead of overwriting customizations. The complete source files are also included. Do not apply both patches.

Keep the current hostname, authentication settings, session secret and persistent state volume. No database migration or contact refresh is required. Rebuild with `npm run build`, run the existing checks, and redeploy through the internal platform. Confirm all four cases, GPAM/Customs filters, mobile layout, copied source links and existing saved notes on the deployed version.

## Content maintenance and verification

`EXECUTIVE-POV.md` is generated from the webpage content by `node scripts/render_executive_brief.mjs`. Keep the report and code together when revising hypotheses. Public source review is current to November 3, 2026; the October 16 Q3 announcement is preliminary and schedules the full report for November 5. Role-level KPI ownership and operational bottlenecks remain inferred.

Production build, 12 unit/API tests and five browser tests passed. Browser validation includes keyboard tabs, expanded business cases, clipboard citations, contact filtering, cross-device note persistence, desktop/mobile fit and automated accessibility checks. No server, authentication or storage code changed.
