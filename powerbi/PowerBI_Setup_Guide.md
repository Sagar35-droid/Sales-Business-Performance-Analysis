# Power BI Dashboard Setup & Design Guide

This project automatically generates both:
1. A **Power BI Project (`.pbip` + TMDL + PBIR)** ready to open directly in **Power BI Desktop**:
   - `powerbi/Sales_Performance_Dashboard.pbip`
   - `powerbi/Sales_Performance_Dashboard.SemanticModel/` (Star Schema + Relationships + 16 DAX Measures)
   - `powerbi/Sales_Performance_Dashboard.Report/` (3-page report layout with slicers, KPI cards, and charts)
2. Normalized **Star Schema CSVs** in `data/powerbi/`.

## Quick Open (Recommended — `.pbip` Project)
1. Install/Open **Power BI Desktop** (2024 or later; ensure **Power BI Project (.pbip) / PBIR** preview features are enabled under *File -> Options -> Preview features*).
2. Open `powerbi/Sales_Performance_Dashboard.pbip`.
3. If you move the folder to another PC, click **Transform data -> Edit parameters** and update `DataFolderPath` to your local `data\powerbi` folder path, then click **Refresh**.
4. Optionally click **File -> Save as -> `.pbix`** to export a single-file binary workbook.

---

## Manual Setup Alternative (Get Data -> Text/CSV)
Load all four CSV files from `data/powerbi/`:
1. `fact_sales.csv` (Fact table — transactional orders)
2. `dim_customers.csv` (Dimension — customers & segments)
3. `dim_products.csv` (Dimension — products, categories, sub-categories)
4. `dim_calendar.csv` (Dimension — continuous date table for Time Intelligence)

> **Tip:** You can also connect Power BI directly to `database/sales_analytics.db` via SQLite ODBC driver if you prefer live SQL querying.

---

## 2. Configure Star Schema Relationships (Model View)
Ensure the following **Many-to-One (`*:1`, Single cross-filter)** relationships exist:
- `fact_sales[customer_id]` -> `dim_customers[customer_id]`
- `fact_sales[product_id]` -> `dim_products[product_id]`
- `fact_sales[order_date]` -> `dim_calendar[date_key]`

Right-click `dim_calendar` -> **Mark as date table** -> Select `date_key`.

---

## 3. Add DAX Measures
Create a dedicated Measures table (Home -> **Enter Data** -> name it `_KPI_Measures`) and paste the measures from `powerbi/DAX_Measures.dax`.

Format:
- Currency measures (`Total Revenue`, `Total Profit`, `Average Order Value (AOV)`): `$#,##0`
- Percentage measures (`Profit Margin %`, `YoY Revenue Growth %`, `MoM Revenue Growth %`, `Loss Order Rate %`): `0.0%`

---

## 4. Recommended 3-Page Dashboard Layout

### Page 1: Executive Overview
- **Top KPI Cards:** `Total Revenue`, `Total Profit`, `Profit Margin %`, `YoY Revenue Growth %`, `Total Orders`, `AOV`
- **Line & Clustered Column Chart:** `dim_calendar[year_month]` vs `Total Revenue` (column) & `Profit Margin %` (line)
- **Donut / Bar Chart:** `Total Revenue` by `dim_products[category]`
- **Filled Map / Horizontal Bar:** `Total Revenue` & `Total Profit` by `fact_sales[region]` / `city`
- **Slicers:** `Year`, `Quarter`, `Region`, `Segment`

### Page 2: Product & Discount Profitability
- **Matrix Table:** `Category` -> `Sub_Category` -> `Product_Name` with `Total Revenue`, `Total Profit`, `Profit Margin %`, `Loss Order Rate %` (use Conditional Formatting on `Profit Margin %`)
- **Clustered Column Chart:** `discount_tier` vs `Total Profit` & `Loss Order Rate %` (highlights profit leakage above 20% discount)
- **Top N Filter Visual:** Top 10 Products by `Total Profit`

### Page 3: Customer & Operations Analytics
- **Stacked Bar Chart:** `dim_customers[segment]` vs `Total Revenue` & `Active Customers`
- **Scatter Plot:** Customer `Total Orders` (X) vs `Total Revenue` (Y) colored by `Segment`
- **Bar + Card Visuals:** `ship_mode` vs `Avg Shipping Days` & `Total Orders`
