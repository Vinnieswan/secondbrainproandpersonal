# Devin deployment handoff

Deploy this account-targeting board to our existing internal platform.

## Package

Source: `shared/sales-prospecting/apps/account-targeting/` in the private `vinnie-reducto/reducto-sales-project` repository. The downloadable ZIP contains the same runnable folder. Keep the repository and deployment internal.

## Deployment steps

1. Use the supplied Dockerfile, or Python 3.12+ with `python3 app.py`. No pip/npm installation or build is needed.
2. Run **one replica**. Mount persistent storage at `/data` and set `DATA_DIR=/data`, `HOST=0.0.0.0`, and `PORT=8080`.
3. Route an internal HTTPS hostname through our existing SSO gateway to port 8080. Restrict access to the intended sales team. Do not expose the unauthenticated upstream directly.
4. Set `PUBLIC_ORIGIN` to the exact public-facing internal origin, for example `https://account-targeting.internal.example`. Replace this example with the actual hostname. Serve the app at the hostname root, or strip a path prefix consistently at the proxy and redirect it to a trailing slash.
5. Configure `/healthz` as the health check. Ensure the container user (UID 10001) can write the mounted directory. Database, WAL and SHM files must share that persistent filesystem.
6. Run the acceptance checks below, record the actual URL and backup policy, and return the URL to Vinnie.

Example local Docker run (replace the example origin before production use):

```sh
docker build -t reducto-account-targeting .
docker run -d --name reducto-account-targeting \
  -p 127.0.0.1:8080:8080 \
  --mount type=volume,source=reducto-account-targeting-data,target=/data \
  -e PUBLIC_ORIGIN=https://account-targeting.internal.example \
  reducto-account-targeting
```

The app does not contain application login, user-level permissions or an assignment audit log. Use platform SSO/access controls. `Vinnie`/`James` selections are targeting choices and never modify Salesforce ownership. Do not add a public deployment or CRM writeback as part of this handoff.

## Acceptance checks

- Initial board: 54 accounts, 12 great fits, 4 recommended drops, 0 assigned targets.
- Default rank begins Marsh, Avery Dennison, Snapsheet, TMX, Tudor. API ranking begins Avery Dennison; Atlas ranking begins Marsh.
- Assign Marsh to James; a second browser sees it after refresh; restart/redeploy with the same volume and it remains assigned.
- Two stale edits to one account cannot silently overwrite one another.
- Import the original ranked CSV: 54 updates, 0 new accounts, existing assignments retained. Missing/invalid scores reject the file without partial changes.
- Search/filter and export work; export includes targeting choices.
- Verify the internal SSO restriction, HTTPS, same-origin writes and `/healthz`.

Deployment status at handoff: source and local checks complete; internal deployment, platform SSO and Docker build remain for Devin. No message has been sent to Devin.
