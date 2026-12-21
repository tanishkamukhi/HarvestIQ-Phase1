
from pathlib import Path
import pandas as pd

DATA_FOLDER = Path("data/raw")
OUTPUT_FOLDER = Path("data/quality_reports")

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

            converted = pd.to_numeric(
                values[present].str.replace(",", "", regex=False),
                errors="coerce"
            )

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

    OUTPUT_FOLDER.mkdir(parents=True, exist_ok=True)

    output_file = OUTPUT_FOLDER / "data_type_validation_report.csv"
    report.to_csv(output_file, index=False)

    print(f"\nReport saved: {output_file}")


if __name__ == "__main__":
    main()
