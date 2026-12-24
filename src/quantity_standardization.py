
"""
HarvestIQ Phase 1
Quantity Standardization Module

Standard quantity unit: kilograms (kg).

Conversion factors documented in the project BRD.
Source QTY and UNIT interpretation requires confirmation
before processing actual client data.
"""

import math


UNIT_CONVERSIONS = {
    "kg": 1,
    "man": 20,
    "qtl": 100,
}


def convert_quantity_to_kg(quantity, unit):
    """Convert a confirmed quantity and unit into kilograms."""

    if quantity is None or unit is None:
        raise ValueError("Quantity and unit are required.")

    normalized_unit = str(unit).strip().lower()

    if normalized_unit not in UNIT_CONVERSIONS:
        raise ValueError("Unsupported quantity unit.")

    try:
        numeric_quantity = float(quantity)
    except (ValueError, TypeError):
        raise ValueError("Quantity must be numeric.")

    if not math.isfinite(numeric_quantity):
        raise ValueError("Quantity must be finite.")

    if numeric_quantity <= 0:
        raise ValueError("Quantity must be positive.")

    return numeric_quantity * UNIT_CONVERSIONS[normalized_unit]


if __name__ == "__main__":
    # Synthetic examples only. No client data.

    print("Quantity standardization test")
    print("100 Kg =", convert_quantity_to_kg(100, "Kg"), "kg")
    print("5 Man =", convert_quantity_to_kg(5, "Man"), "kg")
    print("2 Qtl =", convert_quantity_to_kg(2, "Qtl"), "kg")
