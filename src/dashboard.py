
from pathlib import Path
import glob

import pandas as pd
import streamlit as st


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="HarvestIQ | Market Analytics",
    page_icon="🌾",
    layout="wide"
)

ROOT_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT_DIR / "data" / "raw"


# --------------------------------------------------
# LOAD SOURCE DATA
# --------------------------------------------------

@st.cache_data
def load_data():

    files = glob.glob(str(DATA_DIR / "*.csv"))

    if not files:
        return pd.DataFrame()

    frames = []

    for file in files:
        try:
            df = pd.read_csv(file)
            df.columns = df.columns.str.strip()
            df["SOURCE_FILE"] = Path(file).name
            frames.append(df)

        except Exception as error:
            st.warning(f"Could not load {Path(file).name}: {error}")

    if not frames:
        return pd.DataFrame()

    data = pd.concat(frames, ignore_index=True)

    # Convert numeric columns
    for col in ["QTY", "RATE", "AMOUNT"]:
        if col in data.columns:
            data[col] = pd.to_numeric(
                data[col].astype(str).str.replace("%", "", regex=False),
                errors="coerce"
            )

    # Convert transaction date
    if "TXN_DATE" in data.columns:
        data["TXN_DATE"] = pd.to_datetime(
            data["TXN_DATE"],
            errors="coerce",
            dayfirst=True
        )

    return data


df = load_data()


# --------------------------------------------------
# HEADER
# --------------------------------------------------

st.title("🌾 HarvestIQ")
st.subheader("Data Foundation and Market Analytics")

st.caption(
    "Cotton Purchase Data | Saurashtra Cotton Ginning "
    "and Pressing Pvt. Ltd."
)

st.divider()


if df.empty:
    st.error(
        "No source CSV files found. Please check the data/raw folder."
    )
    st.stop()


# --------------------------------------------------
# VIEW SELECTION
# --------------------------------------------------

st.sidebar.title("HarvestIQ Navigation")

view = st.sidebar.selectbox(
    "Select Dashboard View",
    ["Management View", "Visitor View"]
)

page = st.sidebar.radio(
    "Select Section",
    [
        "Overview",
        "Data Quality",
        "Market Analysis",
        "Moisture Analysis"
    ]
)

st.sidebar.divider()
st.sidebar.caption("HarvestIQ | Phase 1")


# --------------------------------------------------
# COMMON METRICS
# --------------------------------------------------

total_records = len(df)

total_amount = (
    df["AMOUNT"].sum()
    if "AMOUNT" in df.columns
    else 0
)

unique_transactions = (
    df["TXN_NO"].nunique()
    if "TXN_NO" in df.columns
    else 0
)
# Standardize quantity into kilograms
UNIT_CONVERSIONS = {
    "kg": 1,
    "man": 20,
    "qtl": 100
}

if {"QTY", "UNIT"}.issubset(df.columns):

    quantity_numeric = pd.to_numeric(
        df["QTY"].astype("string").str.replace(",", "", regex=False),
        errors="coerce"
    )

    unit_normalized = (
        df["UNIT"]
        .astype("string")
        .str.strip()
        .str.casefold()
    )

    conversion_factor = unit_normalized.map(UNIT_CONVERSIONS)

    df["QTY_KG"] = quantity_numeric * conversion_factor

    total_quantity_kg = df["QTY_KG"].sum(min_count=1)

    unrecognized_units = (
        unit_normalized.notna()
        & ~unit_normalized.isin(UNIT_CONVERSIONS)
    ).sum()

else:
    df["QTY_KG"] = pd.NA
    total_quantity_kg = 0
    unrecognized_units = 0
# --------------------------------------------------
# 1. OVERVIEW
# --------------------------------------------------

