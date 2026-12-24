# HarvestIQ Phase 1 – Design Document

## Project Information

- Project: Data Foundation and Market Analytics
- Client: Saurashtra Cotton Ginning and Pressing Pvt. Ltd.
- Release: v1.0.0
- Prepared by: Stayleen Mudholkar
- Responsibility: Market Data Analysis
- Status: Revised Draft - Changes Requested - Pending Client Approval

## 1. Project Overview

HarvestIQ Phase 1 aims to build a reliable data
foundation for cotton purchase analysis and compare
the factory's purchase prices with APMC market prices.

## 2. Business Objective

Determine whether the factory pays above or below
the market price for raw cotton and quantify the
financial impact of the price difference.

## 3. Technology Stack

- Python 3.11+
- Pandas
- DuckDB
- Parquet
- Pandera
- Streamlit
- Git and GitHub
- Docker
- GitHub Actions
## 4. Data Flow

### Input Files
- Twelve monthly cotton purchase transaction files (December 2025 to November 2026).
- Daily cotton market prices and arrivals from Agmarknet.
- Client business requirements and report formats.

### Processing Steps
- Load monthly purchase files using Python and Pandas.
- Standardize column names, dates and measurement units.
- Validate records using Pandera.
- Identify duplicates, missing values and invalid records.
- Quarantine rejected records with documented reasons.
- Apply confirmed client business rules.
- Integrate purchase records with APMC market data.
- Store cleaned data in Parquet and query using DuckDB.

### Output Tables
- Cleaned purchase transactions.
- Daily APMC market prices and arrivals.
- Purchase and market price comparison.
- Quarantined records.
- Weekly market analysis summaries.

## 5. System Architecture

Raw Purchase Files + Agmarknet Market Data
                    |
                    v
           Data Ingestion (Python)
                    |
                    v
         Data Cleaning (Pandas)
                    |
                    v
        Data Validation (Pandera)
                    |
                    v
          Clean Parquet Files
                    |
                    v
          DuckDB SQL Warehouse
                    |
                    v
         Market Price Analysis
                    |
                    v
          Streamlit Dashboard

## 6. Proposed Database Tables

| Table | Purpose |
|---|---|
| fact_purchases | Cleaned cotton purchase transactions |
| fact_market_prices | Daily APMC prices and arrivals |
| dim_date | Date and reporting periods |
| dim_market | Market information |
| dim_grade | Standardized cotton grades |
| dim_farmer | Anonymized farmer codes |
| quarantine_records | Rejected records and reasons |
| weekly_summary | Weekly purchase and market comparisons |

Final column definitions will be verified against the source files.

## 7. Data Validation Rules

- Validate every column against its expected data type.
- Check missing and invalid values.
- Identify duplicate transaction IDs.
- Identify test records and conflicting transactions.
- Standardize quantities into kilograms.
- Standardize comparable prices into INR per Quintal
  and retain INR per 20 kg for factory reporting.
- Flag invalid dates, quantities and prices.
- Record every correction and rejection.
- Reconcile input row counts with loaded and quarantined rows.
- Prevent duplicate loading when the pipeline is rerun.

## 8. Client-Confirmed Business Rules

Based on the client response dated 13 December 2026:

- Broker purchases use the Rajkot benchmark.
- Brokers receive a 1% commission separately from the purchase price.
- Gondal yard purchases use Gondal APMC prices.
- Gate purchases use Rajkot APMC prices.
- Moisture recorded as "High" is treated as 12% and flagged.
- Percentage-based weight deductions are applied to weight.
- Unresolved business rules will be recorded in the decision log.

The priority of market selection for overlapping broker and yard categories requires clarification.

## 9. Market Data Integration

- Primary reference source: AGMARKNET.
- Alternative sources: CEDA Agri Market Data and
  data.gov.in, subject to coverage verification.
