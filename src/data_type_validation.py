
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent.parent
import pandas as pd

try:
    from .numeric_normalization import normalize_numeric
except ImportError:  # Direct execution from this project
    from numeric_normalization import normalize_numeric

DATA_FOLDER = PROJECT_DIR / "data" / "raw"
OUTPUT_FOLDER = PROJECT_DIR / "data" / "quality_reports"

NUMERIC_COLUMNS = [
    "QTY",
    "RATE",
    "AMOUNT"
]

DATE_COLUMNS = [
    "TXN_DATE",
    "PAY_DATE"
]


def parse_mixed_dates(values):
    """Use the same date-parsing rule across validation scripts."""
    cleaned = values.astype("string").str.strip()

    blank_mask = cleaned.isna() | cleaned.eq("")
    present_values = cleaned[~blank_mask]

    parsed = pd.to_datetime(
        present_values,
        format="mixed",
        dayfirst=True,
        errors="coerce"
    )

    return blank_mask, parsed


def classify_deduction_values(values):
    """
    Classify DEDUCTION_KG values without changing source values.

    Percentages from 0% to 100% are valid.
    Negative values and percentages above 100% are invalid.
    Positive numeric values have unconfirmed units.
    """

    normalized = (
        values.astype("string")
        .str.strip()
        .str.replace(",", "", regex=False)
    )

    missing = normalized.isna() | normalized.eq("")
    present = normalized[~missing]

    percentage_mask = present.str.fullmatch(
        r"-?\d+(?:\.\d+)?\s*%"
    )

    percentage_values = normalize_numeric(
        present.str.replace("%", "", regex=False).str.strip()
    )

    valid_percentage = (
        percentage_mask
        & percentage_values.between(0, 100)
    )

    invalid_percentage = (
        percentage_mask & ~valid_percentage
    )

    numeric_values = normalize_numeric(present.where(~percentage_mask))

    invalid_numeric = (
        ~percentage_mask
        & (numeric_values.isna() | numeric_values.lt(0))
    )

    zero_deduction = (
        ~percentage_mask
        & numeric_values.notna()
        & numeric_values.eq(0)
    )

    numeric_unit_unconfirmed = (
        ~percentage_mask
        & numeric_values.notna()
        & numeric_values.gt(0)
    )

    return {
        "non_blank_values": int(len(present)),
        "invalid_values": int(
            (invalid_percentage | invalid_numeric).sum()
        ),
        "percentage_values": int(valid_percentage.sum()),
        "numeric_unit_unconfirmed": int(
            numeric_unit_unconfirmed.sum()
        ),
        "zero_deduction": int(zero_deduction.sum()),
        "missing_values": int(missing.sum())
    }


def main():
    csv_files = sorted(DATA_FOLDER.glob("*.csv"))

    if not csv_files:
        print(f"No CSV files found in {DATA_FOLDER}")
        return

    results = []

    for file in csv_files:
        print(f"\nProcessing: {file.name}")
        df = pd.read_csv(file, dtype=str)

        # Validate ordinary numeric columns.
        for column in NUMERIC_COLUMNS:
            if column not in df.columns:
                results.append({
                    "file_name": file.name,
                    "column_name": column,
                    "non_blank_values": 0,
                    "invalid_values": 0,
                    "column_missing": True
                })
                continue

            values = df[column].astype("string").str.strip()
            present = values.notna() & values.ne("")

            converted = normalize_numeric(values[present])

            invalid_count = int(converted.isna().sum())

            results.append({
                "file_name": file.name,
                "column_name": column,
                "non_blank_values": int(present.sum()),
                "invalid_values": invalid_count,
                "column_missing": False
            })

        # Validate moisture separately.
        column = "MOISTURE"

        if column in df.columns:
            values = df[column].astype("string").str.strip()
            present = values.notna() & values.ne("")

            normalized = (
                values[present]
                .str.replace("%", "", regex=False)
                .str.strip()
            )

            is_high = normalized.str.lower().eq("high")
            numeric = pd.to_numeric(normalized, errors="coerce")

            invalid_count = int((~is_high & numeric.isna()).sum())

            results.append({
                "file_name": file.name,
                "column_name": column,
                "non_blank_values": int(present.sum()),
                "invalid_values": invalid_count,
                "column_missing": False
            })
        else:
            results.append({
                "file_name": file.name,
                "column_name": column,
                "non_blank_values": 0,
                "invalid_values": 0,
                "column_missing": True
            })

        # Classify DEDUCTION_KG without changing original values.
        column = "DEDUCTION_KG"

        if column in df.columns:
            deduction_summary = classify_deduction_values(
                df[column]
            )

            results.append({
                "file_name": file.name,
                "column_name": column,
                "column_missing": False,
                **deduction_summary
            })

        else:
            results.append({
                "file_name": file.name,
                "column_name": column,
                "non_blank_values": 0,
                "invalid_values": 0,
                "column_missing": True,
                "percentage_values": 0,
                "numeric_unit_unconfirmed": 0,
                "zero_deduction": 0,
                "missing_values": 0
            })

        # Validate dates using the shared mixed-format parser.
        for column in DATE_COLUMNS:
            if column not in df.columns:
                results.append({
                    "file_name": file.name,
                    "column_name": column,
                    "non_blank_values": 0,
                    "invalid_values": 0,
                    "column_missing": True
                })
                continue

            blank_mask, parsed = parse_mixed_dates(df[column])

            results.append({
                "file_name": file.name,
                "column_name": column,
                "non_blank_values": int((~blank_mask).sum()),
                "invalid_values": int(parsed.isna().sum()),
                "column_missing": False
            })

    report = pd.DataFrame(results)

    print("\nDATA TYPE VALIDATION SUMMARY")
    print(report.to_string(index=False))

    print("\nTOTAL INVALID VALUES BY COLUMN")
    print(
        report.groupby("column_name")["invalid_values"]
        .sum()
        .to_string()
    )

    # Show DEDUCTION_KG classification totals separately.
    deduction_report = report[
        report["column_name"] == "DEDUCTION_KG"
    ]

    print("\nDEDUCTION_KG CLASSIFICATION SUMMARY")
    print(
        deduction_report[
            [
                "percentage_values",
                "numeric_unit_unconfirmed",
                "zero_deduction",
                "missing_values"
            ]
        ].sum().to_string()
    )

    OUTPUT_FOLDER.mkdir(parents=True, exist_ok=True)

    output_file = OUTPUT_FOLDER / "data_type_validation_report.csv"
    report.to_csv(output_file, index=False)

    print(f"\nReport saved: {output_file}")


if __name__ == "__main__":
    main()
