# Week 2 â€“ Data Validation Report

## 1. Project Overview

**Project:** HarvestIQ â€“ Phase 1
**Workstream:** Data Foundation and Market Analytics
**Task:** Data Validation
**Repository:** https://github.com/tanishkamukhi/HarvestIQ-Phase1
**Working Branch:** `ansa-data-quality-validation`
**Validation code commit:** Current branch HEAD; see the latest commit in PR #5 history.

This report documents the data validation activities completed for the HarvestIQ Phase 1 project. The work focuses on checking the consistency, completeness, structure, and quality of the monthly agricultural transaction datasets.

## 2. Objective

The main objectives of the data validation task were:

- Verify the structure of the monthly CSV files.
- Check whether all expected columns are present.
- Identify unexpected or additional columns.
- Validate data types and field values using the configured validation rules.
- Identify missing values and duplicate transaction IDs.
- Generate validation reports for further investigation.
- Run automated unit tests to verify the validation logic.
- Ensure that the validation pipeline executes successfully.

## 3. Dataset Overview

The validation process covered 12 monthly CSV files.

**Dataset summary:**

| Description | Result |
|---|---:|
| Monthly CSV files processed | 12 |
| Total records processed | 4,235 |
| Expected columns per file | 18 |
| Missing columns identified | 0 |
| Extra columns identified | 0 |
| Total duplicate transaction ID rows | 131 |

The monthly files covered December 2025 to November 2026.

## 4. Column Validation

The expected dataset structure was checked against all 12 monthly files.

The validation process verified:

- Presence of expected columns.
- Unexpected or additional columns.
- Column-level validation rules.
- Numeric and date-related values.
- Fields requiring further review.

**Column validation summary:**

| Status | Count |
|---|---:|
| PASS | 204 |
| REVIEW | 12 |
| FAIL | 0 |
| **Total checks** | **216** |

All 12 monthly files contained the expected columns, and no additional columns were identified.

The 12 REVIEW results relate to positive numeric values in `DEDUCTION_KG`. Their interpretation and units require business clarification before they can be treated as fully validated.

## 5. Missing Values and Duplicate Transaction Investigation

### 5.1 Missing Values

Missing-value counts were calculated for each monthly CSV file.

The validation process records the total number of missing values for each file in the generated quality report.

Missing values require further assessment to determine whether they are acceptable, optional, or require correction based on the business rules.

### 5.2 Duplicate Transaction IDs

Duplicate transaction IDs were identified using the `TXN_NO` field.

**Monthly duplicate ID results:**

| Monthly file | Duplicate ID rows |
|---|---:|
| December 2025 | 10 |
| January 2026 | 8 |
| February 2026 | 16 |
| March 2026 | 16 |
| April 2026 | 10 |
| May 2026 | 14 |
| June 2026 | 12 |
| July 2026 | 7 |
| August 2026 | 8 |
| September 2026 | 10 |
| October 2026 | 10 |
| November 2026 | 10 |
| **Total** | **131** |

A total of 131 rows were identified as participating in duplicate transaction IDs across the monthly files.

These records have been identified for further investigation. They should not be automatically deleted because the business meaning of repeated transaction IDs must first be confirmed.


### 5.3 Verified File-Wise Row Reconciliation

The DuckDB build independently counts each source CSV and compares that count
with its rows in `clean_transactions`. All 4,235 source rows are retained; no
row is dropped for a missing value, invalid value or repeated transaction ID.

| Source file | Source rows | Loaded rows | Difference |
|---|---:|---:|---:|
| SCGP_kapas_2025_12.csv | 563 | 563 | 0 |
| SCGP_kapas_2026_01.csv | 685 | 685 | 0 |
| SCGP_kapas_2026_02.csv | 532 | 532 | 0 |
| SCGP_kapas_2026_03.csv | 326 | 326 | 0 |
| SCGP_kapas_2026_04.csv | 195 | 195 | 0 |
| SCGP_kapas_2026_05.csv | 131 | 131 | 0 |
| SCGP_kapas_2026_06.csv | 86 | 86 | 0 |
| SCGP_kapas_2026_07.csv | 124 | 124 | 0 |
| SCGP_kapas_2026_08.csv | 228 | 228 | 0 |
| SCGP_kapas_2026_09.csv | 321 | 321 | 0 |
| SCGP_kapas_2026_10.csv | 461 | 461 | 0 |
| SCGP_kapas_2026_11.csv | 583 | 583 | 0 |
| **Total** | **4,235** | **4,235** | **0** |

The generated summary is `data/quality_reports/row_reconciliation.csv` (local,
ignored by Git because it is derived from confidential client data). The current
slice contains 464 `High` moisture rows; the clean table maps these to 12% and
sets `high_moisture_flag`, without applying APMC rate normalization.

## 6. Automated Unit Testing

Automated unit tests were executed to verify the validation rules and related data-quality checks.

**Command executed:**

```powershell
.\.venv\Scripts\python.exe -m unittest discover -v
```

