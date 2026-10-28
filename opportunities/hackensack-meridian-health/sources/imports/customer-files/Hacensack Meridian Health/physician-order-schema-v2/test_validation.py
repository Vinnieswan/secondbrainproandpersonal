"""Synthetic contract tests only; fixtures are not clinical extraction output."""
import copy
import json
import unittest
from pathlib import Path

from jsonschema import Draft202012Validator

from validate_extraction import normalize_response, validate

ROOT = Path(__file__).resolve().parent
SCHEMA = json.loads((ROOT / "physician-order.schema.json").read_text())
POLICY = json.loads((ROOT / "coverage-policy.json").read_text())
CONTEXT = json.loads((ROOT / "example-request-context.json").read_text())


def source(page=104, document="protocol"):
    return dict(document_id=document, pdf_page=page, printed_page=None, section=None,
                table=None, footnote=None, supporting_text="Synthetic test evidence; not a clinical assertion.",
                evidence_type="source_summary")


def gap(item_id, path):
    return dict(id=item_id, field_path=path, issue_type="not_found", description="Synthetic unresolved fixture.",
                needed_from="protocol", sources=[], affected_output=path)


def incomplete_fixture():
    result = {key: [] for key, definition in SCHEMA["properties"].items() if definition.get("type") == "array"}
    result.update(profile_id=POLICY["profile_id"], draft_status="requires_human_review")
    result["study"] = {key: dict(value="Synthetic", sources=[source(1)]) for key in SCHEMA["properties"]["study"]["properties"]}
    result["study"]["protocol_number"]["value"] = "BG-C0979-101"
    result["study"]["protocol_version"]["value"] = "2.0"
    result["order_context"] = dict(**POLICY["target_order"], selection_supported=True, sources=[source(29)], notes=[])
    result["source_inventory"] = {}
    for doc in CONTEXT["documents"]:
        supplied = doc["availability"] == "supplied"
        result["source_inventory"][doc["document_id"]] = dict(
            status=doc["availability"], filename=doc["filename"],
            pages_reviewed=list(range(1, doc["page_count"] + 1)) if supplied else [],
            limitations=[] if supplied else ["Not supplied in test manifest."])
    result["coverage"] = {}
    for key in POLICY["topics"]:
        gid = "gap_" + key
        result["coverage"][key] = dict(status="unresolved", item_ids=[], gap_ids=[gid], explanation="Content not yet extracted.")
        result["unresolved_fields"].append(gap(gid, "coverage." + key))
    result["review_questions"] = {}
    for key in POLICY["required_review_questions"]:
        gid = "gap_question_" + key
        result["review_questions"][key] = dict(status="unresolved", resolution=None, sources=[], gap_ids=[gid])
        result["unresolved_fields"].append(gap(gid, "review_questions." + key))
    return result


def requirement(item_id, key):
    return dict(id=item_id, coverage_keys=[key], name="Synthetic requirement", order_text="Synthetic content.",
                modality="required", origin="protocol", relevance="selected_visit", population=None,
                conditions=[], timing=[], exceptions=[], sources=[source()], review_notes=[])


def mark_extracted(result, key, item_id):
    old = set(result["coverage"][key]["gap_ids"])
    result["unresolved_fields"] = [g for g in result["unresolved_fields"] if g["id"] not in old]
    result["coverage"][key] = dict(status="extracted", item_ids=[item_id], gap_ids=[], explanation=None)


def lab_fixture(key):
    result = incomplete_fixture()
    req = requirement("lab1", key)
    analytes = [dict(code=code, name=code, specimen=None, conditions=[], sources=[source()]) for code in POLICY["topics"][key]["analyte_codes"]]
    lab = dict(requirement=req, panel_or_test="Synthetic panel", analytes=analytes, specimen=None,
               local_order_label=None, mapping_status="source_name_usable", repeat_or_reuse_rule="Synthetic reuse rule.", result_requirement=None)
    result["laboratory_tests"] = [lab]
    mark_extracted(result, key, "lab1")
    return result


def timed_fixture():
    result = incomplete_fixture()
    key = "pk_2h"
    req = requirement("pk_req", "pk_collection")
    result["research_sample_requirements"] = [req]
    mark_extracted(result, "pk_collection", "pk_req")
    timing = dict(verbatim="2 hours (± 15 minutes) after EOI", anchor="infusion_end", relation="after",
                  offset=2, unit="hours", operator=None, window_before=0.25, window_after=0.25,
                  duration=None, recurrence=None, conditions=[], sources=[source(40)])
    event = dict(id="pk2", coverage_keys=[key], procedure="pk_sample", procedure_name="PK",
                 linked_requirement_ids=["pk_req"], visit="Cycle 1 Day 1", relevance="selected_visit", timing=timing,
                 collection_or_measurement_instructions=[], conditions=[], sources=[source(40)], review_notes=[])
    result["timed_procedure_events"] = [event]
    mark_extracted(result, key, "pk2")
    return result


