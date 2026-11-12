"""Independent Decimal expectations for the six newly verified tariff codes."""
import unittest
from customs_rules import assess
from test_customs_rules import example

class ExpandedTariffTests(unittest.TestCase):
    def check_rate(self, code, duty, gst, total):
        out = assess(example(code=code))
        self.assertEqual((out["duty"], out["import_gst"], out["statutory_total"]), (duty, gst, total))
        self.assertFalse(out["customs_submission_enabled"])
    def test_in_shell_pistachios(self): self.check_rate("08025100", "0.00", "1650.00", "1786.21")
    def test_shelled_pistachios(self): self.check_rate("08025200", "0.00", "1650.00", "1786.21")
    def test_skin_care(self): self.check_rate("33049900", "500.00", "1725.00", "2361.21")
    def test_skin_washing_preparation(self): self.check_rate("34013000", "500.00", "1725.00", "2361.21")
    def test_sunglasses(self): self.check_rate("90041000", "0.00", "1650.00", "1786.21")
    def test_goggles(self): self.check_rate("90049001", "500.00", "1725.00", "2361.21")
    def test_foreign_printed_or_unsupported_code_not_accepted(self):
        self.assertIsNone(assess(example(code="9004100000"))["statutory_total"])
        self.assertIsNone(assess(example(code="44079999"))["statutory_total"])

if __name__ == "__main__":
    unittest.main()