- Commodity: Raw cotton (Kapas).
- Markets: Rajkot and Gondal APMC.
- Period: December 2025 to November 2026.
- Collect daily prices and arrivals.
- Record the source and download date.
- Identify missing market dates.
- Standardize market price units before comparison.
- Match purchase records with the appropriate market, date and grade.
- Preserve original public market data without manual editing.

### 9.1 Detailed Market Data Documentation

Detailed public market data research and the proposed
comparison methodology are maintained in
[Market Data Sources](market-data-sources.md).

### 9.2 Client-Requested Market Comparison Rules

Updated on 19 December 2026 in response to client
feedback received on 18 December 2026.

- AGMARKNET is the original public market reference
  source for Rajkot and Gondal APMCs.
- Alternative public sources will be evaluated for
  historical coverage and data verification.
- Gondal yard purchases will use Gondal APMC prices.
- Rajkot gate purchases will use Rajkot APMC prices.
- Broker purchases will be included in the comparison
  using Rajkot APMC prices.
- The 1% broker commission will be reported separately
  from the cotton purchase price.
- All price comparisons will use consistent units.
- The factory moisture deduction baseline is 8%. The client confirmed on 24 December 2026 that APMC market comparisons will use a common 12% moisture basis. The normalization methodology remains pending confirmation.
- Moisture recorded as "High" will be interpreted
  as 12%, and the affected records will be flagged.
- For every full percentage point above 8% moisture,
  1% of the applicable weight will be deducted.
- Percentage deductions apply to weight, not price.
- Missing market prices and unmatched purchase
  records will be flagged and retained for reconciliation.

### 9.3 Factory Deduction and APMC Comparison Basis

The expected weight deduction will be calculated as:

Expected Deduction (%) =
max(0, floor(Moisture Percentage - 8))

Adjusted Weight =
Applicable Weight * (1 - Expected Deduction (%) / 100)

The factory moisture deduction rule and APMC market comparison basis are separate business rules.

**Factory deduction rule:**
- Baseline moisture: 8%.
- For every full percentage point above 8%, 1% of the applicable cotton weight is deducted.
- Moisture recorded as "High" is interpreted as 12% and flagged.
- Example: For 1,000 kg at 12% moisture, the proposed deduction is 4% (40 kg), resulting in 960 kg adjusted weight. This example assumes the deduction has not already been applied to the recorded quantity.

**APMC comparison rule:**
- Market prices will be compared on a common 12% moisture basis.
- The original published APMC moisture basis and the formula for normalization to 12% are pending confirmation.
- The factory's 8% deduction formula must not be automatically applied to published APMC prices.
- The existing factory quantity deduction treatment and comparable quantity basis must be confirmed to prevent double deduction.

No final financial impact calculation will be treated as approved until these assumptions are confirmed in writing.

The proposed effective purchase price will use the
cotton purchase amount excluding broker commission
and the applicable adjusted quantity.

The official amount calculation, quantity basis and
published APMC moisture basis require confirmation.

Comparisons with an unverified market moisture basis
will be flagged and will not be presented as confirmed
like-for-like comparisons.

### 9.4 Outstanding Decisions and Approval

Unresolved business rules and calculation assumptions
will be maintained in the
[Decision Log](decision-log.md).

Detailed market data risks, validation checks,
benchmark selection and financial impact measures
are documented in
[Market Data Sources](market-data-sources.md).

Full market data collection and implementation beyond
the first data slice remain paused until written
client approval is received.

## 10. Business Measures

The following measures will be calculated:

- Total cotton purchase quantity.
- Total purchase expenditure.
- Average purchase price.
- Moisture-adjusted purchase price.
- Applicable APMC benchmark price.
- Purchase price difference against market price.
- Percentage premium or discount.
- Financial impact of paying above or below market price.
- Weekly and monthly price trends.
- Broker commission.
- Margins and payment delays where supported by available data.

### Proposed Comparison Methodology

The following measures are proposed, subject to confirmation of the pending business rules:

