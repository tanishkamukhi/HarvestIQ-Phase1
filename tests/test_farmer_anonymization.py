
"""
HarvestIQ Phase 1
Automated Farmer Pseudonymization Tests

All identifiers are fictional.
"""

import unittest

from src.farmer_anonymization import (
    generate_farmer_codes,
    anonymize_farmer,
)


class TestFarmerAnonymization(unittest.TestCase):

    def test_unique_farmer_codes(self):
        mapping = generate_farmer_codes(
            ["TEST_A", "TEST_B", "TEST_C"]
        )

        self.assertEqual(len(mapping), 3)
        self.assertEqual(len(set(mapping.values())), 3)

    def test_repeated_farmer(self):
        mapping = generate_farmer_codes(
            ["TEST_A", "TEST_B", "TEST_A"]
        )

        self.assertEqual(len(mapping), 2)
        self.assertEqual(
            anonymize_farmer("TEST_A", mapping),
            "F001"
        )

    def test_expected_code_format(self):
        mapping = generate_farmer_codes(["TEST_A"])

        self.assertRegex(mapping["TEST_A"], r"^F[0-9]{3,}$")

    def test_missing_identifier(self):
        mapping = generate_farmer_codes(
            ["TEST_A", None]
        )

        self.assertEqual(len(mapping), 1)
        self.assertIsNone(
            anonymize_farmer(None, mapping)
        )

    def test_blank_identifier(self):
        mapping = generate_farmer_codes(
            ["TEST_A", "", "   "]
        )

        self.assertEqual(len(mapping), 1)
        self.assertIsNone(
            anonymize_farmer("", mapping)
        )

    def test_whitespace_normalization(self):
        mapping = generate_farmer_codes(
            ["TEST_A", " TEST_A "]
        )

        self.assertEqual(len(mapping), 1)
        self.assertEqual(
            anonymize_farmer(" TEST_A ", mapping),
            "F001"
        )

    def test_unknown_farmer(self):
        mapping = generate_farmer_codes(["TEST_A"])

        self.assertIsNone(
            anonymize_farmer("TEST_UNKNOWN", mapping)
        )

    def test_consistent_mapping_order(self):
        first = generate_farmer_codes(
            ["TEST_A", "TEST_B"]
        )

        second = generate_farmer_codes(
            ["TEST_B", "TEST_A"]
        )

        self.assertEqual(first, second)

    def test_empty_input(self):
        self.assertEqual(generate_farmer_codes([]), {})

    def test_original_identifier_not_returned(self):
        mapping = generate_farmer_codes(["TEST_A"])

        result = anonymize_farmer("TEST_A", mapping)

        self.assertNotEqual(result, "TEST_A")
        self.assertEqual(result, "F001")


if __name__ == "__main__":
    unittest.main()
