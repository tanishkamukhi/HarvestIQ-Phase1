
# HarvestIQ Phase 1
## Quantity Standardization, Farmer Pseudonymization and Privacy Checks

**Prepared by:** Stayleen Mudholkar

**Role:** Market Data Analysis

**Original Date:** 24 December 2026

**Last Updated:** 25 December 2026

**Branch:** task/quantity-farmer-standardization

**Pull Request:** #7

**Status:** Preliminary implementation and review-related
improvements completed. All 59 synthetic automated tests
passed. Team re-review and production integration pending.

---

## 1. Objective

Prepare reusable Python utilities for:

- Standardizing cotton purchase quantities into kilograms.
- Replacing original farmer identifiers with pseudonymous codes.
- Detecting prohibited personal information in analytical outputs.
- Supporting consistent and privacy-conscious market analysis.
- Preserving existing farmer codes during incremental mapping updates.

---

## 2. Implementation Files

| File | Purpose |
|---|---|
| src/quantity_standardization.py | Quantity conversion and input validation |
| src/farmer_anonymization.py | Farmer pseudonymization and incremental mapping |
| src/privacy_checks.py | Preliminary privacy checks |
| tests/test_quantity_standardization.py | Quantity conversion tests |
| tests/test_farmer_anonymization.py | Farmer pseudonymization and regression tests |
| tests/test_privacy_checks.py | Privacy validation tests |

The farmer pseudonymization module uses Pandas for
missing-value detection.

Pandas 3.1.2 is already specified in the project
requirements.txt file and was used during testing.

---

## 3. Quantity Standardization

Quantities are standardized into kilograms using the
documented BRD weight conversion references.

| Original Unit | Equivalent Weight |
|---|---:|
| Kg | 1 kg |
| Man | 20 kg |
| Qtl | 100 kg |

### Synthetic Examples

- 100 Kg = 100 kg
- 5 Man = 100 kg
- 2 Qtl = 200 kg

The module validates quantity inputs and handles
unsupported units and invalid numeric values.

Invalid inputs are not silently converted.

Original source quantities and units must be preserved
during future pipeline integration.

The proposed source columns are QTY and UNIT.
Their actual interpretation and applicability across
all monthly files require confirmation.

### Important Distinction

Quantity conversion does not establish the price basis
of the source RATE column.

The applicable purchase rate basis, amount calculation
and financial impact methodology require confirmation
before production implementation.

---

## 4. Farmer Pseudonymization

The module generates coded farmer identifiers
such as F001, F002 and F003.

The implementation supports:

- Consistent codes for repeated identifiers.
- Distinct codes for different normalized identifiers.
- Whitespace normalization.
- Missing-value detection using Pandas.
- Incremental extension of an existing farmer mapping.
- Preservation of previously assigned farmer codes.
- Validation of existing mapping keys and coded identifiers.
- Rejection of duplicate coded farmer identifiers.

Only fictional identifiers were used during development
and testing.

### 4.1 Missing-Value Handling

The original implementation checked only None and
blank identifiers.

During PR #7 review, a limitation was identified where
Pandas missing values could be converted into strings
and incorrectly assigned farmer codes.

The updated implementation excludes:

- None
- Empty strings
- Whitespace-only strings
- Floating-point NaN
- Pandas pd.NA
- Pandas pd.NaT
- Non-scalar identifier inputs

### Synthetic Verification

Input:

    ["TEST_A", float("nan"), pd.NA, None, ""]

Corrected output:

    {"TEST_A": "F001"}

Missing identifiers no longer receive farmer codes
in the tested scenarios.

### 4.2 Incremental Farmer Mapping

The updated generate_farmer_codes function accepts
an optional existing_mapping argument.

Previously assigned farmer codes are preserved when
the existing mapping is supplied.

New identifiers receive the next available sequential
code after the highest existing code number.

The supplied mapping is copied rather than modified
directly.

### Synthetic Example

First run:

| Fictional Identifier | Farmer Code |
|---|---|
| TEST_B | F001 |
| TEST_C | F002 |

Second run, using the existing mapping:

| Fictional Identifier | Farmer Code |
|---|---|
| TEST_B | F001 |
| TEST_C | F002 |
| TEST_A | F003 |

Existing farmer codes remain unchanged when a new
identifier is introduced.

### 4.3 Unknown and Unmapped Identifiers

Missing or unmapped identifiers return None.

