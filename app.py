"""
Interactive BI Dashboard (Streamlit)
------------------------------------
Run locally with:
    streamlit run app.py
"""

from pathlib import Path
import re
import sqlite3
import numpy as np
import pandas as pd
import streamlit as st


BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR / "data" / "cleaned_sales_data.csv"
DB_PATH = BASE_DIR / "database" / "sales_analytics.db"
SQL_FILE = BASE_DIR / "sql" / "business_queries.sql"

st.set_page_config(
    page_title="Sales & Business Performance BI",
    page_icon="📊",
    layout="wide",
)


@st.cache_data
def load_sales_data() -> pd.DataFrame:
    df = pd.read_csv(DATA_PATH)
    df["Order_Date"] = pd.to_datetime(df["Order_Date"])
    return df


@st.cache_data
def load_sql_queries() -> dict[str, str]:
    sql_text = SQL_FILE.read_text(encoding="utf-8")
    pattern = re.compile(r"--\s*QUERY_NAME:\s*(\S+)")
    matches = list(pattern.finditer(sql_text))
    queries = {}
    for idx, match in enumerate(matches):
        name = match.group(1)
        start = match.end()
        end = matches[idx + 1].start() if idx + 1 < len(matches) else len(sql_text)
        queries[name] = sql_text[start:end].strip().rstrip(";") + ";"
    return queries


