
from pathlib import Path
import pandas as pd

DATA_FOLDER = Path("data/raw")
csv_files = sorted(DATA_FOLDER.glob("*.csv"))

results = []

for file in csv_files:
    df = pd.read_csv(file, dtype=str)

    # Clean spaces around transaction IDs
    txn_ids = df["TXN_NO"].fillna("").str.strip()

    # Ignore blank transaction IDs
    valid_ids = txn_ids[txn_ids != ""]

    # Count occurrences of each transaction ID
    id_counts = valid_ids.value_counts()

    # IDs appearing more than once
    duplicate_groups = id_counts[id_counts > 1]

    duplicate_id_groups = len(duplicate_groups)
    rows_in_duplicate_groups = int(duplicate_groups.sum())
    excess_duplicate_rows = int(
        (duplicate_groups - 1).sum()
    )

    results.append({
        "file_name": file.name,
        "duplicate_id_groups": duplicate_id_groups,
        "rows_in_duplicate_groups": rows_in_duplicate_groups,
        "excess_duplicate_rows": excess_duplicate_rows
    })

report = pd.DataFrame(results)

print("\nDUPLICATE TRANSACTION ID INVESTIGATION")
print(report.to_string(index=False))

print("\nTOTAL DUPLICATE ID GROUPS:",
      report["duplicate_id_groups"].sum())

print("TOTAL ROWS IN DUPLICATE GROUPS:",
      report["rows_in_duplicate_groups"].sum())

print("TOTAL EXCESS DUPLICATE ROWS:",
      report["excess_duplicate_rows"].sum())

output_folder = Path("data/quality_reports")
output_folder.mkdir(parents=True, exist_ok=True)

report.to_csv(
    output_folder / "duplicate_investigation_report.csv",
    index=False
)

print("\nReport saved successfully.")