The original source identifier is not returned as a
fallback analytical identifier.

During production integration, unresolved identifiers
should be flagged for validation review without
exposing original personal information.

The final treatment of these records, including whether
they remain in clean tables or enter quarantine,
requires team confirmation.

Original source-row traceability must be preserved.

### 4.4 Proposed Persistent Mapping Approach

To maintain farmer identifier consistency across
monthly files and future pipeline runs, the proposed
workflow is:

1. Load the previously approved farmer mapping from
   restricted storage.
2. Validate existing mapping keys and coded identifiers.
3. Normalize incoming source identifiers.
4. Exclude missing or invalid identifiers.
5. Preserve existing farmer-code assignments.
6. Assign new codes only to previously unseen identifiers.
7. Save the updated mapping securely.
8. Use coded identifiers in approved analytical outputs.

The mapping must remain outside the public GitHub
repository and must not appear in dashboard outputs
or unrestricted logs.

Production storage should include appropriate access
controls, backup procedures and protection against
conflicting concurrent updates.

The storage format, location, ownership and update
mechanism require team approval.

Persistent mapping storage has not yet been implemented.

### 4.5 Limitations

The implementation provides pseudonymization,
not guaranteed irreversible anonymization.

Stable farmer identifiers across runs depend on
reusing the same securely maintained mapping.

Regenerating a mapping from scratch may change
previously assigned identifiers.

The reliability and consistency of PARTY_CODE
across all 12 monthly files remain unverified.

Source identifier types, leading zeros and normalization
rules must be confirmed before production integration.

---

## 5. Preliminary Privacy Checks

The privacy module provides three checks:

1. Detection of prohibited personal information columns.
2. Detection of known sensitive values in supplied text.
3. Validation of farmer identifier format.

Prohibited columns currently include:

- PARTY_NAME
- PARTY_CODE
- FARMER_NAME
- MOBILE
- PHONE
- PHONE_NUMBER
- ADDRESS
- VILLAGE
- REMARKS

Known sensitive value checks return a count without
printing the detected values.

These checks are preliminary safeguards and do not
guarantee detection of every possible sensitive value,
alternative column name or indirect identifier.

Actual database tables, analytical outputs, dashboards,
repository files and logs require separate verification.

---

## 6. Automated Testing Results

All tests were executed using synthetic data.

The original implementation passed 40 automated tests.

Following PR #7 review, 19 additional farmer
pseudonymization regression tests were introduced.

### Updated Test Results


| Test Suite | Tests | Passed | Failed |
|---|---:|---:|---:|
| Quantity standardization | 14 | 14 | 0 |
| Farmer pseudonymization | 29 | 29 | 0 |
| Privacy checks | 16 | 16 | 0 |
| Total | 59 | 59 | 0 |


### Additional Regression Test Coverage

- Floating-point NaN identifiers.
- Pandas pd.NA identifiers.
- Pandas pd.NaT identifiers.
- Inputs containing only missing identifiers.
- Pandas Series inputs.
- Incremental farmer-code preservation.
- Existing mapping immutability.
- Consistency across repeated incremental runs.
- Empty incremental inputs.
- Existing mapping sequence gaps.
- Duplicate existing farmer identifiers.
- Invalid existing farmer identifier formats.
- Zero-valued farmer identifiers.
- Invalid existing mapping keys.
- Non-scalar identifiers.
- None as an existing mapping key.
- Pandas pd.NA as an existing mapping key.
- Noncanonical existing farmer identifier formats.
- Farmer identifier generation beyond F999.

### Combined Test Command

    python -m unittest discover -s tests -p "test_*.py" -v

### Observed Result

    Ran 59 tests in 0.045s

    OK

All three test suites executed successfully together.

No test failures or errors were reported.

---

## 7. Integration Requirements

Before production integration:

- Confirm the actual clean-table schema.
- Confirm source quantity and identifier columns.
- Confirm QTY and UNIT interpretation.
- Confirm PARTY_CODE reliability across monthly files.
- Identify the main data-loading pipeline entry point.
- Review compatibility with existing validation modules.
- Coordinate invalid-record handling with the validation team.
- Approve and establish persistent farmer-code mapping.
- Preserve original row traceability.
- Verify standardized quantities against authorized data.
- Verify privacy checks against analytical outputs,
  database tables, dashboards and logs.
