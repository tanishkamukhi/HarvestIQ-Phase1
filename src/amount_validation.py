
from pathlib import Path
import pandas as pd

DATA_FOLDER = Path("data/raw")
OUTPUT_FOLDER = Path("data/quality_reports")

REQUIRED_COLUMNS = ["QTY", "UNIT", "RATE", "AMOUNT"]


def normalize_numeric(values):
    """
    Normalize numeric text for validation without changing source values.
    Handles comma-separated numbers and surrounding whitespace.
    """
    normalized = (
        values.astype("string")
        .str.strip()
        .str.replace(",", "", regex=False)
    )

    return pd.to_numeric(normalized, errors="coerce")


def main():
    csv_files = sorted(DATA_FOLDER.glob("*.csv"))

    if not csv_files:
        print("No source CSV files found.")
        return

    frames = []

    for file in csv_files:
        df = pd.read_csv(file, dtype=str)

        missing = [
            col for col in REQUIRED_COLUMNS
            if col not in df.columns
        ]

        if missing:
            print(f"Skipping {file.name}: missing columns {missing}")
            continue

        selected = df[REQUIRED_COLUMNS].copy()
        selected["SOURCE_FILE"] = file.name
        frames.append(selected)

    if not frames:
        raise ValueError(
            "No CSV files with the required columns were found."
        )

    all_data = pd.concat(frames, ignore_index=True)

    # Preserve original source values and create separate numeric copies.
    for col in ["QTY", "RATE", "AMOUNT"]:
        all_data[f"{col}_NUMERIC"] = normalize_numeric(
            all_data[col]
        )

    # Preliminary diagnostic only.
    # The actual business formula has not yet been confirmed.
    all_data["PRELIMINARY_AMOUNT"] = (
        all_data["QTY_NUMERIC"] * all_data["RATE_NUMERIC"]
    )

    all_data["DIFFERENCE"] = (
        all_data["AMOUNT_NUMERIC"]
        - all_data["PRELIMINARY_AMOUNT"]
    )

    def classify(row):
        if (
            pd.isna(row["QTY_NUMERIC"])
            or pd.isna(row["RATE_NUMERIC"])
            or pd.isna(row["AMOUNT_NUMERIC"])
        ):
            return "Missing or non-numeric value"

        if abs(row["DIFFERENCE"]) <= 0.01:
            return "Matches preliminary QTY x RATE check"

        return (
            "Potential discrepancy - "
            "business formula unconfirmed"
        )

    all_data["VALIDATION_STATUS"] = all_data.apply(
        classify, axis=1
    )

    summary = (
        all_data.groupby("VALIDATION_STATUS")
        .size()
        .reset_index(name="ROW_COUNT")
    )

    print("\nPRELIMINARY AMOUNT VALIDATION SUMMARY")
    print(summary.to_string(index=False))

    print("\nTOTAL ROWS:", len(all_data))

    print(
        "\nIMPORTANT: QTY x RATE is used only as a preliminary "
        "diagnostic check."
    )
    print(
        "Mismatches are potential discrepancies, not confirmed errors."
    )
    print(
        "The actual business amount formula requires client confirmation."
    )
    print("Original source values are preserved.")
    print("No source data was modified.")

    OUTPUT_FOLDER.mkdir(parents=True, exist_ok=True)

    summary.to_csv(
        OUTPUT_FOLDER / "amount_validation_summary.csv",
        index=False
    )

    print("\nSummary report saved successfully.")


if __name__ == "__main__":
    main()
