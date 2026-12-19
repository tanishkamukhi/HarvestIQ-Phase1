
from pathlib import Path
import pandas as pd

DATA_FOLDER = Path("data/raw")
csv_files = sorted(DATA_FOLDER.glob("*.csv"))

numeric_columns = [
    "QTY",
    "RATE",
    "AMOUNT",
    "DEDUCTION_KG"
]

date_columns = [
    "TXN_DATE",
    "PAY_DATE"
]

results = []

for file in csv_files:
    df = pd.read_csv(file, dtype=str)

    for column in numeric_columns:
        values = df[column].fillna("").str.strip()
        non_blank = values != ""

        converted = pd.to_numeric(
            values[non_blank].str.replace(",", "", regex=False),
            errors="coerce"
        )

        results.append({
            "file_name": file.name,
            "column_name": column,
            "non_blank_values": int(non_blank.sum()),
            "invalid_values": int(converted.isna().sum())
        })

    # Moisture: allow High and numeric values such as 12%
    values = df["MOISTURE"].fillna("").str.strip()
    non_blank = values != ""

    moisture_numeric = (
        values[non_blank]
        .str.replace("%", "", regex=False)
    )

    invalid_moisture = (
        moisture_numeric.str.lower() != "high"
    ) & pd.to_numeric(
        moisture_numeric,
        errors="coerce"
    ).isna()

    results.append({
        "file_name": file.name,
        "column_name": "MOISTURE",
        "non_blank_values": int(non_blank.sum()),
        "invalid_values": int(invalid_moisture.sum())
    })

    # Date check: diagnostic only, day-first interpretation
    for column in date_columns:
        values = df[column].fillna("").str.strip()
        non_blank = values != ""

        parsed = pd.to_datetime(
            values[non_blank],
            errors="coerce",
            dayfirst=True
        )

        results.append({
            "file_name": file.name,
            "column_name": column,
            "non_blank_values": int(non_blank.sum()),
            "invalid_values": int(parsed.isna().sum())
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

output_folder = Path("data/quality_reports")
output_folder.mkdir(parents=True, exist_ok=True)

report.to_csv(
    output_folder / "data_type_validation_report.csv",
    index=False
)

print("\nReport saved successfully.")
