
# HarvestIQ Phase 1 – Market Analysis Assumptions

**Project:** Kapas Procurement Analytics
**Client:** Saurashtra Cotton Ginning and Pressing Pvt. Ltd.
**Prepared by:** Stayleen Mudholkar
**Role:** Market Data Analysis
**Last Updated:** 31 December 2026
**Status:** Draft for Team Review

## 1. Purpose

This document records the confirmed market-analysis
requirements, proposed working assumptions and pending
methodology decisions for HarvestIQ Phase 1.

It supports the revised Design Document and Decision Log
following client feedback received on 25 and 26 December 2026.

This document is limited to the first data slice and does
not authorize further development or implementation.

## 2. Confirmed Client Requirements

| Requirement | Confirmed Rule |
|---|---|
| Market moisture comparison | Rajkot and Gondal rates must be compared on a common 12% moisture basis |
| High moisture | Treat records marked High as 12% and flag them |
| Broker inclusion | Include broker purchases in the same market comparison |
| Broker commission | Keep the 1% commission separate from the cotton purchase price |
| Broker benchmark | Use Rajkot APMC, subject to pending overlapping-category rules |
| Rajkot gate purchases | Use Rajkot APMC prices |
| Gondal yard purchases | Use Gondal APMC prices |
| Weight deduction | The 1% deduction applies to weight, not price |
| Row reconciliation | Every source purchase row must be accounted for |
| Development scope | Do not build beyond the first slice without client approval |

## 3. Moisture Comparison Methodology

### 3.1 Required Comparison Basis

The client requires Rajkot and Gondal market rates
to be compared on a common 12% moisture basis.

However, the original moisture basis of the published
APMC rates and the exact conversion methodology
have not yet been verified and approved.

### 3.2 Proposed First-Slice Working Assumption

Until an approved normalization methodology is available,
the proposed comparison will use recorded market rates
without moisture conversion.

The comparison must be labelled:

**Recorded-rate comparison only — not normalized to 12% moisture.**

Recorded-rate differences must not be presented as
moisture-adjusted price differences or verified
like-for-like financial impacts.

Original market rates and available moisture information
must be retained separately.

This interim approach remains subject to client approval.

### 3.3 High Moisture Records

- Preserve the original moisture value exactly as recorded
  in the source data.
- For records marked "High", store 12% as the interpreted
  moisture value in a separate field.
- Flag records where the original moisture value is "High".
- Do not overwrite the original source moisture value.
- Maintain traceability between the original moisture value,
  interpreted moisture value and applicable interpretation flag.
- Do not assume that an APMC rate is already on a
  12% moisture basis because a purchase record is
  marked as High.

The interpreted 12% value applies to the purchase record
and does not establish the moisture basis of published
APMC market rates.

Final clean-table field names and data types must be
coordinated with the data-validation and clean-table team.

### 3.4 Factory Moisture Deduction

The factory moisture deduction rule is separate
from the market-rate normalization methodology.

As defined in the BRD:

- Standard factory moisture level is 8%.
- For every full percentage point above 8%,
  deduct 1% of the applicable cotton weight.
- The deduction applies to weight, not price.

The factory deduction rule must not automatically
be used as the APMC price normalization formula.

### 3.5 Pending Methodology Decisions

- Original moisture basis of Rajkot APMC rates.
- Original moisture basis of Gondal APMC rates.
- Whether published rates already include
  moisture-related adjustments.
- Exact conversion method for a common 12% basis.
- Approved effective purchase price methodology.
- Treatment of moisture-adjusted financial impact.

No market moisture normalization calculations
will be implemented until the methodology is approved.


## 4. Broker Purchase Treatment

Broker purchases must be included in the same
market comparison as other applicable purchase channels.

The 1% broker commission:

- Must be recorded separately.
- Must not form part of the cotton purchase price
  used in the market-price comparison.
- Must be displayed separately from the purchase price.
- Must not be added to or deducted from the cotton
  purchase price used for market comparison.

