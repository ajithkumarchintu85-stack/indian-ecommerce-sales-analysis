# Indian E-Commerce Sales Analysis

**Business question:** Which customers, states and product categories drive Diwali e-commerce sales in India?

**Data:** 11,231 cleaned transactions from a public Diwali sales dataset. Customer names and IDs are removed from the published data file.

**Tools:** Excel, Python (Pandas), SQL (SQLite), Power BI.

## Key findings
- Total sales: Rs.10.62 crore from 27,955 orders.
- Top state: Uttar Pradesh, Rs.1.93 crore, followed by Maharashtra and Karnataka.
- Top category: Food, 32% of sales, followed by Clothing & Apparel and Electronics & Gadgets.
- Women were the biggest buyer group; age group 26-35 contributed the highest sales.

## Business decisions
- Prioritise Uttar Pradesh, Maharashtra and Karnataka for festive campaigns.
- Protect Food category availability first during Diwali demand.
- Design offers mainly for women aged 26-35, without ignoring other segments.

## Files
- `analysis.py` - Python analysis
- `analysis_queries.sql` - SQL business queries
- `data/diwali_raw.csv` - anonymised dataset, names and IDs removed
- `results.json` - verified summary results

## How to run
Install pandas, then run `python analysis.py`. The script cleans the data, prints key figures, creates the SQLite database and runs the SQL queries.
