#!/usr/bin/env python3
"""Small, dependency-free internal account board. Run behind your SSO proxy."""
import csv
import hashlib
import io
import json
import os
import sqlite3
from contextlib import closing
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, unquote, urlsplit

ROOT = Path(__file__).resolve().parent
OWNERS = ("", "Vinnie", "James")
DECISIONS = ("Target", "Drop", "Partner only", "Verify first")
FIELDS = ("id", "name", "api_fit", "atlas_fit", "original_rank", "lead_product",
          "hypothesis", "buyer", "salesforce_url", "source_url", "recommendation", "decision_reason")
ALIASES = {
    "name": ("name", "account", "company"),
    "api_fit": ("api_fit", "api fit (crm 0-10)"),
    "atlas_fit": ("atlas_fit", "atlas fit (crm 0-10)"),
    "original_rank": ("original_rank", "rank"),
    "lead_product": ("lead_product", "lead product"),
    "hypothesis": ("hypothesis", "pitch to test (hypothesis)"),
    "buyer": ("buyer", "suggested buyer function (unverified)"),
    "salesforce_url": ("salesforce_url", "salesforce account"),
    "source_url": ("source_url", "public supporting source"),
}


def parse_accounts(text):
    reader = csv.DictReader(io.StringIO(text.lstrip("\ufeff")), strict=True)
    headers = {str(h).strip().lower() for h in reader.fieldnames or []}
    for field in ("name", "api_fit", "atlas_fit"):
        if not headers.intersection(ALIASES[field]):
            raise ValueError(f"Missing CSV column: {field}")
    accounts, names, ids = [], set(), set()
    for line, raw in enumerate(reader, 2):
        if len(accounts) >= 10000:
            raise ValueError("Import at most 10,000 accounts at once.")
        if None in raw or any(v is None for v in raw.values()):
            raise ValueError(f"Row {line}: the number of cells must match the header.")
        row = {k.strip().lower(): v.strip() for k, v in raw.items()}
        item = {f: next((row[a] for a in ALIASES.get(f, (f,)) if a in row), "") for f in FIELDS}
        if not item["name"] or len(item["name"]) > 200:
            raise ValueError(f"Row {line}: name must contain 1–200 characters.")
        for field in ("api_fit", "atlas_fit"):
            try:
                score = float(item[field])
                if not 0 <= score <= 10 or not score.is_integer():
                    raise ValueError()
                item[field] = int(score)
            except (ValueError, OverflowError):
                raise ValueError(f"Row {line}: {field} must be a whole number from 0 to 10.")
        for field in ("salesforce_url", "source_url"):
            url = urlsplit(item[field])
            if item[field] and (url.scheme != "https" or not url.netloc or url.username or url.password):
                raise ValueError(f"Row {line}: {field} must be a valid HTTPS URL.")
        sf_url = urlsplit(item["salesforce_url"])
        sf_host = sf_url.hostname or ""
        sf_id = next((part for part in sf_url.path.split("/") if part.startswith("001")
                      and len(part) in (15, 18) and part.isalnum()), "") if sf_host.endswith((".salesforce.com", ".force.com")) else ""
        item["id"] = item["id"] or sf_id or hashlib.sha256(item["name"].casefold().encode()).hexdigest()[:24]
        if not item["id"].replace("-", "").isalnum() or len(item["id"]) > 80:
            raise ValueError(f"Row {line}: invalid id.")
        try:
            item["original_rank"] = int(item["original_rank"]) if item["original_rank"] else None
            if item["original_rank"] is not None and item["original_rank"] < 1:
                raise ValueError()
        except ValueError:
            raise ValueError(f"Row {line}: original_rank must be a positive whole number.")
        if item["recommendation"] and item["recommendation"] not in DECISIONS:
            raise ValueError(f"Row {line}: recommendation must be one of {', '.join(DECISIONS)}.")
        if any(len(str(v or "")) > 10000 for v in item.values()):
            raise ValueError(f"Row {line}: a cell is too long.")
        if item["id"] in ids or item["name"].casefold() in names:
            raise ValueError(f"Row {line}: duplicate account in this file.")
        names.add(item["name"].casefold())
        ids.add(item["id"])
        accounts.append(item)
    if not accounts:
        raise ValueError("The CSV has no account rows.")
    return accounts


def rank_accounts(rows, mode="overall"):
    if mode not in ("overall", "api", "atlas"):
        raise ValueError("Rank by overall, api, or atlas.")
    def key(row):
        score = max(row["api_fit"], row["atlas_fit"]) if mode == "overall" else row[mode + "_fit"]
        return (-score, row["original_rank"], row["name"].casefold(), row["id"])
    result = []
    for rank, row in enumerate(sorted(rows, key=key), 1):
        row = dict(row, rank=rank)
        score = max(row["api_fit"], row["atlas_fit"])
        row["tier"] = "Great fit" if score >= 8 else "Good fit" if score == 7 else "Qualify" if score >= 5 else "Low priority"
        result.append(row)
    return result


