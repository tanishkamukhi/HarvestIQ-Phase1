# HarvestIQ Phase 1: Data Foundation and Market Analytics

## Project Overview
HarvestIQ Phase 1 focuses on building a reliable data foundation and performing market analytics for Saurashtra Cotton Ginning and Pressing Pvt. Ltd.

## Project Objectives
- Understand cotton purchase data.
- Clean and validate monthly purchase files.
- Analyze cotton market prices.
- Compare purchase prices with APMC market prices.
- Develop meaningful business insights.

## Technology Stack
- Python 3.11+
- DuckDB
- Pandas
- Pandera
- Git and GitHub

## Project Structure
- data: Raw and processed datasets.
- notebooks: Data exploration and analysis.
- src: Python source code.
- reports: Project reports and documentation.

## Team Project
This repository is maintained collaboratively by the HarvestIQ project team.

## Installation

Clone the repository:

git clone YOUR_REPOSITORY_URL

Install dependencies:

pip install -r requirements.txt

## Project Status
Week 1: Repository Setup and Project Understanding.

## DuckDB clean-table build

The numbered files in `sql/` define the clean transaction table and transaction measures.
Run the build from the repository root:

```powershell
.\.venv\Scripts\python.exe .\src\build_duckdb.py
```

The command loads the monthly CSVs into `raw_transactions`, executes each numbered SQL file,
and creates `data/processed/harvestiq.duckdb`. It keeps every source row and does not include
party names, mobile numbers, or free-text remarks in `clean_transactions`. `payment_delay_days`
is defined once in `sql/02_transaction_measures.sql`. Factory moisture values
recorded as `High` are mapped to 12% and flagged in the clean table. The build
also writes a file-wise source-to-clean reconciliation to
`data/quality_reports/row_reconciliation.csv`. A price-gap measure is not built
yet: the repository has no loaded APMC price table, and benchmark matching and
effective-price rules remain pending in `decision-log.md`.