def synthetic_complete_fixture():
    """Exercise the success branch; deliberately synthetic, not clinical evidence."""
    result = incomplete_fixture()
    context = copy.deepcopy(CONTEXT)
    for doc in context["documents"]:
        if doc["availability"] != "supplied":
            doc.update(availability="supplied", filename=doc["document_id"] + ".pdf", page_count=1)
            result["source_inventory"][doc["document_id"]] = dict(status="supplied", filename=doc["filename"], pages_reviewed=[1], limitations=[])
    drug = None
    for key, policy in POLICY["topics"].items():
        category = policy["category"]
        src = source((policy["source_pages"] or [1])[0], policy["source_document"])
        req = requirement("item_" + key, key)
        req.update(sources=[src], population="Synthetic subgroup", exceptions=["Synthetic exception."])
        condition = dict(description="Synthetic predicate.", depends_on=["synthetic_input"], sources=[src])
        timing = dict(verbatim="Synthetic timing.", anchor="infusion_end", relation="after", offset=0, unit="minutes", operator=None, window_before=None, window_after=None, duration=None, recurrence=None, conditions=[], sources=[src])
        if key == "infusion_c1d1":
            timing.update(anchor="infusion", relation="during", duration=90, operator=">=")
        elif key == "observation_c1d1":
            timing.update(duration=120, operator=">=")
        req.update(conditions=[condition], timing=[timing])
        if policy["source_document"] == "order_example":
            req["origin"] = "hospital_template"
        elif policy["source_document"] != "protocol":
            req["origin"] = "other_supplied_document"
        ids = [req["id"]]
        if category in ["clinical_assessments", "procedures_and_imaging"]:
            entry = dict(requirement=req, modality_or_method="Synthetic method", body_sites_or_parameters=[], alternatives=[], due_date_rule=None)
        elif category == "safety_and_adverse_event_rules":
            actions = []
            for action_type in {"qtc_repeat_hold": ["repeat_ecg", "hold_drug"], "qtc_persistent_response": ["discontinue_drug", "notify_medical_monitor", "evaluate_cause", "follow_up"], "qtc_confirmed_pk": ["collect_pk"]}.get(key, ["record_or_report"]):
                action = copy.deepcopy(req)
                action["id"] += "_" + action_type
                action["action_type"] = action_type
                ids.append(action["id"])
                actions.append(action)
            entry = dict(requirement=req, trigger_expression="Synthetic trigger.", actions=actions, reporting_period=None)
        elif category == "laboratory_tests":
            entry = dict(requirement=req, panel_or_test="Synthetic panel", analytes=[dict(code=c, name=c, specimen=None, conditions=[condition], sources=[src]) for c in policy["analyte_codes"]], specimen="serum" if key == "lab_pregnancy" else None, local_order_label=None, mapping_status="source_name_usable", repeat_or_reuse_rule="Synthetic reuse rule.", result_requirement="Synthetic result requirement.")
        elif category == "drug_administration":
            if drug is None:
                drug = dict(requirement=req, drug_name="BG-C0979", route="IV", cycle_length="21 days", dose_days=["Day 1"], dose_basis="AiBW", dose_options=[], assigned_dose_status="requires_cohort_or_patient_input", infusion_duration_rules=[], observation_rules=[], preparation_handling_rules=[])
                entry = drug
            else:
                field = "observation_rules" if key == "observation_c1d1" else "infusion_duration_rules" if key in ["infusion_c1d1", "later_cycle_monitoring"] else "preparation_handling_rules"
                drug[field].append(req)
                entry = None
        elif category == "dose_modification_and_safety_references":
            entry = dict(id=req["id"], coverage_keys=[key], topic=key, display_reference="Synthetic pointer.", sources=[src])
        elif category == "procedure_sequence_rules":
            entry = dict(id=req["id"], coverage_keys=[key], before_procedure="ECG", after_procedure="blood", condition=None, proximity_rule=None, sources=[src], review_notes=[])
        elif category == "timed_procedure_events":
            timing.update(anchor=policy["anchor"], relation=policy["relation"], **policy["expected_minutes"])
            entry = dict(id=req["id"], coverage_keys=[key], procedure=policy["procedure"], procedure_name=key, linked_requirement_ids=["item_" + policy["requirement_topic"]], visit=policy["visit"], relevance=policy["relevance"], timing=timing, collection_or_measurement_instructions=[], conditions=[], sources=[src], review_notes=[])
        else:
            entry = req
        if entry is not None:
            result[category].append(entry)
        mark_extracted(result, key, req["id"])
        result["coverage"][key]["item_ids"] = ids
    for key, question in result["review_questions"].items():
        old = set(question["gap_ids"])
        result["unresolved_fields"] = [g for g in result["unresolved_fields"] if g["id"] not in old]
        doc_id = "order_example" if key == "local_grid_intervals" else "study_team_clarification"
        question.update(status="resolved_from_supplied_evidence", resolution="Synthetic supplied clarification.", sources=[source(1, doc_id)], gap_ids=[])
    return result, context


