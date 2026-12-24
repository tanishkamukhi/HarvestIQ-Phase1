# HarvestIQ Phase 1 – Decision Log

**Project:** Kapas Procurement Analytics  
**Client:** Saurashtra Cotton Ginning and Pressing Pvt. Ltd.  
**Version:** 1.1
**Last Updated:** 24 December 2026

## 1. Confirmed Business Rules

| No. | Decision | Status |
|---|---|---|
| 1 | Broker purchases compared with Rajkot APMC | Confirmed |
| 2 | Broker commission of 1% recorded separately | Confirmed |
| 3 | Gondal yard purchases compared with Gondal APMC | Confirmed |
| 4 | Rajkot gate purchases compared with Rajkot APMC | Confirmed |
| 5 | Moisture marked High treated as 12% and flagged | Confirmed |
| 6 | For every full percentage point above 8%, 1% of applicable weight is deducted | Confirmed |
| 7 | Percentage deductions apply to weight, not price | Confirmed |
| 8 | Daily purchase average is weighted by purchase quantity | Confirmed – 24 Dec 2026 |
| 9 | APMC comparison uses a common 12% moisture basis | Confirmed – 24 Dec 2026 |
| 10 | Daily report delivered as an Excel attachment by email to Hetal Patel and the MD | Confirmed – 24 Dec 2026 |
| 11 | Daily report generated on working days only | Confirmed – 24 Dec 2026 |

## 2. Existing Business Rules from BRD

- 1 Man = 20 kg.
- 1 Quintal = 100 kg.
- 1 Quintal = 5 Man.
- Rates below INR 3,000 are treated as per Man.
- Rates of INR 3,000 or above are treated as per Quintal.
- Factory standard moisture baseline is 8%.
- For every full percentage point above 8%, 1% of applicable weight is deducted.
- Fine is compared with Rajkot maximum price.
- Medium is compared with Rajkot modal price.
- Kala is compared with Rajkot minimum price.

## 3. Pending Decisions

| No. | Issue | Status |
|---|---|---|
| 1 | Original published APMC moisture basis | Pending |
| 2 | Exact formula for normalizing APMC prices to 12% moisture | Pending |
| 3 | Whether recorded factory quantity already includes moisture deductions | Pending |
| 4 | Comparable quantity basis for financial impact calculation | Pending |
| 5 | Official amount calculation | Pending |
| 6 | Meaning and unit of source QTY | Pending |
| 7 | Conflicting duplicate transaction handling | Pending |
| 8 | Test-row identification criteria | Pending |
| 9 | Broker commission calculation base | Pending |
| 10 | Overlapping broker and yard category mapping priority | Pending |
| 11 | Gondal grade benchmark selection | Pending |
| 12 | Cotton variety and grade compatibility | Pending |
| 13 | Historical Rajkot and Gondal APMC data coverage | Pending |
| 14 | Daily report effort, final release date and infrastructure dependencies | Pending |

## 4. Market Analysis Decisions and Assumptions

### 4.1 Factory Moisture Deduction

- Factory moisture deduction baseline is 8%.
- For every full percentage point above 8%, 1% of applicable cotton weight is deducted.
- Moisture recorded as "High" is interpreted as 12% and flagged.
- The factory deduction rule must remain separate from the APMC market comparison basis.
- Existing deductions must be checked to prevent double deduction.

### 4.2 APMC Moisture Comparison

- Client confirmed a common 12% moisture comparison basis on 24 December 2026.
- Original published APMC moisture basis must be verified.
- The exact normalization formula to 12% remains pending confirmation.
- The factory's 8% deduction formula must not automatically be applied to APMC prices.
- No unverified moisture-normalized market price will be presented as a confirmed comparable benchmark.

### 4.3 Daily Morning Comparison Sheet

Following client clarification received on 24 December 2026:

| Requirement | Confirmed Decision |
|---|---|
| Factory average | Weighted by purchase quantity |
| Market comparison | Common 12% moisture basis |
| Delivery format | Excel attachment |
| Recipients | Hetal Patel and MD |
| Delivery schedule | Working days only |
| Target delivery time | 9:00 AM |

The preliminary implementation estimate is 5–7 person-days, subject to technical and business-rule verification.

The estimate, final scope and release date are not yet approved.

### 4.4 Pending Daily Report Dependencies

- Confirm the original published APMC moisture basis.
- Confirm the normalization formula to 12%.
- Verify availability of previous working day's Rajkot APMC benchmark.
- Confirm email delivery and scheduling infrastructure.
- Validate the factory purchase data and weighted-average calculation.
- Confirm how missing or delayed market data will be communicated.

Missing market prices will be flagged rather than silently replaced with assumed values.

## 5. Proposed Assumptions Requiring Validation

- Conflicting duplicate transactions will be retained for investigation until approved handling criteria are available.
- Original transaction dates and values will be preserved.
- Other grade mappings will remain pending until approved.
- Amount discrepancies will be reported for investigation, not automatically treated as errors.
- No financial impact calculation will be finalized until the comparable price and quantity methodology is confirmed.

## 6. Data Sources

- Client purchase files: December 2025 – November 2026.
- AGMARKNET public market prices.
- CEDA Agri Market Data for historical reference, subject to verification.

## 7. Project Documentation and Approval

All confirmed decisions, assumptions, pending clarifications and revisions will be maintained in this file.

Related documentation:

- Design Document (`design.md`)
- Market Data Sources (`market-data-sources.md`)

**Design Approval Status:** Changes Requested – Pending Client Approval.

**Important:** No unconfirmed assumption will be treated as an approved client rule. Full market data integration beyond the first data slice remains paused until written client approval is received.

**Project:** HarvestIQ Phase 1 – Kapas Procurement Analytics
**Team:** LogicVeda Technologies