class Store:
    def __init__(self, path, seed=None):
        self.path = str(path)
        Path(path).parent.mkdir(parents=True, exist_ok=True)
        with closing(self.connect()) as db, db:
            db.execute("PRAGMA journal_mode=WAL")
            db.execute("""CREATE TABLE IF NOT EXISTS accounts (
                id TEXT PRIMARY KEY, name TEXT NOT NULL, api_fit INTEGER NOT NULL,
                atlas_fit INTEGER NOT NULL, original_rank INTEGER NOT NULL,
                lead_product TEXT NOT NULL DEFAULT '', hypothesis TEXT NOT NULL DEFAULT '',
                buyer TEXT NOT NULL DEFAULT '', salesforce_url TEXT NOT NULL DEFAULT '',
                source_url TEXT NOT NULL DEFAULT '', recommendation TEXT NOT NULL DEFAULT 'Target',
                decision_reason TEXT NOT NULL DEFAULT '', targeting_owner TEXT NOT NULL DEFAULT '',
                version INTEGER NOT NULL DEFAULT 1)""")
            empty = db.execute("SELECT 1 FROM accounts LIMIT 1").fetchone() is None
        if seed and empty:
            self.import_rows(parse_accounts(Path(seed).read_text(encoding="utf-8")))

    def connect(self):
        db = sqlite3.connect(self.path, timeout=10)
        db.row_factory = sqlite3.Row
        return db

    def all(self):
        with closing(self.connect()) as db:
            return [dict(r) for r in db.execute("SELECT * FROM accounts")]

    def import_rows(self, rows, preview=False):
        with closing(self.connect()) as db, db:
            # Serialize imports so name matching and inserts use one consistent snapshot.
            db.execute("BEGIN IMMEDIATE")
            existing = [dict(r) for r in db.execute("SELECT * FROM accounts")]
            by_id = {r["id"]: r for r in existing}
            by_name = {r["name"].casefold(): r for r in existing}
            next_rank = max((r["original_rank"] for r in existing), default=0)
            added = updated = 0
            matched = set()
            for raw in rows:
                item = raw.copy()
                id_match = by_id.get(item["id"])
                name_match = by_name.get(item["name"].casefold())
                if id_match and name_match and id_match["id"] != name_match["id"]:
                    raise ValueError("An imported id and account name match different saved accounts.")
                old = id_match or name_match
                if old:
                    item["id"] = old["id"]
                if item["id"] in matched:
                    raise ValueError("Two rows resolve to the same existing account.")
                matched.add(item["id"])
                if old:
                    updated += 1
                    for field in FIELDS:
                        if item[field] in ("", None):
                            item[field] = old[field]
                else:
                    added += 1
                    next_rank += 1
                    item["original_rank"] = item["original_rank"] or next_rank
                    item["recommendation"] = item["recommendation"] or "Target"
                if not preview:
                    values = [item[f] for f in FIELDS]
                    updates = ", ".join(f"{f}=excluded.{f}" for f in FIELDS if f != "id")
                    db.execute(f"INSERT INTO accounts ({','.join(FIELDS)}) VALUES ({','.join('?' for _ in FIELDS)}) "
                               f"ON CONFLICT(id) DO UPDATE SET {updates}, version=accounts.version+1", values)
            return {"added": added, "updated": updated, "total": len(rows)}

    def assign(self, account_id, owner, version):
        if owner not in OWNERS or type(version) is not int:
            raise ValueError("Choose Unassigned, Vinnie, or James and supply the current version.")
        with closing(self.connect()) as db, db:
            changed = db.execute("UPDATE accounts SET targeting_owner=?, version=version+1 WHERE id=? AND version=?",
                                 (owner, account_id, version)).rowcount
            row = db.execute("SELECT * FROM accounts WHERE id=?", (account_id,)).fetchone()
            if row is None:
                raise LookupError("Account not found.")
            if not changed:
                raise RuntimeError("This account changed in another session. Refreshed the list; please choose again.")
            return dict(row)


def csv_export(rows):
    output = io.StringIO(newline="")
    fields = ["rank", *FIELDS, "targeting_owner", "version"]
    writer = csv.DictWriter(output, fieldnames=fields, extrasaction="ignore")
    writer.writeheader()
    # Protect spreadsheet users from formula cells in uploaded names or notes.
    for row in rows:
        writer.writerow({k: "'" + v if isinstance(v, str) and v.lstrip().startswith(("=", "+", "-", "@")) else v
                         for k, v in row.items()})
    return output.getvalue().encode("utf-8-sig")