Rajkot APMC is the confirmed benchmark for broker
purchases, subject to resolution of overlapping
broker and yard classifications.

The commission calculation base remains pending
client confirmation.

No broker commission amount or commission-related
financial impact will be calculated until the
calculation base and methodology are confirmed
and approved.

Records belonging to overlapping purchase categories
must be flagged for manual classification until
the applicable mapping priority is confirmed.

Original purchase classification and source values
must remain unchanged.



## 5. APMC Market Mapping

The following market benchmark mappings are confirmed,
subject to resolution of overlapping purchase categories.

| Purchase Category | Applicable Benchmark | Status |
|---|---|---|
| Rajkot gate purchases | Rajkot APMC | Confirmed |
| Gondal yard purchases | Gondal APMC | Confirmed |
| Broker purchases | Rajkot APMC | Confirmed, with overlap priority pending |
| Overlapping purchase categories | Manual classification required | Mapping priority pending |
| Unclassified purchases | Flag for manual review | Proposed |

### 5.1 Overlapping Purchase Categories

A purchase record may satisfy more than one
purchase-category condition.

For example, a broker purchase may also be classified
as a Gondal yard purchase.

Until the applicable mapping priority is confirmed:

- Flag overlapping categories for manual classification.
- Preserve the original purchase classification.
- Do not automatically prioritize broker, gate or yard
  classifications over one another.
- Do not assign conflicting market benchmarks.
- Do not calculate market-price differences for records
  with unresolved benchmark mappings.
- Retain affected records in reconciliation counts.

The final classification priority must be confirmed
before automated market mapping is implemented.

### 5.2 Market Mapping Exceptions

Market mapping exceptions must be identified separately
from source-data loading or validation failures.

Examples include:

- Overlapping purchase categories.
- Missing or unclassified purchase categories.
- Unconfirmed grade or variety mappings.
- Missing applicable market prices.
- Unresolved benchmark selection.

Affected purchase records must remain traceable
to their original source records.

Market benchmarks must not be substituted silently
when the applicable market data is unavailable.

No purchase record may be silently excluded from
reconciliation because of a market mapping exception.


## 6. Market Grade and Variety Mapping

### 6.1 Existing Rajkot BRD Rules

| Factory Grade | Rajkot Benchmark |
|---|---|
| Fine | Maximum price |
| Medium | Modal price |
| Kala | Minimum price |

### 6.2 Gondal Grade Mapping

The applicable minimum, modal or maximum benchmark
for Gondal grades remains pending confirmation.

Rajkot grade-selection rules must not automatically
be applied to Gondal purchases.

Compatibility between factory cotton grades and
published APMC cotton varieties must also be verified.

Unconfirmed mappings must be flagged rather than
treated as approved business rules.

### 6.3 Observed AGMARKNET Grade and Variety Limitations

All 12 monthly AGMARKNET reports covering December 2025
to November 2026 were inspected.

The downloaded reports use the All Type of Report
(All Grades) format for Cotton.

The following limitations were identified:

- No separate cotton variety field is available.
- No separate grade or quality classification field is available.
- Only the reported weighted average modal price is available.
- Separate minimum and maximum prices are not available
  in these downloaded reports.
- The published market moisture basis remains unverified.

Consequently, the downloaded reports do not independently
establish compatibility between factory cotton grades
and published market observations.

The existing Rajkot BRD grade-selection rules remain
unchanged. However, the downloaded modal-price reports
cannot satisfy the minimum and maximum price requirements
for Kala and Fine grades respectively.

Variety and grade compatibility must remain flagged
as unverified. Additional source investigation and
approved mapping rules are required before grade-specific
market comparisons can be implemented.

No variety or grade classification has been inferred
or assigned to the downloaded market records.



## 7. Missing Market-Price Handling

The proposed working assumption is to flag missing
or unmatched market prices as unavailable.

The following controls are proposed:

