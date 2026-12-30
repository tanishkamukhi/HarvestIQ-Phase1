
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent.parent
import hashlib
import pandas as pd

DATA_FOLDER = PROJECT_DIR / "data" / "raw"
OUTPUT_FOLDER = PROJECT_DIR / "data" / "quality_reports"

TRANSACTION_COLUMN = "TXN_NO"


def hash_transaction_id(transaction_id):
    """Create a stable pseudonymous identifier for summary reports.

    A 12-hex-character prefix has only 48 bits and is not secure anonymization;
    predictable transaction IDs may be recovered by guessing and hashing.
    """)
    return hashlib.sha256(
        transaction_id.encode("utf-8")
    ).hexdigest()[:12]


def main():
    csv_files = sorted(DATA_FOLDER.glob("*.csv"))

    if not csv_files:
        print("No CSV files found.")
        return

    all_rows = []

    for file in csv_files:
        print(f"Reading: {file.name}")

        df = pd.read_csv(file, dtype=str)

        if TRANSACTION_COLUMN not in df.columns:
            print(f"WARNING: TXN_NO missing in {file.name}")
            continue

        txn_ids = df[TRANSACTION_COLUMN].astype("string").str.strip()

        for index, transaction_id in txn_ids.items():
            if pd.isna(transaction_id) or transaction_id == "":
                continue

            all_rows.append({
                "file_name": file.name,
                "source_row_number": int(index) + 2,
                "transaction_id": transaction_id
            })

    if not all_rows:
        print("No non-blank transaction IDs found.")
        return

    combined = pd.DataFrame(all_rows)

    detail_results = []

    # Scope 1: Detect duplicates independently within each file.
    within_groups = combined.groupby(
        ["file_name", "transaction_id"]
    )

    for (file_name, transaction_id), group in within_groups:
        occurrence_count = len(group)

        if occurrence_count <= 1:
            continue

        safe_id = hash_transaction_id(transaction_id)

        for _, row in group.iterrows():
            detail_results.append({
                "transaction_id_hash": safe_id,
                "file_name": row["file_name"],
                "source_row_number": row["source_row_number"],
                "occurrences": occurrence_count,
                "files_involved": 1,
                "duplicate_scope": "WITHIN_FILE",
                "reason": (
                    "Transaction ID appears more than once "
                    "within the same file"
                )
            })

    # Scope 2: Detect IDs appearing in multiple files.
    cross_groups = combined.groupby("transaction_id")

    for transaction_id, group in cross_groups:
        file_count = group["file_name"].nunique()

        if file_count <= 1:
            continue

        safe_id = hash_transaction_id(transaction_id)
        occurrence_count = len(group)

        for _, row in group.iterrows():
            detail_results.append({
                "transaction_id_hash": safe_id,
                "file_name": row["file_name"],
                "source_row_number": row["source_row_number"],
                "occurrences": occurrence_count,
                "files_involved": file_count,
                "duplicate_scope": "CROSS_FILE",
                "reason": (
                    "Transaction ID appears in multiple input files"
                )
            })

    detail_columns = [
        "transaction_id_hash",
        "file_name",
        "source_row_number",
        "occurrences",
        "files_involved",
        "duplicate_scope",
        "reason"
    ]

    detail_report = pd.DataFrame(
        detail_results,
        columns=detail_columns
    )

    # Summarise each duplicate scope independently.
    summary_results = []

    for scope in ["WITHIN_FILE", "CROSS_FILE"]:
        scope_rows = detail_report[
            detail_report["duplicate_scope"] == scope
        ]

        if scope_rows.empty:
            groups = 0
            rows = 0
            excess = 0

        elif scope == "WITHIN_FILE":
            grouped = scope_rows.groupby(
                ["file_name", "transaction_id_hash"]
            )

            groups = len(grouped)
            rows = len(scope_rows)

            excess = int(
                (grouped.size() - 1).sum()
            )

        else:
            grouped = scope_rows.groupby(
                "transaction_id_hash"
            )

            groups = len(grouped)
            rows = len(scope_rows)

            excess = int(
                (
                    grouped.size()
                    - grouped["file_name"].nunique()
                ).sum()
            )

        summary_results.append({
            "duplicate_scope": scope,
            "duplicate_id_groups": groups,
            "rows_in_duplicate_groups": rows,
            "excess_duplicate_rows": excess
        })

    summary_report = pd.DataFrame(summary_results)

    print("\nDUPLICATE INVESTIGATION")
    print(summary_report.to_string(index=False))

    print(
        "\nTOTAL DUPLICATE GROUPS:",
        summary_report["duplicate_id_groups"].sum()
    )

    print(
        "TOTAL ROWS IN DUPLICATE GROUPS:",
        summary_report["rows_in_duplicate_groups"].sum()
    )

    print(
        "TOTAL EXCESS DUPLICATE ROWS:",
        summary_report["excess_duplicate_rows"].sum()
    )

    print("\nDUPLICATE ROW LOCATIONS")

    if detail_report.empty:
        print("No duplicate transaction IDs found.")
    else:
        print(detail_report.to_string(index=False))

    OUTPUT_FOLDER.mkdir(parents=True, exist_ok=True)

    summary_report.to_csv(
        OUTPUT_FOLDER / "duplicate_investigation_report.csv",
        index=False
    )

    detail_report.to_csv(
        OUTPUT_FOLDER / "duplicate_transaction_rows.csv",
        index=False
    )

    print("\nBoth duplicate reports saved successfully.")


if __name__ == "__main__":
    main()