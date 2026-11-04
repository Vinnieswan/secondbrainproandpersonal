# DHL contact map

A private, responsive workspace for James to answer three questions about every person: **who are they, where do they sit, and why start a conversation?** This is the source package for the complete saved 123-person snapshot. The user reports the original app is deployed; the executive-hypotheses revision must still be applied by Devin.

The interface includes organization, region, explicit country scope, affiliation status, reason to contact, a working hypothesis, a discovery question and supporting evidence. All eight GPAM members/candidates and ten GSC contacts are included. Current evidence supports 49 affiliations; 70 need verification and four have newer-employer evidence. Every-country and all-VP coverage remains incomplete.

## Executive hypotheses

The top section begins with an executive POV, a country-manager/CIO/divisional-CEO KPI table and four ranked business hypotheses: customs readiness, shipment-desk capacity, billing cash cycle and GPAM delivery economics. The GPAM and Customs tabs focus that shared portfolio without duplicating financial benefits. Each case links documents to operating consequences and KPIs, separates evidence from assumptions, and includes a value model, validation/stop criteria and a two-sentence executive message.

Read the [full executive POV](EXECUTIVE-POV.md), generated from the same content used by the webpage and copy action. Edit `src/hypotheses-data.json`, then run `node scripts/render_executive_brief.mjs` and rebuild. Current DHL disclosures and Reducto documentation are cited; Atlas demonstrations, comparative product claims and inferred role KPIs remain qualified. See [the update handoff](HYPOTHESES-UPDATE.md) for the existing deployment.

## Use the workspace

- Search names, roles, functions and countries; filter organization, region, explicit country assignment and affiliation.
- Open any person to see the organization, reason, hypothesis, next step and source-backed context.
- Browse the interactive structure view: separate divisions, GPAM/application team, operating sponsor, country adopter and the GSC route. Inspect three original Granola screenshots and five timestamped excerpts.
- Save a call list, status, follow-up date and notes. These persist on the server and are available from another authenticated device. Concurrent edits return a conflict instead of silently replacing notes.
- Copy a person brief or a link that reopens the same person and filters; export the current view as CSV.

Existing Emon/Sandeep relationships are marked for coordination with Vinnie. People with newer-employer evidence cannot be added to the DHL call list. Unverified affiliations remain visible with an explicit verification step. Hypotheses are proposed discovery angles; titles do not establish document-workflow ownership or buying authority.

## Run locally

Requires Node.js 24+ and npm. Python 3 is needed only to refresh the source snapshot.

```sh
npm ci
npm run dev
```

Open `http://127.0.0.1:5173`. Local development binds both services to loopback. Anonymous development access is rejected in production and on non-loopback hosts.

```sh
npm run build
npm test
npx playwright install chromium
npm run test:e2e
```

If Chromium is already installed, set `PLAYWRIGHT_CHROMIUM_EXECUTABLE` to its executable path. Browser tests use disposable credentials and a temporary database; they do not touch James's deployed notes.

## Deploy on the internal platform

The platform's exact deployment interface was not supplied. This package supports a standard Node service or container, with no runtime dependency on an enrichment provider or GitHub connection.

1. Build from this folder with the included Dockerfile, or run `npm ci && npm run build` and `npm start` on Node 24+.
2. Assign a stable internal HTTPS hostname. Set `PUBLIC_ORIGIN` to that exact origin, with no path or trailing slash. Serve the application at the hostname root.
3. Configure one of the access modes below. There is no anonymous production mode.
4. Mount persistent storage at `/var/lib/dhl-contact-map` and set `STATE_DIR` accordingly. Run one instance against that SQLite volume. Keep `SESSION_SECRET` stable across restarts when using password mode.
5. Route all paths to the service on `PORT` (3000 by default), monitor `/healthz`, enable automatic restart and use the platform's backup policy for the state volume. James must be able to reach the internal hostname from his laptop and phone through the team's supported access path.

```sh
docker build -t dhl-contact-map .
cp .env.example .env
# Fill .env using the platform's secret manager before running.
docker compose up -d --build
```

The Compose example binds to localhost for a local TLS/SSO reverse proxy. On a managed platform, use its internal service routing. Do not expose the container's port directly when trusting proxy identity headers.

### Prefer existing team SSO

Set `AUTH_MODE=proxy`, `PUBLIC_ORIGIN`, `PROXY_SHARED_SECRET` (32+ random characters), and `ALLOWED_USERS` (comma-separated actual authenticated email addresses, including James). No email addresses are invented in the configuration.