- Preserve the original purchase record.
- Flag missing market prices or source dates.
- Do not replace missing prices with zero.
- Do not silently substitute another market's price.
- Do not assume a price from another date.
- Do not calculate a market-price difference
  when the applicable benchmark is unavailable.
- Retain unmatched records in reconciliation counts.

This approach remains subject to final approval.

### 7.1 Verified Missing Market-Date Findings

The reporting period from 1 December 2025 to
30 November 2026 contains 365 calendar days.

For Rajkot and Gondal APMC combined, this represents
730 possible calendar market-days.

| Market | Calendar Days | Reported Dates | Unreported Dates | Calendar Coverage |
|---|---:|---:|---:|---:|
| Rajkot APMC | 365 | 285 | 80 | 78.08% |
| Gondal APMC | 365 | 157 | 208 | 43.01% |
| Total | 730 | 442 | 288 | 60.55% |

No repeated market-date keys were identified.

The exact 288 unreported market-days have been
documented in the locally generated
`missing_market_dates.csv` evidence file.

These figures represent calendar-day coverage,
not confirmed trading-day coverage.

Unreported dates must not be interpreted as:

- Zero market arrivals.
- Zero market prices.
- Confirmed market holidays.
- Confirmed market closures.

The reasons for unavailable market observations
remain unverified.

Unequal market coverage must be considered when
interpreting market-price comparisons.

No missing prices have been imputed, interpolated
or substituted.


## 8. Public Market Data Sources

AGMARKNET is the identified public market-price source
for Rajkot and Gondal APMCs.

CEDA Agri Market Data may be considered as a
historical reference source, subject to verification.

The existing market-source documentation records
the preliminary source investigation.


All 12 monthly reports for the requested reporting
period have been collected, consolidated and inspected.

Calendar-day coverage has been quantified, and
unreported market dates have been documented.

Complete daily market coverage has not been established.
Cotton variety compatibility, grade compatibility
and the published moisture basis remain unverified.


Market-rate unit conversion must be distinguished
from moisture normalization.


### 8.1 Market Data Traceability Requirements

Each retrieved market-price observation should retain
the following source information wherever available:

- Source name and source reference.
- Market or APMC name.
- Market transaction or reporting date.
- Cotton variety.
- Published grade or quality description.
- Original published market rate.
- Original rate unit, such as INR per Quintal.
- Published minimum, modal and maximum rates, where available.
- Source retrieval date.
- Original published moisture basis, if explicitly provided.

The original published market rate and unit must be
preserved separately from any converted analytical value.

Missing source metadata must be flagged rather than
silently inferred.

The source moisture basis must remain marked as
unverified unless supported by an authoritative source.

Final field names and data types must be coordinated
with the data-loading and clean-table teams.


For example:

- 1 Quintal = 100 kg.
- 1 Man = 20 kg.
- INR per Quintal divided by 5 gives INR per Man.

Unit conversion alone does not establish a common
moisture basis.

### 8.2 Verified AGMARKNET Collection and Monthly Coverage

