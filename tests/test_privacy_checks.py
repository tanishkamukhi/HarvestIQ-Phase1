
"""
HarvestIQ Phase 1
Automated Tests for Privacy Checks

All test values are fictional.
No confidential client data is used.
"""

import unittest

from src.privacy_checks import (
    check_sensitive_columns,
    check_sensitive_values,
    check_farmer_id,
)


class TestPrivacyChecks(unittest.TestCase):

    def test_clean_columns(self):
        columns = [
            "TXN_NO",
            "QUANTITY_KG",
            "FARMER_ID",
        ]

        self.assertEqual(
            check_sensitive_columns(columns),
            [],
        )

    def test_sensitive_columns(self):
        columns = [
            "TXN_NO",
            "PARTY_NAME",
            "MOBILE",
        ]

        self.assertEqual(
            check_sensitive_columns(columns),
            ["MOBILE", "PARTY_NAME"],
        )

    def test_case_and_whitespace_normalization(self):
        columns = [
            " party_name ",
            "mobile",
            " Address ",
        ]

        self.assertEqual(
            check_sensitive_columns(columns),
            ["ADDRESS", "MOBILE", "PARTY_NAME"],
        )

    def test_duplicate_sensitive_columns(self):
        columns = [
            "MOBILE",
            "mobile",
            " MOBILE ",
        ]

        self.assertEqual(
            check_sensitive_columns(columns),
            ["MOBILE"],
        )

    def test_empty_columns(self):
        self.assertEqual(
            check_sensitive_columns([]),
            [],
        )

    def test_all_prohibited_columns(self):
        columns = [
            "PARTY_NAME",
            "PARTY_CODE",
            "FARMER_NAME",
            "MOBILE",
            "PHONE",
            "PHONE_NUMBER",
            "ADDRESS",
            "VILLAGE",
            "REMARKS",
        ]

        self.assertEqual(
            len(check_sensitive_columns(columns)),
            9,
        )

    def test_valid_farmer_id(self):
        self.assertTrue(check_farmer_id("F001"))
        self.assertTrue(check_farmer_id("F125"))
        self.assertTrue(check_farmer_id("F1000"))

    def test_invalid_farmer_id(self):
        invalid_ids = [
            "TEST_A",
            "F01",
            "FABC",
            "123",
            "f001",
            "F001-extra",
        ]

        for farmer_id in invalid_ids:
            with self.subTest(farmer_id=farmer_id):
                self.assertFalse(
                    check_farmer_id(farmer_id)
                )

    def test_missing_farmer_id(self):
        self.assertFalse(check_farmer_id(None))
        self.assertFalse(check_farmer_id(""))

    def test_sensitive_value_detection(self):
        text = "Example log contains TEST_PERSON"

        self.assertEqual(
            check_sensitive_values(
                text,
                ["TEST_PERSON"],
            ),
            1,
        )

    def test_multiple_sensitive_values(self):
        text = "TEST_PERSON and TEST_CODE"

        self.assertEqual(
            check_sensitive_values(
                text,
                ["TEST_PERSON", "TEST_CODE"],
            ),
            2,
        )

    def test_sensitive_value_case_insensitivity(self):
        self.assertEqual(
            check_sensitive_values(
                "Example contains test_person",
                [" TEST_PERSON "],
            ),
            1,
        )

    def test_clean_output_values(self):
        self.assertEqual(
            check_sensitive_values(
                "Farmer F001, Quantity 100 kg",
                ["TEST_PERSON", "TEST_CODE"],
            ),
            0,
        )

    def test_duplicate_sensitive_values(self):
        self.assertEqual(
            check_sensitive_values(
                "TEST_PERSON TEST_PERSON",
                ["TEST_PERSON", "test_person"],
            ),
            1,
        )

    def test_blank_and_missing_sensitive_values(self):
        self.assertEqual(
            check_sensitive_values(
                "Clean synthetic output",
                [None, "", "   "],
            ),
            0,
        )

    def test_empty_sensitive_value_list(self):
        self.assertEqual(
            check_sensitive_values(
                "Clean synthetic output",
                [],
            ),
            0,
        )


if __name__ == "__main__":
    unittest.main()