- Ensure confidential data and identifier mappings
  remain outside the public repository.

### Proposed Integration Sequence

1. Load authorized source records.
2. Preserve original source-row references.
3. Apply approved source validation rules.
4. Standardize eligible quantities into kilograms.
5. Load and extend the approved farmer mapping.
6. Generate coded farmer identifiers.
7. Flag unresolved records for validation review.
8. Apply privacy checks to analytical outputs.
9. Reconcile source and output record counts.
10. Publish only approved privacy-checked outputs.

This sequence is a proposal and has not yet been
integrated into the production pipeline.

The final integration order must be coordinated with
the data-loading and validation modules.

---

### 7.1 Preliminary Source-Code Compatibility Review

Review completed on 25 December 2026.

The following remote branch revisions were inspected:

- origin/ansa-data-quality-validation (541a255)
- origin/tanishka-dashboard-clean (cb4d920)

#### Validation Module Compatibility

Reviewed modules:

- src/data_validation.py
- src/data_type_validation.py
- src/missing_values_by_column.py
- src/rate_unit_profile.py

Findings:

- Expected source columns include QTY, UNIT and PARTY_CODE.
- Source identifiers are read using string data types.
- Null, blank and whitespace handling is aligned in principle.
- Documented weight conversion factors match the
  quantity standardization module.
- Quantity conversion remains separate from the
  unconfirmed purchase rate basis.
- Reviewed validation reports use summary-level reporting.

Ansa's numeric validation removes commas before numeric
conversion. The current quantity utility rejects
comma-formatted numeric strings.

A consistent numeric preprocessing rule must be agreed
before production integration to avoid incorrect conversion
of malformed numeric values.

#### Loading and Reconciliation Compatibility

Reviewed module:

- src/create_load_log.py

Findings:

- Source CSV row counts are compared with DuckDB row counts.
- Reconciliation is performed using source filenames.
- Differences are flagged for review.
- No separate set-aside workflow has been established.

The reviewed module performs load reconciliation rather
than the actual data-loading operation.

The main loading pipeline entry point and final clean-table
schema require confirmation.

#### Remaining Technical Limitations

- Numeric preprocessing rules require coordination.
- Extremely large finite quantities may overflow during
  multiplication and require an additional safeguard.
- Secure persistent farmer mapping storage is not implemented.
- PARTY_CODE consistency across monthly files is unverified.
- Actual client-data and end-to-end integration tests
  remain pending.

#### Compatibility Conclusion

The reviewed modules are aligned in principle with the
proposed quantity standardization, farmer pseudonymization
and privacy-check utilities.

This assessment is based on source-code inspection only.
It does not establish successful production integration.

No teammate source files were modified during this review.

## 8. Scope and Current Limitations

The current work is limited to preliminary utilities,
review-related improvements and synthetic testing.

The following are not yet verified:

- Actual client-data quantity standardization.
- Quantity and identifier interpretation across all
  12 monthly purchase files.
- Production farmer identifier consistency.
- Secure persistent mapping storage.
- End-to-end loading and validation module compatibility.
- DuckDB and Parquet integration.
- End-to-end dashboard privacy.
- Complete pipeline reconciliation.

No original client purchase records were modified
during this development and testing activity.

Full implementation beyond the authorized scope
remains subject to team coordination and client approval.

---

## 9. PR #7 Review Response Summary

| Review Point | Current Status |
|---|---|
| Farmer identifier stability | Incremental mapping implemented and synthetically tested |
| Pandas missing values | Fixed and tested |
| Unknown farmer identifiers | Safe lookup behavior tested; production handling pending |
| Persistent mapping storage | Proposed approach documented; approval pending |
| Actual quantity verification | Pending authorized verification |
| Loading and validation compatibility | Preliminary source-code review completed; end-to-end integration pending |

The implementation improvements address the identified
missing-value and incremental mapping limitations.

Remaining production dependencies require coordination
with the data-loading, validation and project
coordination team members.

---

## 10. Conclusion

The preliminary quantity standardization,
farmer pseudonymization and privacy-check modules
have been implemented and successfully tested.

Following PR #7 review, farmer pseudonymization
was improved to support Pandas missing-value handling
and incremental preservation of existing farmer codes.

All 59 automated synthetic tests passed successfully.

The updated implementation is ready for team re-review.

Actual client-data verification, approved persistent
mapping storage and production pipeline integration
remain pending.
