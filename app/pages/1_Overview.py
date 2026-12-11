import streamlit as st
from app.components.kpi_cards import render_kpis
from app.components.charts import render_line_chart, render_bar_chart

st.set_page_config(page_title="MarketMind | Overview", page_icon="📊", layout="wide")
st.title("Business Overview")
st.caption("Historical Olist Brazilian e-commerce data.")

try:
    from src.analytics.metrics import (
        get_total_revenue, get_total_orders, get_average_order_value,
        get_average_review_score, get_monthly_revenue, get_revenue_by_category
    )
    revenue = get_total_revenue()
    orders = get_total_orders()
    aov = get_average_order_value()
    review = get_average_review_score()
    render_kpis({
        "Product revenue": f"R${revenue:,.2f}",
        "Orders": f"{orders:,}",
        "Average order value": f"R${aov:,.2f}",
        "Average review score": f"{review:.2f}/5",
    })
    st.caption("Product revenue uses order item prices and excludes freight.")
    monthly = get_monthly_revenue()
    categories = get_revenue_by_category()
    render_line_chart(monthly, monthly.columns[0], monthly.columns[1], "Monthly product revenue")
    render_bar_chart(categories.head(10), categories.columns[0], "revenue", "Top 10 categories")
except Exception as exc:
    st.error(f"Could not load overview metrics: {exc}")
