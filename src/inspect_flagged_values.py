
from pathlib import Path
import pandas as pd

DATA_FOLDER = Path("data/raw")
csv_files = sorted(DATA_FOLDER.glob("*.csv"))

columns_to_inspect = [
    "TXN_DATE",
    "PAY_DATE",
    "DEDUCTION_KG"
]

for file in csv_files:
    df = pd.read_csv(file, dtype=str)

    for column in columns_to_inspect:
        values = df[column].fillna("").str.strip()
        values = values[values != ""]

        if column in ["TXN_DATE", "PAY_DATE"]:
            parsed = pd.to_datetime(
                values,
                errors="coerce",
                dayfirst=True
            )
            flagged = values[parsed.isna()]

        else:
            # Remove % temporarily to inspect numeric values
            cleaned = values.str.replace("%", "", regex=False)
            numeric = pd.to_numeric(cleaned, errors="coerce")
            flagged = values[numeric.isna()]

        if len(flagged) > 0:
            print(f"\nFILE: {file.name}")
            print(f"COLUMN: {column}")
            print(f"FLAGGED VALUE COUNTS:")
            print(flagged.value_counts().head(15).to_string())
            print("Total flagged:", len(flagged))

print("\nInspection completed.")
