
from pathlib import Path
import pandas as pd

try:
    from .numeric_normalization import normalize_numeric
except ImportError:  # Direct execution: python src/column_validation.py
    from numeric_normalization import normalize_numeric

# Project folders
PROJECT_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = PROJECT_DIR / "data" / "raw"
CONFIG_FILE = PROJECT_DIR / "config" / "validation_rules.csv"
REPORT_DIR = PROJECT_DIR / "data" / "quality_reports"

REPORT_DIR.mkdir(parents=True, exist_ok=True)


# Read validation rules
def load_validation_rules():
    rules = pd.read_csv(CONFIG_FILE, dtype=str).fillna("")
    rules["required"] = rules["required"].str.strip().str.lower()
    return rules


# Validate one column
def validate_column(df, rule):
    column = rule["column_name"]
    validation_type = rule["validation_type"].strip().lower()
    required = rule["required"] == "yes"

    if column not in df.columns:
        return {
            "column_name": column,
            "status": "FAIL",
            "total_rows": len(df),
            "blank_values": 0,
            "invalid_values": 0,
            "reason": "Column missing from input file"
        }

    values = df[column].astype("string").str.strip()

    blank = values.isna() | values.eq("")
    blank_count = int(blank.sum())
    present = values[~blank]

    invalid_count = 0
    review_required = False
    reason = "Validation passed"

    # Required fields must not be empty
    if validation_type == "not_empty":
        invalid_count = blank_count

    # Optional text fields
    elif validation_type == "text":
        invalid_count = 0

    # Numeric validation
    elif validation_type == "numeric":
        converted = normalize_numeric(present)
        invalid_count = int(converted.isna().sum())

    # Date validation
    elif validation_type == "date":
        parsed = pd.to_datetime(
            present,
            format="mixed",
            dayfirst=True,
            errors="coerce"
        )
        invalid_count = int(parsed.isna().sum())

    # Unit/category validation
    elif validation_type == "category":
        known_units = ["kg", "man", "qtl"]
        unfamiliar = ~present.str.lower().isin(known_units)

        if unfamiliar.any():
            review_required = True
            reason = (
                f"{int(unfamiliar.sum())} unfamiliar UNIT values "
                "need business review"
            )

    # Moisture validation
    elif validation_type == "moisture":
        normalized = (
            present.str.replace("%", "", regex=False).str.strip()
        )

        is_high = normalized.str.lower().eq("high")
        numeric = pd.to_numeric(normalized, errors="coerce")

        invalid_count = int((~is_high & numeric.isna()).sum())

    # Deduction validation
    elif validation_type == "deduction":
        normalized = (
            present.str.replace(",", "", regex=False).str.strip()
        )

        # Identify percentage values
        percentage_mask = normalized.str.fullmatch(
            r"-?\d+(?:\.\d+)?\s*%"
        )

        percentage_values = pd.to_numeric(
            normalized.str.replace("%", "", regex=False).str.strip(),
            errors="coerce"
        )

        # Accept percentages from 0% to 100%, inclusive
        valid_percentage = (
            percentage_mask
            & percentage_values.between(0, 100)
        )

        # Validate numeric values separately
        numeric_values = pd.to_numeric(
            normalized.where(~percentage_mask),
            errors="coerce"
        )

        invalid_percentage = (
            percentage_mask & ~valid_percentage
        )

        invalid_numeric = (
            ~percentage_mask
            & (numeric_values.isna() | numeric_values.lt(0))
        )

        invalid_count = int(
            (invalid_percentage | invalid_numeric).sum()
        )

        # Positive numeric values need business confirmation
        numeric_unit_unconfirmed = (
            ~percentage_mask
            & numeric_values.notna()
            & numeric_values.gt(0)
        )

        if numeric_unit_unconfirmed.any():
            review_required = True
            reason = (
                f"{int(numeric_unit_unconfirmed.sum())} positive "
                "numeric values have unconfirmed units"
            )

    else:
        invalid_count = len(present)
        reason = "Unknown validation rule"

    # Set clear validation failure reasons
    if validation_type == "not_empty" and required and blank_count > 0:
        reason = "Required values are blank"
    elif required and blank_count > 0 and invalid_count > 0:
        reason = "Required values are blank and invalid values found"
    elif required and blank_count > 0:
        reason = "Required values are blank"
    elif invalid_count > 0:
        reason = "Invalid values found"

    # Determine validation status
    status = "PASS"

    if (required and blank_count > 0) or invalid_count > 0:
        status = "FAIL"
    elif review_required:
        status = "REVIEW"

    return {
        "column_name": column,
        "status": status,
        "total_rows": len(df),
        "blank_values": blank_count,
        "invalid_values": invalid_count,
        "reason": reason
    }


# Run validation for every monthly file
def main():
    rules = load_validation_rules()

    files = sorted(RAW_DIR.glob("SCGP_kapas_*.csv"))

    if len(files) != 12:
        raise ValueError(
            f"Expected 12 monthly files, found {len(files)}"
        )

    all_results = []

    print(f"Validation rules loaded: {len(rules)}")
    print(f"Monthly files found: {len(files)}")

    for file in files:
        print(f"\nProcessing: {file.name}")

        df = pd.read_csv(file, dtype=str)

        for _, rule in rules.iterrows():
            result = validate_column(df, rule)
            result["file_name"] = file.name

            all_results.append(result)

            print(
                f"{result['column_name']}: "
                f"{result['status']} | "
                f"Blank: {result['blank_values']} | "
                f"Invalid: {result['invalid_values']} | "
                f"{result['reason']}"
            )

    # Create validation report
    report = pd.DataFrame(all_results)

    output_file = REPORT_DIR / "column_validation_report.csv"
    report.to_csv(output_file, index=False)

    # Stop pipeline only if checks FAIL
    failed_checks = report[report["status"] == "FAIL"]

    if not failed_checks.empty:
        print("\nCOLUMN VALIDATION FAILED")

        print(
            failed_checks[
                ["file_name", "column_name", "reason"]
            ].to_string(index=False)
        )

        raise ValueError(
            f"Column validation failed: "
            f"{len(failed_checks)} checks. Pipeline stopped."
        )

    # Display validation summary
    print("\nCOLUMN VALIDATION SUMMARY")
    print(report.groupby("status").size().to_string())

    print(f"\nTotal column checks: {len(report)}")
    print(f"Report saved: {output_file}")


if __name__ == "__main__":
    main()
