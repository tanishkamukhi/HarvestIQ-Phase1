
import unittest
import pandas as pd

from src.data_type_validation import (
    parse_mixed_dates,
    classify_deduction_values
)


class TestMixedDateParsing(unittest.TestCase):

    def test_valid_mixed_date_formats(self):
        values = pd.Series([
            "25/12/2026",
            "2026-12-24",
            "15-11-2026"
        ])

        blank_mask, parsed = parse_mixed_dates(values)

        self.assertEqual(int(blank_mask.sum()), 0)
        self.assertEqual(len(parsed), 3)
        self.assertEqual(int(parsed.isna().sum()), 0)

    def test_blank_and_missing_dates(self):
        values = pd.Series([
            "25/12/2026",
            "",
            None
        ])

        blank_mask, parsed = parse_mixed_dates(values)

        self.assertEqual(int(blank_mask.sum()), 2)
        self.assertEqual(len(parsed), 1)
        self.assertEqual(int(parsed.isna().sum()), 0)

    def test_invalid_date(self):
        values = pd.Series([
            "invalid-date"
        ])

        blank_mask, parsed = parse_mixed_dates(values)

        self.assertEqual(int(blank_mask.sum()), 0)
        self.assertEqual(int(parsed.isna().sum()), 1)


class TestDeductionClassification(unittest.TestCase):

    def test_valid_percentages(self):
        values = pd.Series([
            "0%",
            "50%",
            "100%"
        ])

        result = classify_deduction_values(values)

        self.assertEqual(result["percentage_values"], 3)
        self.assertEqual(result["invalid_values"], 0)

    def test_invalid_percentages(self):
        values = pd.Series([
            "120%",
            "-5%"
        ])

        result = classify_deduction_values(values)

        self.assertEqual(result["percentage_values"], 0)
        self.assertEqual(result["invalid_values"], 2)

    def test_numeric_deduction_values(self):
        values = pd.Series([
            "0",
            "25",
            "1,200",
            "-10"
        ])

        result = classify_deduction_values(values)

        self.assertEqual(result["zero_deduction"], 1)
        self.assertEqual(result["numeric_unit_unconfirmed"], 2)
        self.assertEqual(result["invalid_values"], 1)

    def test_missing_and_invalid_values(self):
        values = pd.Series([
            "",
            None,
            "abc"
        ])

        result = classify_deduction_values(values)

        self.assertEqual(result["missing_values"], 2)
        self.assertEqual(result["invalid_values"], 1)


if __name__ == "__main__":
    unittest.main()
