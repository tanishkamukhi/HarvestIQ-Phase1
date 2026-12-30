
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent.parent
import pandas as pd

DATA_FOLDER = PROJECT_DIR / "data" / "raw"
csv_files = sorted(DATA_FOLDER.glob("*.csv"))

frames = []

for file in csv_files:
    df = pd.read_csv(file, dtype=str)

    selected = df[
        ["DEDUCTION_KG", "UNIT", "MOISTURE"]
    ].copy()

    selected["DEDUCTION_KG"] = (
        selected["DEDUCTION_KG"].fillna("").str.strip()
    )
    selected["UNIT"] = selected["UNIT"].fillna("").str.strip()
    selected["MOISTURE"] = selected["MOISTURE"].fillna("").str.strip()

    frames.append(selected)

all_data = pd.concat(frames, ignore_index=True)

summary = (
    all_data.groupby(
        ["DEDUCTION_KG", "UNIT", "MOISTURE"],
        dropna=False
    )
    .size()
    .reset_index(name="row_count")
    .sort_values(
        ["DEDUCTION_KG", "UNIT", "MOISTURE"]
    )
)

print("\nDEDUCTION, UNIT AND MOISTURE PROFILE")
print(summary.to_string(index=False))

output_folder = PROJECT_DIR / "data" / "quality_reports"
output_folder.mkdir(parents=True, exist_ok=True)

summary.to_csv(
    output_folder / "deduction_business_profile.csv",
    index=False
)

print("\nReport saved successfully.")
