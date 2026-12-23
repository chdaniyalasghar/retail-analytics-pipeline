# Retail Analytics Pipeline — Streamlit Dashboard

Data Visualization semester project by Daniyal Asghar (53731) and Daniyal Saeed (53937),
BS Data Science, Riphah International University, Islamabad.

End-to-end pipeline on the real course datasets: multi-source ingestion (CSV/JSON/SQLite)
-> Bronze -> Silver -> Gold transformation -> Star Schema warehouse -> interactive
Plotly/Streamlit dashboard.

Revenue = `sales_amount = quantity × unit_price × (1 − discount_rate)`; the course fact
table has no cost column, so only revenue-side measures are shown.

Headline results: revenue $441,304.84 from 3,000 orders and 9,133 units, average order
value $147.10 (2023-01-01 to 2024-03-31); top category Accessories ($135,883.00, 30.79%);
top product Sunglasses ($86,262.00); top region Northeast ($97,853.74, 22.17%);
best month 2023-03 ($36,541.88).

This bundle is self-contained: `streamlit_app.py` reads the Gold-layer CSVs in `output/`
(`gold_fact_sales_enriched.csv`, `gold_monthly_summary.csv`, `gold_category_summary.csv`,
`gold_region_summary.csv`, `gold_top_products.csv`). Category and region filters in the
sidebar filter the enriched Gold fact table; KPIs (revenue, orders, average order value,
units) and all four charts update accordingly.

Run locally: `pip install -r requirements.txt` then `streamlit run streamlit_app.py`.

Live app: https://retail-analytics-pipeline.streamlit.app/
GitHub repo: https://github.com/chdaniyalasghar/retail-analytics-pipeline