Fresh terminal result:

```text
Ran 25 tests in 0.120s
OK
```

**Test execution summary:**

| Description | Result |
|---|---:|
| Tests executed | 25 |
| Passed | 25 |
| Failed | 0 |
| Errors | 0 |
| Execution time | 0.120 seconds |

The tests covered:

- Invalid and valid dates.
- Missing and required columns.
- Invalid numeric values.
- Moisture value validation.
- Deduction value validation.
- Percentage validation.
- Blank and missing values.
- Positive numeric deduction values requiring review.
- Unfamiliar units requiring review.
- Mixed date formats.

All 25 automated tests passed successfully.

## 7. Complete Validation Pipeline Execution

The complete validation pipeline was executed successfully after the review corrections using the following command:

```powershell
.\.venv\Scripts\python.exe .\src\data_validation.py
```

The pipeline performed the column validation process and monthly file validation.

**Fresh execution results:**

- 18 validation rules were loaded.
- 12 monthly CSV files were found.
- All 12 files were processed.
- Column validation completed with 204 PASS, 12 REVIEW, and 0 FAIL results.
- No missing or extra columns were identified.
- A total of 4,235 records were processed.
- Duplicate transaction ID rows were identified for further investigation.
- Both validation reports were generated successfully.

Fresh terminal summary:

```text
Validation rules loaded: 18
Monthly files found: 12
COLUMN VALIDATION SUMMARY: PASS 204, REVIEW 12
Total column checks: 216
DATA QUALITY ASSESSMENT COMPLETE
Files processed: 12
Total rows: 4235
```

**Generated reports:**

```text
data/quality_reports/column_validation_report.csv
data/quality_reports/initial_quality_report.csv
```

The complete pipeline executed successfully in the local development environment.

## 8. Validation Module

The main validation module is:

```text
src/data_validation.py
```

The module includes:

- Expected column definitions.
- Monthly CSV file discovery.
- Monthly dataset loading.
- Missing and extra column checks.
- Missing-value calculations.
- Duplicate transaction ID identification.
- Quality report generation.

The `validate_files()` function is defined in `src/data_validation.py` and is called from the main execution block.

The column validation function is imported from `column_validation` and executed before the monthly file validation process.

The local pipeline execution confirmed that both validation stages ran successfully.

## 9. Git and Pull Request Status

**Repository:** HarvestIQ-Phase1

**Working branch:**

```text
ansa-data-quality-validation
```

**Validation code commit:**

```text
Current branch HEAD; see the latest commit in PR #5 history.
```

**Pull Request:** PR #5

https://github.com/tanishkamukhi/HarvestIQ-Phase1/pull/5

The corrections are committed locally and are being pushed to the existing PR #5 branch.

## 10. Pending Review and Business Clarifications

The following points require further investigation or confirmation:

1. **Duplicate transaction IDs:** Confirm whether repeated `TXN_NO` values represent legitimate multiple records or duplicate transactions.
2. **DEDUCTION_KG interpretation:** Confirm the expected units and business meaning of positive numeric deduction values.
3. **Missing values:** Confirm which fields are mandatory and which fields can legitimately remain blank.
4. **Quantity and unit interpretation:** Confirm the business rules for quantity and unit fields before applying any standardization.
5. **Data corrections:** Any changes to source records should be based on confirmed business rules rather than assumptions.

These items are documented for further discussion with the project team.

## 11. Conclusion

The Week 2 data validation activities covered all 12 monthly CSV files, containing a total of 4,235 records.

The validation pipeline successfully checked the expected dataset structure, executed the configured validation rules, identified missing values and duplicate transaction IDs, and generated the required quality reports.

The automated test suite completed successfully, with all 25 tests passing and no failures or errors.

The latest client feedback requires a revised design response. Data validation can confirm row accounting and quality checks; the recorded-rate-only assumption and release conditions are documented in the Decision Log and remain subject to the client/project contact's confirmation.

Further investigation is required for the identified duplicate transaction IDs and business-rule clarifications, particularly the interpretation of `DEDUCTION_KG`.

The data validation work provides a structured quality-checking foundation for the next stages of the HarvestIQ Phase 1 data pipeline.

## 12. Review Corrections

- Numeric parsing accepts correctly grouped thousands separators and rejects malformed comma placement instead of silently removing commas.
- Rate threshold categories are disabled until a client-approved threshold is configured separately for each unit using `RATE_THRESHOLD_KG`, `RATE_THRESHOLD_MAN`, or `RATE_THRESHOLD_QTL`.
- Duplicate transaction hashes are truncated SHA-256 pseudonyms and do not provide strong anonymization; detailed row reports require restricted access.
- Validation scripts resolve input and output paths from the project root.
- Fresh verification: `python -m unittest discover -v` completed with 25 tests passing. `python src/data_validation.py` completed successfully, processing 12 files and 4,235 rows and generating both reports. The full terminal logs are available in the session output for this run.

