"""
E-commerce Sales Analysis
Run: python analysis.py
Requirements: pandas, matplotlib
"""
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

DATA_FILE = Path(__file__).with_name("sales_data.csv")
OUTPUT_DIR = Path(__file__).with_name("outputs")
OUTPUT_DIR.mkdir(exist_ok=True)

df = pd.read_csv(DATA_FILE, parse_dates=["order_date"])
df["revenue"] = df["unit_price"] * df["quantity"]

# 1. Basic KPIs
total_revenue = df["revenue"].sum()
total_orders = df["order_id"].nunique()
total_units = df["quantity"].sum()
average_order_value = total_revenue / total_orders

print("\\n=== E-COMMERCE SALES REPORT ===")
print(f"Total revenue: Rs. {total_revenue:,.2f}")
print(f"Total orders: {total_orders}")
print(f"Units sold: {total_units}")
print(f"Average order value: Rs. {average_order_value:,.2f}")

# 2. Sales by category and region
category_sales = df.groupby("category")["revenue"].sum().sort_values(ascending=False)
region_sales = df.groupby("region")["revenue"].sum().sort_values(ascending=False)
monthly_sales = df.set_index("order_date").resample("MS")["revenue"].sum()

print("\\nRevenue by category:\\n", category_sales)
print("\\nRevenue by region:\\n", region_sales)
print("\\nMonthly revenue:\\n", monthly_sales)

# 3. Best-selling products
top_products = (df.groupby("product")
                  .agg(units_sold=("quantity", "sum"), revenue=("revenue", "sum"))
                  .sort_values("revenue", ascending=False))
print("\\nTop products by revenue:\\n", top_products.head(5))

# 4. Export summary tables
category_sales.to_csv(OUTPUT_DIR / "category_sales.csv", header=["revenue"])
region_sales.to_csv(OUTPUT_DIR / "region_sales.csv", header=["revenue"])
monthly_sales.to_csv(OUTPUT_DIR / "monthly_sales.csv", header=["revenue"])
top_products.to_csv(OUTPUT_DIR / "product_summary.csv")

# 5. Charts
plt.figure(figsize=(8, 5))
category_sales.plot(kind="bar", title="Revenue by Category")
plt.ylabel("Revenue (Rs.)")
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "category_sales.png")
plt.close()

plt.figure(figsize=(8, 5))
monthly_sales.plot(kind="line", marker="o", title="Monthly Revenue")
plt.ylabel("Revenue (Rs.)")
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "monthly_sales.png")
plt.close()

print(f"\\nAnalysis complete. Files saved in: {OUTPUT_DIR}")
