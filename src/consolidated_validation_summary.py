
from pathlib import Path
import pandas as pd

DATA_FOLDER = Path("data/raw")
REPORT_FOLDER = Path("data/quality_reports")

EXPECTED_COLUMNS = [
    "TXN_NO", "TXN_DATE", "TYPE", "PARTY_CODE", "PARTY_NAME",
    "MOBILE", "VILLAGE", "VARIETY", "GRADE", "QTY", "UNIT",
    "RATE", "AMOUNT", "MARKET", "PAY_DATE", "REMARKS",
    "MOISTURE", "DEDUCTION_KG"
]

DATE_COLUMNS = ["TXN_DATE", "PAY_DATE"]


def normalize_numeric(values):
    """
    Normalize numeric text for validation without changing source values.
    Handles comma-separated numbers and surrounding whitespace.
    """
    normalized = (
        values.astype("string")
        .str.strip()
        .str.replace(",", "", regex=False)
    )

    return pd.to_numeric(normalized, errors="coerce")


def parse_mixed_dates(values):
    """Parse mixed date formats without changing the source values."""
    return pd.to_datetime(
        values,
        format="mixed",
        dayfirst=True,
        errors="coerce"
    )


def main():
    csv_files = sorted(DATA_FOLDER.glob("*.csv"))

    if not csv_files:
        print("No source CSV files found.")
        return

    all_data = []
    total_records = 0
    total_missing_cells = 0
    missing_column_count = 0
    extra_column_count = 0
    invalid_dates = {column: 0 for column in DATE_COLUMNS}

    for file in csv_files:
        df = pd.read_csv(file, dtype=str)

        total_records += len(df)
        total_missing_cells += int(df.isna().sum().sum())

        missing_columns = [
            col for col in EXPECTED_COLUMNS
            if col not in df.columns
        ]

        extra_columns = [
            col for col in df.columns
            if col not in EXPECTED_COLUMNS
        ]

        missing_column_count += len(missing_columns)
        extra_column_count += len(extra_columns)

        for column in DATE_COLUMNS:
            if column in df.columns:
                values = df[column].astype("string").str.strip()
                present = values.notna() & values.ne("")

                parsed = parse_mixed_dates(values[present])

                invalid_dates[column] += int(parsed.isna().sum())

        if "TXN_NO" in df.columns:
            txn_ids = df["TXN_NO"].astype("string").str.strip()
        else:
            txn_ids = pd.Series(
                pd.NA, index=df.index, dtype="string"
            )

        df["_SOURCE_FILE"] = file.name
        df["_TXN_ID_CLEAN"] = txn_ids

        all_data.append(df)

    combined = pd.concat(all_data, ignore_index=True)

    # Duplicate investigation across all source files.
    valid_ids = combined[
        combined["_TXN_ID_CLEAN"].notna()
        & combined["_TXN_ID_CLEAN"].ne("")
    ]

    id_counts = valid_ids["_TXN_ID_CLEAN"].value_counts()
    duplicate_counts = id_counts[id_counts > 1]

    duplicate_groups = len(duplicate_counts)
    duplicate_rows = int(duplicate_counts.sum())
    excess_duplicate_rows = int((duplicate_counts - 1).sum())

    # Separate within-file and cross-file duplicate groups.
    within_file_groups = 0
    cross_file_groups = 0

    for transaction_id in duplicate_counts.index:
        matching_rows = valid_ids[
            valid_ids["_TXN_ID_CLEAN"] == transaction_id
        ]

        if matching_rows["_SOURCE_FILE"].nunique() > 1:
            cross_file_groups += 1
        else:
            within_file_groups += 1

    # Preliminary arithmetic check only.
    # This does not confirm the client's actual amount formula.
    amount_matches = 0
    potential_amount_discrepancies = 0

    required_amount_columns = ["QTY", "RATE", "AMOUNT"]

    if all(
        column in combined.columns
        for column in required_amount_columns
    ):
        # Use the same normalization logic as amount_validation.py.
        # Original source columns remain unchanged.
        qty = normalize_numeric(combined["QTY"])
        rate = normalize_numeric(combined["RATE"])
        amount = normalize_numeric(combined["AMOUNT"])

        valid_amount_rows = (
            qty.notna()
            & rate.notna()
            & amount.notna()
        )

        expected_amount = qty * rate

        matches = valid_amount_rows & (
            (amount - expected_amount).abs() <= 0.01
        )

        amount_matches = int(matches.sum())

        potential_amount_discrepancies = int(
            (valid_amount_rows & ~matches).sum()
        )

    summary_data = [
        ["Source CSV files", len(csv_files), "Calculated from source files"],
        ["Original records", total_records, "Calculated from source files"],
        ["Expected columns per file", len(EXPECTED_COLUMNS), "Configured schema"],
        ["Missing columns", missing_column_count, "Calculated from source files"],
        ["Extra columns", extra_column_count, "Calculated from source files"],
        ["Repeated transaction ID groups", duplicate_groups, "Requires investigation"],
        ["Within-file duplicate groups", within_file_groups, "Requires investigation"],
        ["Cross-file duplicate groups", cross_file_groups, "Requires investigation"],
        ["Rows in repeated ID groups", duplicate_rows, "Requires investigation"],
        ["Excess duplicate rows", excess_duplicate_rows, "Requires investigation"],
        ["Missing cells", total_missing_cells, "Requires review"],
        ["TXN_DATE invalid values", invalid_dates["TXN_DATE"], "Calculated from source files"],
        ["PAY_DATE invalid values", invalid_dates["PAY_DATE"], "Calculated from source files"],
        ["Amount matches QTY x RATE", amount_matches, "Preliminary arithmetic check only"],
        ["Potential amount discrepancies", potential_amount_discrepancies, "Business formula not confirmed"],
        ["Loaded records", "Pending", "Awaiting Krichan confirmation"],
        ["Corrected records", "Pending", "Awaiting Krichan confirmation"],
        ["Rejected records", "Pending", "Awaiting Krichan confirmation"],
    ]

    report = pd.DataFrame(
        summary_data,
        columns=["VALIDATION_ITEM", "RESULT", "STATUS"]
    )

    REPORT_FOLDER.mkdir(parents=True, exist_ok=True)

    output_file = (
        REPORT_FOLDER / "consolidated_validation_summary.csv"
    )

    report.to_csv(output_file, index=False)

    print("\nCONSOLIDATED DATA VALIDATION SUMMARY")
    print(report.to_string(index=False))

    print(f"\nTotal source files: {len(csv_files)}")
    print(f"Total original records: {total_records}")
    print("No source records were modified or deleted.")
    print("Loaded, corrected and rejected counts remain pending.")
    print("Amount validation uses comma and whitespace normalization.")
    print("QTY x RATE remains a preliminary check only.")
    print(f"\nReport saved successfully: {output_file}")


if __name__ == "__main__":
    main()
