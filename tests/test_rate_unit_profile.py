import unittest

from src.rate_unit_profile import classify_rate


class TestRateClassification(unittest.TestCase):
    def test_unconfirmed_unit_is_not_classified(self):
        self.assertEqual(
            classify_rate(2500, "Kg", {"Kg": None, "Qtl": None}),
            "Not classified: unit threshold unconfirmed",
        )

    def test_thresholds_are_specific_to_each_unit(self):
        thresholds = {"Kg": 30, "Qtl": 3000}
        self.assertEqual(classify_rate(2500, "Kg", thresholds), "At or above threshold")
        self.assertEqual(classify_rate(2500, "Qtl", thresholds), "Below threshold")

    def test_missing_value_remains_invalid(self):
        self.assertEqual(classify_rate(float("nan"), "Kg", {"Kg": 30}), "Blank or invalid")


if __name__ == "__main__":
    unittest.main()
