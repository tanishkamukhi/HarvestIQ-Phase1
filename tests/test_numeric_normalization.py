import unittest

import pandas as pd

from src.numeric_normalization import normalize_numeric


class TestNumericNormalization(unittest.TestCase):
    def test_accepts_valid_grouping_and_signs(self):
        values = pd.Series(["1,234.50", "-12", "+2,000", ".5"])
        actual = normalize_numeric(values).tolist()
        self.assertEqual(actual, [1234.5, -12.0, 2000.0, 0.5])

    def test_rejects_malformed_commas(self):
        values = pd.Series(["12,34", "1,,000", "1,23,456", "1,234,", "abc"])
        actual = normalize_numeric(values)
        self.assertEqual(int(actual.isna().sum()), 5)

    def test_blank_is_missing(self):
        values = pd.Series(["", None, "  "])
        self.assertEqual(int(normalize_numeric(values).isna().sum()), 3)


if __name__ == "__main__":
    unittest.main()
