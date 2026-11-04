"""Merge only completed, exact-entity Clay work-email results into missing fields."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
people = json.loads((ROOT / "contacts-master.json").read_text())
by_id = {c["contact_id"]: c for c in people}
rows = []
for f in sorted((ROOT / "raw").glob("clay-email-readback-*.json")):
    snap = json.loads(f.read_text())
    wanted = {r["entity_id"]: r for r in snap["requested_contacts"]}
    for p in snap["structuredContent"]["contacts"]:
        identity = wanted[p["entityId"]]
        c = by_id[identity["contact_id"]]
        result = next(e for e in p["enrichments"] if e["name"] == "Work Email")
        assert result["state"] == "completed"
        value = result["value"]
        if isinstance(value, str):
            value = json.loads(value)
        email = value["Work Email"]
        assert re.fullmatch(r"[^\s@]+@dhl\.com", email, re.I)
        assert not c.get("email") or c["email"] == email
        c.update(email=email, email_source="Clay Work Email, retrieved from exact matched task/entity", email_status="provider_reported_unvalidated",
                 email_validation_status="not_run", enrichment_state="email_returned_by_Clay_unvalidated", needs_email_enrichment=False,
                 email_review_reason=None, clay_email_source=str(f.relative_to(ROOT)))
        rows.append({"contact_id": c["contact_id"], "name": c["name"], "task_id": snap["task_id"], "entity_id": p["entityId"],
                     "email": email, "status": "provider_reported_unvalidated", "source": str(f.relative_to(ROOT)),
                     "nooks_id": c["provider_ids"]["nooks"], "salesforce_id": c["provider_ids"]["salesforce"],
                     "first_name": c["first_name"], "last_name": c["last_name"]})
assert len(rows) == len({r["contact_id"] for r in rows}) == 4
(ROOT / "contacts-master.json").write_text(json.dumps(people, indent=2, ensure_ascii=False) + "\n")
(ROOT / "clay-email-results.json").write_text(json.dumps(rows, indent=2, ensure_ascii=False) + "\n")
print(json.dumps({"additional_DHL_work_emails": len(rows), "total_DHL_work_emails": sum(bool(c.get("email")) for c in people), "names": [r["name"] for r in rows]}))
