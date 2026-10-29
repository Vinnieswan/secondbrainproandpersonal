# Task: deploy the Reducto cold-call playbook to our internal app platform

Use the attached package to make the complete revised cold-call playbook available to the Reducto sales team through our existing internal platform.

## Requested result

Deploy at an appropriate internal route, preferably `/sales/cold-call-playbook/`, and add a navigation entry named **Cold-call playbook** for the sales team. Use the platform's existing company sign-in and authorization. Protect the page and assets; this is internal content, not an anonymous public website.

## Implementation

1. Inspect the internal platform's repository/deployment conventions and use its existing hosting, navigation, and auth patterns.
2. Prefer hosting `public/` as static files. There is no build and no dependency installation. If the platform expects a service/container, use `server.mjs` or the supplied Dockerfile. README documents `PORT`, `HOST`, `BASE_PATH`, health checks, and prefix-preserving vs prefix-stripping proxies.
3. Preserve the full playbook: API and Atlas scripts; all 40 objection responses; book alignment; problem variants; product map; gatekeeper/voicemail/follow-up drafts; preparation guidance; sources.
4. Keep the revised problem-led language intact. This task is deployment and platform integration, not a rewrite.
5. Retain search, category filters, copy controls, section and objection links, mobile layout, and full-playbook printing.
6. Run `npm run check` and `npm test` when using Node, then perform browser checks in the actual platform.

## Acceptance checks on the hosted app

- The sales team can open the route through existing SSO; unauthorized users cannot access the page or assets.
- The chosen route, trailing slash, CSS, and JavaScript resolve correctly.
- All 8 sections and 40 objections are present, including the revised phrases “checking it row by row” and “The file just sits there.”
- Searching `budget` and `Claude` finds relevant responses; clearing restores all 40.
- Category filtering returns the 18 book objections; Atlas returns its own responses.
- Copy buttons copy only the script text on the hosted HTTPS origin.
- A direct link ending `#objection-16` opens the intended response.
- Printing while filtered still includes all 40 responses and hides controls.
- The app works on a phone-sized screen and with keyboard navigation.
- Internal Slack links retain their existing access rules.

## Deliver back

Provide the deployed internal URL, repository/PR or deployment reference, the access group used, and test results. Flag platform-specific blockers or product-content questions instead of guessing. No API credentials or database should be necessary.