if page == "Overview":

    st.header("📊 Business Overview")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Records", f"{total_records:,}")

    col2.metric(
    "Unique Transaction IDs",
    f"{unique_transactions:,}"
    )

    col3.metric(
    "Total Quantity (Kg)*",
    f"{total_quantity_kg:,.0f}"
    )

    col4.metric(
    "Total Purchase Amount",
    f"₹{total_amount:,.2f}"
    )

    st.caption(
    f"Quantity is provisionally standardized using BRD conversion "
    f"factors. Unrecognized unit records: {unrecognized_units}. "
    "Business confirmation is pending."
)

    st.divider()

    st.subheader("Monthly Transaction Trend")

    if "TXN_DATE" in df.columns:

        monthly = (
            df.dropna(subset=["TXN_DATE"])
            .assign(Month=lambda x: x["TXN_DATE"].dt.to_period("M").astype(str))
            .groupby("Month")
            .size()
            .reset_index(name="Transactions")
        )

        if not monthly.empty:
            st.bar_chart(
                monthly.set_index("Month")["Transactions"]
            )
        else:
            st.info("No valid transaction dates available.")

    st.subheader("Purchase Amount Trend")

    if {"TXN_DATE", "AMOUNT"}.issubset(df.columns):

        amount_data = df.dropna(
            subset=["TXN_DATE", "AMOUNT"]
        ).copy()

        amount_data["Month"] = (
            amount_data["TXN_DATE"].dt.to_period("M").astype(str)
        )

        monthly_amount = (
            amount_data.groupby("Month")["AMOUNT"]
            .sum()
        )

        if not monthly_amount.empty:
            st.line_chart(monthly_amount)
        else:
            st.info("No purchase amount data available.")

    st.info(
        "Figures are calculated from the available source CSV records. "
        "Repeated transaction IDs have not been automatically removed."
    )


# --------------------------------------------------
# 2. DATA QUALITY
# --------------------------------------------------

elif page == "Data Quality":

    st.header("🔍 Data Quality Dashboard")

    missing = df.isnull().sum()

    missing_report = pd.DataFrame({
        "Column": missing.index,
        "Missing Values": missing.values,
        "Missing Percentage": (
            missing.values / len(df) * 100
        ).round(2)
    })

    col1, col2 = st.columns(2)

    col1.metric(
        "Total Missing Cells",
        f"{int(missing.sum()):,}"
    )

    col2.metric(
        "Total Columns",
        len(df.columns)
    )

    st.subheader("Missing Values by Column")

    st.dataframe(
        missing_report.sort_values(
            "Missing Values",
            ascending=False
        ),
        use_container_width=True,
        hide_index=True
    )

    st.subheader("Missing Value Distribution")

    chart_data = missing_report[
        missing_report["Missing Values"] > 0
    ]

    if not chart_data.empty:
        st.bar_chart(
            chart_data.set_index("Column")["Missing Values"]
        )
    else:
        st.success("No missing values found.")

    st.subheader("Transaction ID Review")

    if "TXN_NO" in df.columns:

        repeated_mask = (
            df["TXN_NO"].notna()
            & df["TXN_NO"].duplicated(keep=False)
        )

        duplicate_groups = (
            df.loc[repeated_mask, "TXN_NO"].nunique()
        )

        col1, col2 = st.columns(2)

        col1.metric(
            "Repeated ID Groups",
            f"{duplicate_groups:,}"
        )

        col2.metric(
            "Rows in Repeated Groups",
            f"{int(repeated_mask.sum()):,}"
        )

        st.warning(
            "Repeated transaction IDs require investigation. "
            "They are not automatically classified as errors or deleted."
        )
        st.divider()


        st.subheader("Quantity Review")

        if "QTY_KG" in df.columns:

            quantity_review = df[
                df["QTY_KG"] == 50000
            ].copy()

            col1, col2 = st.columns(2)

            col1.metric(
                "Records with 50,000 Kg",
                f"{len(quantity_review):,}"
            )

            unique_ids = (
                quantity_review["TXN_NO"].nunique()
                if "TXN_NO" in quantity_review.columns
                else 0
            )

            col2.metric(
                "Unique Transaction IDs",
                f"{unique_ids:,}"
            )

            review_columns = [
                col for col in
                ["TXN_NO", "TXN_DATE", "QTY", "UNIT", "QTY_KG"]
                if col in quantity_review.columns
            ]

            st.dataframe(
                quantity_review[review_columns],
                use_container_width=True,
                hide_index=True
            )

            st.warning(
                "These records are flagged for review only. "
                "They are not automatically treated as errors or deleted."
            )

        else:
            st.info("Standardized quantity data is not available.")

    st.divider()

    st.subheader("📋 Row Reconciliation")

    reconciliation_file = (
        ROOT_DIR / "reports" / "load_reconciliation_log.csv"
    )

    if reconciliation_file.exists():

        reconciliation = pd.read_csv(reconciliation_file)

        total_source_rows = reconciliation["original_rows"].sum()
        total_loaded_rows = reconciliation["loaded_rows"].sum()
        total_difference = reconciliation["difference"].sum()

        all_pass = (
            (reconciliation["status"] == "PASS").all()
            and total_difference == 0
        )

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Source Rows",
            f"{total_source_rows:,}"
        )

        col2.metric(
            "Loaded Rows",
            f"{total_loaded_rows:,}"
        )

        col3.metric(
            "Row Count Difference",
            f"{total_difference:,}"
        )

        if all_pass:
            st.success(
                "PASS: All monthly files have matching source "
                "and loaded row counts."
            )
        else:
            st.warning(
                "REVIEW: One or more files have reconciliation differences."
            )

        st.dataframe(
            reconciliation,
            use_container_width=True,
            hide_index=True
        )

        st.caption(
            "This confirms file-level row-count reconciliation only. "
            "It does not independently verify individual row identities."
        )

    else:
        st.warning("Reconciliation log file not found.")

    st.subheader("Source File Information")

    if "SOURCE_FILE" in df.columns:

        file_summary = (
            df.groupby("SOURCE_FILE")
            .size()
            .reset_index(name="Records")
        )

        st.dataframe(
            file_summary,
            use_container_width=True,
            hide_index=True
        )


