
from pathlib import Path
import pandas as pd

data_folder = Path("data/raw")
csv_files = sorted(data_folder.glob("*.csv"))

frames = []

for file in csv_files:
    df = pd.read_csv(file, dtype=str)

    required_columns = ["TXN_NO", "QTY", "UNIT", "RATE", "AMOUNT"]

    missing = [col for col in required_columns if col not in df.columns]

    if missing:
        print(f"Skipping {file.name}: missing columns {missing}")
        continue

    selected = df[required_columns].copy()
    selected["SOURCE_FILE"] = file.name
    frames.append(selected)

if not frames:
    raise ValueError("No CSV files with the required columns were found.")

all_data = pd.concat(frames, ignore_index=True)

for col in ["QTY", "RATE", "AMOUNT"]:
    all_data[col] = pd.to_numeric(all_data[col], errors="coerce")

all_data["EXPECTED_AMOUNT"] = all_data["QTY"] * all_data["RATE"]

all_data["DIFFERENCE"] = (
    all_data["AMOUNT"] - all_data["EXPECTED_AMOUNT"]
)

def classify(row):
    if pd.isna(row["QTY"]) or pd.isna(row["RATE"]) or pd.isna(row["AMOUNT"]):
        return "Missing or non-numeric value"

    if abs(row["DIFFERENCE"]) <= 0.01:
        return "Matches QTY x RATE"

    return "Amount discrepancy"

all_data["VALIDATION_STATUS"] = all_data.apply(classify, axis=1)

summary = (
    all_data.groupby("VALIDATION_STATUS")
    .size()
    .reset_index(name="ROW_COUNT")
)

print("\nAMOUNT VALIDATION SUMMARY")
print(summary.to_string(index=False))

print("\nTOTAL ROWS:", len(all_data))

output_folder = Path("data/quality_reports")
output_folder.mkdir(parents=True, exist_ok=True)

summary.to_csv(
    output_folder / "amount_validation_summary.csv",
    index=False
)

print("\nReport saved successfully.")
print("Note: No source data was modified.")
