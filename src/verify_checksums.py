import hashlib
import pandas as pd
from pathlib import Path

RAW_DIR = Path("data/raw")
REPORT_DIR = Path("reports")

REPORT_DIR.mkdir(exist_ok=True)


def calculate_checksum(file_path):
    """Calculate SHA-256 checksum of a file."""
    sha256 = hashlib.sha256()

    with open(file_path, "rb") as file:
        for chunk in iter(lambda: file.read(4096), b""):
            sha256.update(chunk)

    return sha256.hexdigest()


results = []

print("\nHARVESTIQ - SOURCE FILE CHECKSUM REPORT\n")

for file_path in sorted(RAW_DIR.glob("*.csv")):

    checksum_before = calculate_checksum(file_path)

    # Read the file to verify it remains accessible.
    pd.read_csv(file_path)

    checksum_after = calculate_checksum(file_path)

    status = (
        "PASS"
        if checksum_before == checksum_after
        else "REVIEW"
    )

    results.append({
        "filename": file_path.name,
        "checksum_before": checksum_before,
        "checksum_after": checksum_after,
        "status": status
    })

    print(f"{file_path.name}: {status}")

# Save checksum report
df = pd.DataFrame(results)

df.to_csv(
    REPORT_DIR / "checksum_verification_report.csv",
    index=False
)

print("\nTOTAL FILES:", len(df))
print("PASSED:", (df["status"] == "PASS").sum())
print("REVIEW:", (df["status"] == "REVIEW").sum())

print("\nReport saved:")
print("reports/checksum_verification_report.csv")