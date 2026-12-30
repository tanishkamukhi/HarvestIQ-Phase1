
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent.parent
import pandas as pd

DATA_FOLDER = PROJECT_DIR / "data" / "raw"
csv_files = sorted(DATA_FOLDER.glob("*.csv"))

columns_to_check = [
    "TYPE",
    "VARIETY",
    "GRADE",
    "UNIT",
    "MARKET",
    "MOISTURE"
]

all_data = []

for file in csv_files:
    df = pd.read_csv(file, dtype=str)

    for column in columns_to_check:
        values = (
            df[column]
            .fillna("")
            .str.strip()
        )

        for value, count in values.value_counts().items():
            all_data.append({
                "column_name": column,
                "value": value if value else "[BLANK]",
                "count": int(count)
            })

report = pd.DataFrame(all_data)

summary = (
    report.groupby(
        ["column_name", "value"], as_index=False
    )["count"].sum()
    .sort_values(["column_name", "value"])
)

print("\nCOLUMN VALUE PROFILE")
print(summary.to_string(index=False))

output_folder = PROJECT_DIR / "data" / "quality_reports"
output_folder.mkdir(parents=True, exist_ok=True)

summary.to_csv(
    output_folder / "column_value_profile.csv",
    index=False
)

print("\nReport saved successfully.")
