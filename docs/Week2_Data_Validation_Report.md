# HarvestIQ Phase 1 – Week 2 Data Validation Report

**Reporting Period:** 19–25 December 2026
**Role:** Data Validation
**Repository:** https://github.com/tanishkamukhi/HarvestIQ-Phase1
**Branch:** `ansa-data-quality-validation`
**Latest pushed commit:** `f3364b5` – Address data validation review feedback
**Report status:** Updated with latest local test and pipeline results

---

## 1. Objective

The objective of Week 2 was to validate the monthly purchase CSV files, identify data-quality issues, investigate duplicate transaction records, implement validation rules and document records requiring further review.

The original source data must remain unchanged. Records should not be excluded or deleted without approved business criteria.

## 2. Data Validation Implementation

Validation work covers 12 monthly purchase CSV files and the documented 18 source columns.

The validation modules cover:

- Required and missing values.
- Column structure and data types.
- Numeric value validation.
- Date validation.
- Moisture value validation.
- Deduction value validation.
- UNIT value inspection.
- Duplicate transaction investigation.
- Amount and quantity consistency checks.

The validation pipeline was executed successfully against all 12 monthly CSV files.

## 3. Code Review Corrections and Updates

The following validation improvements and review-related corrections have been implemented:

1. Unfamiliar UNIT values are flagged for REVIEW instead of automatically passing.
2. DEDUCTION_KG validation has been aligned across the relevant validation modules.
3. Duplicate transaction IDs are investigated separately within individual files and across files.
4. Comma-separated numeric values are normalized for validation while preserving original source values.
5. Mixed date formats are handled during flagged-value inspection.
6. Positive numeric DEDUCTION_KG values with unconfirmed units are now flagged for REVIEW in column-level validation.

The latest local changes have been tested. They have not yet been committed and pushed as of this report update.

## 4. DEDUCTION_KG Validation

The validation distinguishes the following cases:

| Input category | Validation result |
|---|---|
| Percentage between 0% and 100% | Valid percentage |
| Percentage above 100% | Invalid percentage range |
| Negative percentage | Invalid negative percentage |
| Zero numeric value | Zero deduction – PASS |
| Negative numeric value | Invalid negative numeric |
| Positive numeric value | Unit unconfirmed – REVIEW |
| Invalid text | Invalid format |

Positive numeric values are not assigned an assumed unit. They remain flagged for business confirmation.

The updated column validation now marks positive numeric values with unconfirmed units as REVIEW instead of PASS.

## 5. Duplicate Transaction Investigation

The duplicate investigation was updated to distinguish within-file duplicates from cross-file duplicates.

### Actual investigation output

| Metric | Result |
|---|---:|
| Within-file duplicate groups | 64 |
| Rows in duplicate groups | 131 |
| Excess duplicate rows | 67 |
| Cross-file duplicate groups | 0 |

Original purchase records were preserved.

Duplicate investigation records are kept separate from test-transaction identification. No transaction is classified as a test record without approved criteria.

## 6. Amount Validation

Numeric normalization was implemented for quantity, rate and amount values.

The original source columns are preserved, and separate normalized numeric values are used for validation.

### Preliminary QTY × RATE comparison

| Result | Rows |
|---|---:|
| Preliminary matches | 612 |
| Potential discrepancies | 3,623 |
| Total rows | 4,235 |

**Important:** The QTY × RATE calculation is preliminary. The official business formula has not been confirmed. Potential discrepancies must not be treated as confirmed financial errors.

## 7. Mixed Date Validation

Mixed date formats are handled using pandas date parsing with `format="mixed"` and `dayfirst=True`.

The day-first convention is currently an implementation assumption. Ambiguous date formats require business confirmation.

## 8. Automated Testing

The following command was executed:

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

**Latest result: 19 tests passed, 0 failures.**

### Test coverage

The 19 automated tests cover:

- Column validation, including missing columns and blank required values.
- Numeric value validation.
- Valid and invalid date values.
- Moisture value validation.
- Deduction percentage and zero-value validation.
- Positive numeric deduction values requiring REVIEW.
- Invalid deduction values.
- Unfamiliar UNIT values flagged for business review.
- Deduction data-type classification.
- Mixed date parsing, including blank, missing and invalid dates.

All 19 tests passed in the latest execution.

Broader automated coverage of the remaining validation modules and full integration testing remain pending.

## 9. Validation Pipeline Execution

The following command was executed successfully:

```powershell
.\.venv\Scripts\python.exe src\data_validation.py
```

### Pipeline execution summary