def main() -> None:
    st.title("📊 Sales & Business Performance BI Dashboard")
    st.caption("Python (Pandas, NumPy) • SQLite Star Schema • Interactive Slicers & Profitability Diagnostics")

    if not DATA_PATH.exists():
        st.error("Cleaned dataset not found. Please run `python run_pipeline.py` first.")
        return

    df = load_sales_data()

    # --- Sidebar Slicers (Power BI Style) ---
    st.sidebar.header("🎛️ Dashboard Slicers")
    years = sorted(df["Year"].unique().tolist())
    sel_years = st.sidebar.multiselect("Year", years, default=years)

    regions = sorted(df["Region"].unique().tolist())
    sel_regions = st.sidebar.multiselect("Region", regions, default=regions)

    categories = sorted(df["Category"].unique().tolist())
    sel_categories = st.sidebar.multiselect("Category", categories, default=categories)

    segments = sorted(df["Segment"].unique().tolist())
    sel_segments = st.sidebar.multiselect("Customer Segment", segments, default=segments)

    tiers = sorted(df["Discount_Tier"].unique().tolist())
    sel_tiers = st.sidebar.multiselect("Discount Tier", tiers, default=tiers)

    filtered = df[
        df["Year"].isin(sel_years)
        & df["Region"].isin(sel_regions)
        & df["Category"].isin(sel_categories)
        & df["Segment"].isin(sel_segments)
        & df["Discount_Tier"].isin(sel_tiers)
    ].copy()

    if filtered.empty:
        st.warning("No orders match the current filter selection.")
        return

    # --- Executive KPI Cards ---
    total_rev = filtered["Sales"].sum()
    total_profit = filtered["Profit"].sum()
    margin_pct = (total_profit / total_rev * 100) if total_rev else 0.0
    total_orders = filtered["Order_ID"].nunique()
    aov = total_rev / total_orders if total_orders else 0.0
    loss_rate = (filtered["Is_Profitable"] == 0).mean() * 100

    c1, c2, c3, c4, c5 = st.columns(5)
    c1.metric("Total Revenue", f"${total_rev:,.0f}", f"{total_orders:,} orders")
    c2.metric("Total Profit", f"${total_profit:,.0f}", f"{filtered['Quantity'].sum():,} units")
    c3.metric("Profit Margin %", f"{margin_pct:.2f}%", f"Avg Disc: {filtered['Discount'].mean()*100:.1f}%")
    c4.metric("Avg Order Value", f"${aov:,.2f}", f"Avg Ship: {filtered['Ship_Days'].mean():.1f}d")
    c5.metric("Loss Order Rate", f"{loss_rate:.1f}%", f"{int((filtered['Is_Profitable']==0).sum())} loss orders", delta_color="inverse")

    st.divider()

    tab1, tab2, tab3, tab4 = st.tabs([
        "📈 Executive Overview",
        "💸 Discount & Product Diagnostics",
        "👥 Customer RFM & Shipping",
        "🗄️ SQL Query Explorer",
    ])

    with tab1:
        monthly = (
            filtered.groupby("Year_Month", as_index=False)
            .agg(Revenue=("Sales", "sum"), Profit=("Profit", "sum"))
            .sort_values("Year_Month")
            .set_index("Year_Month")
        )
        st.subheader("Monthly Revenue & Profit Trend")
        st.line_chart(monthly, use_container_width=True)

        col_a, col_b = st.columns(2)
        with col_a:
            st.subheader("Sales & Profit by Category")
            cat_df = filtered.groupby("Category")[["Sales", "Profit"]].sum()
            st.bar_chart(cat_df, use_container_width=True)
        with col_b:
            st.subheader("Sales & Profit by Region")
            reg_df = filtered.groupby("Region")[["Sales", "Profit"]].sum()
            st.bar_chart(reg_df, use_container_width=True)

    with tab2:
        col_l, col_r = st.columns(2)
        with col_l:
            st.subheader("Discount Tier Impact on Total Profit")
            disc_df = (
                filtered.groupby("Discount_Tier", as_index=False)
                .agg(
                    Orders=("Order_ID", "count"),
                    Revenue=("Sales", "sum"),
                    Profit=("Profit", "sum"),
                    Loss_Rate_Pct=("Is_Profitable", lambda s: round((s == 0).mean() * 100, 2)),
                )
                .sort_values("Discount_Tier")
            )
            st.bar_chart(disc_df.set_index("Discount_Tier")[["Profit"]], use_container_width=True)
            st.dataframe(disc_df, use_container_width=True, hide_index=True)

        with col_r:
            st.subheader("Product Profitability Table")
            prod_df = (
                filtered.groupby(["Product_Name", "Category", "Sub_Category"], as_index=False)
                .agg(
                    Units=("Quantity", "sum"),
                    Revenue=("Sales", "sum"),
                    Profit=("Profit", "sum"),
                )
                .sort_values("Profit", ascending=False)
            )
            prod_df["Margin_%"] = np.round((prod_df["Profit"] / prod_df["Revenue"]) * 100, 2)
            st.dataframe(prod_df, use_container_width=True, hide_index=True, height=420)

    with tab3:
        col1, col2 = st.columns(2)
        with col1:
            st.subheader("Customer Segment Revenue")
            seg_df = filtered.groupby("Segment")[["Sales", "Profit"]].sum()
            st.bar_chart(seg_df, use_container_width=True)
        with col2:
            st.subheader("Shipping Mode Performance")
            ship_df = (
                filtered.groupby("Ship_Mode", as_index=False)
                .agg(
                    Orders=("Order_ID", "nunique"),
                    Avg_Ship_Days=("Ship_Days", "mean"),
                    Revenue=("Sales", "sum"),
                    Profit=("Profit", "sum"),
                )
                .sort_values("Orders", ascending=False)
            )
            st.dataframe(ship_df, use_container_width=True, hide_index=True)

        rfm_path = BASE_DIR / "outputs" / "sql_reports" / "09_customer_rfm_segmentation.csv"
        if rfm_path.exists():
            st.subheader("Customer RFM Segmentation (Full Dataset SQL Output)")
            st.dataframe(pd.read_csv(rfm_path), use_container_width=True, hide_index=True)

    with tab4:
        st.subheader("Run Live SQL Queries against SQLite Star Schema")
        if DB_PATH.exists() and SQL_FILE.exists():
            queries = load_sql_queries()
            selected_q = st.selectbox("Choose Business Query", list(queries.keys()))
            sql_stmt = queries[selected_q]
            st.code(sql_stmt, language="sql")
            with sqlite3.connect(DB_PATH) as conn:
                q_df = pd.read_sql_query(sql_stmt, conn)
            st.dataframe(q_df, use_container_width=True, hide_index=True)
            st.download_button(
                "Download Query Result (CSV)",
                data=q_df.to_csv(index=False).encode("utf-8"),
                file_name=f"{selected_q}.csv",
                mime="text/csv",
            )


if __name__ == "__main__":
    main()
