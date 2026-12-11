import streamlit as st

st.set_page_config(page_title="MarketMind | About", page_icon="ℹ️", layout="wide")
st.title("About MarketMind AI")
st.markdown("""
MarketMind AI is an e-commerce business intelligence and research copilot
built around the public Olist Brazilian E-Commerce dataset.

- PostgreSQL-backed analytics
- Gemini function calling
- FAISS-based retrieval-augmented generation
- LangGraph routing and orchestration
- CrewAI specialist analysis

The dataset covers historical activity from 2016 through September 2018.
Product revenue is based on order item prices and excludes freight.
""")
