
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

    def test_quintal_conversion_overflow(self):
        with self.assertRaisesRegex(
            ValueError, "Converted quantity must be finite"
        ):
            convert_quantity_to_kg(1e308, "Qtl")

    def test_man_conversion_overflow(self):
        with self.assertRaisesRegex(
            ValueError, "Converted quantity must be finite"
        ):
            convert_quantity_to_kg(1e308, "Man")

    def test_large_finite_quantity(self):
        self.assertEqual(
            convert_quantity_to_kg(1e308, "Kg"),
            1e308
        )
    def test_comma_formatted_quantity(self):
        self.assertEqual(
            convert_quantity_to_kg("1,000", "Kg"),
            1000
        )

    def test_comma_formatted_decimal(self):
        self.assertEqual(
            convert_quantity_to_kg("1,250.50", "Man"),
            25010
        )

    def test_western_number_grouping(self):
        self.assertEqual(
            convert_quantity_to_kg("1,000,000", "Kg"),
            1000000
        )

    def test_indian_number_grouping(self):
        self.assertEqual(
            convert_quantity_to_kg("1,00,000", "Kg"),
            100000
        )

    def test_indian_grouping_with_decimal(self):
        self.assertEqual(
            convert_quantity_to_kg("12,34,567.50", "Kg"),
            1234567.50
        )

    def test_comma_formatted_quintal(self):
        self.assertEqual(
            convert_quantity_to_kg("1,000", "Qtl"),
            100000
        )

    def test_comma_quantity_with_whitespace(self):
        self.assertEqual(
            convert_quantity_to_kg(" 1,000 ", "Kg"),
            1000
        )

    def test_malformed_comma_grouping(self):
        with self.assertRaisesRegex(
            ValueError, "Invalid comma-formatted quantity"
        ):
            convert_quantity_to_kg("1,2,3", "Kg")

    def test_repeated_commas(self):
        with self.assertRaisesRegex(
            ValueError, "Invalid comma-formatted quantity"
        ):
            convert_quantity_to_kg("1,,000", "Kg")

    def test_invalid_comma_group_size(self):
        with self.assertRaisesRegex(
            ValueError, "Invalid comma-formatted quantity"
        ):
            convert_quantity_to_kg("100,00", "Kg")

    def test_negative_comma_quantity(self):
        with self.assertRaisesRegex(
            ValueError, "Quantity must be positive"
        ):
            convert_quantity_to_kg("-1,000", "Kg")

    def test_comma_in_decimal_part(self):
        with self.assertRaisesRegex(
            ValueError, "Invalid comma-formatted quantity"
        ):
            convert_quantity_to_kg("1,000.5,0", "Kg")

if __name__ == "__main__":
    unittest.main()
