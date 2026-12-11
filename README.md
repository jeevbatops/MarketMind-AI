# MarketMind AI

An e-commerce intelligence and business research copilot built using the
public Olist Brazilian E-Commerce dataset (2016–September 2018).

## Features
- PostgreSQL-backed analytics
- Business insight generation
- Gemini function calling over approved analytics functions
- RAG over project-authored business and dataset documentation
- LangGraph routing and orchestration
- CrewAI specialist analysis
- Streamlit interface

## Setup
1. Use Python 3.11 and activate your virtual environment.
2. Install dependencies: `pip install -r requirements.txt`
3. Copy `.env.example` to `.env` and fill in credentials.
4. Ensure PostgreSQL is running and the `marketmind_ai` database is populated.
5. Build or verify the FAISS index using the existing RAG workflow.
6. Run: `streamlit run app/streamlit_app.py`

## Metric note
Product revenue is the sum of `order_items.price` and excludes freight.
Payment value is a separate measure. The dataset is historical, not live.

This project is under active development; validate page schemas and test
the full workflow before deployment.
