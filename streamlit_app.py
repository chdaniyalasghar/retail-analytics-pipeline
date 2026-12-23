"""Retail Analytics Pipeline - Streamlit dashboard.

Run locally:  streamlit run streamlit_app.py
Deploy free on Streamlit Community Cloud (share.streamlit.io) from a GitHub
repo containing this file, requirements.txt and the output/ Gold CSVs.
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


monthly = load("gold_monthly_summary.csv")
category = load("gold_category_summary.csv")
region = load("gold_region_summary.csv")
products = load("gold_top_products.csv")
fact = load("gold_fact_sales_enriched.csv")

st.title("Retail Analytics Pipeline")
st.caption(
    "Data Visualization Semester Project - Daniyal Asghar (53731) & "
    "Daniyal Saeed (53937), BS Data Science, Riphah International University. "
    "Bronze -> Silver -> Gold pipeline with a Star Schema warehouse."
)

# Sidebar filters (applied to the enriched Gold fact table)
st.sidebar.header("Filters")
cats = st.sidebar.multiselect(
    "Category", sorted(fact["category"].unique()),
    default=sorted(fact["category"].unique()))
regions = st.sidebar.multiselect(
    "Region", sorted(fact["region_name"].unique()),
    default=sorted(fact["region_name"].unique()))
view = fact[fact["category"].isin(cats) & fact["region_name"].isin(regions)]

revenue = view["revenue"].sum()
profit = view["profit"].sum()
orders = len(view)
c1, c2, c3, c4 = st.columns(4)
c1.metric("Total Revenue", f"PKR {revenue:,.0f}")
c2.metric("Total Profit", f"PKR {profit:,.0f}",
          f"{(profit / revenue * 100 if revenue else 0):.2f}% margin")
c3.metric("Orders", f"{orders:,}")
c4.metric("Avg Order Value", f"PKR {(revenue / orders if orders else 0):,.0f}")

left, right = st.columns(2)
with left:
    fig = px.line(monthly, x="year_month", y="revenue", markers=True,
                  title="Monthly Revenue Trend (2025)",
                  labels={"year_month": "Month", "revenue": "Revenue (PKR)"},
                  template="plotly_white")
    st.plotly_chart(fig, use_container_width=True)
    fig = px.bar(region, x="region_name", y="revenue", color="region_name",
                 title="Revenue by Region",
                 labels={"region_name": "Region", "revenue": "Revenue (PKR)"},
                 template="plotly_white")
    st.plotly_chart(fig, use_container_width=True)
with right:
    fig = px.pie(category, names="category", values="revenue", hole=0.45,
                 title="Revenue Share by Category", template="plotly_white")
    st.plotly_chart(fig, use_container_width=True)
    fig = px.bar(products.head(8), x="revenue", y="product_name",
                 orientation="h", color="category",
                 title="Top Products by Revenue",
                 labels={"revenue": "Revenue (PKR)", "product_name": "Product"},
                 template="plotly_white")
    fig.update_layout(yaxis={"categoryorder": "total ascending"})
    st.plotly_chart(fig, use_container_width=True)

st.subheader("Gold Layer Summary Tables")
tab1, tab2, tab3 = st.tabs(["Monthly", "Category", "Region"])
tab1.dataframe(monthly, use_container_width=True)
tab2.dataframe(category, use_container_width=True)
tab3.dataframe(region, use_container_width=True)

st.caption(
    "Note: course datasets were not available at build time, so this demo uses "
    "a seed-42 generated dataset modelled on the lab manual schema, as "
    "documented in the project report."
)
