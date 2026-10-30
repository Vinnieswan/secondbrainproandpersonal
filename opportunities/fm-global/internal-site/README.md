# FM account workspace

A static internal website for the FM account strategy developed in the Codex chat **Research FM Global account POV**. It gives colleagues a shared place to read the business context, workflow hypotheses, stakeholder map, evidence and podcast transcript.

The site is a dated research snapshot. It does not automatically synchronize Google Sheets, Salesforce, Gong or GitHub, and it does not provide a shared editing database. Maintain its JSON content in the private repository and redeploy after changes. The internal hosting platform supplies authentication.

## Start locally

Use Node.js 20 or later. There are no runtime packages to install.

```sh
npm run build
npm start
```

Open `http://127.0.0.1:8080/`. For direct editing without a build, run `npm run dev`; refresh the browser after changing a source file. JSON fetches require an HTTP server, so opening `index.html` through `file://` is not supported.

## Deploy on the internal platform

Build with `npm run build` and publish **only `dist/`** through an authenticated internal static host. Every route must require the platform's session, including JSON, source documents, downloads, fonts and `BUILD_INFO.json`. A client-side login page does not protect static files. Keep the underlying storage private or restrict origin access to the authenticated proxy.

The app uses relative asset URLs and hash navigation. It can live at `/` or a subpath such as `/accounts/fm/`. Keep the trailing slash, mount the full `dist/` folder at that path, and preserve relative paths. No history-API fallback is required.

To preview the same subpath locally:

```sh
BASE_PATH=/accounts/fm/ npm start
```

The preview server defaults to `127.0.0.1:8080`. `PORT`, `HOST`, `BASE_PATH`, and `SITE_DIR` can be set for a local environment; `SITE_DIR` is a filesystem directory containing the static site. Do not expose the preview server as an unauthenticated public service.

## Container option

```sh
docker build -t fm-account-workspace .
docker run --rm -p 127.0.0.1:8080:8080 fm-account-workspace
```

The image builds the static files with Node and serves them with nginx on port 8080 as a non-root user. No app secrets are required. Docker image tags in the supplied example should be pinned to approved digests by the internal platform's image policy.

For a production subpath behind a reverse proxy, strip that prefix before forwarding to the container. For example, `/accounts/fm/data/account.json` must arrive at the container as `/data/account.json`. Redirect `/accounts/fm` to `/accounts/fm/` at the authenticated edge. Apply platform authentication before forwarding both page and asset requests.

## Source layout

| Path | Purpose |
|---|---|
| `public/index.html` | App entry point and accessible page shell |
| `public/app.js` | Navigation and interactive views |
| `public/styles.css` | Responsive interface styling |
| `public/data/account.json` | Business model, POV, workflows, product boundaries and illustrative scenario |
| `public/data/stakeholders.json` | FM contacts with source qualifications and gift-candidate meaning |
| `public/data/sources.json` | Dated source links and provenance |
| `public/data/activity.json` | Decisions, AI initiatives, open questions and next steps |
| `public/data/documents.json` | Downloadable-document index; paths are relative to `public/` |
| `public/documents/` | Preserved original source material and labeled archives |
| `scripts/build.mjs` | Validates content and copies the static bundle to `dist/` |
| `scripts/serve.mjs` | Local static preview server |
| `nginx.conf` / `Dockerfile` | Optional internal container hosting |
| `DEVIN_HANDOFF.md` | Ready-to-use implementation and deployment brief |

`dist/` is generated and should not be committed. Each build includes `BUILD_INFO.json` with SHA-256 hashes for the published source files. Do not put credentials, environment files or connector tokens in `public/`: everything in that folder becomes a browser-accessible asset after authentication.

## Update the shared workspace

1. Fetch the latest private repository state and read the FM current context.
2. Reconcile new evidence with its dates and provenance. Preserve original text separately from summaries; label assumptions and reported roles.
3. Edit the appropriate JSON file. Add download files to `public/documents/` and index them in `public/data/documents.json`.
4. Run `npm run build` and `npm test`, then preview the changed views on desktop and mobile.
5. Commit the source changes to the private repository and redeploy `dist/` through the platform's normal authenticated workflow.

When updating contacts, re-read the live FM sheet rather than treating a static export as current. Gift-candidate “Yes” is a planning field, not proof that a gift was sent, that a person is an executive, or that they have purchasing authority. Keep the user's explicit nomination of Jeevan distinct from the older sheet's executive-priority flags.

## Research boundaries to preserve

- The current lead hypothesis concerns claims preparation and adjuster capacity. It is not a qualified opportunity or confirmed buying reason.
- The 5% handling-labor efficiency / $50,000 per $1 million scenario is illustrative: 25% preparation share × 20% net effort reduction. It is not an FM baseline, forecast, company-wide margin gain or cash saving.
- The uploaded Sound Policy transcript is a public podcast, not a customer sales meeting. Conversation exports and summaries are not substitutes for original meeting transcripts.
- Some first-session deliverables were missing during recovery. Do not invent them or claim the original 76-source registry was recovered.
- Earlier local POV-skill use was not verified. Packaging the site does not establish that the full research workflow was completed.
- Atlas application capabilities and underlying Reducto APIs have different boundaries. Preserve dated product qualifications and human review.

The source snapshots include private business-contact context. This repository and its deployed assets belong on the internal platform. The implementation has no analytics, connector credentials or outbound write integrations.

## Validation

`npm run build` checks required files, JSON parsing, document paths and exclusion of hidden files or symlinks from the public bundle. `npm test` runs the included Node tests. The deployment acceptance checks in `DEVIN_HANDOFF.md` cover real platform authentication, subpath hosting and downloadable evidence; those depend on the eventual hosting environment.

No deployment is performed by the package itself. See `THIRD_PARTY_NOTICES.md` for asset provenance and licensing.

## Preview and validation

![FM account workspace preview](preview.png)

See [validation results](VALIDATION.md) and the [browser test report](validation/browser-results.json). The preview uses the packaged research snapshot.