| Metric | Result |
|---|---:|
| Validation rules loaded | 18 |
| Monthly CSV files processed | 12 |
| Total records processed | 4,235 |
| Total column checks | 216 |
| PASS checks | 204 |
| REVIEW checks | 12 |
| FAIL checks | 0 |

All 12 monthly files were processed successfully.

Each monthly file contained the expected column structure, with no missing or extra columns reported.

The 12 REVIEW results correspond to the DEDUCTION_KG column in each monthly file. Positive numeric values have unconfirmed units and require business clarification.

### Generated quality reports

The pipeline generated the following reports:

- `data/quality_reports/column_validation_report.csv`
- `data/quality_reports/initial_quality_report.csv`

These reports contain the column validation results and initial data-quality assessment.

## 10. Team-Reported Data Loading Verification

The team coordinator reported the following results:

- 12 monthly CSV files loaded into DuckDB.
- 4,235 source records reconciled.
- Zero missing rows in exact row-level comparison.
- Zero extra rows in exact row-level comparison.
- All 12 source-file checksum verifications passed.

These are team-reported loading and reconciliation results, not independent verification performed by the Data Validation owner.

## 11. Pending Dependencies

| Pending item | Required confirmation |
|---|---|
| Final clean-table schema | Tanishka / Krichan |
| Complete approved validation rules | Tanishka / mentor / client |
| Main data-loading entry point | Krichan |
| Validation integration into every load | Krichan / project team |
| R4 test-transaction identification criteria | Mentor / client through Tanishka |
| Quantity and UNIT interpretation | Stayleen / business |
| PARTY_CODE consistency and anonymization | Stayleen |
| Broader automated tests and integration evidence | Data Validation / project team |
| Consistency between consolidated and individual amount validation modules | Further code review required |

Until official test-row identification criteria are received, suspicious records will remain separate with REVIEW status. No records will be excluded or deleted based on assumptions.

## 12. Assumptions and Risks

1. Positive numeric deduction values remain unit-unconfirmed and are flagged for REVIEW.
2. The QTY × RATE comparison is preliminary until the business formula is approved.
3. The day-first date interpretation requires confirmation.
4. Quantity standardization requires confirmation of business interpretation for QTY and UNIT combinations.
5. The factory's 8% moisture deduction must remain separate from the APMC common 12% moisture normalization requirement.
6. The mathematical formula for APMC normalization to 12% has not yet been confirmed.
7. Validation pipeline execution does not independently confirm final clean-table integration or business-rule approval.

## 13. GitHub Updates

The following branch contains the Data Validation implementation:

**Branch:** `ansa-data-quality-validation`

**Latest pushed commit:** `f3364b5` – Address data validation review feedback

The previously pushed changes include updates to:

- `src/amount_validation.py`
- `src/column_validation.py`
- `src/data_type_validation.py`
- `src/deduction_value_profile.py`
- `src/duplicate_investigation.py`
- `src/inspect_flagged_values.py`
- `tests/test_column_validation.py`

The latest local changes include the positive numeric DEDUCTION_KG REVIEW classification and updated automated tests.

The latest local test and pipeline results have been verified, but these changes still need to be committed and pushed to the existing branch and PR #5.

## 14. Overall Week 2 Status

### Completed

- Main validation implementation updates.
- Five earlier code-review corrections.
- Additional positive numeric DEDUCTION_KG REVIEW classification.
- Duplicate investigation improvements.
- Controlled validation checks.
- 19 passing automated tests.
- Successful pipeline execution across 12 monthly CSV files.
- Generation of column validation and initial quality reports.
- Preservation of original purchase data.

### Pending

- Final schema and business-rule confirmation.
- Loading pipeline entry-point confirmation.
- Validation integration evidence.
- R4 test-row identification criteria.
- Quantity and UNIT interpretation.
- PARTY_CODE consistency and anonymization confirmation.
- Consolidated amount validation consistency review.
- Broader automated test coverage.
- Final integration documentation.
- Commit and push of the latest local review fixes.

### Conclusion

The Data Validation implementation has made substantial progress during Week 2. The latest local changes have been verified through 19 passing automated tests and successful execution of the validation pipeline across 12 monthly CSV files containing 4,235 records.

The pipeline reported 204 PASS checks, 12 REVIEW checks and zero FAIL checks. The REVIEW results relate to positive numeric DEDUCTION_KG values whose units remain unconfirmed.

Original purchase data remains preserved throughout the investigation.

Final completion of the full validation workflow depends on outstanding schema, business-rule, data interpretation and pipeline-integration confirmations. The latest local changes must also be committed and pushed to the existing PR before they can be reviewed on GitHub.
