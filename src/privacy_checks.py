
"""
HarvestIQ Phase 1
Preliminary Privacy Checks Module

Checks output column names and known sensitive values.
Uses fictional data for development and testing.
"""

import re


SENSITIVE_COLUMNS = {
    "PARTY_NAME",
    "PARTY_CODE",
    "FARMER_NAME",
    "MOBILE",
    "PHONE",
    "PHONE_NUMBER",
    "ADDRESS",
    "VILLAGE",
    "REMARKS",
}


def check_sensitive_columns(columns):
    """Identify prohibited columns in clean outputs."""

    return sorted({
        str(column).strip().upper()
        for column in columns
        if str(column).strip().upper() in SENSITIVE_COLUMNS
    })


def check_sensitive_values(text, sensitive_values):
    """Count known sensitive values without printing them."""

    normalized_text = str(text).casefold()

    matches = {
        str(value).strip().casefold()
        for value in sensitive_values
        if value is not None
        and str(value).strip()
        and str(value).strip().casefold() in normalized_text
    }

    return len(matches)


def check_farmer_id(farmer_id):
    """Check whether an identifier follows the coded format."""

    if farmer_id is None:
        return False

    return bool(
        re.fullmatch(r"F[0-9]{3,}", str(farmer_id))
    )


if __name__ == "__main__":
    # Fictional examples only.

    clean_columns = [
        "TXN_NO",
        "QUANTITY_KG",
        "FARMER_ID",
    ]

    unsafe_columns = [
        "TXN_NO",
        "PARTY_NAME",
        "MOBILE",
    ]

    print("Privacy checks test")

    print(
        "Clean column violations:",
        len(check_sensitive_columns(clean_columns))
    )

    print(
        "Unsafe column violations:",
        len(check_sensitive_columns(unsafe_columns))
    )

    print(
        "Valid farmer code:",
        check_farmer_id("F001")
    )

    print(
        "Invalid farmer code:",
        check_farmer_id("TEST_A")
    )

    print(
        "Sensitive value matches:",
        check_sensitive_values(
            "Example log contains TEST_PERSON",
            ["TEST_PERSON"]
        )
    )
