"""Retail Analytics Pipeline - Streamlit dashboard.

Reads the Gold-layer CSVs in output/ (built by code/08_retail_analytics.py
from the real course datasets). Revenue = sales_amount
= quantity * unit_price * (1 - discount_rate); the course fact table has
no cost column, so only revenue-side measures are shown.

Run locally:  streamlit run streamlit_app.py
Live app:     https://retail-analytics-pipeline.streamlit.app/
Repository:   https://github.com/chdaniyalasghar/retail-analytics-pipeline
"""
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

BASE = Path(__file__).resolve().parent
OUT = BASE / "output"

st.set_page_config(page_title="Retail Analytics Pipeline", layout="wide")


@st.cache_data
def load(name):
    return pd.read_csv(OUT / name)


fact = load("gold_fact_sales_enriched.csv")   # columns incl. category, region_name,
                                             # revenue, quantity, year_month, product_name
monthly_all = load("gold_monthly_summary.csv")
category_all = load("gold_category_summary.csv")
region_all = load("gold_region_summary.csv")
products_all = load("gold_top_products.csv")

st.title("Retail Analytics Pipeline")
st.caption(
    "Data Visualization semester project - Daniyal Asghar (53731) & "
    "Daniyal Saeed (53937), BS Data Science, Riphah International University, "
    "Islamabad. Built on the real course dataset (fact_sales + dim_date / "
    "dim_product / dim_customer / dim_region, 2023-01-01 to 2024-03-31) with a "
    "Bronze -> Silver -> Gold pipeline and a Star Schema warehouse. "
    "Revenue = quantity x unit_price x (1 - discount_rate)."
)

# Sidebar filters (applied to the enriched Gold fact table)
st.sidebar.header("Filters")
categories = sorted(fact["category"].unique())
regions = sorted(fact["region_name"].unique())
cats = st.sidebar.multiselect("Category", categories, default=categories)
regs = st.sidebar.multiselect("Region", regions, default=regions)
view = fact[fact["category"].isin(cats) & fact["region_name"].isin(regs)]

revenue = view["revenue"].sum()
orders = len(view)
units = int(view["quantity"].sum())
c1, c2, c3, c4 = st.columns(4)
c1.metric("Total Revenue", f"${revenue:,.2f}")
c2.metric("Orders", f"{orders:,}")
c3.metric("Avg Order Value", f"${(revenue / orders if orders else 0):,.2f}")
c4.metric("Units Sold", f"{units:,}")

if view.empty:
    st.warning("No orders match the selected filters.")
else:
    monthly = (view.groupby("year_month", as_index=False)["revenue"].sum()
               .sort_values("year_month"))
    category = (view.groupby("category", as_index=False)["revenue"].sum()
                .sort_values("revenue", ascending=False))
    region = (view.groupby("region_name", as_index=False)["revenue"].sum()
              .sort_values("revenue", ascending=False))
    products = (view.groupby(["product_name", "category"], as_index=False)["revenue"]
                .sum().sort_values("revenue", ascending=False).head(8))

    left, right = st.columns(2)
    with left:
        fig = px.line(monthly, x="year_month", y="revenue", markers=True,
                      title="Monthly Revenue Trend",
                      labels={"year_month": "Month", "revenue": "Revenue ($)"},
                      template="plotly_white")
        st.plotly_chart(fig, use_container_width=True)
        fig = px.bar(region, x="region_name", y="revenue", color="region_name",
                     title="Revenue by Region",
                     labels={"region_name": "Region", "revenue": "Revenue ($)"},
                     template="plotly_white")
        fig.update_layout(showlegend=False)
        st.plotly_chart(fig, use_container_width=True)
    with right:
        fig = px.pie(category, names="category", values="revenue", hole=0.45,
                     title="Revenue Share by Category", template="plotly_white")
        fig.update_traces(textinfo="label+percent")
        st.plotly_chart(fig, use_container_width=True)
        fig = px.bar(products.sort_values("revenue"), x="revenue", y="product_name",
                     orientation="h", color="category",
                     title="Top Products by Revenue",
                     labels={"revenue": "Revenue ($)", "product_name": "Product"},
                     template="plotly_white")
        st.plotly_chart(fig, use_container_width=True)

st.subheader("Gold Layer Summary Tables (full dataset, unfiltered)")
tab1, tab2, tab3, tab4 = st.tabs(["Monthly", "Category", "Region", "Top Products"])
tab1.dataframe(monthly_all, use_container_width=True)
tab2.dataframe(category_all, use_container_width=True)
tab3.dataframe(region_all, use_container_width=True)
tab4.dataframe(products_all, use_container_width=True)

st.caption(
    "Headline results (full dataset): revenue $441,304.84 from 3,000 orders and "
    "9,133 units, average order value $147.10. Top category Accessories "
    "($135,883.00, 30.79%); top product Sunglasses ($86,262.00); top region "
    "Northeast ($97,853.74, 22.17%); best month 2023-03 ($36,541.88)."
)
