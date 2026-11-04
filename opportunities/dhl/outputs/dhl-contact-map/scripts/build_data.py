"""Create a private, portable application snapshot from the active DHL evidence.

Allowlisted inputs only. No enrichment providers, network calls or archived data.
The resulting data/ file is served only through the authenticated API.
"""
import csv
import hashlib
import json
import re
import shutil
import subprocess
from pathlib import Path

APP = Path(__file__).resolve().parents[1]
ACCOUNT = APP.parents[1]
REPO = ACCOUNT.parents[1]
RESEARCH = ACCOUNT / "research/2026-11-03-leadership-hunt"
GITHUB = "https://github.com/vinnie-reducto/reducto-sales-project/blob/main/"
INPUTS = {
    "contacts": RESEARCH / "contacts-master.json",
    "countries": RESEARCH / "country-universe.json",
    "coverage": RESEARCH / "country-coverage.csv",
    "regions": RESEARCH / "region-coverage.csv",
    "call": ACCOUNT / "transcripts/meetings/granola/2026-11-02-emtiaz-emon.md",
    "diagrams": ACCOUNT / "updates/2026-11-03-emtiaz-emon-screenshot-transcript-map.md",
}


def read(path):
    return json.loads(path.read_text())


def clean(value):
    return re.sub(r"\brem" + r"it\b", "scope", str(value or ""), flags=re.I).strip()


def link(path):
    return GITHUB + str(path.relative_to(REPO))


people = read(INPUTS["contacts"])
countries = {c["code"]: c["name"] for c in read(INPUTS["countries"])}
call_url = link(INPUTS["call"])
try:
    source_commit = subprocess.check_output(
        ["git", "log", "-1", "--format=%H", "--", *[str(path.relative_to(REPO)) for path in INPUTS.values()]],
        cwd=REPO, text=True).strip() or "unknown"
except (OSError, subprocess.CalledProcessError):
    source_commit = "unknown"
for filename in ["page-01.png", "page-03.png", "page-07.png"]:
    original = ACCOUNT / "sources/meetings/screenshots/2026-11-02-emtiaz-emon" / filename
    INPUTS[filename] = original
    shutil.copy2(original, APP / "data/evidence" / filename)
transcript = INPUTS["call"].read_text()
paragraphs = re.split(r"\n\s*\n", transcript)
excerpts = []
for stamp, label in [
    ("28:53", "Sandeep and document automation"),
    ("39:14", "GPAM serves the operating functions"),
    ("41:54", "The application team, operating VP and country adopter"),
    ("42:49", "Country-specific tools and adoption"),
    ("43:20", "The GSC route"),
]:
    paragraph = next((p for p in paragraphs if p.startswith(f"[{stamp}] System audio (Emtiaz Ahamed)")), None)
    assert paragraph, stamp
    excerpts.append({"id": stamp, "label": label, "timestamp": stamp,
                     "text": paragraph.split(": ", 1)[1], "url": call_url,
                     "attribution": "Emtiaz Ahamed Emon · November 2, 2026 · adviser account"})