# --------------------------------------------------
# 3. MARKET ANALYSIS
# --------------------------------------------------

elif page == "Market Analysis":

    st.header("📈 Market Analysis")

    if "MARKET" not in df.columns:

        st.warning("MARKET column is not available.")

    else:

        market_data = df.copy()
                # Market and Variety Filters
        st.subheader("Filter Market Data")
        if "TXN_DATE" in market_data.columns:


            valid_dates = market_data["TXN_DATE"].dropna()

            if not valid_dates.empty:

                date_range = st.date_input(
                    "Select Transaction Date Range",
                    value=(
                        valid_dates.min().date(),
                        valid_dates.max().date()
                    ),
                    min_value=valid_dates.min().date(),
                    max_value=valid_dates.max().date()
                )

                if len(date_range) == 2:
                    start_date, end_date = date_range

                    market_data = market_data[
                        market_data["TXN_DATE"].dt.date.between(
                            start_date,
                            end_date
                        )
                    ]

        filter_col1, filter_col2 = st.columns(2)

        if "MARKET" in market_data.columns:
            market_options = sorted(
                market_data["MARKET"]
                .dropna()
                .astype(str)
                .str.strip()
                .loc[lambda x: x != ""]
                .unique()
                .tolist()
            )

            selected_markets = filter_col1.multiselect(
                "Select Market",
                market_options,
                default=market_options
            )

            market_data = market_data[
                market_data["MARKET"]
                .astype("string")
                .str.strip()
                .isin(selected_markets)
            ]

        if "VARIETY" in market_data.columns:
            variety_options = sorted(
                market_data["VARIETY"]
                .dropna()
                .astype(str)
                .unique()
                .tolist()
            )

            selected_varieties = filter_col2.multiselect(
                "Select Cotton Variety",
                variety_options,
                default=variety_options
            )

            market_data = market_data[
                market_data["VARIETY"]
                .astype(str)
                .isin(selected_varieties)
            ]

        st.caption(
            f"Showing {len(market_data):,} filtered records."
        )

        market_data["MARKET"] = (
            market_data["MARKET"]
            .astype("string")
            .str.strip()
        )

        market_data = market_data[
            market_data["MARKET"].notna()
            & (market_data["MARKET"] != "")
        ]

        if market_data.empty:

            st.info("No market information available.")

        else:

            st.subheader("Records by Market")

            market_counts = (
                market_data.groupby("MARKET")
                .size()
                .sort_values(ascending=False)
            )

            st.bar_chart(market_counts)

            st.subheader("Market-wise Purchase Amount")

            if "AMOUNT" in market_data.columns:

                market_amount = (
                    market_data.groupby("MARKET")["AMOUNT"]
                    .sum()
                    .sort_values(ascending=False)
                )

                st.bar_chart(market_amount)

            if {"RATE", "UNIT"}.issubset(market_data.columns):

                st.subheader("Average Rate by Market and Unit")

                rate_summary = (
                    market_data.dropna(subset=["RATE"])
                    .groupby(["MARKET", "UNIT"])
                    .agg(
                        Average_Rate=("RATE", "mean"),
                        Minimum_Rate=("RATE", "min"),
                        Maximum_Rate=("RATE", "max"),
                        Transactions=("RATE", "count")
                    )
                    .reset_index()
                    .round(2)
                )

                st.dataframe(
                    rate_summary,
                    use_container_width=True,
                    hide_index=True
                )

                st.caption(
                    "APMC market comparisons will use a common 12% moisture basis. "
                    "The normalization formula and source price basis are pending confirmation. "
                    "Rates shown above are recorded rates, not yet normalized for comparison."
                )



            st.info(
                "This section describes recorded purchase data. "
                "It does not represent verified APMC market-rate comparisons."
            )



