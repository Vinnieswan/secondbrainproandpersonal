import csv
import io
import json
import tempfile
import threading
import unittest
from pathlib import Path
from urllib.error import HTTPError
from urllib.request import Request, urlopen

from app import ROOT, Store, make_server, parse_accounts, rank_accounts


class AccountBoardTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.database = Path(self.tmp.name) / "accounts.sqlite3"
        self.store = Store(self.database, ROOT / "accounts.csv")
        self.server = make_server(self.store, port=0)
        self.thread = threading.Thread(target=self.server.serve_forever, daemon=True)
        self.thread.start()
        self.url = f"http://127.0.0.1:{self.server.server_port}"

    def tearDown(self):
        self.server.shutdown()
        self.server.server_close()
        self.thread.join()
        self.tmp.cleanup()

    def request(self, path, method="GET", body=None, **headers):
        if body is not None:
            headers.setdefault("Content-Type", "application/json")
        request = Request(self.url + path, data=json.dumps(body).encode() if body is not None else None,
                          method=method, headers=headers)
        try:
            response = urlopen(request, timeout=5)
        except HTTPError as e:
            response = e
        with response:
            data = response.read()
            return response.status, json.loads(data) if "application/json" in response.headers.get("Content-Type", "") else data

    def test_original_review_is_reproduced_and_product_rank_changes(self):
        status, body = self.request("/api/accounts")
        self.assertEqual(status, 200)
        accounts = body["accounts"]
        self.assertEqual(len(accounts), 54)
        self.assertEqual([r["original_rank"] for r in accounts], list(range(1, 55)))
        self.assertEqual(sum(r["tier"] == "Great fit" for r in accounts), 12)
        self.assertEqual(sum(r["recommendation"] == "Drop" for r in accounts), 4)
        _, body = self.request("/api/accounts?sort=api")
        scores = [r["api_fit"] for r in body["accounts"]]
        self.assertEqual(scores, sorted(scores, reverse=True))
        self.assertEqual(body["accounts"][0]["name"], "Avery Dennison")
        _, body = self.request("/api/accounts?sort=atlas")
        self.assertEqual(body["accounts"][0]["name"], "Marsh McLennan")

    def test_two_clients_conflict_and_restart_keeps_assignment(self):
        a = rank_accounts(self.store.all())[0]
        path = "/api/accounts/" + a["id"]
        status, updated = self.request(path, "PATCH", {"targeting_owner": "James", "version": a["version"]})
        self.assertEqual(status, 200)
        status, body = self.request(path, "PATCH", {"targeting_owner": "Vinnie", "version": a["version"]})
        self.assertEqual(status, 409)
        self.assertIn("another session", body["error"])
        self.assertEqual(rank_accounts(Store(self.database, ROOT / "accounts.csv").all())[0]["targeting_owner"], "James")
        status, _ = self.request(path, "PATCH", {"targeting_owner": "", "version": updated["version"]})
        self.assertEqual(status, 200)

    def test_import_preview_merge_and_atomic_rejection(self):
        a = rank_accounts(self.store.all())[0]
        self.store.assign(a["id"], "Vinnie", a["version"])
        text = 'name,api_fit,atlas_fit\nMarsh McLennan,7,9\n"Example, Inc.",8,0\n'
        status, body = self.request("/api/import/preview", "POST", {"csv": text})
        self.assertEqual((status, body["added"], body["updated"]), (200, 1, 1))
        self.assertEqual(len(self.store.all()), 54)
        status, _ = self.request("/api/import", "POST", {"csv": text})
        self.assertEqual(status, 200)
        rows = self.store.all()
        self.assertEqual(len(rows), 55)
        marsh = next(r for r in rows if r["id"] == a["id"])
        self.assertEqual((marsh["api_fit"], marsh["targeting_owner"]), (7, "Vinnie"))
        status, _ = self.request("/api/import", "POST", {"csv": "name,api_fit,atlas_fit\nValid New,8,8\nInvalid New,NaN,5"})
        self.assertEqual(status, 400)
        self.assertEqual(len(self.store.all()), 55)

    def test_previous_chat_csv_import_preserves_all_accounts_and_assignments(self):
        a = rank_accounts(self.store.all())[0]
        self.store.assign(a["id"], "James", a["version"])
        text = (ROOT / "sources/original-ranked-54.csv").read_text()
        status, body = self.request("/api/import", "POST", {"csv": text})
        self.assertEqual((status, body["added"], body["updated"]), (200, 0, 54))
        self.assertEqual(rank_accounts(self.store.all())[0]["targeting_owner"], "James")

    def test_invalid_score_owner_and_cross_origin_rejected(self):
        for score in ("", "NaN", "Infinity", "11", "-1", "3.5"):
            with self.subTest(score=score), self.assertRaises(ValueError):
                parse_accounts(f"name,api_fit,atlas_fit\nExample,{score},7")
        a = rank_accounts(self.store.all())[0]
        path = "/api/accounts/" + a["id"]
        status, _ = self.request(path, "PATCH", {"targeting_owner": "Other", "version": 1})
        self.assertEqual(status, 400)
        status, _ = self.request(path, "PATCH", {"targeting_owner": "James", "version": 1}, Origin="https://other.example")
        self.assertEqual(status, 403)

    def test_export_contains_assignments_and_escapes_spreadsheet_formulas(self):
        self.store.import_rows(parse_accounts('name,api_fit,atlas_fit\n=HYPERLINK(),1,1'))
        status, body = self.request("/api/export")
        rows = list(csv.DictReader(io.StringIO(body.decode("utf-8-sig"))))
        self.assertEqual(status, 200)
        self.assertEqual(len(rows), 55)
        self.assertIn("targeting_owner", rows[0])
        self.assertEqual(rows[-1]["name"], "'=HYPERLINK()")
        status, _ = self.request("/../app.py")
        self.assertEqual(status, 404)


if __name__ == "__main__":
    unittest.main()
