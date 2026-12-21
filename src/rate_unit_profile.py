
from pathlib import Path
import os
import pandas as pd

DATA_FOLDER = Path("data/raw")
OUTPUT_FOLDER = Path("data/quality_reports")

# Configurable threshold.
# Default: 3000. Override using the RATE_THRESHOLD environment variable.
RATE_THRESHOLD = float(os.getenv("RATE_THRESHOLD", "3000"))

# Quantity conversion reference documented in the project BRD.
# These are weight conversions, not confirmed price conversions.
UNIT_CONVERSIONS = {
    "Kg": 1,
    "Man": 20,
    "Qtl": 100
}


def main():
    csv_files = sorted(DATA_FOLDER.glob("*.csv"))

    if not csv_files:
        print("No source CSV files found.")
        return

    frames = []

    for file in csv_files:
        df = pd.read_csv(file, dtype=str)

        required_columns = ["UNIT", "RATE"]

        if not all(column in df.columns for column in required_columns):
            print(f"Skipping {file.name}: UNIT or RATE column missing.")
            continue

        selected = df[["UNIT", "RATE"]].copy()

        selected["UNIT"] = (
            selected["UNIT"].fillna("").str.strip()
        )

        selected["RATE"] = (
            selected["RATE"].fillna("").str.strip()
        )

        frames.append(selected)

    if not frames:
        print("No usable UNIT and RATE data found.")
        return

    all_data = pd.concat(frames, ignore_index=True)

    all_data["RATE_NUMERIC"] = pd.to_numeric(
        all_data["RATE"], errors="coerce"
    )

    all_data["RATE_STATUS"] = all_data["RATE_NUMERIC"].apply(
        lambda value: (
            "Blank or non-numeric"
            if pd.isna(value)
            else "Numeric"
        )
    )

    all_data["UNIT"] = all_data["UNIT"].replace("", "[BLANK]")

    all_data["UNIT_CONVERSION_KG"] = (
        all_data["UNIT"].map(UNIT_CONVERSIONS)
    )

    all_data["RATE_THRESHOLD"] = RATE_THRESHOLD

    all_data["RATE_CATEGORY"] = all_data["RATE_NUMERIC"].apply(
        lambda value: (
            "Blank or invalid"
            if pd.isna(value)
            else (
                "Below threshold"
                if value < RATE_THRESHOLD
                else "At or above threshold"
            )
        )
    )

    summary = (
        all_data.groupby("UNIT", dropna=False)
        .agg(
            total_rows=("RATE", "size"),
            blank_or_invalid=(
                "RATE_STATUS",
                lambda values: (
                    values == "Blank or non-numeric"
                ).sum()
            ),
            minimum_rate=("RATE_NUMERIC", "min"),
            maximum_rate=("RATE_NUMERIC", "max"),
            below_threshold=(
                "RATE_CATEGORY",
                lambda values: (
                    values == "Below threshold"
                ).sum()
            ),
            at_or_above_threshold=(
                "RATE_CATEGORY",
                lambda values: (
                    values == "At or above threshold"
                ).sum()
            ),
            conversion_kg=("UNIT_CONVERSION_KG", "first")
        )
        .reset_index()
    )

    summary["rate_threshold"] = RATE_THRESHOLD

    print("\nCOMPACT RATE SUMMARY BY UNIT")
    print(summary.to_string(index=False))

    print(f"\nConfigured rate threshold: {RATE_THRESHOLD}")

    print("\nDOCUMENTED UNIT CONVERSIONS")
    for unit, kilograms in UNIT_CONVERSIONS.items():
        print(f"{unit}: {kilograms} kg")

    print(
        "\nNote: Unit conversions describe quantity weight only. "
        "Rate price basis requires business confirmation."
    )

    OUTPUT_FOLDER.mkdir(parents=True, exist_ok=True)

    summary.to_csv(
        OUTPUT_FOLDER / "rate_unit_summary.csv",
        index=False
    )

    print("\nSummary saved successfully.")


if __name__ == "__main__":
    main()
