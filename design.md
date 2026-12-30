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

### 7.1 Verified File-Wise Row Reconciliation

The DuckDB build independently counts each source CSV and compares that count
with its rows in `clean_transactions`. Every source row is retained; rows with
missing values, validation flags or repeated transaction IDs are not deleted.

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

The generated local summary is `data/quality_reports/row_reconciliation.csv`.
It contains counts only and is excluded from Git. The current source slice has
464 `High` moisture rows; the clean table stores 12% and flags each row.

## 8. Client-Confirmed Business Rules

Based on the client response dated 13 December 2026:

- Broker purchases use the Rajkot benchmark.
- Brokers receive a 1% commission separately from the purchase price.
- Gondal yard purchases use Gondal APMC prices.
- Gate purchases use Rajkot APMC prices.
- Moisture recorded as "High" is treated as 12% and flagged.
- Percentage-based weight deductions are applied to weight.
- Unresolved business rules will be recorded in the decision log.

Where a record has overlapping broker and yard classifications, flag it for confirmation rather than silently choosing a benchmark.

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

Updated in response to client feedback received 18-26 December 2026.

- Broker purchases are included in the same comparison using Rajkot APMC.
- The 1% broker commission is displayed separately and is not part of the cotton price.
- Gondal yard purchases use Gondal APMC; gate purchases at Rajkot use Rajkot APMC.
- Factory moisture recorded as "High" is treated as 12% and the row is flagged.
- Missing market prices and unmatched purchases remain flagged; they are not filled with zero.
- Source APMC rates and source moisture information are retained separately.

### 9.3 Factory Moisture Deduction and APMC Comparison Basis

The factory's BRD moisture deduction is separate from APMC moisture normalization.
The factory standard is 8%; for each full percentage point above 8%, 1% of
applicable weight is deducted. The confirmed "High" value is treated as 12%
and flagged for review. This factory weight rule is not used as an APMC price
conversion formula.

The client wants Rajkot and Gondal APMC comparisons on a 12% moisture basis,
but the source moisture basis and a valid conversion formula are not confirmed.
Until the client approves a method, the first-slice output will show recorded
APMC rates only, label them as unnormalized recorded rates, and make no claim
that they are on a common 12% basis. Price gaps and financial impacts that
require normalized rates remain pending. Original rates and available source
moisture fields will be retained.

The proposed effective purchase price (excluding broker commission, divided
by applicable adjusted quantity) also remains pending confirmation of the
official amount calculation and quantity basis.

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

The following measures are planned. Measures requiring an unapproved normalized
APMC rate remain pending and must not be presented as verified results:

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

Financial Impact =
Price Difference per Quintal * Comparable Quantity in Quintals

Equivalent calculations may use INR per Man
(20 kg), provided the quantity uses the same unit.

Positive financial impact represents additional purchase cost.

The formulas above are not authorized for production price-gap reporting until
the APMC normalization method, grade mapping, official amount calculation and
quantity basis are confirmed. The first slice can report recorded-rate inputs
and data quality only.


## 11. Dashboard Design

The dashboard must provide two separate views:

- **Management view:** retain the full moisture reading, deduction details and related calculations.
- **Visitor view:** remove only moisture deduction details and calculations that depend on them; keep other dashboard information unchanged. Keep the views separate so visitor access cannot expose management figures. Do not use the visitor view until Hetal Patel confirms it after review with Mansukhbhai Vaghasiya.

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
- File-wise source-to-clean row reconciliation with zero difference required for every monthly file.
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
- First data-slice design: changes requested on 26 December 2026; revised response and confirmation are pending.
- Daily morning sheet proposal: accepted on 25 December 2026 subject to the recorded assumptions, deferred scope and delivery conditions in decision-log.md.
- Visitor view: remains pending client confirmation before use.

### Revision Summary - 19 December 2026

The market data documentation has been revised
to address the client's feedback regarding:

- Rajkot and Gondal APMC benchmark mapping.
- Common 8% moisture basis methodology.
- Treatment of "High" moisture as 12% with flagging.
- Percentage-based weight deductions.
- Separate reporting of the 1% broker commission.
- Price and quantity standardization.
- Market data validation and risk mitigation.

The DuckDB first-slice tables and file-wise row reconciliation are now documented below.
The published APMC moisture basis and conversion method remain unconfirmed; recorded-rate-only comparisons must not be labelled as 12% normalized.
Development beyond the currently accepted first slice remains paused until the revised design is approved.


## 17. Conclusion

HarvestIQ Phase 1 will establish a reliable and validated data foundation for cotton purchase analysis. The system will help the client understand purchase price differences against applicable APMC market benchmarks and quantify their financial impact.