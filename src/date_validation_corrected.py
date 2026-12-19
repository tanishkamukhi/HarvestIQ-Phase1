
from pathlib import Path
import pandas as pd

DATA_FOLDER = Path("data/raw")
csv_files = sorted(DATA_FOLDER.glob("*.csv"))

results = []

for file in csv_files:
    df = pd.read_csv(file, dtype=str)

    for column in ["TXN_DATE", "PAY_DATE"]:
        values = df[column].fillna("").str.strip()

        non_blank = values != ""
        present_values = values[non_blank]

        parsed = pd.to_datetime(
            present_values,
            format="mixed",
            dayfirst=True,
            errors="coerce"
        )

        invalid_values = present_values[parsed.isna()]

        results.append({
            "file_name": file.name,
            "column_name": column,
            "total_rows": len(df),
            "blank_values": int((~non_blank).sum()),
            "valid_dates": int(parsed.notna().sum()),
            "invalid_dates": int(parsed.isna().sum())
        })

        if len(invalid_values) > 0:
            print(f"\nFILE: {file.name}")
            print(f"COLUMN: {column}")
            print("Unparseable values:")
            print(invalid_values.value_counts().head(10).to_string())

report = pd.DataFrame(results)

print("\nCORRECTED DATE VALIDATION REPORT")
print(report.to_string(index=False))

print("\nTOTALS BY COLUMN")
print(
    report.groupby("column_name")[
        ["blank_values", "valid_dates", "invalid_dates"]
    ].sum().to_string()
)

output_folder = Path("data/quality_reports")
output_folder.mkdir(parents=True, exist_ok=True)

report.to_csv(
    output_folder / "corrected_date_validation_report.csv",
    index=False
)

print("\nReport saved successfully.")
