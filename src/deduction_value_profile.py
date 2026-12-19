
from pathlib import Path
import pandas as pd

DATA_FOLDER = Path("data/raw")
csv_files = sorted(DATA_FOLDER.glob("*.csv"))

all_values = []

for file in csv_files:
    df = pd.read_csv(file, dtype=str)

    values = df["DEDUCTION_KG"].fillna("").str.strip()

    for value, count in values.value_counts().items():
        all_values.append({
            "file_name": file.name,
            "value": value if value else "[BLANK]",
            "count": int(count)
        })

report = pd.DataFrame(all_values)

summary = (
    report.groupby("value", as_index=False)["count"]
    .sum()
    .sort_values("count", ascending=False)
)

print("\nDEDUCTION_KG VALUE PROFILE")
print(summary.to_string(index=False))

print("\nTOTAL VALUES:",
      summary["count"].sum())

output_folder = Path("data/quality_reports")
output_folder.mkdir(parents=True, exist_ok=True)

summary.to_csv(
    output_folder / "deduction_value_profile.csv",
    index=False
)

print("\nReport saved successfully.")
