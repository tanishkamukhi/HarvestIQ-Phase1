
"""
HarvestIQ Phase 1
Mixed-Input Regression Test

Uses synthetic records only to verify combined behavior
of quantity standardization, farmer pseudonymization,
and preliminary privacy checks.

This test does not establish production pipeline integration.
"""

import unittest
from copy import deepcopy

from src.quantity_standardization import convert_quantity_to_kg
from src.farmer_anonymization import (
    generate_farmer_codes,
    anonymize_farmer,
)
from src.privacy_checks import (
    check_sensitive_columns,
    check_sensitive_values,
    check_farmer_id,
)


class TestMixedInputRegression(unittest.TestCase):

    def test_mixed_records(self):

        # Synthetic records only.
        records = [
            {"PARTY_CODE": "TEST_A", "QTY": 100, "UNIT": "Kg"},
            {"PARTY_CODE": "TEST_B", "QTY": 5, "UNIT": "Man"},
            {"PARTY_CODE": "TEST_A", "QTY": 100, "UNIT": "Kg"},
            {"PARTY_CODE": "TEST_C", "QTY": 2, "UNIT": "Qtl"},
            {"PARTY_CODE": None, "QTY": 50, "UNIT": "Kg"},
            {"PARTY_CODE": "TEST_D", "QTY": None, "UNIT": "Man"},
            {"PARTY_CODE": "TEST_E", "QTY": 10, "UNIT": None},
            {"PARTY_CODE": "TEST_F", "QTY": "1,000", "UNIT": "Kg"},
            {"PARTY_CODE": "TEST_G", "QTY": "12,34", "UNIT": "Kg"},
        ]

        original_records = deepcopy(records)

        farmer_mapping = generate_farmer_codes(
            record["PARTY_CODE"] for record in records
        )

        results = []

        for row_number, record in enumerate(records, start=1):

            farmer_id = anonymize_farmer(
                record["PARTY_CODE"],
                farmer_mapping,
            )

            try:
                quantity_kg = convert_quantity_to_kg(
                    record["QTY"],
                    record["UNIT"],
                )
            except ValueError:
                quantity_kg = None

            status = (
                "REVIEW"
                if farmer_id is None or quantity_kg is None
                else "PASS"
            )

            results.append({
                "SOURCE_ROW": row_number,
                "QTY_ORIGINAL": record["QTY"],
                "UNIT_ORIGINAL": record["UNIT"],
                "QUANTITY_KG": quantity_kg,
                "FARMER_ID": farmer_id,
                "STATUS": status,
            })

        # Verify all records are retained.
        self.assertEqual(len(results), len(records))

        # Verify duplicate records remain separately traceable.
        self.assertEqual(
            results[0]["FARMER_ID"],
            results[2]["FARMER_ID"],
        )
        self.assertEqual(
            results[0]["QUANTITY_KG"],
            results[2]["QUANTITY_KG"],
        )
        self.assertNotEqual(
            results[0]["SOURCE_ROW"],
            results[2]["SOURCE_ROW"],
        )

        # Verify quantity conversions and invalid inputs.
        expected_quantities = [
            100.0,
            100.0,
            100.0,
            200.0,
            50.0,
            None,
            None,
            1000.0,
            None,
        ]

        self.assertEqual(
            [row["QUANTITY_KG"] for row in results],
            expected_quantities,
        )

        # Verify missing and unknown farmer identifiers.
        self.assertIsNone(results[4]["FARMER_ID"])
        self.assertIsNone(
            anonymize_farmer("TEST_UNKNOWN", farmer_mapping)
        )

        # Verify original input records remain unchanged.
        self.assertEqual(records, original_records)

        for source, result in zip(records, results):
            self.assertEqual(
                source["QTY"],
                result["QTY_ORIGINAL"],
            )
            self.assertEqual(
                source["UNIT"],
                result["UNIT_ORIGINAL"],
            )

        # Verify synthetic review status.
        self.assertEqual(
            [row["STATUS"] for row in results],
            [
                "PASS",
                "PASS",
                "PASS",
                "PASS",
                "REVIEW",
                "REVIEW",
                "REVIEW",
                "PASS",
                "REVIEW",
            ],
        )

        # Verify preliminary privacy checks.
        self.assertEqual(
            check_sensitive_columns(results[0].keys()),
            [],
        )

        self.assertEqual(
            check_sensitive_values(
                str(results),
                list(farmer_mapping.keys()),
            ),
            0,
        )

        for result in results:
            farmer_id = result["FARMER_ID"]

            if farmer_id is not None:
                self.assertTrue(check_farmer_id(farmer_id))


if __name__ == "__main__":
    unittest.main()
