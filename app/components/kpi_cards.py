import streamlit as st

def render_kpis(metrics: dict):
    items = list(metrics.items())
    if not items:
        st.info("No KPI data available.")
        return
    columns = st.columns(min(4, len(items)))
    for i, (label, value) in enumerate(items):
        columns[i % len(columns)].metric(str(label), str(value))
