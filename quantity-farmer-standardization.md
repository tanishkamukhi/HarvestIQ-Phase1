
# HarvestIQ Phase 1
## Quantity Standardization, Farmer Pseudonymization and Privacy Checks

**Prepared by:** Stayleen Mudholkar

**Role:** Market Data Analysis

**Date:** 24 December 2026

**Branch:** task/quantity-farmer-standardization

**Status:** Preliminary implementation and synthetic testing completed.
Team review and integration pending.

---

## 1. Objective

Prepare reusable Python utilities for:

- Standardizing cotton purchase quantities into kilograms.
- Replacing original farmer identifiers with pseudonymous codes.
- Detecting prohibited personal information in analytical outputs.
- Supporting consistent and privacy-conscious market analysis.

---

## 2. Implementation Files

| File | Purpose |
|---|---|
| src/quantity_standardization.py | Quantity conversion and input validation |
| src/farmer_anonymization.py | Farmer identifier pseudonymization |
| src/privacy_checks.py | Preliminary privacy checks |
| tests/test_quantity_standardization.py | Quantity conversion tests |
| tests/test_farmer_anonymization.py | Farmer pseudonymization tests |
| tests/test_privacy_checks.py | Privacy validation tests |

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

### Important Distinction

Quantity conversion does not establish the price basis
of the source RATE column.

The applicable purchase rate basis, amount calculation
and financial impact methodology require confirmation
before production implementation.

---

## 4. Farmer Pseudonymization

The preliminary module generates coded farmer identifiers
such as F001, F002 and F003.

The implementation supports:

- Consistent codes for repeated identifiers within a mapping.
- Distinct codes for different normalized identifiers.
- Handling missing and unknown identifiers.
- Whitespace normalization.

Only fictional identifiers were used during development
and testing.

The original identifier-to-code mapping must remain
restricted and must not be committed to GitHub.

### Limitations

The current implementation provides pseudonymization,
not guaranteed irreversible anonymization.

Persistent identifier consistency across monthly files,
incremental loads and pipeline reruns requires an approved
mapping management approach.

The final source identifier and treatment of missing
identifiers require coordination with the loading and
validation modules.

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

---

## 6. Automated Testing Results

All tests were executed using synthetic data.

| Test Suite | Tests | Passed | Failed |
|---|---:|---:|---:|
| Quantity standardization | 14 | 14 | 0 |
| Farmer pseudonymization | 10 | 10 | 0 |
| Privacy checks | 16 | 16 | 0 |
| Total | 40 | 40 | 0 |

### Combined Test Command

    python -m unittest discover -s tests -p "test_*.py" -v

### Observed Result

    Ran 40 tests in 0.011s

    OK

All three test suites executed successfully together.

---

## 7. Integration Requirements

Before production integration:

- Confirm the actual clean-table schema.
- Confirm source quantity and identifier columns.
- Coordinate integration with the data-loading module.
- Coordinate validation and invalid-record handling.
- Establish persistent farmer-code mapping.
- Preserve original row traceability.
- Verify standardized quantities against authorized data.
- Verify privacy checks against analytical outputs,
  database tables, dashboards and logs.
- Ensure confidential data and identifier mappings
  remain outside the public repository.

---

## 8. Scope and Current Limitations

The current work is limited to preliminary utilities
and synthetic testing.

The following are not yet verified:

- Actual client-data quantity standardization.
- All 12 monthly purchase files.
- Production farmer identifier consistency.
- DuckDB and Parquet integration.
- End-to-end dashboard privacy.
- Complete pipeline reconciliation.

No original client purchase records were modified
during this development and testing activity.

Full implementation beyond the authorized scope
remains subject to team coordination and client approval.

---
### Farmer Identifier Stability

The current preliminary farmer pseudonymization
module generates deterministic identifiers for
a fixed set of source party codes.

If the source population changes, regenerating
the mapping may change previously assigned
farmer identifiers.

Production integration requires:

- A persistent farmer identifier mapping across
  monthly loads and repeated pipeline runs.
- Confirmation that PARTY_CODE is a reliable
  and unique farmer identifier.
- Consistent handling of null, blank and NaN
  source identifiers.
- Secure storage of the original-to-coded
  mapping outside the public GitHub repository.
- Coordination with the data-loading and
  validation modules.

The current implementation is intended for
synthetic testing and team review only.

Production-level identifier stability and
privacy verification remain pending.
## 9. Conclusion

The preliminary quantity standardization,
farmer pseudonymization and privacy-check modules
have been implemented and successfully tested
using 40 automated synthetic test cases.

The modules are ready for team review.

Actual client-data verification and production
pipeline integration remain pending.
