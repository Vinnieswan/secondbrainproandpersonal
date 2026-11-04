"""Attach attributed Clay context without treating provider biographies as verified facts."""
import json
import re
import unicodedata
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def read(name):
    return json.loads((ROOT / name).read_text())


def save(name, data):
    (ROOT / name).write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n")


def norm(s):
    return " ".join(unicodedata.normalize("NFKC", s).casefold().split())


def url(s):
    return re.sub(r"https?://(?:[a-z]+\.)?linkedin.com", "linkedin.com", (s or "").rstrip("/"))


people = read("contacts-master.json")
by_name = {norm(c["name"]): c for c in people}
by_url = {url(c["linkedin_url"]): c for c in people if c.get("linkedin_url")}
context, email_jobs, audit = [], defaultdict(list), []
for f in sorted((ROOT / "raw").glob("clay-context-1-*.json")):
    snap = json.loads(f.read_text())
    data = snap["structuredContent"]
    assert not snap.get("isError") and not data.get("hasMore")
    for p in data["contacts"]:
        c = by_url.get(url(p.get("url"))) or by_name.get(norm(p["name"]))
        if not c and p["name"] == "Marius Serban (DHL Ro)":
            c = by_name[norm("Marius Serban")]
        assert c, "Unresolved Clay identity: " + p["name"]
        # All fourteen were reviewed for employer/role/geography agreement before this merge.
        assert "dhl" in p["latest_experience_company"].lower()
        usable, unusable = [], []
        for e in p.get("enrichments", []):
            value = e.get("value") or ""
            bad = bool(re.search(r"placeholder|Valid Variables|Invalid or Missing Variables|Rule Violations|prompt template", value, re.I))
            record = {"name": e["name"], "state": e["state"], "value": value,
                      "usable_as_person_context": e["state"] == "completed" and not bad}
            (usable if record["usable_as_person_context"] else unusable).append(record)
        obj = {"contact_id": c["contact_id"], "name": c["name"], "provider": "Clay", "task_id": data["taskId"],
               "entity_id": p["entityId"], "profile_url": p["url"], "provider_company": p["latest_experience_company"],
               "provider_title": p["latest_experience_title"], "provider_role_start": p.get("latest_experience_start_date"),
               "provider_location": p.get("location_name"), "usable_context": usable, "unusable_responses": unusable,
               "identity_basis": "Curated profile URL matches" if url(c.get("linkedin_url")) == url(p["url"]) else "Name, DHL role and geographic/remit evidence reviewed; provider match is not independent verification",
               "source_snapshot": str(f.relative_to(ROOT)), "checked_date": "2026-11-03", "confidence": "provider_reported_not_independently_verified"}
        context.append(obj)
        c["person_context_provider"] = "Clay"
        c["person_context_source"] = obj["source_snapshot"]
        c["provider_ids"]["clay"] = p["entityId"]
        c["latest_provider_title"] = p["latest_experience_title"]
        c["latest_provider_title_start"] = p.get("latest_experience_start_date")
        c["provider_work_history"] = "\n\n".join(e["value"] for e in usable if e["name"] == "Summarize Work History")
        c["provider_research_notes"] = "\n\n".join(e["value"] for e in usable if e["name"] != "Summarize Work History")
        c["provider_research_profile_url"] = p["url"]
        c["provider_context_review_required"] = True
        if c["name"] == "Matt Davies":
            c.setdefault("prior_title_in_saved_research", c["title"])
            c["title"] = "VP, Global Process & Application Management, Commercial Domain (Clay-reported; current remit unconfirmed)"
            c["gpam_relationship"] = "Clay_reports_current_VP_GPam_Commercial_Domain_independent_confirmation_pending"
            c["additional_context"] = "Clay's matched profile lists VP, Global Process & Application Management, Commercial Domain, from April 2025. Its research connects him to myDHLi and digital freight/document handling. This is stronger than the earlier 2022 Digital Customer Interaction title, but current title and GPAM mandate remain provider-reported."
        if not c.get("email") or c.get("clay_email_source"):
            email_jobs[data["taskId"]].append({"contact_id": c["contact_id"], "entity_id": p["entityId"], "name": c["name"]})
        audit.append({"provider": "Clay", "contact_id": c["contact_id"], "provider_name": p["name"], "profile_url": p["url"],
                      "status": "context_retained_with_provider_label", "reason": obj["identity_basis"]})

# The employer-alias pass produced a same-name Supply Chain manager; it is outside this DGF identity.
for f in sorted((ROOT / "raw").glob("clay-context-2-*.json")):
    data = json.loads(f.read_text())["structuredContent"]
    assert not data.get("hasMore")
    for p in data["contacts"]:
        assert p["name"] == "Michael Young" and p["latest_experience_company"] == "DHL Supply Chain"
        audit.append({"provider": "Clay", "provider_name": p["name"], "profile_url": p["url"],
                      "status": "rejected_wrong_division_and_role", "reason": "General Manager at DHL Supply Chain does not match the DGF North America CEO; not enriched or merged."})

assert len(context) == len({c["contact_id"] for c in context}) == 14
save("contacts-master.json", people)
save("provider-person-context.json", context)
save("provider-match-audit.json", audit)
save("clay-email-gap-plan.json", [{"task_id": t, "contacts": cs} for t, cs in email_jobs.items()])
print(json.dumps({"provider_profiles_with_context": len(context),
                  "usable_work_history_rows": sum(any(e["name"] == "Summarize Work History" for e in c["usable_context"]) for c in context),
                  "usable_custom_context_rows": sum(any(e["name"] != "Summarize Work History" for e in c["usable_context"]) for c in context),
                  "unusable_custom_rows": sum(len(c["unusable_responses"]) for c in context),
                  "email_gap_jobs": [{"task_id": t, "names": [c["name"] for c in cs]} for t, cs in email_jobs.items()]}, indent=2))