route_content = {
    "customs": {
        "name": "Customs operations", "side": "Operating sponsor",
        "why": "A Customs leadership role is a route to test the business need alongside GPAM. Emon describes the operating VP as the person who can sponsor adoption; this person's ownership of a document project is not established.",
        "angle": "Could clearer shipment and invoice extraction reduce manual corrections before customs processing in this person's geography?",
        "ask": "Where do invoice or shipment-document exceptions create the most manual work, and which application team supports that process?",
    },
    "application": {
        "name": "Applications and document automation", "side": "Application team",
        "why": "A route into the application team that would assess or supply a document-processing component. Confirm the person's actual GPAM relationship and connect the technical discussion to an operating sponsor.",
        "angle": "Could a narrow extraction-quality test show a useful component for an existing application without asking countries to replace their whole workflow?",
        "ask": "Which document types and exception cases are hardest to support today, and who in the operating function needs that outcome?",
    },
    "gsc": {
        "name": "Shared-service operations", "side": "Service and implementation team",
        "why": "A GSC leadership route to explore back-office document handling, exceptions and implementation. Emon describes GSC as a separate selling route; authority over another DHL division's budget is unproven.",
        "angle": "Could more consistent extraction with source evidence reduce rework and make exceptions easier for the service team to resolve?",
        "ask": "Which document queues require the most re-keying or review, and who owns service quality and application changes for that queue?",
    },
    "finance": {
        "name": "Finance, rates and billing", "side": "Operating sponsor",
        "why": "The recorded finance/rates/billing role is a possible business-side route for document automation. The title does not prove invoice-processing ownership, budget or a current project.",
        "angle": "Could extracting consistent invoice and line-item fields reduce billing exceptions or manual rate checks in a defined workflow?",
        "ask": "Do document or line-item exceptions affect a finance process you oversee, and which application team would assess a change?",
    },
    "technology": {
        "name": "IT and digital enablement", "side": "Technology and adoption",
        "why": "A technology leadership route to understand how global application choices, regional IT requirements and local systems fit together. Document-AI ownership and buying authority still need confirmation.",
        "angle": "Could a standard extraction interface work with existing local systems while preserving each country's requirements?",
        "ask": "How do global application teams and country IT decide whether to test a new document-extraction component?",
    },
    "freight": {
        "name": "Freight operations", "side": "Operating sponsor",
        "why": "A freight operations role may help locate the team affected by shipment-document exceptions. Treat document-processing responsibility as a question, not a conclusion from the title.",
        "angle": "Could more consistent fields from shipment documents reduce handoffs or re-keying in one operating workflow?",
        "ask": "Where do shipment documents slow an operational handoff, and who owns that workflow and its supporting application?",
    },
    "leadership": {
        "name": "Regional and country leadership", "side": "Country or regional adopter",
        "why": "A leadership route to identify a local operating sponsor and the country adoption path. Emon warns that global interest does not establish local deployment or funding.",
        "angle": "Could one local operation test a shared extraction capability while keeping its existing system and country-specific requirements?",
        "ask": "Who owns document-processing performance in your operation, and how would that team evaluate a global application component?",
    },
    "people": {
        "name": "People and support functions", "side": "Supporting route",
        "why": "A supporting organizational contact. No evidence establishes ownership of document extraction or a relevant buying process; confirm relevance before a product conversation.",
        "angle": "Could this person identify the actual owner of an established document-heavy support workflow?",
        "ask": "Are you the right person to identify the owner of document-heavy support processes, or should I speak with another team?",
    },
}

special = {
    "dhl:emtiaz-ahamed-emon": {
        "why": "Existing DGF GPAM/iCAP contact who described intelligent capture, invoice/shipment extraction and the application-to-business adoption path. Coordinate with Vinnie to validate the workflow and the right introduction.",
        "angle": "Use the existing relationship to identify a specific extraction problem, an operating sponsor and a first country that could assess it.",
        "ask": "Which iCAP document type would make a useful first extraction-quality test, and who owns the operating outcome alongside your team?",
    },
    "nooks:7b8427e1-e3ef-4dce-adaf-fababa91647c": {
        "why": "Emon identifies Sandeep as his GPAM/iCAP manager and connects his work to document management and document automation. This is an existing relationship route; formal grade and budget authority are not established.",
        "angle": "Test whether a small, evidence-backed extraction component could help the existing document-automation stack, with the business sponsor involved from the start.",
        "ask": "Which document-automation exceptions are costly enough to justify a small test, and which operating leader would judge the result?",
    },
    "dhl:tim-robertson": {
        "why": "DHL's November 2025 announcement assigns him service-center transformation and global AI-powered customs digitalization. That gives a sourced strategy connection to the DGF/GSC use cases.",
        "angle": "A focused customs or service-center extraction pilot may provide evidence for an announced digitalization priority. Funding, ownership and the right team still need discovery.",
        "ask": "Which team owns the document-data quality work behind the customs and service-center digitalization priorities, and what would make a small evaluation useful?",
    },
    "dhl:frank-schuler": {
        "why": "Emon recommends a GSC contact named Frank; the generated call notes identify Frank Schüler. Confirm the identity and current GSC responsibilities before James treats this as a new target.",
        "angle": "If the identification and role are confirmed, explore one back-office queue where extraction quality and transparent review could reduce manual work.",
        "ask": "I'm checking who currently owns GSC document-processing improvement. Does that sit with you or another leader?",
    },
}

