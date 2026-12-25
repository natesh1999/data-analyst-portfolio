# Sales Performance Analysis

**Goal:** Find what drives revenue and profit.

**Data:** `sales.csv`, 2,000 orders from 2025. The data is synthetic, and its patterns were built into the generator, so the findings are for practice only.

**Run** (from the main folder, after installing requirements): `python 01-sales-performance/analysis.py` (Windows: `py 01-sales-performance/analysis.py`)

## Findings
- Revenue INR 101.0 million, profit INR 28.1 million (27.8% margin), average order INR 50,496.
- South is the top region (INR 34.5 million); East is the lowest (INR 14.6 million).
- November is the best month (INR 16.0 million).
- Laptops give the most profit.

## Charts
![monthly_revenue](charts/monthly_revenue.png)
![revenue_by_region](charts/revenue_by_region.png)

## Power BI dashboard (to be built)
Load the CSV with **Get data > Text/CSV**, then add:
- `Revenue = SUMX(sales, sales[quantity] * sales[unit_price])`
- `Profit = SUMX(sales, sales[quantity] * (sales[unit_price] - sales[unit_cost]))`
- `Orders = DISTINCTCOUNT(sales[order_id])`
- `Avg Order Value = DIVIDE([Revenue], [Orders])`
- Line chart by month, bar charts by region and product, region slicer.