class ValidationTests(unittest.TestCase):
    def audit(self, result, context=CONTEXT):
        return validate(result, SCHEMA, POLICY, context)

    def test_schema_is_valid(self):
        Draft202012Validator.check_schema(SCHEMA)

    def test_honest_missing_content_is_valid_but_blocks(self):
        report = self.audit(incomplete_fixture())
        self.assertTrue(report["schema_valid"])
        self.assertEqual(report["semantic_issues"], [])
        self.assertFalse(report["complete_for_draft_generation"])
        self.assertEqual(len(report["unresolved_topics"]), 77)

    def test_missing_topic_rejected(self):
        result = incomplete_fixture()
        del result["coverage"]["qtc_repeat_hold"]
        self.assertFalse(self.audit(result)["schema_valid"])

    def test_false_extracted_claim_without_records_rejected(self):
        result = incomplete_fixture()
        result["coverage"]["qtc_repeat_hold"] = dict(status="extracted", item_ids=[], gap_ids=[], explanation=None)
        self.assertFalse(self.audit(result)["schema_valid"])

    def test_coagulation_requires_pt_ptt_inr(self):
        result = lab_fixture("lab_coagulation")
        self.assertTrue(self.audit(result)["schema_valid"])
        self.assertEqual(self.audit(result)["semantic_issues"], [])
        result["laboratory_tests"][0]["analytes"] = []
        self.assertFalse(self.audit(result)["schema_valid"])

    def test_chemistry_cannot_omit_direct_bilirubin(self):
        result = lab_fixture("lab_chemistry")
        self.assertTrue(self.audit(result)["schema_valid"])
        result["laboratory_tests"][0]["analytes"] = [a for a in result["laboratory_tests"][0]["analytes"] if a["code"] != "direct_bilirubin"]
        self.assertFalse(self.audit(result)["schema_valid"])

    def test_analyte_evidence_required(self):
        result = lab_fixture("lab_chemistry")
        result["laboratory_tests"][0]["analytes"][0]["sources"] = []
        self.assertFalse(self.audit(result)["schema_valid"])

    def test_broken_coverage_link_rejected(self):
        result = lab_fixture("lab_chemistry")
        result["coverage"]["lab_chemistry"]["item_ids"] = ["missing"]
        self.assertIn("broken_item_link", [x["code"] for x in self.audit(result)["semantic_issues"]])

    def test_wrong_category_cannot_satisfy_lab(self):
        result = incomplete_fixture()
        result["administrative_requirements"] = [requirement("fake_lab", "lab_chemistry")]
        mark_extracted(result, "lab_chemistry", "fake_lab")
        self.assertIn("wrong_category", [x["code"] for x in self.audit(result)["semantic_issues"]])

    def test_missing_template_claim_disagrees_with_manifest(self):
        result = incomplete_fixture()
        result["source_inventory"]["order_example"] = dict(status="not_supplied", filename=None, pages_reviewed=[], limitations=["Missing"])
        self.assertIn("manifest_mismatch", [x["code"] for x in self.audit(result)["semantic_issues"]])

    def test_wrong_table_metadata_detected(self):
        result = incomplete_fixture()
        result["order_context"]["sources"][0].update(pdf_page=31, table="Table 3")
        self.assertIn("table_page_mismatch", [x["code"] for x in self.audit(result)["semantic_issues"]])

    def test_unknown_source_id_rejected(self):
        result = incomplete_fixture()
        result["order_context"]["sources"][0]["document_id"] = "invented"
        self.assertFalse(self.audit(result)["schema_valid"])

    def test_duplicate_ids_detected(self):
        result = lab_fixture("lab_coagulation")
        result["laboratory_tests"].append(copy.deepcopy(result["laboratory_tests"][0]))
        self.assertIn("duplicate_id", [x["code"] for x in self.audit(result)["semantic_issues"]])

    def test_real_timing_window_units(self):
        result = timed_fixture()
        self.assertEqual(self.audit(result)["semantic_issues"], [])
        # Regression: treating 15 minutes as 15 hours must fail even though both are numbers.
        result["timed_procedure_events"][0]["timing"]["window_before"] = 15
        self.assertIn("timing_value_mismatch", [x["code"] for x in self.audit(result)["semantic_issues"]])

    def test_start_end_swap_detected(self):
        result = timed_fixture()
        result["timed_procedure_events"][0]["timing"]["anchor"] = "infusion_start"
        self.assertIn("timing_anchor_mismatch", [x["code"] for x in self.audit(result)["semantic_issues"]])

    def test_broken_timing_requirement_link(self):
        result = timed_fixture()
        result["timed_procedure_events"][0]["linked_requirement_ids"] = ["nonexistent"]
        self.assertIn("broken_requirement_link", [x["code"] for x in self.audit(result)["semantic_issues"]])

    def test_blank_operator_is_not_unknown(self):
        result = timed_fixture()
        result["timed_procedure_events"][0]["timing"]["operator"] = ""
        self.assertFalse(self.audit(result)["schema_valid"])

    def test_no_unsupported_clinical_resolution(self):
        result = incomplete_fixture()
        key = "pk_vitals_sequence"
        old = set(result["review_questions"][key]["gap_ids"])
        result["unresolved_fields"] = [g for g in result["unresolved_fields"] if g["id"] not in old]
        result["review_questions"][key] = dict(status="resolved_from_supplied_evidence", resolution="Assumed sequence", sources=[source(103)], gap_ids=[])
        self.assertIn("unsupported_resolution", [x["code"] for x in self.audit(result)["semantic_issues"]])

    def test_citation_wrappers_and_sdk_list(self):
        self.assertEqual(normalize_response({"response_type": "v3_extract", "result": {"a": {"value": 2, "citations": []}}}), {"a": 2})
        self.assertEqual(normalize_response({"job_id": "test", "result": [{"a": 2}]}), {"a": 2})
        # Schema facts have value+sources, so they must not be mistaken for wrappers.
        fact = {"value": "BG-C0979", "sources": []}
        self.assertEqual(normalize_response(fact), fact)

    def test_profile_rejects_another_visit(self):
        result = incomplete_fixture()
        result["order_context"]["cycle"] = 2
        self.assertFalse(self.audit(result)["schema_valid"])

    def test_complete_contract_can_pass_but_is_never_clinical_approval(self):
        result, context = synthetic_complete_fixture()
        report = self.audit(result, context)
        self.assertEqual(report["schema_errors"], [])
        self.assertEqual(report["semantic_issues"], [])
        self.assertTrue(report["complete_for_draft_generation"])
        self.assertTrue(report["clinical_review_required"])

    def test_exact_quote_verified_against_actual_source(self):
        if not all(Path(d["source_path"]).is_file() for d in CONTEXT["documents"] if d["availability"] == "supplied"):
            self.skipTest("Original PDFs not available on this machine")
        result = incomplete_fixture()
        evidence = result["study"]["protocol_number"]["sources"][0]
        evidence.update(evidence_type="exact_quote", supporting_text="BG-C0979-101")
        self.assertEqual(validate(result, SCHEMA, POLICY, CONTEXT, True)["semantic_issues"], [])
        evidence["supporting_text"] = "INTENTIONALLY ABSENT QUOTE FOR VALIDATOR TEST"
        self.assertIn("quote_not_found", [i["code"] for i in validate(result, SCHEMA, POLICY, CONTEXT, True)["semantic_issues"]])

    def test_qtc_response_cannot_omit_hold_action(self):
        result, context = synthetic_complete_fixture()
        rule = next(r for r in result["safety_and_adverse_event_rules"] if "qtc_repeat_hold" in r["requirement"]["coverage_keys"])
        rule["actions"] = [a for a in rule["actions"] if a["action_type"] != "hold_drug"]
        self.assertFalse(self.audit(result, context)["schema_valid"])

    def test_measurement_cannot_link_unrelated_requirement(self):
        result = timed_fixture()
        result["timed_procedure_events"][0]["linked_requirement_ids"] = ["pk_req"]
        result["research_sample_requirements"][0]["coverage_keys"] = ["ada_collection"]
        self.assertIn("wrong_event_requirement", [i["code"] for i in self.audit(result)["semantic_issues"]])

    def test_observation_duration_not_confused_with_offset(self):
        result, context = synthetic_complete_fixture()
        observation = result["drug_administration"][0]["observation_rules"][0]
        observation["timing"][0]["duration"] = None
        observation["timing"][0]["offset"] = 120
        self.assertFalse(self.audit(result, context)["schema_valid"])


if __name__ == "__main__":
    unittest.main()
