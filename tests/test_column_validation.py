
import unittest
import pandas as pd

from src.column_validation import validate_column


class TestColumnValidation(unittest.TestCase):

    def check(self, values, column, validation_type, required="no"):
        df = pd.DataFrame({column: values})

        rule = {
            "column_name": column,
            "validation_type": validation_type,
            "required": required
        }

        return validate_column(df, rule)

    def test_required_column_with_blank_value(self):
        result = self.check(
            ["1001", ""], "TXN_NO", "not_empty", "yes"
        )
        self.assertEqual(result["status"], "FAIL")
        self.assertEqual(result["reason"], "Required values are blank")

    def test_missing_column(self):
        result = validate_column(
            pd.DataFrame({"OTHER": ["1001"]}),
            {
                "column_name": "TXN_NO",
                "validation_type": "not_empty",
                "required": "yes"
            }
        )
        self.assertEqual(result["status"], "FAIL")
        self.assertEqual(result["reason"], "Column missing from input file")

    def test_valid_numeric_values(self):
        result = self.check(
            ["100", "250", "0"], "QTY", "numeric"
        )
        self.assertEqual(result["status"], "PASS")
        self.assertEqual(result["invalid_values"], 0)

    def test_invalid_numeric_value(self):
        result = self.check(
            ["100", "abc", "250"], "QTY", "numeric"
        )
        self.assertEqual(result["status"], "FAIL")
        self.assertEqual(result["invalid_values"], 1)

    def test_valid_dates(self):
        result = self.check(
            ["15/04/2026", "2026-05-20"], "TXN_DATE", "date"
        )
        self.assertEqual(result["status"], "PASS")

    def test_invalid_date(self):
        result = self.check(
            ["15/04/2026", "invalid-date"], "TXN_DATE", "date"
        )
        self.assertEqual(result["status"], "FAIL")
        self.assertEqual(result["invalid_values"], 1)

    def test_valid_moisture_values(self):
        result = self.check(
            ["12", "15%", "High"], "MOISTURE", "moisture"
        )
        self.assertEqual(result["status"], "PASS")

    def test_invalid_moisture_value(self):
        result = self.check(
            ["12", "invalid"], "MOISTURE", "moisture"
        )
        self.assertEqual(result["status"], "FAIL")
        self.assertEqual(result["invalid_values"], 1)

    def test_valid_deduction_percentage_and_zero(self):
        result = self.check(
            ["1%", "2.5%", "0", ""],
            "DEDUCTION_KG",
            "deduction"
        )
        self.assertEqual(result["status"], "PASS")
        self.assertEqual(result["blank_values"], 1)

    def test_positive_numeric_deduction_requires_review(self):
        result = self.check(
            ["1%", "10", "0"],
            "DEDUCTION_KG",
            "deduction"
        )
        self.assertEqual(result["status"], "REVIEW")
        self.assertIn("unconfirmed units", result["reason"])

    def test_invalid_deduction_value(self):
        result = self.check(
            ["1%", "10", "abc", "-5", "105%"],
            "DEDUCTION_KG",
            "deduction"
        )
        self.assertEqual(result["status"], "FAIL")
        self.assertGreaterEqual(result["invalid_values"], 1)

    def test_unfamiliar_unit_is_flagged_for_review(self):
        result = self.check(
            ["Kg", "Unknown"], "UNIT", "category"
        )
        self.assertEqual(result["status"], "REVIEW")
        self.assertEqual(result["invalid_values"], 0)
        self.assertIn("business review", result["reason"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
