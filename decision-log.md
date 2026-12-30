# HarvestIQ Phase 1 – Decision Log

**Project:** Kapas Procurement Analytics  
**Client:** Saurashtra Cotton Ginning and Pressing Pvt. Ltd.  
**Version:** 1.0

## 1. Confirmed Business Rules

| No. | Decision | Status |
|---|---|---|
| 1 | Broker purchases compared with Rajkot APMC | Confirmed |
| 2 | Broker commission of 1% recorded separately | Confirmed |
| 3 | Gondal yard purchases compared with Gondal APMC | Confirmed |
| 4 | Gate purchases compared with Rajkot APMC | Confirmed |
| 5 | Moisture marked High treated as 12% | Confirmed |
| 6 | High moisture records must be flagged | Confirmed |
| 7 | 1% deduction means 1% of weight | Confirmed |

## 2. Existing Business Rules from BRD

- 1 Man = 20 kg.
- Rates below 3,000 are treated as per Man.
- Rates of 3,000 or above are treated as per Quintal.
- Standard moisture level is 8%.
- For every full 1% above 8%, 1% of weight is deducted.
- Fine is compared with Rajkot maximum price.
- Medium is compared with Rajkot modal price.
- Kala is compared with Rajkot minimum price.

## 3. Pending Decisions

| No. | Issue | Status |
|---|---|---|
| 1 | Benchmark for other grades | Pending |
| 2 | Missing market price handling | Pending |
| 3 | Meaning of QTY | Pending |
| 4 | Conflicting duplicate transactions | Pending |
| 5 | Official amount calculation | Pending |
| 6 | Date format interpretation | Pending |
| 7 | Weekly Rate Sheet format | Pending |
| 8 | Final report format | Pending |

## 4. Proposed Assumptions

The following assumptions require team review and approval before implementation.

- Missing market prices will be flagged rather than silently filled.
- Conflicting duplicate records will be kept aside for investigation.
- Original transaction dates will be preserved during processing.
- Other grade mappings will remain pending until approved.
- Amount discrepancies will be reported for investigation.

### 4.1 Market Analysis Decisions Pending Confirmation

Updated: 19 December 2026

The following items have been identified during
the design revision following client feedback
received on 18 December 2026.

| Decision Required | Proposed Approach | Status |
|---|---|---|
| APMC moisture basis | Client requests 12% comparison; source basis and valid conversion method remain unverified. Use recorded rates only until approved. | Pending |
| Effective purchase price | Use cotton purchase amount excluding broker commission divided by applicable adjusted quantity | Pending |
| Source quantity interpretation | Confirm the meaning and unit of QTY before conversion | Pending |
| Broker commission calculation base | Confirm the applicable amount for calculating the 1% commission | Pending |
| Overlapping broker and yard categories | Confirm market mapping priority | Pending |
| Gondal grade benchmark selection | Confirm applicable minimum, maximum or modal price | Pending |
| Cotton variety compatibility | Confirm suitable factory grade and APMC variety mappings | Pending |
| Missing market prices | Flag unmatched records without silently substituting prices | Pending |
| Historical market coverage | Verify Rajkot and Gondal data availability for the complete reporting period | Pending |

### 4.2 Existing BRD and Client-Confirmed Rules

- Standard moisture level is 8%, as defined in the BRD.
- Moisture recorded as "High" is treated as 12%
  and the affected record must be flagged.
- For every full percentage point above 8% moisture,
  deduct 1% of the applicable weight.
- Percentage deductions apply to weight, not price.
- Broker purchases are included in market comparisons.
- The 1% broker commission is reported separately.
- Gondal yard purchases use Gondal APMC prices.
- Rajkot gate purchases use Rajkot APMC prices.
- Every original purchase row must be accounted for
  in the reconciliation.

No pending assumption will be treated as an
approved business rule.

Full market data collection and development beyond
the first data slice remain paused until written
client approval is received.

Related documentation:

- [Design Document](design.md)
- [Market Data Sources](market-data-sources.md)

## 5. Data Sources

- Client purchase files: December 2025 – November 2026.
- Agmarknet public market prices.
- CEDA Agri Market Data for historical reference.

## 6. Project Documentation

All business decisions, assumptions and changes will be maintained in this file.

**Important:** No unconfirmed assumption will be treated as an approved client rule.

**Project:** HarvestIQ Phase 1  
**Team:** LogicVeda Technologies

## 7. Client Clarifications and Release Conditions (21-26 December 2026)

### 7.1 Moisture and Price Comparison

- The factory's BRD deduction uses an 8% standard and deducts 1% of applicable weight for each full percentage point above 8%. A recorded `High` moisture value is interpreted as 12% and the row is flagged.
- These factory weight rules are separate from APMC price normalization.
- The client requests a 12% basis for Rajkot and Gondal price comparisons, but the published APMC moisture basis and a valid conversion formula remain unconfirmed.
- **Working assumption pending client confirmation:** retain original APMC rates and source moisture; show recorded rates only, clearly labelled as unnormalized. Do not claim a 12% comparison or publish normalized price gaps/financial impacts until the method is approved.
- Broker purchases remain in the Rajkot comparison. The 1% commission is reported separately and excluded from the cotton purchase price.
- Gate purchases at Rajkot use Rajkot APMC; Gondal yard purchases use Gondal APMC.

### 7.2 Dashboard Visibility Requirement

- Management view retains the complete moisture readings, deductions and dependent calculations.
- Visitor view removes only moisture deduction details and calculations that depend on them; all other dashboard content stays the same.
- Keep the views separate so visitor users cannot access management figures. Keep the visitor view out of use until Hetal Patel confirms it after review with Mansukhbhai Vaghasiya.

### 7.3 Accepted Daily Sheet Conditions

The client accepted the daily morning sheet proposal on 25 December 2026, with these conditions:

- The factory average is weighted by purchase quantity.
- The requested comparison basis is 12% moisture, but normalized price gaps remain pending until the APMC method is approved.
- Delivery is an Excel attachment emailed to Hetal Patel and the MD on working days, by 9:00 AM.
- Target release date: 12 January 2027.
- Accepted estimate: 7.5 person-days.
- Deferred: extended historical APMC integration, advanced historical market trends, additional market integrations and non-essential dashboard enhancements.

### 7.4 File-Wise Source-to-Clean Reconciliation

The build independently counted each source CSV and compared it with the corresponding rows in DuckDB `clean_transactions`. All source rows are preserved, including rows with data-quality flags and repeated transaction IDs.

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

The reproducible summary is written to `data/quality_reports/row_reconciliation.csv`; it is generated locally and is excluded from Git. The current source slice has 464 `High` moisture rows. The clean table maps each to 12% and flags it; this does not normalize APMC prices.

The revised design remains pending after the client's 26 December change request. The recorded-rate-only assumption above is a proposed response and is not an approval to calculate normalized price gaps.