def make_server(store, host="127.0.0.1", port=8080):
    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *_):
            pass  # Do not write account data or request bodies to access logs.

        def send(self, status, data, content_type="application/json; charset=utf-8", headers=None):
            body = json.dumps(data).encode() if isinstance(data, (dict, list)) else data
            self.send_response(status)
            self.send_header("Content-Type", content_type)
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Cache-Control", "no-store")
            self.send_header("X-Content-Type-Options", "nosniff")
            self.send_header("Referrer-Policy", "no-referrer")
            self.send_header("Content-Security-Policy", "default-src 'self'; script-src 'self'; style-src 'self'; "
                             "font-src 'self'; img-src 'self'; connect-src 'self'; object-src 'none'; "
                             "base-uri 'none'; frame-ancestors 'self'; form-action 'self'")
            for k, v in (headers or {}).items():
                self.send_header(k, v)
            self.end_headers()
            self.wfile.write(body)

        def do_GET(self):
            parsed = urlsplit(self.path)
            if parsed.path == "/healthz":
                return self.send(200, {"ok": True})
            if parsed.path in ("/api/accounts", "/api/export"):
                mode = parse_qs(parsed.query).get("sort", ["overall"])[0]
                try:
                    rows = rank_accounts(store.all(), mode)
                except ValueError as e:
                    return self.send(400, {"error": str(e)})
                if parsed.path == "/api/export":
                    return self.send(200, csv_export(rows), "text/csv; charset=utf-8",
                                     {"Content-Disposition": 'attachment; filename="account-targeting.csv"'})
                return self.send(200, {"accounts": rows})
            public = (ROOT / "public").resolve()
            file = (public / (unquote(parsed.path).lstrip("/") or "index.html")).resolve()
            if not file.is_relative_to(public) or not file.is_file():
                return self.send(404, {"error": "Not found."})
            types = {".html": "text/html; charset=utf-8", ".css": "text/css; charset=utf-8",
                     ".js": "text/javascript; charset=utf-8", ".svg": "image/svg+xml",
                     ".woff2": "font/woff2", ".csv": "text/csv; charset=utf-8", ".txt": "text/plain; charset=utf-8"}
            return self.send(200, file.read_bytes(), types.get(file.suffix, "application/octet-stream"))

        def read_json(self):
            if self.headers.get("Content-Type", "").split(";")[0] != "application/json":
                raise ValueError("Send application/json.")
            origin = self.headers.get("Origin")
            allowed = os.environ.get("PUBLIC_ORIGIN", "").rstrip("/")
            local_origins = {"http://" + self.headers.get("Host", ""), "https://" + self.headers.get("Host", "")}
            if self.headers.get("Sec-Fetch-Site") == "cross-site" or (origin and origin not in ({allowed} if allowed else local_origins)):
                raise PermissionError("Cross-origin writes are not allowed.")
            size = int(self.headers.get("Content-Length", "0"))
            if size < 1 or size > 2_000_000:
                raise ValueError("Request must contain between 1 byte and 2 MB.")
            self.connection.settimeout(15)
            body = json.loads(self.rfile.read(size))
            if not isinstance(body, dict):
                raise ValueError("Send a JSON object.")
            return body

        def write_request(self):
            try:
                path = urlsplit(self.path).path
                body = self.read_json()
                if self.command == "PATCH" and path.startswith("/api/accounts/"):
                    row = store.assign(path.rsplit("/", 1)[-1], body.get("targeting_owner"), body.get("version"))
                    return self.send(200, row)
                if self.command == "POST" and path in ("/api/import", "/api/import/preview"):
                    if not isinstance(body.get("csv"), str):
                        raise ValueError("Supply CSV text in the csv field.")
                    rows = parse_accounts(body["csv"])
                    return self.send(200, store.import_rows(rows, preview=path.endswith("/preview")))
                return self.send(404, {"error": "Not found."})
            except PermissionError as e:
                return self.send(403, {"error": str(e)})
            except LookupError as e:
                return self.send(404, {"error": str(e)})
            except RuntimeError as e:
                return self.send(409, {"error": str(e)})
            except (ValueError, csv.Error, UnicodeError, TypeError) as e:
                return self.send(400, {"error": str(e)})
            except sqlite3.Error:
                return self.send(503, {"error": "Storage is unavailable. Please retry."})

        do_POST = write_request
        do_PATCH = write_request

    return ThreadingHTTPServer((host, port), Handler)


if __name__ == "__main__":
    database = Path(os.environ.get("DATA_DIR", str(ROOT / "data"))) / "accounts.sqlite3"
    server = make_server(Store(database, ROOT / "accounts.csv"), os.environ.get("HOST", "127.0.0.1"), int(os.environ.get("PORT", "8080")))
    print(f"Account targeting: http://{server.server_address[0]}:{server.server_address[1]}", flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()