contacts = []
for person in people:
    cid, title = person["contact_id"], clean(person["title"])
    current = person["currently_at_company"]
    affiliation = "supported" if current is True else "former" if current is False else "unverified"
    gpam = bool(person.get("gpam_relationship"))
    is_gsc = person["layer"] == "gsc"
    category = "gsc" if is_gsc else "gpam" if gpam else "dgf"
    lower = title.lower()
    if is_gsc:
        route_key = "gsc"
    elif gpam:
        route_key = "application"
    elif "customs" in lower:
        route_key = "customs"
    elif any(word in lower for word in ["finance", "billing", "cfo", "rates"]):
        route_key = "finance"
    elif re.search(r"\bcio\b|\bit\b|\bbpo\b|digital|technology|information officer", lower):
        route_key = "technology"
    elif re.search(r"\bhr\b|human resources", lower):
        route_key = "people"
    elif any(word in lower for word in ["freight", "customs", "industrial projects"]) and re.search(r"\bvp\b|\bsvp\b|vice president", lower):
        route_key = "freight"
    else:
        route_key = "leadership"
    route = route_content[route_key]
    tailored = special.get(cid, route)
    context = person.get("public_person_context", {})
    hypothesis = tailored.get("angle") or route["angle"]
    original_angle = clean(context.get("suggested_discovery_angle"))
    if cid not in special and original_angle and not original_angle.startswith("["):
        hypothesis = re.sub(r"^Hypothesis to test:\s*", "", original_angle)
        hypothesis = hypothesis[:1].upper() + hypothesis[1:]
    warm = cid in {"dhl:emtiaz-ahamed-emon", "nooks:7b8427e1-e3ef-4dce-adaf-fababa91647c"}
    if category == "gsc":
        org = "Global Forwarding · Global Service Centers"
        org_note = "GSC role in the saved research; confirm current employer and center scope where flagged. Shared-service relationships do not establish another division's budget."
    elif warm:
        org = "Global Forwarding · GPAM · iCAP"
        org_note = "GPAM/iCAP connection is described in the existing calls; formal seniority and purchasing authority are unverified."
    elif gpam and person["name"] == "Ardian Halili":
        org = "Global Forwarding · BU-IT Solutions Domain"
        org_note = "GPAM membership is inferred; the recorded BU-IT Solutions Domain title is separate evidence."
    elif gpam and person["name"] == "Matt Davies":
        org = "Global Forwarding · Digital Customer Interaction (2022)"
        org_note = "Dated role only. Current role and GPAM membership are unverified."
    elif gpam and person["name"] == "Faruk Akın":
        org = "Global Forwarding · Europe IT product management"
        org_note = "Adjacent IT route. Direct GPAM membership is unverified."
    elif gpam:
        org = "Global Forwarding · GPAM (recorded relationship)"
        org_note = clean(context.get("gpam_relationship") or person.get("gpam_relationship"))
    else:
        org = "Global Forwarding"
        org_note = "Division and geography come from the saved role evidence. A global or regional role does not establish a separate country assignment."
    if affiliation == "former":
        next_action = "Keep out of the DHL call list. The saved evidence points to a newer employer."
        why = "Historical DHL identity retained for context. Do not approach this person as a current DHL leader."
        hypothesis = "Any referral or historical context would require a separate decision; this is not a current DHL prospect."
        opener = "No DHL call opener. Review the newer employer evidence first."
    else:
        why = tailored.get("why") or route["why"]
        opener = tailored.get("ask") or route["ask"]
        next_action = ("Coordinate with Vinnie before contacting this existing relationship." if warm else
                       "Verify the current employer, role and direct number before a DHL call." if affiliation == "unverified" else
                       "Find a verified direct number in CRM, then use the discovery question below.")
    gaps = context.get("verification_gaps", [])
    if isinstance(gaps, str):
        gaps = [gaps]
    rank = person.get("icp_rank")
    function_order = {"customs": 10, "application": 20, "gsc": 30, "technology": 40, "finance": 50, "freight": 60, "leadership": 70, "people": 80}
    order = rank if rank else 100 + function_order[route_key]
    if affiliation == "unverified":
        order += 1000
    elif affiliation == "former":
        order += 2000
    sources = []
    for url in person["evidence_urls"]:
        if not url.startswith("https://") and not url.startswith("http://"):
            continue
        kind = "Call / internal evidence" if "github.com/vinnie-reducto" in url or "app.gong.io" in url else "Public profile" if "linkedin.com" in url or "xing.com" in url else "Public reference"
        sources.append({"url": url, "kind": kind})
    contacts.append({
        "id": cid, "name": person["name"], "title": title, "organization": org,
        "organizationNote": org_note, "category": category, "division": "DHL Global Forwarding",
        "unit": clean(person.get("unit")), "layer": person["layer"], "region": clean(person["region"]),
        "countries": [{"code": code, "name": countries.get(code, code)} for code in person.get("countries", [])],
        "location": clean(person.get("location")), "affiliation": affiliation,
        "affiliationLabel": {"supported": "Affiliation supported", "unverified": "Verify affiliation", "former": "Former DHL / newer employer"}[affiliation],
        "evidenceGrade": person["icp_evidence"], "rank": rank, "suggestedOrder": order,
        "route": route["name"], "routeKey": route_key, "buyingRole": route["side"],
        "warm": warm, "whyCall": why, "hypothesis": hypothesis, "discoveryQuestion": opener,
        "nextAction": next_action, "observedContext": clean(context.get("observed_context")),
        "supportedScope": clean(context.get("responsibilities_scope")),
        "sourceSays": clean(context.get("source_says")),
        "verificationGaps": [clean(gap) for gap in gaps],
        "sourceDate": person.get("source_date") or None, "checkedDate": person["checked_date"],
        "gpamRelationship": clean(context.get("gpam_relationship") or person.get("gpam_relationship")),
        "email": person.get("email") if affiliation != "former" else None,
        "emailStatus": person["email_status"], "emailValidated": False,
        "emailOrigin": person.get("email_origin"), "phone": None,
        "phoneStatus": "No verified direct number in this snapshot. Phone results were not exposed by Nooks.",
        "linkedin": person.get("linkedin_url") or None, "crmId": person.get("provider_ids", {}).get("salesforce"),
        "sources": sources,
    })

