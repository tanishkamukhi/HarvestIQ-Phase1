
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent.parent
import pandas as pd

DATA_FOLDER = PROJECT_DIR / "data" / "raw"

csv_files = sorted(DATA_FOLDER.glob("*.csv"))

columns_to_inspect = [
    "TXN_DATE",
    "PAY_DATE",
    "DEDUCTION_KG"
]

for file in csv_files:
    df = pd.read_csv(file, dtype=str)

    for column in columns_to_inspect:

        if column not in df.columns:
            print(f"\nFILE: {file.name}")
            print(f"WARNING: Column {column} not found.")
            continue

        values = df[column].fillna("").str.strip()
        values = values[values != ""]

        if column in ["TXN_DATE", "PAY_DATE"]:

            # Support mixed date formats using day-first parsing.
            parsed = pd.to_datetime(
                values,
                errors="coerce",
                format="mixed",
                dayfirst=True
            )

            flagged = values[parsed.isna()]

        else:
            # Remove commas and percentage symbols for inspection.
            cleaned = (
                values
                .str.replace(",", "", regex=False)
                .str.replace("%", "", regex=False)
                .str.strip()
            )

            numeric = pd.to_numeric(
                cleaned,
                errors="coerce"
            )

            flagged = values[numeric.isna()]

        if len(flagged) > 0:
            print(f"\nFILE: {file.name}")
            print(f"COLUMN: {column}")
            print("FLAGGED VALUE COUNTS:")
            print(
                flagged.value_counts()
                .head(15)
                .to_string()
            )
            print("Total flagged:", len(flagged))

print("\nInspection completed.")
