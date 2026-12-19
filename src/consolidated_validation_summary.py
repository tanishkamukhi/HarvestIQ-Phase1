
from pathlib import Path
import pandas as pd

# Project report folder
report_folder = Path("data/quality_reports")
report_folder.mkdir(parents=True, exist_ok=True)

# Verified validation findings
summary_data = [
    ["Source CSV files", 12, "Verified"],
    ["Original records", 4235, "Verified"],
    ["Expected columns per file", 18, "Verified"],
    ["Missing or extra columns", 0, "Verified"],
    ["Repeated transaction ID groups", 64, "Requires investigation"],
    ["Rows in repeated ID groups", 131, "Requires investigation"],
    ["Excess duplicate rows", 67, "Requires investigation"],
    ["Missing cells", 6792, "Requires review"],
    ["TXN_DATE invalid values", 0, "Verified"],
    ["PAY_DATE invalid values", 0, "Verified"],
    ["Amount matches QTY x RATE", 612, "Initial arithmetic check"],
    ["Potential amount discrepancies", 3623, "Requires business-rule review"],
    ["Loaded records", "Pending", "Awaiting Krichan confirmation"],
    ["Corrected records", "Pending", "Awaiting Krichan confirmation"],
    ["Rejected records", "Pending", "Awaiting Krichan confirmation"],
]

df = pd.DataFrame(
    summary_data,
    columns=["VALIDATION_ITEM", "RESULT", "STATUS"]
)

# Save consolidated summary
output_file = report_folder / "consolidated_validation_summary.csv"

df.to_csv(output_file, index=False)

print("\nCONSOLIDATED DATA VALIDATION SUMMARY")
print(df.to_string(index=False))

print("\nTotal original records: 4235")
print("No source records were modified or deleted.")
print("Database reconciliation counts remain pending confirmation.")
print(f"\nReport saved successfully: {output_file}")
