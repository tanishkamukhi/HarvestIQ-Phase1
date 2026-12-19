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
| APMC moisture basis | Verify whether published market prices represent the standard 8% moisture basis | Pending |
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