
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent.parent
import pandas as pd

# Project data folder
DATA_FOLDER = PROJECT_DIR / "data" / "raw"

# Find all monthly CSV files
csv_files = sorted(DATA_FOLDER.glob("*.csv"))

results = []

for file in csv_files:
    df = pd.read_csv(file, dtype=str)

    results.append({
        "file_name": file.name,
        "original_row_count": len(df)
    })

# Create report
report = pd.DataFrame(results)

# Calculate total
total_rows = report["original_row_count"].sum()

print("\nMONTHLY ROW COUNT REPORT")
print(report.to_string(index=False))

print("\nTotal files:", len(csv_files))
print("Total original rows:", total_rows)

# Save report locally
output_folder = PROJECT_DIR / "data" / "quality_reports"
output_folder.mkdir(parents=True, exist_ok=True)

report.to_csv(
    output_folder / "monthly_row_count_report.csv",
    index=False
)

print("\nReport saved successfully.")
