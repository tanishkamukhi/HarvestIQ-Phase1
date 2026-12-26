
# HarvestIQ Phase 1 – Market Analysis Assumptions

**Project:** Kapas Procurement Analytics
**Client:** Saurashtra Cotton Ginning and Pressing Pvt. Ltd.
**Prepared by:** Stayleen Mudholkar
**Role:** Market Data Analysis
**Last Updated:** 26 December 2026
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

## 8. Public Market Data Sources

AGMARKNET is the identified public market-price source
for Rajkot and Gondal APMCs.

CEDA Agri Market Data may be considered as a
historical reference source, subject to verification.

The existing market-source documentation records
the preliminary source investigation.

Complete historical coverage, cotton variety
compatibility and published moisture basis remain
unverified.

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
| Historical market coverage | Verify before claiming complete coverage | Pending |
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

This document does not independently verify
file-wise reconciliation, record-level reconciliation
or production integration.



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

## 13. Review and Handover

Prepared for Tanishka Mukhi for review and
consolidation into the revised Design Document
and Decision Log.

Final methodology decisions and further development
remain subject to client approval.
