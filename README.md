# Retail Analytics Pipeline — Streamlit Dashboard

Data Visualization semester project by Daniyal Asghar (53731) and Daniyal Saeed (53937),
BS Data Science, Riphah International University, Islamabad.

End-to-end pipeline: multi-source ingestion (CSV/JSON/SQLite) -> Bronze -> Silver -> Gold
medallion transformation -> Star Schema warehouse -> interactive Plotly dashboard.

Headline results: revenue PKR 55,263,129, profit margin 27.43%, 2,965 orders,
top category Electronics (52.52%), top region Punjab (37.9%), best month March 2025.

Run locally: `pip install -r requirements.txt` then `streamlit run streamlit_app.py`.

Note: course datasets were not available at build time, so the demo uses a seed-42
generated dataset modelled on the lab manual schema, as documented in the project report.
