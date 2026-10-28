"""Validate structure, topic coverage, references and visit-specific timing.

This gate does not establish clinical correctness or authorize an order.
Exit: 0 eligible review draft; 1 valid but incomplete; 2 invalid input/contract.
"""
import argparse
import json
import math
import re
import sys
import unicodedata
from collections import Counter
from pathlib import Path

from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parent


def unwrap(value):
    if isinstance(value, dict):
        if set(value) == {"value", "citations"}:
            return unwrap(value["value"])
        return {k: unwrap(v) for k, v in value.items()}
    if isinstance(value, list):
        return [unwrap(v) for v in value]
    return value


def normalize_response(value):
    if isinstance(value, dict) and "result" in value and ("response_type" in value or "job_id" in value):
        value = value["result"]
    value = unwrap(value)
    if isinstance(value, list) and len(value) == 1:
        return value[0]
    return value


def walk(value, path=()):
    yield path, value
    if isinstance(value, dict):
        for key, child in value.items():
            yield from walk(child, path + (key,))
    elif isinstance(value, list):
        for i, child in enumerate(value):
            yield from walk(child, path + (i,))


def pointer(path):
    return "/" + "/".join(str(p).replace("~", "~0").replace("/", "~1") for p in path)


def normalized_text(value):
    value = unicodedata.normalize("NFKC", value).replace("\u00ad", "")
    return re.sub(r"\s+", "", value).casefold()


