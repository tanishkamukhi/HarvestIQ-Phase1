"""
HarvestIQ Phase 1
Farmer Pseudonymization Module

Replaces confirmed farmer identifiers with coded identifiers.

Supports missing-value handling and incremental extension
of an existing farmer mapping.

Only synthetic data is used for development and testing.

PARTY_CODE consistency and secure persistent mapping storage
require confirmation before actual client-data integration.
"""

import re

import pandas as pd


def normalize_party_code(party_code):
    """Normalize a scalar identifier and reject missing values."""

    if not pd.api.types.is_scalar(party_code):
        return None

    if pd.isna(party_code):
        return None

    normalized_code = str(party_code).strip()

    if not normalized_code:
        return None

    return normalized_code



def generate_farmer_codes(party_codes, existing_mapping=None):
    """
    Generate farmer codes while preserving existing assignments.

    Existing mappings must come from an authorized,
    securely maintained source during production integration.
    """

    mapping = (
        dict(existing_mapping)
        if existing_mapping is not None
        else {}
    )

    # Validate existing coded identifiers.
    assigned_ids = set()

    for original_code, farmer_id in mapping.items():
        if (
            not isinstance(original_code, str)
            or normalize_party_code(original_code) != original_code
        ):
            raise ValueError("Invalid existing mapping key")

        if not isinstance(farmer_id, str):
            raise ValueError("Invalid farmer identifier")

        if not re.fullmatch(r"F[0-9]{3,}", farmer_id):
            raise ValueError("Invalid farmer identifier format")

        farmer_number = int(farmer_id[1:])

        if farmer_number < 1:
            raise ValueError("Invalid farmer identifier number")

        if farmer_id != f"F{farmer_number:03d}":
            raise ValueError("Noncanonical farmer identifier format")

        if farmer_id in assigned_ids:
            raise ValueError("Duplicate coded farmer identifier")

        assigned_ids.add(farmer_id)

    next_index = max(
        (int(code[1:]) for code in assigned_ids),
        default=0,
    ) + 1

    unique_codes = set()

    for code in party_codes:
        normalized_code = normalize_party_code(code)

        if normalized_code is not None:
            unique_codes.add(normalized_code)

    # Assign new codes without changing existing assignments.
    for code in sorted(unique_codes):
        if code not in mapping:
            mapping[code] = f"F{next_index:03d}"
            next_index += 1

    return mapping



def anonymize_farmer(party_code, farmer_mapping):
    """
    Return the coded farmer identifier.

    Missing or unmapped identifiers return None.
    Original identifiers are never used as fallback values.
    """

    normalized_code = normalize_party_code(party_code)

    if normalized_code is None:
        return None

    return farmer_mapping.get(normalized_code)


if __name__ == "__main__":
    # Fictional identifiers only.
    synthetic_codes = [
        "TEST_A",
        "TEST_B",
        "TEST_A",
        "TEST_C",
        None,
        float("nan"),
        pd.NA,
    ]

    mapping = generate_farmer_codes(synthetic_codes)

    print("Farmer pseudonymization test")

    for index, code in enumerate(synthetic_codes, start=1):
        farmer_id = anonymize_farmer(code, mapping)

        print(f"Record {index}: {farmer_id}")

    print("Unique farmer codes:", len(mapping))