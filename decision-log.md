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

## 5. Data Sources

- Client purchase files: December 2025 – November 2026.
- Agmarknet public market prices.
- CEDA Agri Market Data for historical reference.

## 6. Project Documentation

All business decisions, assumptions and changes will be maintained in this file.

**Important:** No unconfirmed assumption will be treated as an approved client rule.

**Project:** HarvestIQ Phase 1  
**Team:** LogicVeda Technologies