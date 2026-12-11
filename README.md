# 📊 Sales & Business Performance Analysis

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Cleaning-150458?logo=pandas&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-Analytics-013243?logo=numpy&logoColor=white)
![SQLite](https://img.shields.io/badge/SQL-SQLite%20Star%20Schema-003B57?logo=sqlite&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Matplotlib%20%26%20Seaborn-Visualization-11557C)
![Excel](https://img.shields.io/badge/Excel-Automated%20Report-217346?logo=microsoftexcel&logoColor=white)
![Power BI](https://img.shields.io/badge/Power%20BI-DAX%20%26%20Star%20Schema-F2C811?logo=powerbi&logoColor=black)

An end-to-end **Data Analytics & Business Intelligence** portfolio project analyzing 2 years of retail & B2B sales transactions (**2024–2025**) using **Python (NumPy, Pandas)**, **Matplotlib & Seaborn**, **SQL (SQLite Star Schema)**, **Excel (`openpyxl`)**, and **Power BI (Star Schema + DAX)**.

---

## 🎯 Business Objectives
1. **Clean & Standardize Raw Transactional Data:** Handle duplicates, mixed date formats, missing values, and invalid quantities via an automated Python ETL pipeline.
2. **Model a Star Schema Warehouse:** Build normalized dimension & fact tables (`dim_customers`, `dim_products`, `dim_calendar`, `fact_sales`) in SQLite and export Power BI–ready CSVs.
3. **Evaluate Revenue, Margin & YoY/MoM Growth:** Use SQL CTEs and Window Functions (`LAG`, `RANK`, `NTILE`, `SUM OVER`) to track performance across time, categories, and regions.
4. **Diagnose Profit Leakage & Customer Value:** Quantify the impact of high discounting on order profitability and segment customers using **RFM (Recency, Frequency, Monetary)** scoring.
5. **Deliver Executive Reporting:** Generate 8 publication-grade charts, a multi-sheet formatted Excel workbook with native charts, and a Power BI DAX measure suite.

---

## 🛠️ Tech Stack

| Layer | Tools Used | Purpose |
| :--- | :--- | :--- |
| **Data Engineering & ETL** | Python, Pandas, NumPy | Raw data cleaning, imputation, mixed-date parsing, feature engineering |
| **Database & SQL Analytics** | SQLite (`sales_analytics.db`), SQL | Star Schema modeling, CTEs, Window Functions, RFM segmentation |
| **EDA & Visualization** | Matplotlib, Seaborn | 8 high-resolution executive charts (`outputs/charts/`) |
| **Excel Reporting** | `openpyxl` | Multi-sheet Executive Workbook with KPI cards, conditional formatting & charts |
| **BI Dashboarding** | Power BI Desktop | Star Schema CSVs (`data/powerbi/`) + DAX measures (`powerbi/DAX_Measures.dax`) |

---

## 📈 Key Business Findings (Observed Pipeline Results)

- **Overall Performance (2024–2025):** **4,989 clean orders** across **615 unique customers** and **14,208 units sold**, generating **$5,265,365.44** in total revenue and **$635,514.84** in total profit (**12.07%** overall profit margin, **$1,055.39** AOV).
- **Strong YoY Growth:** Revenue grew **+17.21% YoY** (from **$2,424,106.32** in 2024 to **$2,841,259.12** in 2025), while profit grew **+16.76% YoY**.
- **Discount Profit Leakage:**
  - Orders with **0% discount** achieved a **20.47%** profit margin and **0.00%** loss rate.
  - Orders with **>20% discount** (avg **36.07%**) suffered a **-23.44%** profit margin, causing **-$98,298.92** net loss across **449 loss-making orders** (**77.68%** loss rate).
- **Category Winners vs. Margin Drags:**
  - **Technology** leads profitability — **Laptops** generated **$1,755,256.43** in revenue (**33.34%** share) and **$295,109.09** in profit (**16.81%** margin).
  - **Conference Tables** (Furniture) posted a negative margin (**-4.07%**, **-$24,070.07** profit), highlighting a clear pricing/discount review opportunity.
- **Customer RFM Segmentation:** **189 Champions** (avg **17.56** orders, recency **20.7 days**) drove **$3,638,374.97** (**69.1%** of total revenue), while **37 At-Risk High-Value customers** represent **$267,059.42** in retention potential.

---

## 🖼️ Visual Insights Preview

### Monthly Revenue & Profit Trajectory
![Monthly Revenue and Profit Trend](outputs/charts/01_monthly_revenue_profit_trend.png)

### Category & Sub-Category Performance
![Category and Sub-Category Performance](outputs/charts/02_category_subcategory_performance.png)

### Discount Impact on Profit Margin & Loss Rate
![Discount vs Profit Impact](outputs/charts/04_discount_vs_profit_impact.png)

### Customer Segment & RFM Breakdown
![Customer Segment and RFM](outputs/charts/06_customer_segment_and_rfm.png)

*(All 8 charts are available in [`outputs/charts/`](outputs/charts/).)*

---

## 📁 Repository Structure

```text
Sales_Business_Performance_Analysis/
├── data/
│   ├── generate_dataset.py             # Generates 2-year transactional dataset with realistic anomalies
│   ├── raw_sales_data.csv              # Raw dataset (5,045 rows with duplicates, nulls, casing issues)
│   ├── cleaned_sales_data.csv          # Cleaned & engineered dataset (4,989 rows)
│   └── powerbi/                        # Normalized Star Schema tables for Power BI
│       ├── fact_sales.csv
│       ├── dim_customers.csv
│       ├── dim_products.csv
│       └── dim_calendar.csv
├── database/
│   └── sales_analytics.db              # Populated SQLite Star Schema database
├── sql/
│   ├── schema.sql                      # DDL for Star Schema + analytical view (vw_sales_analytics)
│   └── business_queries.sql            # 10 business analytics SQL queries
├── src/
│   ├── 01_data_cleaning.py             # ETL pipeline & Star Schema builder
│   ├── 02_sql_analysis.py              # Executes SQL queries & exports CSV reports
│   ├── 03_eda_visualizations.py        # Generates 8 Matplotlib & Seaborn charts
│   ├── 04_excel_report_generator.py    # Generates formatted Excel Executive Workbook
│   ├── 05_interactive_dashboard.py     # Generates standalone offline HTML BI dashboard
│   └── 06_powerbi_pbip_generator.py    # Generates Power BI Project (.pbip + TMDL + PBIR)
├── powerbi/
│   ├── Sales_Performance_Dashboard.pbip # Official Power BI Project entry file
│   ├── Sales_Performance_Dashboard.SemanticModel/ # TMDL Star Schema & 16 DAX measures
│   ├── Sales_Performance_Dashboard.Report/          # PBIR 3-page report visuals
│   ├── DAX_Measures.dax                # Core, Time Intelligence & Customer DAX measures
│   └── PowerBI_Setup_Guide.md          # Step-by-step Power BI modeling & layout guide
├── outputs/
│   ├── cleaning_audit_report.txt       # ETL audit summary
│   ├── dashboard.html                  # Zero-dependency Interactive BI Dashboard
│   ├── Sales_Performance_Executive_Report.xlsx
│   ├── charts/                         # 8 PNG visualizations
│   └── sql_reports/                    # 10 SQL query result CSVs
├── app.py                              # Interactive Streamlit BI Dashboard app
├── .gitignore
├── LICENSE
├── requirements.txt
└── run_pipeline.py                     # One-click end-to-end execution script
```

---

## 🚀 How to Run Locally

1. **Clone the repository:**
   ```bash
   git clone https://github.com/<your-username>/Sales-Business-Performance-Analysis.git
   cd Sales-Business-Performance-Analysis
   ```
2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
3. **Run the complete end-to-end pipeline:**
   ```bash
   python run_pipeline.py
   ```
4. **Launch the Interactive BI Dashboard:**
   - **Option A (Zero-setup HTML):** Double-click [`outputs/dashboard.html`](outputs/dashboard.html) in any browser.
   - **Option B (Streamlit Web App):**
     ```bash
     streamlit run app.py
     ```

---

## 📊 Power BI & Excel Deliverables
- **Power BI Project (`.pbip`):** Open [`powerbi/Sales_Performance_Dashboard.pbip`](powerbi/Sales_Performance_Dashboard.pbip) in Power BI Desktop for the full 3-page report, Star Schema model, and 16 DAX measures (see [`powerbi/PowerBI_Setup_Guide.md`](powerbi/PowerBI_Setup_Guide.md)).
- **Offline Interactive BI Dashboard:** Double-click [`outputs/dashboard.html`](outputs/dashboard.html) or run `streamlit run app.py`.
- **Excel Report:** Open [`outputs/Sales_Performance_Executive_Report.xlsx`](outputs/Sales_Performance_Executive_Report.xlsx) for KPI cards, YoY & MoM tables, conditional formatting, and native Excel charts.

---

## 📄 License
This project is licensed under the [MIT License](LICENSE).
