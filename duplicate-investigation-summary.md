# Duplicate Transaction Investigation Summary

**Project:** HarvestIQ - Phase 1  
**Workstream:** Data Validation  
**Reporting Period:** December 2025 - November 2026  
**Prepared On:** 23 December 2026

## 1. Objective

To identify repeated transaction IDs across the 12 monthly purchase CSV files and document the affected records for further investigation.

## 2. Overall Findings

| Validation Item | Result |
|---|---:|
| Monthly source files examined | 12 |
| Within-file duplicate transaction ID groups | 64 |
| Rows belonging to duplicate groups | 131 |
| Excess duplicate occurrences | 67 |
| Cross-file duplicate groups | 0 |

## 3. Monthly Distribution

| Source File | Flagged Rows |
|---|---:|
| SCGP_kapas_2025_12.csv | 10 |
| SCGP_kapas_2026_01.csv | 8 |
| SCGP_kapas_2026_02.csv | 16 |
| SCGP_kapas_2026_03.csv | 16 |
| SCGP_kapas_2026_04.csv | 10 |
| SCGP_kapas_2026_05.csv | 14 |
| SCGP_kapas_2026_06.csv | 12 |
| SCGP_kapas_2026_07.csv | 7 |
| SCGP_kapas_2026_08.csv | 8 |
| SCGP_kapas_2026_09.csv | 10 |
| SCGP_kapas_2026_10.csv | 10 |
| SCGP_kapas_2026_11.csv | 10 |
| **Total** | **131** |

## 4. Investigation Methodology

The duplicate investigation was conducted by checking transaction IDs within individual monthly files and across all 12 source files.

The detailed investigation report contains the following information:

- An anonymized transaction ID hash.
- Source file name.
- Source row number.
- Number of occurrences.
- Number of files involved.
- Duplicate scope.
- Reason for flagging.

The investigation reports omit raw transaction IDs and farmers' personal information. The transaction identifier is a truncated SHA-256 digest (12 hexadecimal characters, 48 bits) used as a stable pseudonym for grouping. It is not secure anonymization: transaction IDs with a small or predictable search space may be recovered by hashing guesses, and truncation increases collision risk compared with a full digest. Treat the detailed report as sensitive, limit access, and do not publish it externally. The hash is unsalted to keep IDs consistent across runs; a future externally shared report should use an approved keyed HMAC or omit row-level identifiers.

## 5. Investigation Results

All 131 flagged rows were identified for the following reason:

"Transaction ID appears more than once within the same file."

No cross-file duplicate transaction ID groups were identified.

## 6. Key Observations

- February 2026 and March 2026 recorded the highest number of flagged rows, with 16 each.
- July 2026 recorded the lowest number of flagged rows, with 7.
- The 67 excess occurrences require further investigation.
- Repeated transaction IDs are considered potential duplicates and should not automatically be classified as data errors.

## 7. Pending Business Review

The following points require confirmation from the project or business team:

1. Whether the repeated transaction IDs represent genuine duplicate records or legitimate separate transactions.
2. Which record should be retained if a duplicate is confirmed.
3. Whether any flagged records should be set aside and, if so, the appropriate reason.
4. The final reconciliation and disposition of the flagged records.

No source records have been deleted, modified, or rejected during this investigation.

## 8. Supporting Reports

The following supporting reports are available in the `data/quality_reports/` directory:

- `duplicate_investigation_report.csv`
- `duplicate_transaction_rows.csv`

## 9. Conclusion

The technical duplicate investigation identified 64 within-file repeated transaction ID groups involving 131 rows across all 12 monthly purchase files. No cross-file duplicate groups were identified.

The findings have been documented for further business review. Final classification and record disposition remain pending confirmation from the relevant project or business stakeholders.