The trusted SSO proxy must remove incoming `X-Forwarded-User` and `X-Internal-Auth-Secret` headers, then set the authenticated user's email and the shared secret on **every `/api/` request**. The application requires both the allowlisted user and the secret. Restrict network access to the trusted proxy. Use the platform's real authentication integration rather than accepting a browser-supplied identity header.

### Portable password access

If the platform has no SSO adapter, set `AUTH_MODE=password`, `ACCESS_PASSWORD` (16+ strong unique characters), `SESSION_SECRET` (32+ random characters), `PUBLIC_ORIGIN` and `COOKIE_SECURE=true`. Generate secrets in the platform's secret manager. For example, `openssl rand -base64 36` generates a suitable random value; use separate values for the password and session key.

Password mode is a shared internal workspace, not individual user accounts. Sessions use signed, HttpOnly, Secure, SameSite cookies, expire after seven days and can be invalidated by rotating the session key. Failed login attempts are rate-limited. Production requires HTTPS and secure cookies. Sensitive API responses are not cached. State-changing requests require the exact workspace origin.

## Storage and portability

- `data/dhl.json`: generated source snapshot, loaded by the server and returned only after authentication. It is not imported into the public JavaScript bundle.
- `data/evidence/`: three original diagrams, also served through authenticated routes.
- `STATE_DIR/activity.sqlite` plus its SQLite WAL files: shared call list, status, notes, follow-up date, author, timestamp and version. Persist the whole directory. For live backups, use SQLite's online backup facility or quiesce the service before copying the complete database; do not copy only an active database file while ignoring its WAL.
- `dist/`: static UI produced by Vite. Static assets contain no contact snapshot or saved notes.

The runtime image runs as the unprivileged `node` user and works with a read-only root filesystem. It needs only its mounted state directory writable. The production server uses Node built-ins; the frontend dependencies are bundled at build time. Fonts and icons are self-hosted, and the application makes no third-party runtime requests. Opening an evidence/profile link is an explicit user action.

For multiple replicas, replace SQLite with a shared transactional database first. Do not deploy replicas with separate local note stores. Password-mode authors are labeled as a shared SDR workspace; proxy mode records the authenticated user's email.

## Refresh the evidence

From this folder inside the sales-project checkout:

```sh
npm run data:refresh
npm run build
npm test
```

The builder reads only the active `contacts-master.json`, country/region coverage, original Granola transcript and screenshot concordance. It copies the three source images and records input hashes and the latest source commit. It makes no network, enrichment or CRM calls and never reads archived provider output. The current completeness checks deliberately require all 123 existing identities; if the roster grows, update those expectations alongside the new source snapshot. Updating the research snapshot does not replace saved call notes, which use stable contact IDs.

The relevant call is November 2, 2026, saved as **Emtiaz Ahamed Emon** and transcribed as **Iman**. The application treats his descriptions as attributed adviser context. The diagram's approximate function/country counts are not used as official organization or operating-footprint facts. No named reporting lines are invented. GSC is not portrayed as another DHL business division.

## Contact-field limits

Nooks requests were executed for all 123 contacts in the prior research run. It exposed 90 primary email values: 85 DHL-group-domain values and five outside-domain review values; 33 were blank. This app shows the roster's usable DHL-group fields with an unvalidated warning and hides former-employer email fields. It does not guess addresses or present outside-domain values as current DHL contacts. Previously written CRM values retain their origin metadata in the private snapshot.

No direct phone values were exposed by Nooks. The interface says a direct number is needed and lets James copy the CRM contact ID or open a known public profile. It does not display a fabricated dial button or claim phone lookup failed. Detailed person context comes from the saved public and meeting evidence; Nooks did not expose biographies, supplier details or a direct Deepline run ID. No new enrichment is performed by this application.

## Verification

Run `npm test` for source-population integrity, explicit country scope, filtering, deep links, safe CSV export, durable notes, conflict handling and protected API access. Run `npm run test:e2e` for desktop/mobile use, GPAM/employer warnings, two-device persistence, the protected diagram and WCAG A/AA scans.

After building an image tagged `dhl-contact-map:review`, `python3 scripts/container-smoke.py` checks a non-root, read-only production container, authenticated contacts, Secure cookies and notes surviving a container restart. It uses disposable credentials and cleans up its own container and volume. The script targets the local Docker socket explicitly.

See [validation results](validation/), [interface previews](preview/) and [the Devin handoff](DEVIN-HANDOFF.md). The hosted internal URL and platform access settings remain deployment work for Devin; no live deployment is claimed here.
