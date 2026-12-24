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

### 3.1 Alternative Public Market Data Sources

| Source | Website | Proposed Purpose |
|---|---|---|
| AGMARKNET | https://agmarknet.gov.in | Original government market reports and price verification |
| CEDA Agri Market Data | https://agmarknet.ceda.ashoka.edu.in | Historical data collection, subject to coverage verification |
| Open Government Data Platform | https://data.gov.in | Secondary price verification and gap investigation |

### 3.2 Source Selection Strategy

- AGMARKNET remains the original reference source.
- CEDA will be evaluated as a historical data download source.
- One primary collection source will be selected after verifying historical coverage and data quality.
- Alternative sources will be used for verification or documented gap filling.
- Overlapping records will be checked to prevent duplicate observations.
- Source URL, download date, reporting period and original filename will be recorded.
- Original downloaded files will be preserved without manual modification.
- CEDA attribution and data usage requirements will be followed where applicable.
- Full historical coverage has not yet been verified.
- Full data collection remains paused until client approval.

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
- Market benchmarks will follow the BRD and confirmed
  client rules, including grade-specific price selection.
  Unresolved benchmark rules require clarification.
- Missing market dates and benchmark selection rules
  must be agreed upon before implementation.

### 8.1 Market Benchmark Mapping

The market benchmark must be selected according to
the confirmed purchase-channel rules.

| Purchase Channel | Reference Market |
|---|---|
| Factory gate purchases at Rajkot | Rajkot APMC |
| Broker purchases | Rajkot APMC |
| Gondal yard purchases | Gondal APMC |

Broker purchases must be included in the same market
price comparison as other eligible purchases.

The 1% broker commission must be recorded separately
from the cotton purchase price.

### 8.2 Grade-Specific Benchmark Selection

The BRD defines the following Rajkot benchmark rules:

| Cotton Grade | Rajkot Benchmark |
|---|---|
| Fine | Maximum market price |
| Medium | Modal market price |
| Kala | Minimum market price |
| Other grades | Pending client clarification |

The general Rajkot modal-price comparison and the
grade-specific comparison must be distinguished.

The applicability of these grade-specific rules to
Gondal APMC requires clarification.

### 8.3 Market Matching and Comparability

- Match purchases using the transaction date,
  applicable market and approved grade or variety mapping.
- Preserve the original market name and cotton variety.
- Do not assume that different cotton varieties
  are directly comparable.
- Flag purchases without a suitable market benchmark.
- Do not replace missing market prices with zero.
- Do not silently substitute Rajkot prices for Gondal.
- Record unresolved benchmark selection rules in
  decision-log.md.
- Confirm the mapping priority where broker and
  yard purchase classifications overlap.

### 8.4 Price and Quantity Standardization

All analytical price comparisons will use INR per
quintal as the standard unit. INR per Man will also
be available for factory reporting.

#### Unit Conversion Rules

| Unit | Equivalent |
|---|---|
| 1 Man | 20 kg |
| 1 Quintal | 100 kg |
| 1 Quintal | 5 Man |
| 1 Metric Tonne | 10 Quintals |

#### Factory Purchase Rate Interpretation

According to the BRD:

- Rates below INR 3,000 are treated as INR per Man.
- Rates of INR 3,000 or above are treated as INR per Quintal.
- Original purchase rates must be preserved.
- Invalid or missing rates must be flagged.

#### Price Conversion Formulas

- Price per Quintal = Price per Man * 5
- Price per Man = Price per Quintal / 5

#### Quantity Conversion Formulas

- Quantity in kg = Quantity in Man * 20
- Quantity in Quintals = Quantity in kg / 100
- Quantity in Quintals = Quantity in Man / 5
- Arrival Quantity in Quintals = Arrival Quantity in MT * 10

The meaning and unit of the source QTY field must
be confirmed before applying quantity conversions.

#### Illustrative Price Conversion

| Parameter | Example Value |
|---|---:|
| Factory purchase rate per Man | INR 1,500 |
| Factory purchase rate per Quintal | INR 7,500 |
| APMC market price per Quintal | INR 7,200 |
| APMC market price per Man | INR 1,440 |
| Unadjusted price difference per Quintal | INR 300 |

These values are illustrative and do not represent
actual factory transactions or observed market prices.

Final price comparisons must account for moisture,
grade, market mapping and applicable business rules.

### 8.5 Moisture Normalization Methodology

#### Standard Moisture Basis

The BRD defines 8% as the factory moisture deduction
baseline for cotton purchase analysis.

The client confirmed on 24 December 2026 that Rajkot
and Gondal APMC market comparisons must use a
common 12% moisture basis.

The exact normalization methodology for converting
published APMC prices to the common 12% basis
remains pending confirmation.

#### Confirmed Moisture Rules

- Factory standard moisture deduction baseline is 8%.
- For every full percentage point above 8%,
  deduct 1% of the applicable weight.
- Moisture recorded as "High" must be treated as 12%.
- Records containing "High" moisture must be flagged.
- Preserve the original moisture value.
- Percentage deductions apply to weight, not price.
- Missing or invalid moisture values must be flagged
  for investigation.