- Price difference between comparable factory purchase price and APMC benchmark.
- Premium or discount percentage.
- Estimated financial impact of paying above or below market price.

The proposed formulas are:

Price Difference = Comparable Purchase Price - Market Benchmark Price

Premium Percentage = (Price Difference / Market Benchmark Price) × 100

Financial Impact = Price Difference per Quintal × Comparable Quantity in Quintals

Equivalent calculations may use INR per Man (20 kg), provided the price and quantity use the same unit.

Positive price difference indicates that the factory purchase price is above the applicable market benchmark.

**Pending confirmation:**
- Final factory purchase price calculation.
- APMC price normalization to the common 12% moisture basis.
- Treatment of existing factory weight deductions.
- Comparable quantity and financial impact calculation basis.

No final financial impact result will be reported until these assumptions receive written client approval.

Final moisture adjustment, grade mapping and quantity basis must follow the BRD and documented decisions.

## 11. Dashboard Design

The Streamlit dashboard will include:

- Purchase overview and key performance indicators.
- Weekly and monthly purchase trends.
- Rajkot and Gondal market price trends.
- Purchase price versus market price comparison.
- Premium and discount analysis.
- Moisture and grade analysis.
- Financial impact analysis.
- Data quality summary.
- Filters for date, market and cotton grade.

## 12. Testing and Quality Assurance

- Unit tests using pytest.
- Data validation tests using Pandera.
- Row count reconciliation tests.
- Duplicate detection tests.
- Business calculation tests.
- Market price matching tests.
- Repeat-run consistency tests.
- Automated testing using GitHub Actions.
- Reproducible pipeline execution on a clean machine.

## 13. Data Privacy and Security

- Do not commit confidential client files to GitHub.
- Represent farmers using anonymized codes.
- Exclude personal information from dashboards and logs.
- Keep raw and processed data outside version control.
- Never commit passwords or API keys.

## 14. Team Responsibilities

| Team Member | Responsibility |
|---|---|
| Krichan Adhikari | Data Loading |
| Ansa Alias | Data Validation |
| Stayleen Mudholkar | Market Data Analysis |
| Tanishka Mukhi | Dashboard Development and Project Coordination |

## 15. Expected Deliverables

- Validated purchase datasets.
- Public market datasets with source information.
- Documented DuckDB SQL tables.
- Streamlit dashboard.
- Data quality note.
- Findings report of no more than six pages.
- Design document and decision log.
- Pipeline execution logs for all twelve months.
- Release note and tagged source code.
- Demonstration video.

Forecasting is outside the scope of Phase 1.


## 16. Client Approval

- Document version: 0.2 (Proposed Revision)
- Initial client submission date: 18 December 2026
- Initial submission time: 10:12 PM
- Submitted by: Tanishka Mukhi
- Client feedback received: 18 December 2026
- Status: Changes Requested - Pending Approval
- Revised submission date: Pending
- Client approval date: Pending
- Approval evidence: Pending

### Revision Summary – 24 December 2026

The design documentation has been updated to incorporate the proposed revisions regarding:

- Separation of the factory's 8% moisture deduction rule from the APMC market comparison basis.
- Client-confirmed common 12% moisture basis for APMC market comparison, with normalization methodology pending confirmation.
- Treatment of "High" moisture as 12%, with affected records flagged.
- An example of factory weight deduction calculation.
- Pending confirmation of the original published APMC moisture basis and normalization formula.
- Pending confirmation of existing factory deductions and comparable quantity basis.
- Keeping financial impact calculations provisional until written client approval.
- Maintaining the distinction between confirmed business rules and pending assumptions.

**Approval Status:** Changes Requested – Pending Client Approval.

Full market data integration beyond the first data slice remains paused until written client approval is received.
## 17. Conclusion

HarvestIQ Phase 1 will establish a reliable and validated data foundation for cotton purchase analysis. The system will help the client understand purchase price differences against applicable APMC market benchmarks and quantify their financial impact.