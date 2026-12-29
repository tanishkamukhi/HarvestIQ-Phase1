"""
HarvestIQ Phase 1
Automated Farmer Pseudonymization Tests

All identifiers are fictional.
"""

import unittest

import pandas as pd

from src.farmer_anonymization import (
    generate_farmer_codes,
    anonymize_farmer,
    normalize_party_code,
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

        self.assertRegex(
            mapping["TEST_A"],
            r"^F[0-9]{3,}$"
        )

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
        self.assertEqual(
            generate_farmer_codes([]),
            {}
        )

    def test_original_identifier_not_returned(self):
        mapping = generate_farmer_codes(["TEST_A"])

        result = anonymize_farmer("TEST_A", mapping)

        self.assertNotEqual(result, "TEST_A")
        self.assertEqual(result, "F001")

    # Regression tests added following PR #7 review.

    def test_float_nan_identifier(self):
        mapping = generate_farmer_codes(
            ["TEST_A", float("nan")]
        )

        self.assertEqual(mapping, {"TEST_A": "F001"})
        self.assertIsNone(
            anonymize_farmer(float("nan"), mapping)
        )

    def test_pandas_na_identifier(self):
        mapping = generate_farmer_codes(
            ["TEST_A", pd.NA]
        )

        self.assertEqual(mapping, {"TEST_A": "F001"})
        self.assertIsNone(
            anonymize_farmer(pd.NA, mapping)
        )

    def test_pandas_nat_identifier(self):
        mapping = generate_farmer_codes(
            ["TEST_A", pd.NaT]
        )

        self.assertEqual(mapping, {"TEST_A": "F001"})
        self.assertIsNone(
            anonymize_farmer(pd.NaT, mapping)
        )

    def test_all_missing_identifiers(self):
        mapping = generate_farmer_codes(
            [None, float("nan"), pd.NA, pd.NaT, "", " "]
        )

        self.assertEqual(mapping, {})

    def test_pandas_series_input(self):
        party_codes = pd.Series(
            ["TEST_A", pd.NA, "TEST_B", "TEST_A"],
            dtype="string"
        )

        mapping = generate_farmer_codes(party_codes)

        self.assertEqual(
            mapping,
            {"TEST_A": "F001", "TEST_B": "F002"}
        )

    def test_incremental_mapping_preserves_ids(self):
        first = generate_farmer_codes(
            ["TEST_B", "TEST_C"]
        )

        second = generate_farmer_codes(
            ["TEST_A", "TEST_B", "TEST_C"],
            existing_mapping=first
        )

        self.assertEqual(second["TEST_B"], "F001")
        self.assertEqual(second["TEST_C"], "F002")
        self.assertEqual(second["TEST_A"], "F003")

    def test_existing_mapping_not_modified(self):
        existing = {"TEST_A": "F001"}

        updated = generate_farmer_codes(
            ["TEST_B"],
            existing_mapping=existing
        )

        self.assertEqual(
            existing,
            {"TEST_A": "F001"}
        )

        self.assertEqual(
            updated,
            {"TEST_A": "F001", "TEST_B": "F002"}
        )

    def test_incremental_repeat_run(self):
        first = generate_farmer_codes(
            ["TEST_A", "TEST_B"]
        )

        second = generate_farmer_codes(
            ["TEST_A", "TEST_B"],
            existing_mapping=first
        )

        self.assertEqual(first, second)

    def test_empty_incremental_input(self):
        existing = {"TEST_A": "F001"}

        updated = generate_farmer_codes(
            [],
            existing_mapping=existing
        )

        self.assertEqual(updated, existing)

    def test_incremental_mapping_with_gaps(self):
        existing = {
            "TEST_A": "F001",
            "TEST_B": "F005"
        }

        updated = generate_farmer_codes(
            ["TEST_C"],
            existing_mapping=existing
        )

        self.assertEqual(updated["TEST_C"], "F006")

    def test_duplicate_existing_farmer_ids(self):
        existing = {
            "TEST_A": "F001",
            "TEST_B": "F001"
        }

        with self.assertRaises(ValueError):
            generate_farmer_codes(
                ["TEST_C"],
                existing_mapping=existing
            )

    def test_invalid_existing_farmer_id(self):
        existing = {"TEST_A": "INVALID"}

        with self.assertRaises(ValueError):
            generate_farmer_codes(
                ["TEST_B"],
                existing_mapping=existing
            )

    def test_zero_existing_farmer_id(self):
        existing = {"TEST_A": "F000"}

        with self.assertRaises(ValueError):
            generate_farmer_codes(
                ["TEST_B"],
                existing_mapping=existing
            )

    def test_invalid_existing_mapping_key(self):
        existing = {" ": "F001"}

        with self.assertRaises(ValueError):
            generate_farmer_codes(
                ["TEST_A"],
                existing_mapping=existing
            )

    def test_non_scalar_identifier(self):
        self.assertIsNone(
            normalize_party_code(["TEST_A", "TEST_B"])
        )


    def test_none_existing_mapping_key(self):
        with self.assertRaises(ValueError):
            generate_farmer_codes(
                [],
                existing_mapping={None: "F001"}
            )

    def test_pandas_na_existing_mapping_key(self):
        with self.assertRaises(ValueError):
            generate_farmer_codes(
                [],
                existing_mapping={pd.NA: "F001"}
            )

    def test_noncanonical_existing_farmer_id(self):
        with self.assertRaises(ValueError):
            generate_farmer_codes(
                [],
                existing_mapping={"TEST_A": "F0001"}
            )

    def test_farmer_id_above_999(self):
        mapping = generate_farmer_codes(
            ["TEST_B"],
            existing_mapping={"TEST_A": "F999"}
        )

        self.assertEqual(mapping["TEST_A"], "F999")
        self.assertEqual(mapping["TEST_B"], "F1000")



if __name__ == "__main__":
    unittest.main()