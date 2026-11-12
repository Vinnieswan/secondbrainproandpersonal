"""Financial examples and failure paths; no extraction accuracy claim."""
import copy
import unittest
from customs_rules import assess, amount, source_checks, packet_checks


def example(value="10000", code="61091012", currency="NZD", mode="sea"):
    return {"shipment_id": "TEST", "facts": {"destination_country": "New Zealand", "document_number": "TEST-1", "country_of_origin": "USA", "currency": currency}, "assessment": {
        "entry_date": "2026-11-12", "ordinary_commercial_goods": True,
        "valuation_reviewed": True, "consignment_aggregation_reviewed": True,
        "customs_value_total": value, "cif_or_freight_included": False,
        "international_freight_nzd": "1000", "international_insurance_nzd": "0", "transport_mode": mode,
        "lines": [{"source_line_reference": "items[0]", "customs_value": value, "nz_tariff_code": code,
                   "classification_reviewed": True, "preference_decision": "normal_rate_no_preference_claim"}]}}


class CustomsRulesTests(unittest.TestCase):
    def test_linked_quantity_mismatch_is_detected(self):
        source = {"shipment_reference": "SHIP-1", "total_units": 500, "total_unit_label": "PCS"}
        docs = [{"document_type": "packing_list", "shipment_reference": "SHIP-1", "total_units": 480, "total_unit_label": "PCS"}, {"document_type": "bill_of_lading", "shipment_reference": "SHIP-1"}]
        self.assertEqual(packet_checks(source, docs), ["Invoice and linked packing-list quantities disagree."])

    def test_unrelated_documents_not_reconciled(self):
        source = {"shipment_reference": "SHIP-1", "total_units": 500, "total_unit_label": "PCS"}
        docs = [{"document_type": "packing_list", "shipment_reference": "OTHER", "total_units": 480, "total_unit_label": "PCS"}]
        self.assertTrue(any("linkage" in text for text in packet_checks(source, docs)))
        self.assertFalse(any("quantities disagree" in text for text in packet_checks(source, docs)))

    def test_sets_not_compared_as_pieces(self):
        source = {"shipment_reference": "SHIP-1", "total_units": 1000, "total_unit_label": "SET"}
        docs = [{"document_type": "packing_list", "shipment_reference": "SHIP-1", "total_units": 2000, "total_unit_label": "PCS"}]
        self.assertTrue(any("units differ" in text for text in packet_checks(source, docs)))
    def test_three_normal_rates_and_gst_bases(self):
        for code, duty, gst, total in [("61091012", "1000.00", "1800.00", "2936.21"), ("69120001", "500.00", "1725.00", "2361.21"), ("84713000", "0.00", "1650.00", "1786.21")]:
            with self.subTest(code=code):
                out = assess(example(code=code))
                self.assertEqual((out["duty"], out["import_gst"], out["statutory_total"]), (duty, gst, total))
                self.assertFalse(out["customs_submission_enabled"])

    def test_mixed_shipment_levy_once(self):
        inp = example(value="20000")
        inp["assessment"]["lines"] = [
            {"customs_value": "5000", "nz_tariff_code": "61091012", "preference_decision": "normal_rate_no_preference_claim"},
            {"customs_value": "5000", "nz_tariff_code": "69120001", "preference_decision": "normal_rate_no_preference_claim"},
            {"customs_value": "10000", "nz_tariff_code": "84713000", "preference_decision": "normal_rate_no_preference_claim"}]
        out = assess(inp)
        self.assertEqual(out["statutory_total"], "4148.71")
        self.assertEqual(out["levies_including_gst"], "136.21")

    def test_usd_rate_direction(self):
        out = assess(example(value="5500", currency="USD"))
        self.assertEqual(out["customs_value_nzd"], "10000.00")
        self.assertEqual(out["statutory_total"], "2936.21")

    def test_unknown_freight_is_not_zero(self):
        inp = example()
        del inp["assessment"]["international_freight_nzd"]
        out = assess(inp)
        self.assertIsNone(out["import_gst"])
        self.assertIsNone(out["statutory_total"])

    def test_threshold_and_low_value_levy(self):
        low, high = assess(example(value="1000")), assess(example(value="1000.01"))
        self.assertEqual(low["import_gst"], "0.00")
        self.assertEqual(low["levies_including_gst"], "2.40")
        self.assertNotEqual(high["import_gst"], "0.00")
        self.assertEqual(high["levies_including_gst"], "136.21")
        self.assertEqual(low["levy_payer"], "usually_freight_forwarder")

    def test_foreign_destination_never_charged_nz_taxes(self):
        inp = example()
        inp["facts"]["destination_country"] = "China"
        inp["assessment"]["destination_country"] = "NZ"
        out = assess(inp)
        self.assertEqual(out["status"], "not_a_new_zealand_import")
        self.assertIsNone(out["duty"])

    def test_explicit_scenario_preserves_original_route(self):
        inp = example()
        inp["facts"]["destination_country"] = "China"
        inp["assessment"].update(scenario=True, destination_country="NZ", assumptions=["What-if destination only"])
        out = assess(inp)
        self.assertEqual(out["original_destination_country"], "China")
        self.assertEqual(out["record_kind"], "nz_what_if_scenario")
        self.assertEqual(out["statutory_total"], "2936.21")

    def test_preference_requires_documented_decision(self):
        inp = example()
        line = inp["assessment"]["lines"][0]
        line.update(preference_decision="broker_approved", broker_approved_rate="0", origin_country="China")
        self.assertIsNone(assess(inp)["statutory_total"])
        line.update(origin_evidence_ref="TEST-ORIGIN", tariff_decision_ref="TEST-BROKER-DECISION")
        self.assertEqual(assess(inp)["duty"], "0.00")

    def test_unknown_classification_cannot_default_to_zero(self):
        inp = example(code="99999999")
        self.assertIsNone(assess(inp)["statutory_total"])

    def test_partial_line_coverage_cannot_produce_full_total(self):
        inp = example()
        inp["assessment"]["lines"][0]["customs_value"] = "5000"
        self.assertIsNone(assess(inp)["statutory_total"])

    def test_cif_double_count_prevented(self):
        inp = example()
        inp["assessment"]["cif_or_freight_included"] = True
        self.assertIsNone(assess(inp)["statutory_total"])

    def test_future_and_missing_dates_block(self):
        inp = example()
        inp["assessment"]["entry_date"] = "2026-11-23"
        self.assertIsNone(assess(inp)["statutory_total"])
        inp["assessment"]["entry_date"] = None
        self.assertIsNone(assess(inp)["statutory_total"])

    def test_fees_need_evidence_and_tax_treatment(self):
        inp = example()
        inp["assessment"]["additional_fees"] = [{"name": "Brokerage", "amount_nzd_ex_gst": "100", "gst_rate": "0.15", "evidence_ref": "TEST-QUOTE"}]
        out = assess(inp)
        self.assertEqual(out["known_charges_total"], "3051.21")
        inp["assessment"]["additional_fees"][0].pop("evidence_ref")
        self.assertIsNone(assess(inp)["known_charges_total"])

    def test_air_and_sea_use_separate_levy_rates(self):
        out = assess(example(mode="air"))
        self.assertEqual(out["customs_levy_ex_gst"], "7.24")
        self.assertEqual(out["mpi_levy_ex_gst"], "44.57")
        self.assertNotEqual(out["levies_including_gst"], "136.21")

    def test_nan_negative_and_boolean_money_rejected(self):
        for val in [True, "NaN", "Infinity", "-1", None]:
            self.assertIsNone(amount(val))

    def test_summary_components_not_counted_twice(self):
        f = {"document_number": "T", "country_of_origin": "India", "invoice_total": "9250", "items": [{"quantity": "1000", "unit_price": "9.25", "line_amount": "9250"}], "supporting_lines": [{"line_amount": "5250"}, {"line_amount": "4000"}]}
        self.assertEqual(source_checks(f), [])

    def test_pending_status_and_arithmetic_raise_review(self):
        f = {"document_number": "T", "country_of_origin": "USA", "document_status": "Pending Approval OPEN", "invoice_total": "100", "items": [{"quantity": "10", "unit_price": "10", "line_amount": "99"}]}
        self.assertEqual(len(source_checks(f)), 3)


if __name__ == "__main__":
    unittest.main()
