# Validation — October 30, 2026

- `npm test`: seven data-integrity checks passed, including snapshot counts, complete workflow hypotheses, gift semantics, local document paths, source URL scanning, financial component reconciliation, and byte-identical podcast text.
- `npm run build`: generated the self-contained `dist/` bundle with per-file checksums in `BUILD_INFO.json`.
- Browser checks: all six views, four workflow dialogs, stakeholder/source search and filters, empty states, keyboard focus, financial scenario arithmetic, transcript search/next/previous, and all twelve file downloads passed.
- Mobile: all six views fit a 390-pixel viewport. The navigation and stakeholder table scroll within their own containers.
- Root and `/accounts/fm/` subpath navigation and asset loading passed.
- No runtime JavaScript errors, failed asset responses, or unsolicited external requests were observed.
- Docker/nginx: image built and served HTML, JSON, CSS, JavaScript, fonts and transcript with expected MIME types and production content-security policy. Process runs as UID 101. Local validation container was stopped.

The website has not been deployed to an internal platform. Organization-specific authentication and authorization must be configured and tested by the hosting team, including direct data and document URLs. The app is a read-only research snapshot and has no shared editing backend or automatic source synchronization.

## Optional browser regression

Install Python Playwright in a development environment and install a compatible Chromium browser. Start the local app, then run:

```sh
python3 tests/browser_smoke.py --help
```

The browser test accepts a base URL and output folder; `PLAYWRIGHT_CHROMIUM_EXECUTABLE` can point to an existing compatible Chromium binary. Browser tools are test-only and are not runtime dependencies.