#### Expected Weight Deduction Formula

Expected Deduction (%) =
max(0, floor(Moisture Percentage - 8))

Expected Deducted Weight (kg) =
Gross Weight (kg) * Expected Deduction (%) / 100

Expected Adjusted Weight (kg) =
Gross Weight (kg) - Expected Deducted Weight (kg)

The applicable gross-weight field must be verified
before implementation.

#### Illustrative Moisture Adjustment

| Parameter | Example Value |
|---|---:|
| Original gross weight | 1,000 kg |
| Recorded moisture | High |
| Interpreted moisture | 12% |
| Standard moisture | 8% |
| Expected weight deduction | 4% |
| Expected deducted weight | 40 kg |
| Expected adjusted weight | 960 kg |
| Adjusted quantity in Quintals | 9.6 |
| Adjusted quantity in Man | 48 |
| High moisture flag | True |

This example is illustrative and does not represent
an actual factory transaction.

#### Moisture Validation

- Compare recorded deductions with expected deductions.
- Flag discrepancies for investigation.
- Preserve original and calculated weight values.
- Avoid applying moisture deductions twice.
- Retain records with unresolved moisture values
  for reconciliation and review.

#### Common-Basis Price Comparison

Factory purchase rates will be standardized to
INR per Quintal.

The factory moisture deduction baseline is 8%.
For every full percentage point above 8%, 1% of
the applicable cotton weight is deducted.

APMC market prices will be compared on a common
12% moisture basis, as confirmed by the client
on 24 December 2026.

The original published APMC moisture basis and
the exact normalization formula to 12% remain
pending confirmation.

The factory's 8% moisture deduction formula must
not automatically be applied to published APMC prices.

The proposed effective purchase price calculation is:

Effective Purchase Price per Quintal =
Cotton Purchase Amount excluding Broker Commission /
Applicable Comparable Quantity in Quintals

The existing factory quantity deduction treatment
and comparable quantity basis must be confirmed
before implementation to prevent double deduction.

Where market moisture information is unavailable,
the comparison must be flagged as having an
unverified moisture basis.

No final financial impact calculation will be
reported until the normalization and quantity
methodology are confirmed in writing.

The original factory purchase quantity and any
deductions already applied must be verified before
calculating the comparable quantity.

### 8.6 Broker Commission Treatment

According to the confirmed client business rules:

- Broker purchases must be included in the market
  price comparison.
- Broker purchases must be compared with Rajkot APMC.
- The 1% broker commission must be recorded separately
  from the cotton purchase price.
- Broker commission must not distort the cotton
  price comparison.
- The applicable commission calculation base must
  be confirmed before implementation.
- Overlapping broker and yard classifications must
  be resolved through the decision log.

### 8.7 Price Comparison and Financial Impact

Price comparisons will use consistent price units,
applicable market benchmarks, grade mappings and
the approved moisture adjustment methodology.

#### Proposed Analytical Measures

Price Difference =
Comparable Factory Price - Comparable Market Price

Premium or Discount (%) =
(Price Difference / Comparable Market Price) * 100

Financial Impact =
Price Difference per Quintal *
Comparable Quantity in Quintals

#### Interpretation

- Positive difference: Factory pays above the market.
- Negative difference: Factory pays below the market.
- Zero difference: Factory price equals the benchmark.
- Missing or invalid benchmark: Comparison unavailable.

Broker commission will be reported separately.

Financial impact calculations must use the approved
quantity and moisture basis.

Records without a valid comparable benchmark must
not contribute to confirmed financial impact totals.

### 8.8 Market Data Validation Checks

The following checks are proposed before integrating
public market data with factory purchase records:

- Validate market names and transaction dates.
- Verify commodity and cotton variety.
- Check for missing or invalid prices.
- Ensure minimum price <= modal price <= maximum price.
- Check for duplicate market observations.
- Verify price and arrival quantity units.
- Validate market and grade benchmark mapping.
- Flag missing market observations.
- Flag unverified moisture comparability.
- Preserve original source values and source references.
- Report matched and unmatched purchase records.

Unmatched purchase records must remain accounted for
in the overall row reconciliation.

### 8.9 Market Data Risks and Mitigation

| Risk | Proposed Mitigation |
|---|---|
| Missing daily market prices | Flag missing observations and seek approval for fallback rules |
| Limited Gondal historical records | Verify coverage using alternative public sources |
| Different cotton varieties | Confirm compatible grade and variety mappings |
| Inconsistent price units | Standardize prices before comparison |
| Unknown APMC moisture basis | Verify the basis and flag unconfirmed comparisons |
| Duplicate market observations | Validate unique keys and investigate conflicts |
| Incorrect broker commission treatment | Maintain commission separately from cotton price |
| Unresolved business rules | Record pending decisions in decision-log.md |
| Delayed client approval | Pause implementation beyond the first data slice |

All proposed assumptions require review before
implementation.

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
