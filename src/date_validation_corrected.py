
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent.parent
import pandas as pd

DATA_FOLDER = PROJECT_DIR / "data" / "raw"
OUTPUT_FOLDER = PROJECT_DIR / "data" / "quality_reports"

DATE_COLUMNS = ["TXN_DATE", "PAY_DATE"]


def parse_mixed_dates(values):
    """
    Parse mixed date formats consistently.
    Original source values are not modified.
    """
    cleaned_values = values.astype("string").str.strip()

    blank_mask = cleaned_values.isna() | cleaned_values.eq("")
    present_values = cleaned_values[~blank_mask]

    parsed_dates = pd.to_datetime(
        present_values,
        format="mixed",
        dayfirst=True,
        errors="coerce"
    )

    return blank_mask, parsed_dates


def main():
    csv_files = sorted(DATA_FOLDER.glob("*.csv"))

    if not csv_files:
        print(f"No CSV files found in: {DATA_FOLDER}")
        return

    results = []

    for file in csv_files:
        print(f"\nProcessing: {file.name}")

        df = pd.read_csv(file, dtype=str)

        for column in DATE_COLUMNS:

            if column not in df.columns:
                results.append({
                    "file_name": file.name,
                    "column_name": column,
                    "total_rows": len(df),
                    "blank_values": 0,
                    "valid_dates": 0,
                    "invalid_dates": 0,
                    "column_missing": True
                })
                print(f"  {column}: COLUMN MISSING")
                continue

            blank_mask, parsed_dates = parse_mixed_dates(df[column])

            invalid_values = parsed_dates[parsed_dates.isna()]

            blank_count = int(blank_mask.sum())
            valid_count = int(parsed_dates.notna().sum())
            invalid_count = int(parsed_dates.isna().sum())

            results.append({
                "file_name": file.name,
                "column_name": column,
                "total_rows": len(df),
                "blank_values": blank_count,
                "valid_dates": valid_count,
                "invalid_dates": invalid_count,
                "column_missing": False
            })

            print(
                f"  {column}: "
                f"Valid={valid_count}, "
                f"Blank={blank_count}, "
                f"Invalid={invalid_count}"
            )

            if invalid_count > 0:
                print("  Unparseable date examples:")
                print(
                    invalid_values.astype(str)
                    .value_counts()
                    .head(5)
                    .to_string()
                )

    report = pd.DataFrame(results)

    print("\nDATE VALIDATION REPORT")
    print(report.to_string(index=False))

    print("\nTOTALS BY COLUMN")

    totals = report.groupby("column_name")[
        ["blank_values", "valid_dates", "invalid_dates"]
    ].sum()

    print(totals.to_string())

    OUTPUT_FOLDER.mkdir(parents=True, exist_ok=True)

    output_file = OUTPUT_FOLDER / "corrected_date_validation_report.csv"

    report.to_csv(output_file, index=False)

    print(f"\nReport saved: {output_file}")


if __name__ == "__main__":
    main()
