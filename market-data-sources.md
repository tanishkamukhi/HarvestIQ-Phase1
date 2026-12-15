# HarvestIQ Phase 1 - Market Data Sources

## 1. Project Information

- Project: Data Foundation and Market Analytics
- Prepared by: Stayleen Mudholkar
- Responsibility: Market Data Analysis
- Task: Week 1 - Market Data Source Preparation
- Date: 15 December 2026
- Status: Preliminary Research Completed - Pending Client Approval

## 2. Objective

Identify reliable public market data sources for cotton
prices at Rajkot and Gondal APMCs to support future
comparison with factory purchase prices.

## 3. Primary Data Source

- Source: AGMARKNET
- Website: https://agmarknet.gov.in/home
- Provider: Government of India
- Department: Directorate of Marketing and Inspection
- State: Gujarat
- District: Rajkot
- Commodity Group: Fibre Crops
- Commodity: Cotton

## 4. Historical Data Access

Navigation:

1. Open the AGMARKNET website.
2. Select Reports.
3. Select Price & Arrival Reports.
4. Select Date Wise Prices for Specified Commodity.
5. Select the required year and month.
6. Select Gujarat as the state.
7. Select Cotton as the commodity.
8. Complete the captcha and generate the report.
9. Locate Rajkot APMC and Gondal APMC.

The report provides an export option for future data
collection.

## 5. Preliminary Data Availability

Historical data availability was checked for November 2026.

| Parameter | Rajkot APMC | Gondal APMC |
|---|---|---|
| Historical data | Available | Available |
| Cotton variety observed | Narma BT Cotton | H.B (Unginned) |
| Daily records observed | 19 | 3 |
| Recent three-day report | Available | No data found |
| Price unit | INR/Quintal | INR/Quintal |
| Arrival unit | Metric Tonnes | Metric Tonnes |

These observations are preliminary and do not represent
a complete historical data availability assessment.

## 6. Required Data Fields

| Field | Description |
|---|---|
| arrival_date | Date of market observation |
| state | State name |
| district | District name |
| market_name | APMC market name |
| commodity | Commodity name |
| variety | Cotton variety |
| arrivals_mt | Market arrivals in metric tonnes |
| min_price | Minimum price in INR per quintal |
| max_price | Maximum price in INR per quintal |
| modal_price | Reported modal price in INR per quintal |
| source | Market data source |

State, district, commodity and source information may
need to be added from the report context.

## 7. Initial Findings

- Historical cotton price records are available for
  both Rajkot and Gondal APMCs.
- Rajkot has more reported observations than Gondal
  for the month examined.
- Different cotton varieties are reported by the
  two markets.
- Minimum, maximum and modal prices are available.
- Market arrival quantities are also available.

## 8. Data Limitations and Considerations

- Market prices may not be reported for every date.
- Missing prices must not be treated as zero.
- Cotton variety and quality differences must be
  considered before comparing market prices.
- Factory and market price units must be standardized.
- Historical coverage must be checked against the
  factory purchase data period.
- The modal price is proposed as a market benchmark,
  subject to confirmation of business requirements.
- Missing market dates and benchmark selection rules
  must be agreed upon before implementation.

## 9. Proposed Future Workflow

After receiving client approval:

1. Confirm the required historical date range.
2. Collect cotton market data for both APMCs.
3. Standardize column names and data types.
4. Validate missing values and duplicate records.
5. Standardize price and quantity units.
6. Load validated market data into DuckDB.
7. Compare factory purchase prices with suitable
   market benchmarks.
8. Calculate price differences and financial impact.
9. Coordinate with the dashboard development team.

## 10. Current Status

Preliminary market data source identification and
availability verification have been completed.

Full data collection, processing and implementation
will begin after client approval of the design document.
