import duckdb
import pandas as pd
from pathlib import Path

RAW_DIR = Path("data/raw")
REPORT_DIR = Path("reports")

REPORT_DIR.mkdir(exist_ok=True)

con = duckdb.connect("data/harvestiq.duckdb")

results = []

print("\nHARVESTIQ - LOAD RECONCILIATION REPORT\n")

for file_path in sorted(RAW_DIR.glob("*.csv")):

    # Count rows independently from original CSV
    original_rows = len(pd.read_csv(file_path))

    # Count rows loaded into DuckDB for this file
    loaded_rows = con.execute(
        """
        SELECT COUNT(*)
        FROM cotton_purchases
        WHERE filename = ?
        """,
        [str(file_path).replace("\\", "/")]
    ).fetchone()[0]

    difference = original_rows - loaded_rows

    # No separate set-aside workflow has been established.
    set_aside_rows = 0 if difference == 0 else None

    status = "PASS" if difference == 0 else "REVIEW"

    results.append({
        "filename": file_path.name,
        "original_rows": original_rows,
        "loaded_rows": loaded_rows,
        "difference": difference,
        "status": status
    })

    print(
        f"{file_path.name}: "
        f"Original={original_rows}, "
        f"Loaded={loaded_rows}, "
        f"Difference={difference}, "
        f"Status={status}"
    )

df = pd.DataFrame(results)

df.to_csv(
    REPORT_DIR / "load_reconciliation_log.csv",
    index=False
)

print("\nTOTAL ORIGINAL ROWS:", df["original_rows"].sum())
print("TOTAL LOADED ROWS:", df["loaded_rows"].sum())
print("TOTAL DIFFERENCE:", df["difference"].sum())
print("FILES PASSED:", (df["status"] == "PASS").sum())
print("FILES REVIEW:", (df["status"] == "REVIEW").sum())

con.close()

print("\nReport saved: reports/load_reconciliation_log.csv")