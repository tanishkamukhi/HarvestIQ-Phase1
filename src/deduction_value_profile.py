
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent.parent
import pandas as pd

DATA_FOLDER = PROJECT_DIR / "data" / "raw"
OUTPUT_FOLDER = PROJECT_DIR / "data" / "quality_reports"

COLUMN_NAME = "DEDUCTION_KG"


def classify_deduction(raw_value):
    """
    Classify deduction values without changing the original value.

    Percentages from 0% to 100% are valid.
    Negative values and percentages above 100% are invalid.
    Positive numeric values retain unconfirmed units.
    """

    if pd.isna(raw_value) or str(raw_value).strip() == "":
        return "MISSING"

    # Preserve the original source value.
    original_value = str(raw_value).strip()

    # Normalize only for validation.
    normalized = original_value.replace(",", "").strip()

    # Percentage validation.
    if normalized.endswith("%"):
        percentage_text = normalized[:-1].strip()

        try:
            percentage = float(percentage_text)

            if percentage < 0:
                return "INVALID_NEGATIVE_PERCENTAGE"

            if percentage > 100:
                return "INVALID_PERCENTAGE_RANGE"

            return "PERCENTAGE"

        except ValueError:
            return "INVALID_PERCENTAGE_FORMAT"

    # Numeric validation.
    try:
        numeric_value = float(normalized)

        if numeric_value < 0:
            return "INVALID_NEGATIVE_NUMERIC"

        if numeric_value == 0:
            return "ZERO_DEDUCTION"

        return "NUMERIC_UNIT_UNCONFIRMED"

    except ValueError:
        return "INVALID_FORMAT"


def main():
    csv_files = sorted(DATA_FOLDER.glob("*.csv"))

    if not csv_files:
        print(f"No CSV files found in {DATA_FOLDER}")
        return

    results = []

    for file in csv_files:
        print(f"\nProcessing: {file.name}")

        df = pd.read_csv(file, dtype=str)

        if COLUMN_NAME not in df.columns:
            print(f"WARNING: {COLUMN_NAME} column missing")
            continue

        # Keep source values unchanged.
        original_values = df[COLUMN_NAME]

        for raw_value, count in original_values.value_counts(
            dropna=False
        ).items():

            classification = classify_deduction(raw_value)

            if pd.isna(raw_value) or str(raw_value).strip() == "":
                preserved_value = "[BLANK]"
            else:
                preserved_value = str(raw_value).strip()

            results.append({
                "file_name": file.name,
                "original_value": preserved_value,
                "classification": classification,
                "count": int(count)
            })

    report = pd.DataFrame(results)

    print("\nDEDUCTION VALUE VALIDATION REPORT")
    print(report.to_string(index=False))

    print("\nTOTAL COUNTS BY CLASSIFICATION")

    summary = (
        report.groupby("classification")["count"]
        .sum()
        .sort_values(ascending=False)
    )

    print(summary.to_string())

    total_records = int(report["count"].sum())

    print(f"\nTOTAL RECORDS CHECKED: {total_records}")

    OUTPUT_FOLDER.mkdir(parents=True, exist_ok=True)

    output_file = OUTPUT_FOLDER / "deduction_value_profile.csv"

    report.to_csv(output_file, index=False)

    print(f"\nReport saved: {output_file}")


if __name__ == "__main__":
    main()
