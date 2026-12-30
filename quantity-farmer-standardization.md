
# HarvestIQ Phase 1
## Quantity Standardization, Farmer Pseudonymization and Privacy Checks

**Prepared by:** Stayleen Mudholkar

**Role:** Market Data Analysis

**Original Date:** 24 December 2026

**Last Updated:** 30 December 2026

**Branch:** task/quantity-farmer-standardization

**Pull Request:** #7

**Status:** Preliminary implementation and latest PR #7
review corrections completed locally. All 75 synthetic
automated tests passed, including the mixed-input
regression test. Team re-review, shared numeric
preprocessing policy, actual client-data verification,
persistent mapping storage, mapping membership verification
and production integration remain pending.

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
| tests/test_mixed_input_regression.py | Combined synthetic regression test for quantity conversion, farmer pseudonymization, source-value preservation and preliminary privacy checks |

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

Original source QTY and UNIT values must be preserved
without overwriting them during future pipeline integration.

The standardized quantity must be stored separately
in kilograms.

Proposed integration fields include:

| Field | Purpose |
|---|---|
| QTY_ORIGINAL | Original source quantity |
| UNIT_ORIGINAL | Original source unit |
| QUANTITY_KG | Standardized quantity in kilograms |
| SOURCE_ROW | Original source-row reference |

These field names are illustrative and require
coordination with the approved clean-table schema.

Invalid or unresolved quantities must be flagged for
review without silently replacing original values.

Original-value preservation has been verified using
synthetic mixed-input regression testing. Actual
DuckDB and Parquet integration remains pending.

The proposed source columns are QTY and UNIT.
Their actual interpretation and applicability across
all monthly files require confirmation.

### 3.1 Post-Conversion Overflow Protection

The quantity standardization module validates that
the input quantity is finite and positive.

An additional finite-value check is performed after
multiplication by the applicable conversion factor.

This prevents extremely large finite input quantities
from producing infinite standardized quantities.

Overflowing conversions raise a ValueError instead
of returning an invalid standardized quantity.

Synthetic regression tests cover overflow during
Man and Qtl conversions and preservation of large
finite quantities when the result remains finite.

### 3.2 Numeric Preprocessing

Numeric strings are normalized by removing surrounding
whitespace before conversion.

The module supports correctly formatted international
and Indian comma-separated numeric strings.

| Synthetic Input | Expected Result in kg |
|---|---:|
| 1,000 Kg | 1000 |
| 1,250.50 Man | 25010 |
| 1,000 Qtl | 100000 |
| 1,000,000 Kg | 1000000 |
| 1,00,000 Kg | 100000 |
| 12,34,567.50 Kg | 1234567.50 |

Comma placement is validated before commas are removed.

Malformed numeric strings such as 1,2,3, 1,,000,
100,00 and 1,000.5,0 are rejected.

Missing, non-numeric, non-finite, zero and negative
quantities remain subject to input validation.

Original source values are not modified.

The stricter comma-validation approach is a proposed
implementation safeguard and requires coordination
with the data-validation team before production use.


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

### 5.1 Exact-Name Column Check Limitations

Column names are normalized by removing surrounding
whitespace and converting them to uppercase.

The check then compares each normalized column name
against the predefined prohibited-column list.

This approach detects known prohibited column names
but does not automatically identify:

- Alternative column names or aliases.
- Renamed or misspelled sensitive columns.
- Sensitive information stored in permitted columns.
- Nested fields or indirect personal identifiers.

A zero-violation result does not guarantee that an
output is free from personal information.

The prohibited-column list must be reviewed against
the approved clean-table schema before integration.

### 5.2 Substring-Based Sensitive Value Detection

The sensitive-value check uses case-insensitive
substring matching against supplied text.

It returns the number of distinct matching normalized
sensitive values without printing those values.

The check depends on the completeness and accuracy
of the supplied sensitive-value list.

Known limitations include:

- Unknown sensitive values may remain undetected.
- Reformatted, encoded or modified values may be missed.
- Short sensitive values may match unrelated text,
  producing false positives.
- Indirect identifiers and contextual personal
  information may not be detected.

A zero-match result is not proof that an output
contains no personal information.

Sensitive-value lists must be handled securely and
must not be committed to the public repository.

### 5.3 Farmer Identifier Format Validation

The check_farmer_id function performs a format-only
check using the regular expression F[0-9]{3,}.

For example, F001 and F1000 satisfy the format check.

However, this check does not establish:

