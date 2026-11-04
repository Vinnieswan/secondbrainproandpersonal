# Validation — November 3, 2026

Passed against the packaged Python application and plain JavaScript frontend:

- Six standard-library integration tests: 54 seeded accounts and original rank reproduction; product-specific sorting; shared assignment persistence after reopening the database; conflicting stale writes; import preview and atomic validation/merge; original chat CSV compatibility; assignment preservation; rejected scores/owners/cross-origin writes; export and spreadsheet-formula escaping; blocked static path traversal.
- JavaScript syntax check with `node --check public/app.js`.
- Chromium browser checks at 1440px and 390px: initial counts, James assignment visible after reload and in a second browser page, owner/recommendation filters, search, API/overall sorting, detail dialog, rejected incomplete CSV, preview and import of an existing account, assignment retained after import, downloaded CSV, and horizontally scrollable mobile table without whole-page overflow. No uncaught browser errors.
- Browser tests used `/tmp/account-targeting-preview`, not the shipped seed or a production database. Test assignment was cleared afterward. The package contains no runtime database.

Not performed: Docker image build, deployment to the internal platform, platform SSO/access-control validation, volume backup/restore, or a production load test. These remain in `DEVIN_HANDOFF.md`. No external Salesforce writes or outreach occurred.
