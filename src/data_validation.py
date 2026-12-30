
from pathlib import Path
import pandas as pd
try:
    from .column_validation import main as run_column_validation
except ImportError:  # Direct execution: python src/data_validation.py
    from column_validation import main as run_column_validation

# Project directory
PROJECT_DIR = Path(__file__).resolve().parent.parent

# Input directory
RAW_DIR = PROJECT_DIR / "data" / "raw"

# Report directory
REPORT_DIR = PROJECT_DIR / "data" / "quality_reports"
REPORT_DIR.mkdir(parents=True, exist_ok=True)

# Expected columns from client CSV files
EXPECTED_COLUMNS = [
    "TXN_NO", "TXN_DATE", "TYPE", "PARTY_CODE",
    "PARTY_NAME", "MOBILE", "VILLAGE", "VARIETY",
    "GRADE", "QTY", "UNIT", "RATE", "AMOUNT",
    "MARKET", "PAY_DATE", "REMARKS", "MOISTURE",
    "DEDUCTION_KG"
]


def validate_files():

    files = sorted(RAW_DIR.glob("SCGP_kapas_*.csv"))

    if len(files) != 12:
        raise ValueError(
            f"Expected 12 monthly files, found {len(files)}"
        )

    monthly_results = []
    total_rows = 0

    for file in files:

        df = pd.read_csv(file, dtype=str)

        original_rows = len(df)
        total_rows += original_rows

        # Check column structure
        missing_columns = [
            col for col in EXPECTED_COLUMNS
            if col not in df.columns
        ]

        extra_columns = [
            col for col in df.columns
            if col not in EXPECTED_COLUMNS
        ]

        # Count missing values
        missing_counts = df.isna().sum()

        # Check duplicate transaction IDs
        duplicate_ids = (
            df["TXN_NO"].duplicated(keep=False).sum()
            if "TXN_NO" in df.columns else 0
        )

        # Store summary only, never personal data
        monthly_results.append({
            "file": file.name,
            "total_rows": original_rows,
            "missing_columns": len(missing_columns),
            "extra_columns": len(extra_columns),
            "duplicate_id_rows": int(duplicate_ids),
            "missing_values_total": int(
                missing_counts.sum()
            )
        })

        print(f"Processed: {file.name}")
        print(f"Rows: {original_rows}")
        print(f"Missing columns: {missing_columns}")
        print(f"Extra columns: {extra_columns}")
        print(f"Duplicate ID rows: {duplicate_ids}")
        print("-" * 45)

    # Save monthly quality report
    report = pd.DataFrame(monthly_results)

    report.to_csv(
        REPORT_DIR / "initial_quality_report.csv",
        index=False
    )

    print("\nDATA QUALITY ASSESSMENT COMPLETE")
    print(f"Files processed: {len(files)}")
    print(f"Total rows: {total_rows}")
    print(
        "Report saved:",
        REPORT_DIR / "initial_quality_report.csv"
    )


if __name__ == "__main__":
    run_column_validation()
    validate_files()