- Whether the identifier exists in the approved mapping.
- Whether it belongs to the correct farmer.
- Whether the identifier is unique within the mapping.
- Whether it follows the canonical identifier rules
  enforced by the farmer mapping module.

For example, F000 and F0001 can pass the current
format-only check but are not valid canonical
identifiers under the mapping-generation rules.

An identifier such as F999 may satisfy the format
check even when it has not been assigned to any farmer.

Production integration must separately verify farmer
identifier membership against the approved mapping.

### 5.4 Production Privacy Verification

These checks are preliminary safeguards rather than
a comprehensive personal information detection system.

The current implementation does not establish
complete anonymization or production privacy compliance.

Actual database tables, analytical outputs, dashboards,
repository files and logs require separate verification.

Persistent farmer mapping storage, mapping membership
verification and end-to-end privacy validation remain
pending team approval and production integration.

---


## 6. Automated Testing Results

All automated tests were executed using synthetic data.

The latest test suite includes quantity standardization,
farmer pseudonymization, preliminary privacy checks
and a combined mixed-input regression test.

### Latest Test Results

Test date: 30 December 2026.

| Test Suite | Tests | Passed | Failed |
|---|---:|---:|---:|
| Quantity standardization | 29 | 29 | 0 |
| Farmer pseudonymization | 29 | 29 | 0 |
| Privacy checks | 16 | 16 | 0 |
| Mixed-input regression | 1 | 1 | 0 |
| Total | 75 | 75 | 0 |

### Quantity Standardization Regression Coverage

- Kg, Man and Qtl conversion.
- Numeric strings and decimal quantities.
- International and Indian comma-separated quantities.
- Malformed comma placement and repeated commas.
- Invalid comma group sizes.
- Invalid commas within decimal portions.
- Missing quantities and units.
- Unsupported units.
- Zero and negative quantities.
- Non-numeric and non-finite quantities.
- Post-conversion overflow during Man and Qtl conversion.
- Preservation of large finite quantities.

### Farmer Pseudonymization Regression Coverage

- Repeated and distinct farmer identifiers.
- Whitespace normalization.
- Missing and unknown identifiers.
- Floating-point NaN identifiers.
- Pandas pd.NA and pd.NaT identifiers.
- Non-scalar identifiers.
- Pandas Series inputs.
- Incremental farmer-code preservation.
- Existing mapping immutability.
- Consistency across repeated incremental runs.
- Empty incremental inputs.
- Existing mapping sequence gaps.
- Duplicate existing farmer identifiers.
- Invalid existing mapping keys.
- Invalid and noncanonical farmer identifiers.
- Farmer identifier generation beyond F999.

### Preliminary Privacy Check Coverage

- Detection of known prohibited column names.
- Case and whitespace normalization.
- Detection of supplied sensitive values.
- Duplicate sensitive-value handling.
- Empty and missing input handling.
- Farmer identifier format validation.

### Mixed-Input Regression Test

The following test was added on 30 December 2026:

    tests/test_mixed_input_regression.py

The test combines nine synthetic input records
and exercises the existing quantity standardization,
farmer pseudonymization and preliminary privacy modules.

The test verifies:

- Retention of all nine synthetic input records.
- Preservation of duplicate records with distinct
  source-row references.
- Consistent coded identifiers for repeated farmers.
- Correct conversion of Kg, Man and Qtl quantities.
- Handling of missing quantities and units.
- Handling of missing and unknown farmer identifiers.
- Acceptance of correctly formatted comma quantities.
- Rejection of malformed comma quantities.
- Preservation of original QTY and UNIT values.
- Separation of original and standardized quantities.
- Illustrative review flags for unresolved records.
- Preliminary sensitive-column and sensitive-value checks.
- Farmer identifier format checks.

The test uses a synthetic orchestration workflow.

Its output field names and PASS/REVIEW statuses
are illustrative and do not establish an approved
production schema or validation policy.

The test does not establish actual client-data
verification, persistent mapping storage, mapping
membership verification or DuckDB/Parquet integration.

### Combined Test Command

    python -m unittest discover -s tests -v

### Observed Result

    Ran 75 tests in 0.035s

    OK

All four test suites executed successfully together.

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
- Confirm a shared numeric preprocessing policy with
  the data-validation team, particularly comma handling.
- Preserve original QTY and UNIT values separately
  from standardized quantities.
- Approve persistent mapping storage, ownership,
  access controls and update procedures.
- Verify farmer identifier membership against the
  approved persistent mapping.
- Coordinate output fields and data types with
  Ansa's proposed clean-table schema.
- Verify DuckDB and Parquet integration using
  authorized data after the required approvals.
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

