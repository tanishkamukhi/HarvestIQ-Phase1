
"""
HarvestIQ Phase 1
Farmer Pseudonymization Module

Replaces confirmed farmer identifiers with coded identifiers.
Uses synthetic data for development and testing.

The reliability of PARTY_CODE requires business confirmation
before processing actual client records.
"""


def generate_farmer_codes(party_codes):
    """Generate consistent codes for known farmer identifiers."""

    unique_codes = set()

    for code in party_codes:
        if code is None:
            continue

        normalized_code = str(code).strip()

        if normalized_code:
            unique_codes.add(normalized_code)

    return {
        code: f"F{index:03d}"
        for index, code in enumerate(
            sorted(unique_codes), start=1
        )
    }


def anonymize_farmer(party_code, farmer_mapping):
    """Return the coded identifier without exposing the original."""

    if party_code is None:
        return None

    normalized_code = str(party_code).strip()

    if not normalized_code:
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
    ]

    mapping = generate_farmer_codes(synthetic_codes)

    print("Farmer pseudonymization test")

    for index, code in enumerate(synthetic_codes, start=1):
        farmer_id = anonymize_farmer(code, mapping)

        print(f"Record {index}: {farmer_id}")

    print("Unique farmer codes:", len(mapping))