def validate(data, schema, policy, context, verify_source_text=False):
    result = normalize_response(data)
    schema_errors = [dict(path=pointer(e.absolute_path), message=e.message)
                     for e in Draft202012Validator(schema).iter_errors(result)]
    issues = []

    def issue(path, code, message):
        issues.append(dict(path=path, code=code, message=message))

    # Avoid crashing or reporting misleading secondary errors on malformed input.
    if schema_errors:
        return dict(schema_valid=False, schema_errors=schema_errors, semantic_issues=[],
                    unresolved_topics=[], unresolved_review_questions=[], blocking_gap_ids=[],
                    complete_for_draft_generation=False, draft_generation_gate="blocked",
                    source_text_check="not_run", clinical_review_required=True)

    docs_list = context.get("documents", [])
    docs = {x["document_id"]: x for x in docs_list}
    if len(docs) != len(docs_list) or set(docs) != set(policy["source_ids"]):
        issue("/context/documents", "manifest_mismatch", "Caller manifest must contain each supported document ID exactly once.")
    if context.get("profile_id") != policy["profile_id"] or context.get("target_order") != policy["target_order"]:
        issue("/context", "context_mismatch", "Caller context does not match the version-locked profile.")
    if not result["order_context"]["selection_supported"]:
        issue("/order_context", "unsupported_selection", "Extractor did not establish support for the requested visit.")
    for doc_id, inventory in result["source_inventory"].items():
        actual = docs.get(doc_id, {})
        if inventory["status"] != actual.get("availability") or inventory["filename"] != actual.get("filename"):
            issue("/source_inventory/" + doc_id, "manifest_mismatch", "Extractor inventory disagrees with the caller's actual submitted-source manifest.")
        if inventory["status"] == "supplied":
            count = actual.get("page_count")
            if not isinstance(count, int) or isinstance(count, bool) or count < 1:
                issue("/context/documents/" + doc_id, "page_count_missing", "Supply an independently verified page count.")
            elif any(page > count for page in inventory["pages_reviewed"]):
                issue("/source_inventory/" + doc_id, "page_out_of_range", "Reviewed page exceeds caller-supplied page count.")

    all_nodes = list(walk(result))
    id_nodes = [(path, node) for path, node in all_nodes if isinstance(node, dict) and "id" in node]
    counts = Counter(node["id"] for _, node in id_nodes)
    for item_id, count in counts.items():
        if count > 1:
            issue("/", "duplicate_id", f"{item_id}: {count} occurrences; IDs must be globally unique, including gaps.")
    records = {node["id"]: (path, node) for path, node in id_nodes if "coverage_keys" in node}
    requirements = {node["id"] for _, node in id_nodes if "order_text" in node}
    gaps = {node["id"]: node for node in result["unresolved_fields"]}
    referenced_gaps = set()

    for key, entry in result["coverage"].items():
        expected = policy["topics"][key]
        for gap_id in entry["gap_ids"]:
            referenced_gaps.add(gap_id)
            if gap_id not in gaps:
                issue("/coverage/" + key, "broken_gap_link", f"Unknown gap {gap_id}.")
            elif entry["status"] == "source_conflict" and gaps[gap_id]["issue_type"] != "source_conflict":
                issue("/coverage/" + key, "conflict_not_recorded", "Source conflict must link a source_conflict issue.")
        for item_id in entry["item_ids"]:
            if item_id not in records:
                issue("/coverage/" + key, "broken_item_link", f"Unknown content record {item_id}.")
                continue
            path, record = records[item_id]
            if path[0] != expected["category"]:
                issue("/coverage/" + key, "wrong_category", f"{item_id} is in {path[0]}, expected {expected['category']}.")
            if key not in record["coverage_keys"]:
                issue("/coverage/" + key, "missing_backlink", f"{item_id} does not claim this coverage topic.")
            if not any(s["document_id"] == expected["source_document"] for s in record["sources"]):
                issue(pointer(path), "wrong_evidence_origin", f"{key} requires evidence from {expected['source_document']}.")
            if expected["category"] == "timed_procedure_events":
                timing = record.get("timing", {})
                if record.get("procedure") != expected["procedure"] or record.get("relevance") != expected["relevance"]:
                    issue(pointer(path), "wrong_timed_event", "Procedure or current/future-visit relevance disagrees with the coverage topic.")
                if record.get("visit") != expected["visit"]:
                    issue(pointer(path), "wrong_event_visit", f"Expected {expected['visit']}.")
                linked_records = [records[item][1] for item in record.get("linked_requirement_ids", []) if item in records]
                if not linked_records or any(expected["requirement_topic"] not in item["coverage_keys"] for item in linked_records):
                    issue(pointer(path), "wrong_event_requirement", f"Event must link requirements covering {expected['requirement_topic']}, not unrelated IDs.")
                if timing.get("duration") is not None:
                    issue(pointer(path), "point_event_duration", "Sample/measurement events use offsets/windows, not an infusion-duration field.")
                if timing.get("anchor") != expected["anchor"] or timing.get("relation") != expected["relation"]:
                    issue(pointer(path), "timing_anchor_mismatch", "Timing must preserve the reviewed protocol anchor/relation. Record any proposed reinterpretation in review_questions instead.")
                factor = {"minutes": 1, "hours": 60, "days": 1440}.get(timing.get("unit"))
                for field, target in expected["expected_minutes"].items():
                    value = timing.get(field)
                    valid = value is None if target is None else value is not None and factor is not None and math.isclose(value * factor, target, abs_tol=1e-8)
                    if not valid:
                        issue(pointer(path + ("timing", field)), "timing_value_mismatch", f"Expected {target} minutes (null = not specified by source); do not invent a window.")
        if entry["status"] == "extracted" and not entry["item_ids"]:
            issue("/coverage/" + key, "empty_coverage", "Extracted coverage needs linked records.")

    for item_id, (path, record) in records.items():
        for key in record["coverage_keys"]:
            if item_id not in result["coverage"][key]["item_ids"]:
                issue(pointer(path), "untracked_record", f"Record claims {key} but coverage does not link back to it.")
        for linked in record.get("linked_requirement_ids", []):
            if linked not in requirements:
                issue(pointer(path), "broken_requirement_link", f"{linked} is not an existing requirement ID.")
        if path[0] == "template_or_local_requirements" and record.get("origin") not in ["hospital_template", "multiple_supplied_sources"]:
            issue(pointer(path), "local_as_protocol", "Local-template content must retain its hospital-template origin.")
        if "order_text" in record and (record.get("population") or "").strip().casefold() == "all patients":
            conditional_keys = {"tumor_non_crpc", "tumor_crpc", "bone_crpc", "bone_non_crpc", "brain_imaging", "lab_psa", "lab_pregnancy", "lab_hbv_followup", "lab_hcv_followup"}
            if set(record["coverage_keys"]) & conditional_keys:
                issue(pointer(path), "overbroad_population", "Conditional population cannot be 'All patients' for this topic.")
        for key, expected_duration in [("infusion_c1d1", 90), ("observation_c1d1", 120)]:
            if key in record["coverage_keys"]:
                durations = [t for t in record.get("timing", []) if t.get("duration") is not None]
                if not any(t["duration"] * {"minutes": 1, "hours": 60}.get(t["unit"], 0) == expected_duration for t in durations):
                    issue(pointer(path), "duration_mismatch", f"{key} requires the reviewed {expected_duration}-minute minimum duration.")

    for i, lab in enumerate(result["laboratory_tests"]):
        codes = [a["code"] for a in lab["analytes"]]
        if len(set(codes)) != len(codes):
            issue(f"/laboratory_tests/{i}/analytes", "duplicate_analyte", "Duplicate analyte codes.")
        if lab["mapping_status"] in ["local_mapping_needed", "unresolved"]:
            issue(f"/laboratory_tests/{i}/mapping_status", "local_mapping_unresolved", "Resolve the hospital label/panel mapping, or retain a blocked draft.")
        if lab["mapping_status"] == "local_mapping_supported":
            if docs.get("local_mapping", {}).get("availability") != "supplied" or not lab["local_order_label"]:
                issue(f"/laboratory_tests/{i}", "unsupported_local_mapping", "An explicit mapping document and populated local label are required; the template label alone does not establish panel equivalence.")
        if "lab_pregnancy" in lab["requirement"]["coverage_keys"] and set(codes) != {"serum_hcg"}:
            issue(f"/laboratory_tests/{i}/analytes", "mixed_visit_pregnancy_tests", "Keep this profile's first-dose serum test separate from later-cycle tests.")

    for key, question in result["review_questions"].items():
        for gap_id in question["gap_ids"]:
            referenced_gaps.add(gap_id)
            if gap_id not in gaps:
                issue("/review_questions/" + key, "broken_gap_link", f"Unknown gap {gap_id}.")
        if question["status"] == "resolved_from_supplied_evidence":
            needed = "order_example" if key == "local_grid_intervals" else "study_team_clarification"
            if not any(s["document_id"] == needed for s in question["sources"]):
                issue("/review_questions/" + key, "unsupported_resolution", f"This known interpretation question requires supplied {needed} evidence; do not resolve by model assumption.")
    for gap_id in gaps:
        if gap_id not in referenced_gaps:
            issue("/unresolved_fields/" + gap_id, "unlinked_gap", "Link this issue to affected coverage or review_questions so a renderer cannot miss it.")

    pdf_readers = {}
    if verify_source_text:
        try:
            from pypdf import PdfReader
            for doc_id, doc in docs.items():
                if doc.get("availability") == "supplied":
                    source_path = doc.get("source_path")
                    if not source_path or not Path(source_path).is_file():
                        issue("/context/documents/" + doc_id, "source_file_missing", "Source-text verification requires the actual local PDF.")
                        continue
                    reader = PdfReader(source_path)
                    pdf_readers[doc_id] = reader
                    if len(reader.pages) != doc.get("page_count"):
                        issue("/context/documents/" + doc_id, "page_count_mismatch", "Actual PDF page count disagrees with manifest.")
        except (ImportError, OSError, ValueError) as exc:
            issue("/context", "source_verification_failed", str(exc))
    page_text = {}
    for path, source in all_nodes:
        if not isinstance(source, dict) or "document_id" not in source:
            continue
        doc_id, page = source["document_id"], source["pdf_page"]
        doc = docs.get(doc_id, {})
        if doc.get("availability") != "supplied":
            issue(pointer(path), "unavailable_source", f"Cites unavailable source {doc_id}.")
        count = doc.get("page_count")
        if isinstance(count, int) and page > count:
            issue(pointer(path), "page_out_of_range", f"Page {page} exceeds {count} pages.")
        if page not in result["source_inventory"][doc_id]["pages_reviewed"]:
            issue(pointer(path), "unreviewed_page", "Citation page is not in pages_reviewed.")
        if doc_id == "protocol" and source.get("table"):
            table = re.search(r"\bTable\s+(\d+)\b", source["table"], re.I)
            expected = policy["reviewed_page_tables"].get(str(page))
            if table and expected is not None and int(table.group(1)) != expected:
                issue(pointer(path), "table_page_mismatch", f"This reviewed page contains Table {expected}/its footnotes, not {table.group(1)}.")
        if verify_source_text and source["evidence_type"] == "exact_quote" and doc_id in pdf_readers:
            reader = pdf_readers[doc_id]
            if 1 <= page <= len(reader.pages):
                cache_key = (doc_id, page)
                if cache_key not in page_text:
                    page_text[cache_key] = normalized_text(reader.pages[page - 1].extract_text() or "")
                if normalized_text(source["supporting_text"]) not in page_text[cache_key]:
                    issue(pointer(path), "quote_not_found", "Exact quote not found on cited page. Verify visually; PDF reading order can affect this check.")

    unresolved = [key for key, entry in result["coverage"].items() if entry["status"] != "extracted"]
    unresolved_questions = [key for key, q in result["review_questions"].items() if q["status"] == "unresolved"]
    complete = not issues and not unresolved and not unresolved_questions and not gaps
    return dict(schema_valid=True, schema_errors=[], semantic_issues=issues,
                coverage_topic_count=len(policy["topics"]), extracted_topic_count=len(policy["topics"]) - len(unresolved),
                unresolved_topics=unresolved, unresolved_review_questions=unresolved_questions,
                blocking_gap_ids=sorted(gaps), complete_for_draft_generation=complete,
                draft_generation_gate="eligible_for_review_draft" if complete else "blocked",
                source_text_check="performed_for_exact_quotes" if verify_source_text else "not_run",
                clinical_review_required=True,
                limitation="Coverage links and quote matches cannot prove semantic correctness, detect every missing requirement, or authorize clinical use.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("--context", type=Path, required=True, help="Independently prepared manifest matching the actual extraction inputs.")
    parser.add_argument("--report", type=Path)
    parser.add_argument("--verify-source-text", action="store_true")
    args = parser.parse_args()
    try:
        schema = json.loads((ROOT / "physician-order.schema.json").read_text())
        policy = json.loads((ROOT / "coverage-policy.json").read_text())
        Draft202012Validator.check_schema(schema)
        report = validate(json.loads(args.input.read_text()), schema, policy, json.loads(args.context.read_text()), args.verify_source_text)
    except Exception as exc:
        print(f"Validation could not finish: {exc}", file=sys.stderr)
        return 2
    if args.report:
        args.report.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n")
    summary = {key: value for key, value in report.items() if key not in ["schema_errors", "semantic_issues", "unresolved_topics", "blocking_gap_ids"]}
    summary["schema_error_count"] = len(report["schema_errors"])
    summary["semantic_issue_count"] = len(report["semantic_issues"])
    summary["unresolved_topic_count"] = len(report["unresolved_topics"])
    print(json.dumps(summary, indent=2))
    for error in (report["schema_errors"] + report["semantic_issues"])[:12]:
        print(f"{error['path']}: {error['message']}")
    if not report["schema_valid"]:
        return 2
    return 0 if report["complete_for_draft_generation"] else 1


if __name__ == "__main__":
    sys.exit(main())
