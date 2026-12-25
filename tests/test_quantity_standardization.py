
"""
HarvestIQ Phase 1
Automated Quantity Standardization Tests

All test cases use synthetic data.
"""

import unittest

from src.quantity_standardization import convert_quantity_to_kg


class TestQuantityStandardization(unittest.TestCase):

    def test_kg_conversion(self):
        self.assertEqual(
            convert_quantity_to_kg(100, "Kg"), 100
        )

    def test_man_conversion(self):
        self.assertEqual(
            convert_quantity_to_kg(5, "Man"), 100
        )

    def test_quintal_conversion(self):
        self.assertEqual(
            convert_quantity_to_kg(2, "Qtl"), 200
        )

    def test_decimal_quantity(self):
        self.assertEqual(
            convert_quantity_to_kg(2.5, "Man"), 50
        )

    def test_unit_case_and_spaces(self):
        self.assertEqual(
            convert_quantity_to_kg(5, " MAN "), 100
        )

    def test_numeric_string(self):
        self.assertEqual(
            convert_quantity_to_kg("5", "Man"), 100
        )

    def test_invalid_unit(self):
        with self.assertRaises(ValueError):
            convert_quantity_to_kg(10, "Unknown")

    def test_missing_quantity(self):
        with self.assertRaises(ValueError):
            convert_quantity_to_kg(None, "Kg")

    def test_missing_unit(self):
        with self.assertRaises(ValueError):
            convert_quantity_to_kg(10, None)

    def test_non_numeric_quantity(self):
        with self.assertRaises(ValueError):
            convert_quantity_to_kg("invalid", "Kg")

    def test_negative_quantity(self):
        with self.assertRaises(ValueError):
            convert_quantity_to_kg(-10, "Kg")

    def test_zero_quantity(self):
        with self.assertRaises(ValueError):
            convert_quantity_to_kg(0, "Kg")

    def test_nan_quantity(self):
        with self.assertRaises(ValueError):
            convert_quantity_to_kg(float("nan"), "Kg")

    def test_infinite_quantity(self):
        with self.assertRaises(ValueError):
            convert_quantity_to_kg(float("inf"), "Kg")


if __name__ == "__main__":
    unittest.main()
