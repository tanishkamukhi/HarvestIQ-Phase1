# HarvestIQ Phase 1 - Week 2 Data Validation Report

**Reporting Period:** 19-25 December 2026  
**Role:** Data Validation  
**Repository:** https://github.com/tanishkamukhi/HarvestIQ-Phase1  
**Branch:** `ansa-data-quality-validation`  
**Latest Commit:** `f3364b5` - Address data validation review feedback

---

## 1. Objective

The objective of Week 2 was to validate the monthly purchase CSV files, identify data-quality issues, investigate duplicate transaction records, implement validation rules and document records requiring further review.

The original source data must remain unchanged. Records should not be excluded or deleted without approved business criteria.

## 2. Data Validation Implementation

Validation work covers the 12 monthly purchase CSV files and the documented 18 source columns.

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

## 3. Code Review Corrections

Five review comments were addressed:

1. Unfamiliar UNIT values are flagged for REVIEW instead of automatically passing.
2. DEDUCTION_KG validation was aligned across the relevant validation modules.
3. Duplicate transaction IDs are investigated separately within individual files and across files.
4. Comma-separated numeric values are normalized for validation while preserving original source values.
5. Mixed date formats are handled during flagged-value inspection.

## 4. DEDUCTION_KG Validation

The validation distinguishes the following cases:

| Input category | Validation result |
|---|---|
| Percentage between 0% and 100% | Valid percentage |
| Percentage above 100% | Invalid percentage range |
| Negative percentage | Invalid negative percentage |
| Zero numeric value | Zero deduction |
| Negative numeric value | Invalid negative numeric |
| Positive numeric value | Unit unconfirmed |
| Invalid text | Invalid format |

Positive numeric values are not assigned an assumed unit.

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

### Preliminary QTY Ã- RATE comparison

| Result | Rows |
|---|---:|
| Preliminary matches | 612 |
| Potential discrepancies | 3,623 |
| Total rows | 4,235 |

**Important:** The QTY Ã- RATE calculation is preliminary. The official business formula has not been confirmed. Potential discrepancies must not be treated as confirmed financial errors.

## 7. Mixed Date Validation

Mixed date formats are handled using pandas date parsing with `format="mixed"` and `dayfirst=True`.

The day-first convention is currently an implementation assumption. Ambiguous date formats require business confirmation.

## 8. Automated Testing

Command executed:

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

**Result: 11 tests passed.**

The tests cover column validation, including missing columns, blank required values, invalid dates, invalid numeric values, moisture values, deduction values and unfamiliar UNIT handling.

Additional controlled checks were performed for deduction validation, numeric normalization, duplicate scopes and mixed date formats.

The 11 automated tests primarily cover `column_validation.py`; comprehensive automated coverage of all validation modules remains pending.

## 9. Team-Reported Data Loading Verification

The team coordinator reported the following results:

- 12 monthly CSV files loaded into DuckDB.
- 4,235 source records reconciled.
- Zero missing rows in exact row-level comparison.
- Zero extra rows in exact row-level comparison.
- All 12 source-file checksum verifications passed.

These are team-reported loading and reconciliation results, not independent verification performed by the Data Validation owner.

## 10. Pending Dependencies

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

Until official test-row identification criteria are received, suspicious records will remain separate with REVIEW status. No records will be excluded or deleted based on assumptions.

## 11. Assumptions and Risks

1. Positive numeric deduction values remain unit-unconfirmed.
2. The QTY Ã- RATE comparison is preliminary until the business formula is approved.
3. The day-first date interpretation requires confirmation.
4. Quantity standardization requires confirmation of business interpretation for QTY and UNIT combinations.
5. The factory's 8% moisture deduction must remain separate from the APMC common 12% moisture normalization requirement.
6. The mathematical formula for APMC normalization to 12% has not yet been confirmed.

## 12. GitHub Updates

The five review corrections were committed and pushed to:

**Branch:** `ansa-data-quality-validation`

**Latest commit:** `f3364b5` - Address data validation review feedback

The changes include updates to:

- `src/amount_validation.py`
- `src/column_validation.py`
- `src/data_type_validation.py`
- `src/deduction_value_profile.py`
- `src/duplicate_investigation.py`
- `src/inspect_flagged_values.py`
- `tests/test_column_validation.py`

## 13. Overall Week 2 Status

**Completed:**

- Main validation implementation updates.
- Five code-review corrections.
- Duplicate investigation improvements.
- Controlled validation checks.
- 11 passing automated tests.
- Latest changes pushed to GitHub.

**Pending:**

- Final schema and business-rule confirmation.
- Loading pipeline entry-point confirmation.
- Validation integration evidence.
- R4 test-row identification criteria.
- Broader automated test coverage.
- Final integration documentation.

**Conclusion:**

The Data Validation implementation has made substantial progress during Week 2. The latest review corrections have been pushed, and the current automated tests are passing. Final completion of the full validation workflow depends on the outstanding schema, business-rule and pipeline-integration confirmations.

Original purchase data remains preserved throughout the investigation.
