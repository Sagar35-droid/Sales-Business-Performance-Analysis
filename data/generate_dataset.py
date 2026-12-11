"""
Synthetic Retail & B2B Sales Dataset Generator
----------------------------------------------
Generates a realistic 2-year (2024-2025) transactional sales dataset with
intentional data quality anomalies (duplicates, missing values, casing issues,
mixed date formats) to demonstrate end-to-end ETL cleaning with Pandas & NumPy.
"""

from pathlib import Path
import numpy as np
import pandas as pd


def generate_sales_dataset(seed: int = 42, n_orders: int = 5000) -> pd.DataFrame:
    rng = np.random.default_rng(seed)

    # Product catalog: (category, sub_category, product_name, base_unit_price, base_margin)
    catalog = [
        ("Technology", "Laptops", "ProBook 15 Ultra Laptop", 980.0, 0.24),
        ("Technology", "Laptops", "AeroSlim 14 Business Notebook", 1250.0, 0.26),
        ("Technology", "Smartphones", "Nova X12 5G Smartphone", 720.0, 0.21),
        ("Technology", "Smartphones", "Pulse Pro Max Phone", 890.0, 0.22),
        ("Technology", "Monitors", "UltraView 27 4K Monitor", 410.0, 0.25),
        ("Technology", "Accessories", "ErgoWave Wireless Mouse & KB", 85.0, 0.36),
        ("Technology", "Accessories", "ThunderDock USB-C Hub", 145.0, 0.34),
        ("Technology", "Printers", "LaserJet Pro Office Printer", 360.0, 0.18),
        ("Furniture", "Office Chairs", "ErgoMesh Executive Chair", 320.0, 0.22),
        ("Furniture", "Office Chairs", "ComfortLine Task Chair", 195.0, 0.20),
        ("Furniture", "Standing Desks", "FlexiHeight Standing Desk", 540.0, 0.16),
        ("Furniture", "Bookcases", "OakWood 5-Tier Bookcase", 260.0, 0.08),
        ("Furniture", "Conference Tables", "Summit 8-Seat Board Table", 890.0, 0.06),
        ("Office Supplies", "Paper & Stationery", "Premium A4 Copy Paper (Box)", 42.0, 0.42),
        ("Office Supplies", "Binders", "Heavy-Duty Ring Binders (12pk)", 28.0, 0.45),
        ("Office Supplies", "Storage", "Modular Archive Storage Bins", 55.0, 0.35),
        ("Office Supplies", "Art Supplies", "Studio Marker & Sketch Kit", 64.0, 0.38),
        ("Office Supplies", "Fasteners", "Steel Clips & Fastener Pack", 18.0, 0.48),
    ]

    regions_cities = {
        "West": [("California", "Los Angeles", "90001"), ("California", "San Francisco", "94105"), ("Washington", "Seattle", "98101")],
        "East": [("New York", "New York City", "10001"), ("Massachusetts", "Boston", "02108"), ("Pennsylvania", "Philadelphia", "19103")],
        "Central": [("Illinois", "Chicago", "60601"), ("Texas", "Dallas", "75201"), ("Texas", "Austin", "73301")],
        "South": [("Florida", "Miami", "33101"), ("Georgia", "Atlanta", "30301"), ("North Carolina", "Charlotte", "28202")],
    }
    region_probs = [0.32, 0.28, 0.23, 0.17]
    regions_list = list(regions_cities.keys())

    segments = ["Consumer", "Corporate", "Home Office"]
    segment_probs = [0.50, 0.32, 0.18]

    ship_modes = ["Standard Class", "Second Class", "First Class", "Same Day"]
    ship_probs = [0.58, 0.20, 0.15, 0.07]
    ship_days_map = {
        "Standard Class": (4, 7),
        "Second Class": (2, 4),
        "First Class": (1, 3),
        "Same Day": (0, 1),
    }

    # Generate 650 recurring customers
    n_customers = 650
    customer_ids = [f"CUST-{1000 + i}" for i in range(n_customers)]
    first_names = ["Aarav", "Priya", "Rohan", "Ananya", "Vikram", "Neha", "Kabir", "Meera", "Arjun", "Sanya",
                   "Liam", "Emma", "Noah", "Olivia", "Ethan", "Sophia", "Mason", "Ava", "Lucas", "Mia"]
    last_names = ["Sharma", "Verma", "Patel", "Mehta", "Nair", "Kapoor", "Gupta", "Singh", "Joshi", "Rao",
                  "Miller", "Davis", "Wilson", "Taylor", "Anderson", "Thomas", "Moore", "Martin", "Clark", "Lewis"]
    customer_names = [
        f"{rng.choice(first_names)} {rng.choice(last_names)}" for _ in range(n_customers)
    ]
    customer_segments = rng.choice(segments, size=n_customers, p=segment_probs)

    # Seasonal date sampling across 2024-01-01 to 2025-12-31
    all_dates = pd.date_range("2024-01-01", "2025-12-31", freq="D")
    # Higher probability in Q4 (Oct-Dec) and ~18% growth in 2025
    month_weights = np.array([0.75, 0.72, 0.88, 0.85, 0.92, 0.96, 0.90, 0.95, 1.05, 1.15, 1.38, 1.50])
    date_weights = np.array([
        month_weights[d.month - 1] * (1.18 if d.year == 2025 else 1.0)
        for d in all_dates
    ])
    date_weights /= date_weights.sum()

    order_dates = rng.choice(all_dates, size=n_orders, p=date_weights)
    order_dates = pd.to_datetime(order_dates)

    # Assign customers with Pareto-like frequency (some repeat buyers)
    cust_weights = rng.pareto(1.8, size=n_customers) + 0.3
    cust_weights /= cust_weights.sum()
    chosen_cust_idx = rng.choice(n_customers, size=n_orders, p=cust_weights)

    records = []
    for i in range(n_orders):
        o_date = order_dates[i]
        order_id = f"ORD-{o_date.year}-{100001 + i}"
        c_idx = chosen_cust_idx[i]
        cust_id = customer_ids[c_idx]
        cust_name = customer_names[c_idx]
        segment = customer_segments[c_idx]

        region = rng.choice(regions_list, p=region_probs)
        city_choices = regions_cities[region]
        state, city, postal = city_choices[rng.integers(0, len(city_choices))]

        ship_mode = rng.choice(ship_modes, p=ship_probs)
        low_d, high_d = ship_days_map[ship_mode]
        ship_date = o_date + pd.Timedelta(days=int(rng.integers(low_d, high_d + 1)))

        cat_idx = int(rng.integers(0, len(catalog)))
        cat, sub_cat, prod_name, base_price, base_margin = catalog[cat_idx]
        prod_id = f"PRD-{1001 + cat_idx}"

        # Quantity & Discount
        qty = int(rng.choice([1, 2, 3, 4, 5, 6, 8], p=[0.24, 0.28, 0.20, 0.12, 0.08, 0.05, 0.03]))
        discount = float(rng.choice([0.0, 0.05, 0.10, 0.15, 0.20, 0.30, 0.40, 0.50],
                                    p=[0.36, 0.14, 0.18, 0.10, 0.10, 0.06, 0.04, 0.02]))

        # Unit price slight market variation (+/- 6%)
        unit_price = round(base_price * rng.uniform(0.94, 1.06), 2)
        gross_sales = unit_price * qty
        net_sales = round(gross_sales * (1.0 - discount), 2)

        # Cost & Profit calculation: high discounts erode profit rapidly
        unit_cost = unit_price * (1.0 - base_margin)
        total_cost = unit_cost * qty
        shipping_cost = round(3.5 + qty * (2.5 if ship_mode == "Standard Class" else 6.0), 2)
        noise = rng.normal(0.0, net_sales * 0.02)
        profit = round(net_sales - total_cost - shipping_cost * 0.25 + noise, 2)

        records.append({
            "Order_ID": order_id,
            "Order_Date": o_date.strftime("%Y-%m-%d"),
            "Ship_Date": ship_date.strftime("%Y-%m-%d"),
            "Ship_Mode": ship_mode,
            "Customer_ID": cust_id,
            "Customer_Name": cust_name,
            "Segment": segment,
            "Region": region,
            "State": state,
            "City": city,
            "Postal_Code": postal,
            "Product_ID": prod_id,
            "Category": cat,
            "Sub_Category": sub_cat,
            "Product_Name": prod_name,
            "Unit_Price": unit_price,
            "Quantity": qty,
            "Discount": discount,
            "Sales": net_sales,
            "Cost": round(total_cost, 2),
            "Profit": profit,
        })

    df = pd.DataFrame(records)

    # --- Inject realistic dirty data anomalies (~2.5%) for ETL demonstration ---
    # 1. Exact duplicate rows (45 rows)
    dup_indices = rng.choice(df.index, size=45, replace=False)
    df = pd.concat([df, df.loc[dup_indices]], ignore_index=True)

    # 2. Missing Postal_Code (35 rows) and Customer_Name (15 rows)
    df.loc[rng.choice(df.index, size=35, replace=False), "Postal_Code"] = np.nan
    df.loc[rng.choice(df.index, size=15, replace=False), "Customer_Name"] = np.nan

    # 3. Inconsistent text casing & whitespace in Category / Region (40 rows)
    dirty_case_idx = rng.choice(df.index, size=40, replace=False)
    df.loc[dirty_case_idx[:20], "Category"] = df.loc[dirty_case_idx[:20], "Category"].str.lower() + " "
    df.loc[dirty_case_idx[20:], "Region"] = " " + df.loc[dirty_case_idx[20:], "Region"].str.upper()

    # 4. Mixed date format (DD/MM/YYYY) in 30 rows
    mixed_date_idx = rng.choice(df.index, size=30, replace=False)
    df.loc[mixed_date_idx, "Order_Date"] = pd.to_datetime(
        df.loc[mixed_date_idx, "Order_Date"]
    ).dt.strftime("%d/%m/%Y")

    # 5. Invalid negative Quantity / zero Sales anomalies (12 rows)
    bad_qty_idx = rng.choice(df.index, size=12, replace=False)
    df.loc[bad_qty_idx, "Quantity"] = -1

    # Shuffle rows
    df = df.sample(frac=1.0, random_state=seed).reset_index(drop=True)
    return df


def main() -> None:
    out_dir = Path(__file__).resolve().parent
    out_path = out_dir / "raw_sales_data.csv"
    df = generate_sales_dataset(seed=42, n_orders=5000)
    df.to_csv(out_path, index=False)
    print(f"[Data Generator] Saved {len(df):,} raw rows to {out_path}")


if __name__ == "__main__":
    main()