Source: [AGMARKNET](https://agmarknet.gov.in/home)

Source retrieval date: 30 December 2026.

Local consolidation and validation date:
31 December 2026.

Report selection:

- Report: All Type of Report (All Grades).
- Report type: Market Wise.
- State: Gujarat.
- District: Rajkot.
- Markets: Rajkot APMC and Gondal APMC.
- Commodity group: Fibre Crops.
- Commodity: Cotton.
- Reporting frequency: Date Wise.
- Measures: Arrival Quantity and Weighted Average Modal Prices.
- Reporting period: December 2025 to November 2026.

All 12 monthly Excel reports contain the Data_Report
worksheet and ten source columns.

The following monthly coverage results were verified
through execution of the local consolidation and
coverage analysis scripts.

| Month | Calendar Days | Rajkot Reported | Rajkot Unreported | Rajkot Coverage | Gondal Reported | Gondal Unreported | Gondal Coverage |
|---|---:|---:|---:|---:|---:|---:|---:|
| Dec 2025 | 31 | 27 | 4 | 87.10% | 21 | 10 | 67.74% |
| Jan 2026 | 31 | 25 | 6 | 80.65% | 16 | 15 | 51.61% |
| Feb 2026 | 28 | 24 | 4 | 85.71% | 9 | 19 | 32.14% |
| Mar 2026 | 31 | 20 | 11 | 64.52% | 8 | 23 | 25.81% |
| Apr 2026 | 30 | 25 | 5 | 83.33% | 14 | 16 | 46.67% |
| May 2026 | 31 | 26 | 5 | 83.87% | 12 | 19 | 38.71% |
| Jun 2026 | 30 | 25 | 5 | 83.33% | 17 | 13 | 56.67% |
| Jul 2026 | 31 | 26 | 5 | 83.87% | 17 | 14 | 54.84% |
| Aug 2026 | 31 | 22 | 9 | 70.97% | 10 | 21 | 32.26% |
| Sep 2026 | 30 | 20 | 10 | 66.67% | 16 | 14 | 53.33% |
| Oct 2026 | 31 | 26 | 5 | 83.87% | 14 | 17 | 45.16% |
| Nov 2026 | 30 | 19 | 11 | 63.33% | 3 | 27 | 10.00% |
| Total | 365 | 285 | 80 | 78.08% | 157 | 208 | 43.01% |

Calendar coverage is calculated as:

Reported unique market dates / Calendar days x 100.

The consolidated dataset contains 442 market records
with no repeated market-date keys.

Gondal APMC has lower calendar coverage than Rajkot
APMC throughout the reporting period.

The lowest observed coverage is Gondal APMC in
November 2026, with three reported dates out of
30 calendar days.

The monthly coverage summary and exact missing-date
list have been generated locally for team review.


### 8.3 Implemented Source Traceability

The locally consolidated AGMARKNET dataset preserves
the original market observations and their source
references.

The following traceability fields have been implemented:

| Field | Purpose |
|---|---|
| SOURCE_FILE | Identifies the local source Excel filename |
| SOURCE_SHEET | Identifies the original worksheet |
| SOURCE_EXCEL_ROW | Identifies the original Excel row number |
| REPORT_MONTH | Identifies the monthly reporting period |
| MARKET_DATE_ORIGINAL | Preserves the original reported date |
| MARKET_DATE | Stores the standardized reporting date |

Original arrival quantities, arrival units, modal prices
and price units are retained.

All 442 consolidated records passed the preliminary
source traceability completeness check.

The original downloaded Excel reports remain unchanged
and are stored separately from the Git repository.

The source filenames refer to the locally organized
downloaded reports.

These fields represent the current local market-data
processing structure and not an approved production
DuckDB schema.

Final schema integration remains subject to team review.


### 8.4 Market Measurement Unit Standardization

The downloaded AGMARKNET reports use:

- Arrival quantity: Metric Tonnes.
- Modal price: INR per Quintal.

The following measurement unit conversions have been
implemented in the local market-data processing script.

| Measurement | Original Unit | Standardized Unit | Conversion |
|---|---|---|---|
| Arrival quantity | Metric Tonnes | Kilograms | Multiply by 1000 |
| Modal price | INR per Quintal | INR per 20 kg | Divide by 5 |

The derived analytical fields are:

- ARRIVAL_QUANTITY_KG
- MODAL_PRICE_INR_PER_20KG

The original source values and units remain preserved
separately from the derived analytical values.

Verified execution results:

| Check | Result |
|---|---|
| Input market records | 442 |
| Standardized market records | 442 |
| Row count difference | 0 |
| Original column preservation | PASS |
| Source traceability preservation | PASS |
| Original modal price range | INR 7000 to 9855 per Quintal |
| Converted modal price range | INR 1400 to 1971 per 20 kg |
| Original arrival quantity range | 0.6 to 520 Metric Tonnes |
| Converted arrival quantity range | 600 to 520000 kg |

The following limitation flags have been retained:

| Field | Status |
|---|---|
| MOISTURE_BASIS_STATUS | UNVERIFIED |
| MOISTURE_NORMALIZATION_STATUS | NOT_APPLIED |
| VARIETY_STATUS | NOT_AVAILABLE_IN_REPORT |
| GRADE_STATUS | NOT_AVAILABLE_IN_REPORT |

Measurement unit standardization does not constitute
moisture normalization.

No 12% moisture normalization, broker commission
calculation or financial impact calculation has been
performed.

The standardized market dataset remains local and
has not been integrated into the production pipeline.



## 9. Pending Decisions and Working Assumptions

| Issue | Proposed Working Assumption | Status |
|---|---|---|
| APMC moisture basis | Preserve recorded source rates | Pending verification |
| 12% normalization formula | Do not implement until approved | Pending |
| Interim market comparison | Recorded rates only, explicitly not 12% normalized | Proposed |
| Broker commission base | Keep commission separate without assuming the calculation base | Pending |
| Overlapping purchase categories | Flag for mapping review | Pending |
| Gondal grade mapping | Do not reuse Rajkot grade rules automatically | Pending |
| Cotton variety compatibility | Flag unverified mappings | Pending |
| Missing market prices | Flag as unavailable without substitution | Proposed |
| Historical market coverage | All 12 monthly reports collected; calendar coverage quantified and missing dates documented | Local verification completed; full daily coverage not established |
| Unreported market dates | Retain unavailable dates without assuming zero arrivals or market closures | 288 market-days identified; reasons unverified |
| Market grade and variety availability | Do not infer classifications from all-grades modal-price reports | Report limitations verified; compatibility pending |
| Market measurement unit standardization | Preserve original values and derive kilograms and INR per 20 kg | Locally implemented and verified |
| Market-data pipeline integration | Coordinate final schema and integration with the team | Pending |
| Financial impact methodology | Do not claim verified moisture-adjusted financial impact | Pending |




## 10. Reconciliation and Team Dependencies

Every original purchase row must remain accounted
for throughout the loading, validation and market
analysis process.

### 10.1 File-Level Reconciliation

File-wise reconciliation must record:

- Source filename.
- Source row count.
- Loaded row count.
- Rejected or quarantined row count, where applicable.
- Unaccounted row count.
- Reconciliation difference.

File-level reconciliation must establish that
all source rows are accounted for.

### 10.2 Record-Level Reconciliation

Individual purchase records must remain traceable
to their original source records.

Record-level reconciliation should distinguish:

- Successfully loaded records.
- Records with validation failures.
- Records with missing market prices.
- Records with unresolved market mappings.
- Records with overlapping purchase categories.
- Records with unconfirmed grade or variety mappings.
- Records requiring manual investigation.

Records must not be silently dropped because
of validation failures or unresolved market mappings.

### 10.3 Reconciliation Exceptions

Reconciliation exceptions must be documented
separately from market mapping exceptions.

Any discrepancy between source and loaded row counts
must be investigated and explained.

Records retained for manual investigation must
remain included in the reconciliation totals.

No reconciliation figures will be presented as
verified until supported by actual execution results.

### 10.4 Team Dependencies

The following activities require coordination:

- Data-loading and clean-table schema confirmation.
- Validation and invalid-record handling.
- Market mapping and exception classification.
- Quantity standardization integration.
- Farmer identifier pseudonymization integration.
- Privacy verification of analytical outputs.

Verified reconciliation results will be consolidated
into the revised Design Document and Decision Log
by the project coordination team.

This document records verified local public market-data
file reconciliation and preliminary validation results.

It does not independently verify client purchase-data
file reconciliation, client purchase record-level
reconciliation or production integration.


### 10.5 Verified Public Market-Data File Reconciliation

The following reconciliation results relate exclusively
to the downloaded public AGMARKNET reports.

They do not represent client purchase-data reconciliation
or production database integration.

| Local Source Filename | Worksheet Rows | Metadata Rows | Rajkot Records | Gondal Records | Consolidated Records | Difference |
|---|---:|---:|---:|---:|---:|---:|
| Decembe2025r.xlsx | 53 | 5 | 27 | 21 | 48 | 0 |
| January2026.xlsx | 46 | 5 | 25 | 16 | 41 | 0 |
| February2026.xlsx | 38 | 5 | 24 | 9 | 33 | 0 |
| March2026.xlsx | 33 | 5 | 20 | 8 | 28 | 0 |
| April2026.xlsx | 44 | 5 | 25 | 14 | 39 | 0 |
| May2026.xlsx | 43 | 5 | 26 | 12 | 38 | 0 |
| June2026.xlsx | 47 | 5 | 25 | 17 | 42 | 0 |
| July2026.xlsx | 48 | 5 | 26 | 17 | 43 | 0 |
| August2026.xlsx | 37 | 5 | 22 | 10 | 32 | 0 |
| September2026.xlsx | 41 | 5 | 20 | 16 | 36 | 0 |
| October2026.xlsx | 45 | 5 | 26 | 14 | 40 | 0 |
| November2026.xlsx | 27 | 5 | 19 | 3 | 22 | 0 |
| Total | 502 | 60 | 285 | 157 | 442 | 0 |

The 60 non-data worksheet rows comprise:

- 24 report title and column-header rows.
- 36 blank, note and weighted-average formula rows.

These rows are report metadata and not market
observations.

Reconciliation difference is calculated as:

Worksheet rows - Metadata rows - Consolidated records.

All 12 source files have a reconciliation difference
of zero.

No market observation was discarded during consolidation.

No repeated keys were identified using MARKET,
COMMODITY and MARKET_DATE.

The original December filename has been retained
in the traceability documentation.

The locally generated file_reconciliation.csv and
duplicate_market_dates.csv provide supporting evidence.

Client purchase record-level market matching,
mapping exceptions and production reconciliation
remain separate pending activities.

### 10.6 Preliminary Public Market-Data Validation

The consolidated dataset was subjected to 18 preliminary
data quality checks.

| Validation Category | Checks Executed | Passed |
|---|---:|---:|
| Arrival quantity validation | 5 | 5 |
| Modal price validation | 4 | 4 |
| Source classification and unit validation | 7 | 7 |
| Repeated market-date key validation | 1 | 1 |
| Source traceability completeness | 1 | 1 |
| Total | 18 | 18 |

Verified execution summary:

- Market records checked: 442.
- Checks passed: 18.
- Checks requiring review: 0.
- Validation exception entries: 0.

Arrival quantity validation covers missing,
non-numeric, infinite, negative and zero values.

Modal price validation covers missing, non-numeric,
infinite and non-positive values.

Classification validation covers state, district,
commodity group, commodity, market, arrival unit
and price unit.

The supporting local evidence files are:

- market_validation_summary.csv
- market_validation_exceptions.csv

These checks establish preliminary structural and
numeric consistency within the downloaded dataset.

They do not establish source business accuracy,
grade compatibility, variety compatibility,
market moisture basis or approved comparison methodology.

No client purchase-data verification or production
pipeline integration is implied by these results.




## 11. Scope and Approval Restrictions

The current work is limited to documentation,
methodology review and first-slice planning.

The revised design and proposed methodology remain
subject to team review and client approval.

The following activities must not proceed without
the applicable written approvals:

- Implementation of market moisture normalization.
- Selection of an unconfirmed 12% moisture conversion formula.
- Calculation or reporting of moisture-adjusted
  financial impact.
- Calculation of broker commission amounts before
  confirmation of the applicable calculation base.
- Adoption of unconfirmed Gondal grade or variety mappings.
- Automatic resolution of overlapping purchase categories
  before classification priority is confirmed.
- Substitution of missing market prices or unapproved
  market benchmarks.
- Development beyond the approved first data slice.

Recorded-rate comparisons, if approved for the first
slice, must be clearly labelled as recorded-rate
comparisons and must not be presented as verified
12% moisture-normalized comparisons.

Original source values must remain preserved and
traceable throughout future processing.

No proposed assumption in this document should
be interpreted as an approved client business rule.

Further implementation must follow the revised
Design Document, Decision Log and written client
approval.


## 12. References

- Business Requirements Document (BRD).
- Client feedback dated 18, 25 and 26 December 2026.
- [Design Document](design.md)
- [Decision Log](decision-log.md)
- [Market Data Sources](market-data-sources.md)

### 12.1 Supporting Local Processing Scripts and Evidence

The AGMARKNET market-data processing activities are
supported by the following locally prepared Python
scripts.

| Script | Purpose |
|---|---|
| consolidate_agmarknet.py | Consolidates the 12 monthly reports and verifies file-level reconciliation |
| analyze_market_coverage.py | Calculates monthly calendar coverage and identifies unreported market dates |
| validate_market_data.py | Performs 18 preliminary market-data quality checks |
| standardize_market_units.py | Standardizes arrival quantities and modal price measurement units |

The following supporting CSV files have been generated.

| Evidence File | Purpose |
|---|---|
| agmarknet_consolidated.csv | Consolidated market observations with source traceability |
| file_reconciliation.csv | File-wise source and consolidated row reconciliation |
| duplicate_market_dates.csv | Repeated market-date key investigation |
| monthly_coverage.csv | Month-wise calendar coverage summary |
| missing_market_dates.csv | Exact unreported market dates |
| market_validation_summary.csv | Preliminary validation results |
| market_validation_exceptions.csv | Validation exception records |
| agmarknet_standardized.csv | Market observations with derived standardized units |

The four Python scripts and eight CSV evidence files
are maintained in a separate local workspace.

The 12 original downloaded Excel reports are preserved
separately and remain unchanged.

These supporting files have not been committed to
the Git repository or integrated into the production
DuckDB or Parquet pipeline.

Evidence sharing, repository inclusion and final
integration will be coordinated with the project team.


## 13. Review and Handover

Prepared for Tanishka Mukhi for team review and
consolidation into the revised Design Document
and Decision Log.

### 13.1 Completed Local Market-Data Activities

As of 31 December 2026, the following activities
have been completed locally:

- Collection of all 12 monthly AGMARKNET reports.
- Consolidation of 442 market observations.
- Verification of 285 Rajkot APMC records.
- Verification of 157 Gondal APMC records.
- Month-wise calendar coverage analysis.
- Identification of 288 unreported market-days.
- File-level reconciliation with zero differences.
- Repeated market-date key verification with zero
  repeated keys identified.
- Execution of 18 preliminary data quality checks,
  all passed with zero exception entries.
- Measurement unit standardization with original
  source values preserved.
- Documentation of source traceability and
  market comparison limitations.
- Preparation of reusable local processing scripts
  and supporting CSV evidence.

### 13.2 Pending Decisions and Dependencies

The following activities remain pending:

- Team review of the market-data processing results.
- Coordination of source documentation and evidence sharing.
- Verification of published market moisture basis.
- Client approval of the 12% normalization methodology.
- Verification of cotton variety and grade compatibility.
- Availability of minimum and maximum market prices
  required by the existing Rajkot BRD grade rules.
- Confirmation of Gondal grade-selection rules.
- Confirmation of overlapping purchase-category priority.
- Approval of the broker commission calculation base.
- Approval of the financial impact methodology.
- Final clean-table schema coordination.
- Client purchase record-level market matching.
- Production DuckDB and Parquet pipeline integration.

### 13.3 Current Review Status

The local AGMARKNET collection, consolidation,
coverage analysis, preliminary validation and
measurement unit standardization activities are
completed for team review.

The proposed recorded-rate comparison methodology
remains subject to client approval.

No 12% moisture-normalized comparison, broker
commission amount or financial impact calculation
has been implemented.

The Week 3 market-data activity remains In Progress
pending team review and resolution of applicable
dependencies.

Final methodology decisions and further development
remain subject to client approval.
