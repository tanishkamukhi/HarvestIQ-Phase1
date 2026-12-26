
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

- Treat moisture recorded as "High" as 12%.
- Flag the affected record.
- Preserve the original moisture value.
- Do not assume that an APMC rate is already on a
  12% moisture basis because a purchase record is
  marked as High.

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

Rajkot APMC is the confirmed benchmark for broker
purchases, subject to resolution of overlapping
broker and yard classifications.

The commission calculation base and treatment of
overlapping purchase categories remain pending.

## 5. APMC Market Mapping

| Purchase Category | Applicable Benchmark | Status |
|---|---|---|
| Rajkot gate purchases | Rajkot APMC | Confirmed |
| Gondal yard purchases | Gondal APMC | Confirmed |
| Broker purchases | Rajkot APMC | Confirmed, with overlap priority pending |
| Overlapping broker and yard categories | Mapping priority to be confirmed | Pending |
| Unclassified purchases | Flag for review | Proposed |

Market benchmarks must not be substituted silently
when the applicable market data is unavailable.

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
for, including records with missing market prices
or unresolved market mappings.

File-wise reconciliation must show:

- Source filename.
- Source row count.
- Loaded row count.
- Difference.

Verified reconciliation counts will be consolidated
into the Design Document and Decision Log by the
project coordination team.

This document does not independently verify
file-wise reconciliation or production integration.

## 11. Scope and Approval Restrictions

The current work is documentation and methodology
review within the first-slice scope.

The revised design remains subject to client approval.

The following activities must not proceed without
the applicable approvals:

- Implementation of market moisture normalization.
- Adoption of unconfirmed grade mappings.
- Unverified moisture-adjusted financial calculations.
- Development beyond the first data slice.

No proposed assumption is presented as an
approved client decision.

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