The numeric preprocessing compatibility review was
updated on 28 December 2026 using the latest inspected
revision of origin/ansa-data-quality-validation (b746c44).

Ansa's numeric validation removes surrounding whitespace
and commas before numeric conversion.

The updated quantity standardization module supports
correctly formatted international and Indian
comma-separated numeric strings.

Unlike the reviewed validation implementation, the
quantity utility validates comma placement before
removing commas.

This additional safeguard prevents malformed numeric
strings from being silently converted into incorrect
quantities.

Compatibility has improved for correctly formatted
comma-separated quantities. However, the two modules
may classify malformed comma-separated values differently.

A common numeric preprocessing policy must be agreed
with the data-validation team before production integration.

No teammate source files were modified.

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

- A common numeric preprocessing policy requires team
  coordination, particularly for malformed comma placement.
- Post-conversion overflow protection has been implemented
  and verified using synthetic regression tests.
- Secure persistent farmer mapping storage is not implemented.
- Farmer ID membership verification against an approved
  persistent mapping remains pending.
- PARTY_CODE consistency across monthly files is unverified.
- Actual QTY and UNIT interpretation requires confirmation.
- Final clean-table schema and integration interfaces
  require team approval.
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
- Secure persistent mapping storage and approved
  mapping ownership, access controls and update procedures.
- Farmer identifier membership verification against
  the approved persistent mapping.
- Shared numeric preprocessing policy across the
  quantity standardization and validation modules.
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

### 9.1 Initial Review

| Review Point | Current Status |
|---|---|
| Farmer identifier stability | Incremental mapping implemented and synthetically tested |
| Pandas missing values | Fixed and tested |
| Unknown farmer identifiers | Safe lookup behavior tested; production handling pending |
| Persistent mapping storage | Proposed approach documented; approval pending |
| Actual quantity verification | Pending authorized verification |
| Loading and validation compatibility | Preliminary source-code review completed; end-to-end integration pending |

### 9.2 Additional Review - 28 December 2026

| Review Point | Current Status |
|---|---|
| Post-conversion finite-value check | Implemented and tested |
| Substring-based sensitive-value detection limitations | Documented in Section 5.2 |
| Exact-name column check limitations | Documented in Section 5.1 |
| Farmer ID format versus mapping membership | Documented in Section 5.3 |
| Numeric preprocessing compatibility | Comma-formatted quantities supported and tested; shared policy pending |
| Persistent mapping storage | Not implemented; team approval pending |
| End-to-end pipeline integration | Pending approved schema and integration approach |


### 9.3 Latest Review Response - 30 December 2026

| Review Point | Current Status |
|---|---|
| Mixed-input regression test | Implemented and passed |
| Duplicate record preservation | Verified using synthetic records |
| Missing quantities and identifiers | Covered by mixed-input regression test |
| Multiple quantity units | Verified using synthetic Kg, Man and Qtl inputs |
| Original QTY and UNIT preservation | Verified synthetically; production schema confirmation pending |
| Shared numeric preprocessing policy | Coordination initiated with Ansa; agreement pending |
| Persistent farmer mapping storage | Not implemented; approval pending |
| Farmer mapping membership verification | Pending approved persistent mapping |
| Actual client-data verification | Pending authorized verification |
| DuckDB and Parquet integration | Pending approved schema and integration approach |

All 75 synthetic automated tests passed successfully.


The additional review corrections have been completed
locally and are ready for team re-review.

The current implementation does not establish successful
production integration or complete privacy compliance.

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

Additional review corrections completed on
28 December 2026 include:

- Post-conversion overflow protection.
- Support for correctly formatted comma-separated quantities.
- Rejection of malformed comma-separated quantities.
- Documentation of privacy-check limitations.
- Clarification of farmer ID format validation limitations.
- Documentation of pending production dependencies.

The latest review corrections completed on
30 December 2026 include:

- Addition of a combined mixed-input regression test.
- Synthetic verification of duplicate record preservation.
- Synthetic verification of original QTY and UNIT
  preservation.
- Verification of combined missing-value handling
  and multiple quantity-unit conversions.
- Clarification of remaining integration dependencies.
- Initiation of numeric preprocessing coordination
  with the data-validation team.

All 75 automated synthetic tests passed successfully,
with no failures or errors.

The updated implementation is ready for team re-review.

Actual client-data verification, shared numeric
preprocessing policy, approved persistent mapping
storage, farmer mapping membership verification and
end-to-end production pipeline integration remain pending.

Production integration must not proceed until the
required team approvals and dependencies are resolved.
