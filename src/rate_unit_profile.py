
from pathlib import Path
import pandas as pd

data_folder = Path("data/raw")
csv_files = sorted(data_folder.glob("*.csv"))

frames = []

for file in csv_files:
    df = pd.read_csv(file, dtype=str)

    selected = df[["UNIT", "RATE"]].copy()
    selected["UNIT"] = selected["UNIT"].fillna("").str.strip()
    selected["RATE"] = selected["RATE"].fillna("").str.strip()

    frames.append(selected)

all_data = pd.concat(frames, ignore_index=True)

all_data["RATE_NUMERIC"] = pd.to_numeric(
    all_data["RATE"], errors="coerce"
)

all_data["RATE_STATUS"] = all_data["RATE_NUMERIC"].apply(
    lambda x: "Blank or non-numeric" if pd.isna(x) else "Numeric"
)

summary = (
    all_data.groupby("UNIT", dropna=False)
    .agg(
        total_rows=("RATE", "size"),
        blank_or_invalid=("RATE_STATUS",
                          lambda x: (x == "Blank or non-numeric").sum()),
        minimum_rate=("RATE_NUMERIC", "min"),
        maximum_rate=("RATE_NUMERIC", "max"),
        below_3000=("RATE_NUMERIC", lambda x: (x < 3000).sum()),
        at_least_3000=("RATE_NUMERIC", lambda x: (x >= 3000).sum())
    )
    .reset_index()
)

print("\nCOMPACT RATE SUMMARY BY UNIT")
print(summary.to_string(index=False))

output_folder = Path("data/quality_reports")
output_folder.mkdir(parents=True, exist_ok=True)

summary.to_csv(
    output_folder / "rate_unit_summary.csv",
    index=False
)

print("\nSummary saved successfully.")