# --------------------------------------------------
# 4. MOISTURE ANALYSIS
# --------------------------------------------------

elif page == "Moisture Analysis":

    st.header("💧 Moisture Analysis")

    if "MOISTURE" not in df.columns:

        st.warning("MOISTURE column is not available.")

    else:

        # Preserve original moisture values
        raw_moisture = (
            df["MOISTURE"]
            .astype("string")
            .str.strip()
        )

        # Separate blank, High and numeric values
        missing_moisture = (
            raw_moisture.isna()
            | raw_moisture.fillna("").eq("")
        ).sum()

        high_moisture = (
            raw_moisture
            .fillna("")
            .str.casefold()
            .eq("high")
        ).sum()

        numeric_moisture = pd.to_numeric(
            raw_moisture.str.replace("%", "", regex=False),
            errors="coerce"
        )

        valid_moisture = numeric_moisture.dropna()

        # Moisture metrics
        col1, col2, col3, col4 = st.columns(4)

        col1.metric(
            "Numeric Moisture Records",
            f"{len(valid_moisture):,}"
        )

        col2.metric(
            "Average Numeric Moisture",
            f"{valid_moisture.mean():.2f}%"
            if not valid_moisture.empty else "N/A"
        )

        col3.metric(
            "High Moisture Records",
            f"{high_moisture:,}"
        )

        col4.metric(
            "Blank Moisture Records",
            f"{missing_moisture:,}"
        )

        # Moisture distribution
        st.subheader("Moisture Distribution")

        if not valid_moisture.empty:

            st.bar_chart(
                valid_moisture.value_counts().sort_index()
            )

        else:

            st.info("No numeric moisture readings available.")

        # Management and Visitor Views
        if view == "Management View":

            st.divider()
            st.subheader("Management Moisture Details")

            st.caption(
                "Management can view the original moisture readings "
                "and full recorded deduction details."
            )

            if "DEDUCTION_KG" in df.columns:

                deduction_report = df[
                    ["MOISTURE", "DEDUCTION_KG"]
                ].copy()

                st.dataframe(
                    deduction_report,
                    use_container_width=True,
                    hide_index=True
                )

            else:

                st.info("Deduction information is not available.")

        else:

            st.info(
                "Visitor View displays moisture information only. "
                "Moisture deduction details and related calculations are hidden."
            )

# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.divider()

st.caption(
    "HarvestIQ | Phase 1 – Data Foundation and Market Analytics"
)
