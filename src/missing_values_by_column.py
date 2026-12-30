
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent.parent
import pandas as pd

DATA_FOLDER = PROJECT_DIR / "data" / "raw"
csv_files = sorted(DATA_FOLDER.glob("*.csv"))

results = []

for file in csv_files:
    df = pd.read_csv(file, dtype=str)

    for column in df.columns:
        missing_count = df[column].isna().sum()

        # Also count cells containing only spaces as missing
        blank_count = (
            df[column].fillna("").str.strip() == ""
        ).sum()

        results.append({
            "file_name": file.name,
            "column_name": column,
            "total_rows": len(df),
            "missing_values": int(blank_count),
            "missing_percentage": round(
                (blank_count / len(df)) * 100, 2
            ) if len(df) else 0
        })

report = pd.DataFrame(results)

print("\nMISSING VALUES BY COLUMN")
print(report.to_string(index=False))

print("\nTOTAL MISSING CELLS:",
      report["missing_values"].sum())

print("\nCOLUMNS WITH MISSING VALUES:")
summary = (
    report.groupby("column_name")["missing_values"]
    .sum()
    .sort_values(ascending=False)
)

print(summary[summary > 0].to_string())

output_folder = PROJECT_DIR / "data" / "quality_reports"
output_folder.mkdir(parents=True, exist_ok=True)

report.to_csv(
    output_folder / "missing_values_by_column_report.csv",
    index=False
)

print("\nReport saved successfully.")
