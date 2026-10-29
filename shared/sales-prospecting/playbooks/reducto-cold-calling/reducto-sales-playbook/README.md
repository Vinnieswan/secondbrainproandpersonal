# Reducto sales cold-call playbook

A complete, portable app for the Reducto sales team. It contains the revised problem-led API and Atlas scripts, all 40 objection responses, book alignment notes, product map, gatekeeper scripts, voicemails, follow-up drafts, and call preparation guidance.

Prepared for internal-platform handoff on October 29, 2026. Script revision: October 27. Product evidence: October 22. Packaging does not reverify product availability or pricing.

## Quick start

Requires Node.js 22 or later for the optional server. No dependency install and no build are needed.

```sh
npm start
```

Open `http://localhost:3000/`. To check the package:

```sh
npm run check
npm test
```

The browser app itself is plain HTML/CSS/JavaScript. It has no Node requirement if your platform serves static files.

## Choose the deployment path

### 1. Static hosting — simplest

Deploy the **contents of `public/`** to the existing authenticated internal platform. Entry point: `index.html`. There is no build command. The publish/output directory is `public`.

Keep `index.html`, `styles.css`, and `app.js` together. Relative asset URLs support hosting at either `/` or `/sales/cold-call-playbook/`. The platform should redirect a bare subpath to its trailing-slash URL so relative assets resolve correctly. Hash links such as `#objections` need no SPA rewrite.

### 2. Node service

```sh
HOST=0.0.0.0 PORT=3000 BASE_PATH=/sales/cold-call-playbook npm start
```

| Setting | Default | Purpose |
| --- | --- | --- |
| `PORT` | `3000` | Listener port; use the platform-assigned port when provided. |
| `HOST` | `127.0.0.1` | Use `0.0.0.0` in a container or remotely routed service. |
| `BASE_PATH` | `/` | Set this when the proxy forwards the path prefix unchanged. |

If the reverse proxy **strips** `/sales/cold-call-playbook` before forwarding, keep `BASE_PATH=/` and have the proxy perform the public trailing-slash redirect. If it **preserves** the prefix, set `BASE_PATH=/sales/cold-call-playbook`.

Health check: `GET /healthz` (also available at `<BASE_PATH>/healthz`). The server exposes only the three public assets; README, tests, and server source are not served. It supports graceful shutdown on SIGTERM/SIGINT.

### 3. Container

```sh
docker build -t reducto-sales-playbook .
docker run --rm -p 3000:3000 reducto-sales-playbook
```

For a path prefix:

```sh
docker run --rm -p 3000:3000 \
  -e BASE_PATH=/sales/cold-call-playbook \
  reducto-sales-playbook
```

The image runs as the unprivileged `node` user and includes a health check. The default image is `node:24-alpine`; replace or pin it to your organization's approved Node image as required. No build-time package download is needed beyond the base image.

## Access and platform integration

This is **internal sales enablement**, including links to internal Slack sources. Put the entire route and its static assets behind the platform's existing SSO/access controls. The app does not implement authentication; the Node server is unauthenticated when accessed directly. `noindex` is a crawler instruction, not access control.

No API keys, database, external CDN, analytics, or runtime integrations are needed. The app does not send calls, messages, or customer data. Clipboard operations happen locally; filters are in-memory and reset on reload. Source links open only when a reader clicks them and retain the destination service's normal permissions.

Serve over HTTPS for one-click clipboard access. If the Clipboard API is unavailable, the app selects the script and asks the user to copy with the keyboard. The optional Node server sets a CSP allowing local scripts/styles only. Configure your platform's framing policy if embedding this app in an iframe.

For an existing React/Next/other frontend, the easiest integration is mounting these static files at the chosen route or embedding that route. If converting to components, retain the complete content and interactions listed below; no conversion is required for hosting.

## Reader features

- Revised API and Atlas call scripts, with one-click copy for each spoken block.
- All 40 objection responses, searchable by wording or alternate keywords.
- Category filter: book objections, Reducto, Atlas, and stop requests.
- Press `/` to jump to objection search; Escape clears the query.
- Stable section anchors and objection anchors, e.g. `#objection-16`.
- Print full playbook: temporarily includes every objection even when filtered.
- Responsive layout and keyboard-accessible controls.
- All prose is in HTML and stays readable if JavaScript is unavailable.

## Files and editing

```text
public/index.html    Complete editable playbook and page structure
public/styles.css    Responsive and print styles
public/app.js        Search, filters, copy controls, deep links, printing
server.mjs           Optional zero-dependency static server
Dockerfile           Optional container deployment
test/server.test.mjs HTTP and deployment-path checks
DEVIN_HANDOFF.md     Ready-to-use implementation handoff
VALIDATION.md        Checks performed and deployment checks still needed
```

The authoritative content for this package is `public/index.html`. No original Downloads file, Python generator, absolute local path, or book JSON is required to deploy it.

When editing an objection, preserve its `id`, `.objection` class, `.tag`, and `data-search` aliases. The category filter uses the tag prefix `Book`, `Reducto`, `Atlas`, or `Exit`. If adding/removing cards, update the visible total in the title/navigation and the expected total in the test. JavaScript calculates the live count automatically.

After changing product claims, update the product-evidence date and relevant source notes. Keep the API and Atlas pitches problem-led. Do not revert to a generic product pitch or claim that an account has a problem without evidence.

## Content provenance

This package preserves the complete revised playbook created in this chat, including the original methodology attribution and source links. It contains an original Reducto adaptation of the supplied audiobook guide; the full book JSON is not included. Internal product research notes are references for sellers, not customer-facing proof. No publication or deployment has been performed as part of this handoff.
