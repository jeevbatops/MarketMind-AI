import streamlit as st
from app.components.sidebar import render_sidebar

st.set_page_config(page_title="MarketMind AI", page_icon="📊", layout="wide")
render_sidebar()
st.title("MarketMind AI")
st.subheader("E-commerce intelligence, grounded in data.")
st.write("Explore business performance, analytics, and the AI assistant using the pages in the sidebar.")
st.info("Start with Overview or open AI Assistant to ask a business question.")
