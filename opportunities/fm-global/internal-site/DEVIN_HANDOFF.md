# Devin handoff — host the FM internal account workspace

## Goal

Host this repository folder as an internal website for Vinnie and authorized colleagues. The app and account content are already built. Use the static app as supplied; adapt the hosting configuration to the internal platform. Do not start a new account-research project or replace qualified evidence with generated claims.

Repository location:

```text
opportunities/fm-global/internal-site/
```

## Implementation brief to give Devin

> Deploy the FM account workspace as an authenticated internal static site. Use Node 20+ to run `npm run build`, then publish `dist/` using the platform's existing sign-in and authorization. There is no application backend or runtime package installation. Keep the full published directory private: `data/`, `documents/`, fonts and download URLs must require the same authorization as the HTML page. Preserve relative paths and hash navigation so the app works at a root URL or a trailing-slash subpath. Do not embed connector credentials, publish the repository, add an open public origin, or treat browser local state as shared collaboration. Validate the supplied content, searches/filters, document downloads and mobile layout. Confirm the platform's unauthenticated and unauthorized requests are rejected before delivering the internal URL. Use the acceptance checklist below and report the deployed version and any remaining platform-dependent work.

## Local commands

```sh
cd opportunities/fm-global/internal-site
npm run build
npm test
npm start
```

Preview URL: `http://127.0.0.1:8080/`.

For subpath testing:

```sh
BASE_PATH=/accounts/fm/ PORT=8081 npm start
```

Preview URL: `http://127.0.0.1:8081/accounts/fm/`.

For a container:

```sh
docker build -t fm-account-workspace .
docker run --rm -p 127.0.0.1:8080:8080 fm-account-workspace
```

The container serves the site at `/` on port 8080. If the platform exposes `/accounts/fm/`, configure the authenticated reverse proxy to strip `/accounts/fm/` before forwarding. The unauthenticated origin must not be reachable outside the trusted deployment boundary. Use the organization's approved image digests in production.

## Acceptance checks on the hosted platform

- An authorized colleague can sign in and open every workspace section from the internal URL.
- An unauthenticated user cannot retrieve the page **or** directly request `data/stakeholders.json`, `documents/` files, or any other account asset. Verify in a fresh browser session and with direct requests. A 200 response containing private data is a failure even if the main page shows a sign-in screen.
- A signed-in person outside the allowed group cannot access those same paths. Verify whatever group policy the platform uses.
- The static origin/storage endpoint cannot bypass the authentication layer.
- Reloading and opening hash links work at the chosen path. CSS, JavaScript, fonts, JSON and downloads return 200 under that path; arbitrary missing files return 404.
- Search and filters work; empty states are readable; keyboard focus and navigation work; the workspace fits a phone-sized viewport.
- Document links download the full intended files. The podcast is labeled as a public podcast; summaries and conversation archives retain their coverage labels.
- The page makes the snapshot date visible. There is no false claim of live synchronization, saved shared edits, qualified opportunity status or verified ROI.
- Browser network activity has no unexplained analytics calls or third-party font/script dependencies. Outbound source links open only when the user follows them.
- No secrets, signed access URLs or hidden assistant content appear in the deployed bundle.
- The deployed content is the output of the recorded build. Retain the build identifier or `BUILD_INFO.json` manifest for rollback and traceability.

## Content and future collaboration

The source of truth is the maintained private FM repository context plus the cited evidence. This website is a shared **read-only snapshot**, regenerated from the checked-in JSON. Updates use reviewable repository changes and redeployment. The Google Sheet remains an external working artifact and may change independently.

If the team later needs shared notes, edits or automatic Sheet/CRM synchronization, scope that as a separate enhancement with a real authenticated backend, persistent storage, concurrency handling and connector permissions. Do not add mock controls that imply shared writes exist.

Keep these distinctions during any adaptation:

- “Reported role” remains reported until directly verified.
- A proposed stakeholder is not a champion, buyer or budget owner without evidence.
- Jeevan's gift-candidate Yes was explicitly requested. No gift is recorded as purchased or sent.
- The claims-preparation hypothesis and illustrative financial model are assumptions to validate.
- Public podcast text, customer meeting transcripts, summaries and user/assistant history are different evidence types.
- Missing initial files and unverified prior local POV-skill use remain explicit gaps.
- Preserve current Atlas/API limitations and source dates; do not silently turn older product claims into current capabilities.

## Delivery back to the team

Return the internal URL, deployment path, build/version identifier, authorization coverage and verification results. State any unresolved platform access issue concretely. Do not contact prospects, send gifts, change the Google Sheet/CRM, or publish account material externally as part of hosting this site.
