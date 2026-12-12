"""
E-Commerce Business Analytics - reproducible analysis
Run: python analysis.py
Requires: pandas, numpy, matplotlib, seaborn
"""
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

raw = pd.read_csv("ecommerce_raw_data.csv", parse_dates=["order_date"])
print("Raw rows:", len(raw))
print("Missing values:\n", raw.isna().sum())
print("Duplicate order IDs:", raw.duplicated("order_id").sum())

df = raw.drop_duplicates("order_id").copy()
for c in ["region", "sales_channel"]:
    df[c] = df[c].fillna(df[c].mode()[0])
df["discount_pct"] = df["discount_pct"].fillna(df["discount_pct"].median())
df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")
df = df.dropna(subset=["order_date", "order_id"])
df["quantity"] = pd.to_numeric(df["quantity"], errors="coerce")
q1, q3 = df["quantity"].quantile([.25, .75])
upper = q3 + 1.5 * (q3-q1)
df["quantity"] = df["quantity"].clip(upper=upper)
df["year"] = df.order_date.dt.year
df["month"] = df.order_date.dt.month
df["order_month"] = df.order_date.dt.to_period("M").astype(str)
df["profit_margin"] = df.profit / df.revenue.replace(0, np.nan)
df.to_csv("ecommerce_cleaned_data.csv", index=False)

revenue, profit = df.revenue.sum(), df.profit.sum()
orders, customers = df.order_id.nunique(), df.customer_id.nunique()
print(f"Revenue: {revenue:,.2f}")
print(f"Profit: {profit:,.2f}")
print(f"Orders: {orders:,}")
print(f"Average order value: {revenue/orders:,.2f}")
print(f"Profit margin: {profit/revenue:.2%}")
print(f"Customers: {customers:,}")
