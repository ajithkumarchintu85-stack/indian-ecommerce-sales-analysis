"""Indian E-Commerce Sales Analysis - Sreiyan A.
Dataset: Diwali Sales Data (public dataset of Indian retail sales during the
Diwali festive season), downloaded from the TidyTuesday GitHub mirror:
https://raw.githubusercontent.com/rfordatascience/tidytuesday/master/data/2023/2023-11-14/diwali_sales_data.csv
"""
import json
import sqlite3
from pathlib import Path

import pandas as pd

# BASE is the folder this file lives in, so the script works on any computer
# as long as the data folder sits next to it. (It used to be a fixed path
# that only existed on the machine it was first built on.)
BASE = Path(__file__).resolve().parent
RAW = BASE / "data" / "diwali_raw.csv"
CLEAN = BASE / "data" / "diwali_sales_cleaned.csv"
DB = BASE / "data" / "diwali_sales.db"

# ---------- Load ----------
df = pd.read_csv(RAW, encoding="unicode_escape")
rows_before = len(df)
print(f"Rows before cleaning: {rows_before}")
print(f"Columns: {list(df.columns)}")

# ---------- Clean ----------
# The raw file has some rows where Amount is blank. A sale without an amount
# cannot be used for any sales total, so I removed those rows.
null_amount = int(df["Amount"].isna().sum())
df = df.dropna(subset=["Amount"])
df = df.drop_duplicates()
# Remove spaces around text values, just in case
for col in df.select_dtypes(include="object").columns:
    df[col] = df[col].astype(str).str.strip()
df["Orders"] = df["Orders"].astype(int)
df["Amount"] = df["Amount"].round(2)
rows_after = len(df)
print(f"Rows with missing Amount removed: {null_amount}")
print(f"Rows after cleaning: {rows_after}")

df.to_csv(CLEAN, index=False)

# ---------- Basic figures ----------
total_sales = float(df["Amount"].sum())
total_orders = int(df["Orders"].sum())
total_transactions = int(len(df))
avg_order_value = total_sales / total_orders

by_state = df.groupby("State")["Amount"].sum().sort_values(ascending=False)
by_category = df.groupby("Product_Category")["Amount"].sum().sort_values(ascending=False)
by_gender = df.groupby("Gender")["Amount"].sum().sort_values(ascending=False)
by_age_group = df.groupby("Age Group")["Amount"].sum().sort_values(ascending=False)
by_occupation = df.groupby("Occupation")["Amount"].sum().sort_values(ascending=False)
orders_by_gender = df.groupby("Gender")["Orders"].sum()

results = {
    "rows_before": rows_before,
    "rows_after": rows_after,
    "null_amount_removed": null_amount,
    "total_sales": round(total_sales, 2),
    "total_orders": total_orders,
    "total_transactions": total_transactions,
    "avg_amount_per_order": round(avg_order_value, 2),
    "top5_states": {k: round(float(v), 2) for k, v in by_state.head(5).items()},
    "top5_categories": {k: round(float(v), 2) for k, v in by_category.head(5).items()},
    "sales_by_gender": {k: round(float(v), 2) for k, v in by_gender.items()},
    "orders_by_gender": {k: int(v) for k, v in orders_by_gender.items()},
    "sales_by_age_group": {k: round(float(v), 2) for k, v in by_age_group.items()},
    "top_occupation": {list(by_occupation.index)[0]: round(float(by_occupation.iloc[0]), 2)},
    "top_state": {list(by_state.index)[0]: round(float(by_state.iloc[0]), 2)},
    "top_category": {list(by_category.index)[0]: round(float(by_category.iloc[0]), 2)},
}
with open(BASE / "data" / "results.json", "w") as f:
    json.dump(results, f, indent=2)

print("\n--- Key figures ---")
print(f"Total sales: Rs. {total_sales:,.0f}")
print(f"Total orders: {total_orders:,}")
print(f"Transactions (rows): {total_transactions:,}")
print("\nTop 5 states by sales:")
print(by_state.head(5))
print("\nTop 5 product categories by sales:")
print(by_category.head(5))
print("\nSales by gender:")
print(by_gender)
print("\nSales by age group:")
print(by_age_group)
print(f"\nTop occupation by sales: {by_occupation.index[0]} (Rs. {by_occupation.iloc[0]:,.0f})")

# ---------- SQL part ----------
# Load the cleaned data into SQLite and run the business queries.
con = sqlite3.connect(DB)
df.to_sql("sales", con, if_exists="replace", index=False)

QUERIES = {
    "Q1_total_sales_and_orders": """
SELECT ROUND(SUM(Amount), 2) AS total_sales, SUM(Orders) AS total_orders
FROM sales;""",
    "Q2_top5_states_by_sales": """
SELECT State, ROUND(SUM(Amount), 2) AS sales
FROM sales
GROUP BY State
ORDER BY sales DESC
LIMIT 5;""",
    "Q3_top5_categories_by_sales": """
SELECT Product_Category, ROUND(SUM(Amount), 2) AS sales
FROM sales
GROUP BY Product_Category
ORDER BY sales DESC
LIMIT 5;""",
    "Q4_sales_by_gender": """
SELECT Gender, ROUND(SUM(Amount), 2) AS sales, SUM(Orders) AS orders
FROM sales
GROUP BY Gender
ORDER BY sales DESC;""",
    "Q5_sales_by_age_group": """
SELECT "Age Group" AS age_group, ROUND(SUM(Amount), 2) AS sales
FROM sales
GROUP BY "Age Group"
ORDER BY sales DESC;""",
}

with open(BASE / "analysis_queries.sql", "w") as f:
    f.write("-- Indian E-Commerce (Diwali) Sales Analysis - 5 business queries\n")
    f.write("-- Table: sales (loaded from the cleaned Diwali Sales dataset)\n\n")
    for name, q in QUERIES.items():
        f.write(f"-- {name}\n{q.strip()}\n\n")

print("\n--- SQL query results ---")
for name, q in QUERIES.items():
    out = pd.read_sql_query(q, con)
    print(f"\n{name}:")
    print(out.to_string(index=False))
con.close()
print("\nDone. Cleaned CSV, SQLite DB, SQL file and results.json saved.")
