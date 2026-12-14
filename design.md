# HarvestIQ Phase 1 – Design Document

## Project Information

- Project: Data Foundation and Market Analytics
- Client: Saurashtra Cotton Ginning and Pressing Pvt. Ltd.
- Release: v1.0.0
- Prepared by: Stayleen Mudholkar
- Responsibility: Market Data Analysis
- Status: Draft – Pending Client Approval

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
- Standardize comparable prices into INR per 20 kg.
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

- Source: Agmarknet or data.gov.in.
- Commodity: Raw cotton (Kapas).
- Markets: Rajkot and Gondal APMC.
- Period: December 2025 to November 2026.
- Collect daily prices and arrivals.
- Record the source and download date.
- Identify missing market dates.
- Standardize market price units before comparison.
- Match purchase records with the appropriate market, date and grade.
- Preserve original public market data without manual editing.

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

Proposed comparison formulas:

Price Difference = Comparable Purchase Price - Market Benchmark Price

Premium Percentage = (Price Difference / Market Benchmark Price) * 100

Financial Impact = Price Difference * Comparable Quantity in 20 kg units

Positive financial impact represents additional purchase cost.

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

- Document version: 0.1
- Status: Draft
- Client submission date: Pending
- Client approval date: Pending
- Approval evidence: Pending

Development beyond the first data slice will remain paused until client approval or written permission is received.

## 17. Conclusion

HarvestIQ Phase 1 will establish a reliable and validated data foundation for cotton purchase analysis. The system will help the client understand purchase price differences against applicable APMC market benchmarks and quantify their financial impact.