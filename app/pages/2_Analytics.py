import streamlit as st
from app.components.charts import render_bar_chart, render_line_chart

st.set_page_config(page_title="MarketMind | Analytics", page_icon="📈", layout="wide")
st.title("Analytics Explorer")

try:
    from src.analytics.metrics import (
        get_monthly_orders, get_orders_by_status, get_revenue_by_state,
        get_payment_method_analysis, get_delivery_performance_by_state,
        get_delivery_vs_review_analysis, get_top_products
    )
    monthly = get_monthly_orders()
    status = get_orders_by_status()
    states = get_revenue_by_state()
    payments = get_payment_method_analysis()
    delivery = get_delivery_performance_by_state()
    satisfaction = get_delivery_vs_review_analysis()
    products = get_top_products()

    render_line_chart(monthly, monthly.columns[0], monthly.columns[1], "Monthly orders")
    render_bar_chart(status, status.columns[0], status.columns[1], "Orders by status")
    render_bar_chart(states.head(10), states.columns[0], "revenue", "Revenue by customer state")
    render_bar_chart(payments, "payment_type", "total_payment_value", "Payment value by method")
    st.subheader("Delivery performance by state")
    st.dataframe(delivery, use_container_width=True)
    st.subheader("Delivery versus review score")
    st.dataframe(satisfaction, use_container_width=True)
    st.subheader("Top products")
    st.dataframe(products, use_container_width=True)
except Exception as exc:
    st.error(f"Could not load analytics: {exc}")