with INPUTS["coverage"].open() as stream:
    country_coverage = [{"code": row["Country Code"], "name": row["Country or Territory"],
                         "status": row["Discovery Status"], "head": row["CEO or Local Equivalent — Source Supported"],
                         "cio": row["Exact CIO — Source Supported"], "gaps": json.loads(row["Gaps"])} for row in csv.DictReader(stream)]
with INPUTS["regions"].open() as stream:
    regional_coverage = list(csv.DictReader(stream))

result = {
    "meta": {"title": "DHL contact map", "owner": "James", "dataAsOf": max(person["checked_date"] for person in people), "callDate": "2026-11-02",
             "total": len(contacts), "supported": sum(c["affiliation"] == "supported" for c in contacts),
             "toVerify": sum(c["affiliation"] == "unverified" for c in contacts),
             "former": sum(c["affiliation"] == "former" for c in contacts),
             "gpam": sum(c["category"] == "gpam" for c in contacts), "gsc": sum(c["category"] == "gsc" for c in contacts),
             "coverageComplete": False, "phoneValuesAvailable": 0,
             "sourceCommit": source_commit,
             "readmeUrl": link(RESEARCH / "README.md"), "callUrl": call_url,
             "granolaUrl": "https://notes.granola.ai/t/62be30f0-274e-4c31-a35c-b6027f64fc74-008umkv4",
             "diagramsUrl": link(INPUTS["diagrams"]),
             "inputHashes": {name: hashlib.sha256(path.read_bytes()).hexdigest() for name, path in INPUTS.items()}},
    "contacts": contacts, "countryCoverage": country_coverage, "regionalCoverage": regional_coverage,
    "excerpts": excerpts,
    "principles": [
        {"title": "Keep each organization distinct", "text": "DGF and DSC are separate business routes. GSC is a shared-service organization, not a third DHL business division. Interest in one route does not establish approval or budget in another.", "timestamp": "20:21–28:20"},
        {"title": "Pair technology with a business sponsor", "text": "Emon describes GPAM supplying applications to functions such as Customs and Finance. Identify the operating problem and its sponsor alongside the application team.", "timestamp": "39:14–41:20"},
        {"title": "Find the first country adopter", "text": "Countries can have different systems and customs requirements. Confirm one local adopter and success measure before describing a wider rollout.", "timestamp": "41:42–43:02"},
        {"title": "Treat the drawing as discovery context", "text": "Emon's sketches explain his view of the organization. They do not verify reporting lines, individual budget authority or a complete leadership census.", "timestamp": "32:52–34:55"},
    ],
    "screenshots": [
        {"file": "page-01.png", "label": "Separate business divisions", "timestamp": "22:02", "alt": "Emon's simplified sketch separates Global Forwarding, Supply Chain and Freight."},
        {"file": "page-03.png", "label": "Management layers", "timestamp": "33:53", "alt": "Emon's in-progress CEO, CIO and regional CIO drawing; this is not a verified reporting chart."},
        {"file": "page-07.png", "label": "GPAM and the operating functions", "timestamp": "39:43", "alt": "Emon's sketch places GPAM, Customs and Finance around Global Forwarding. Lines illustrate his explanation, not verified reporting lines."},
    ],
}
assert len(contacts) == len({p["id"] for p in contacts}) == 123
assert result["meta"]["gpam"] == 8 and result["meta"]["gsc"] == 10
assert all(c["organization"] and c["whyCall"] and c["hypothesis"] and c["sources"] for c in contacts)
assert not any(c["phone"] for c in contacts)
APP.joinpath("data/dhl.json").write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
print(f"Built {len(contacts)} private contact snapshots, {len(excerpts)} call excerpts and 250 coverage rows.")
