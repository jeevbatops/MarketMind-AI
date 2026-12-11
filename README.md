# MarketMind AI
### An AI-Powered Business Intelligence and Multi-Agent Analytics Copilot for E-Commerce

MarketMind AI is an AI-powered e-commerce intelligence platform that combines traditional business analytics with Generative AI, Retrieval-Augmented Generation (RAG), function calling, and multi-agent workflows.

Built using the **Olist Brazilian E-Commerce Dataset**, the platform analyzes historical e-commerce data and allows users to interact with business metrics, retrieve relevant business knowledge, explore operational performance, and generate strategic recommendations through a conversational AI assistant.

The project demonstrates how Business Intelligence and modern AI technologies can work together to support data-driven business decision-making.

---

## Project Overview

E-commerce businesses generate large volumes of data across orders, customers, products, payments, sellers, and deliveries. Extracting meaningful insights from this data often requires multiple analytical tools and technical skills.

MarketMind AI addresses this challenge by providing a unified platform where users can:

- Explore key business performance indicators.
- Analyze revenue, orders, products, sellers, and customer satisfaction.
- Investigate delivery performance and operational inefficiencies.
- Ask natural-language questions about business performance.
- Retrieve relevant information from business documentation.
- Generate strategic recommendations using specialized AI agents.

The platform combines deterministic analytics with AI-powered interpretation to produce grounded business insights.

## Key Features

### 1. Business Intelligence and Analytics

A dedicated analytics layer built with Python, Pandas, and PostgreSQL.

Key analytical capabilities include:

- Total revenue and order analysis.
- Average order value.
- Revenue by product category and geographic region.
- Top-performing products and sellers.
- Monthly revenue and order trends.
- Payment method analysis.
- Order status distribution.
- Delivery performance and late-delivery analysis.
- Relationship between delivery performance and customer review scores.

### 2. AI-Powered Business Assistant

A conversational assistant that accepts natural-language business questions.

Examples:

- What is the total revenue?
- Which product category generates the highest revenue?
- Which states have the highest revenue?
- How is delivery performance affecting customer satisfaction?
- Analyze delivery performance and recommend improvements.

The assistant uses Gemini function calling to identify and execute approved analytical functions rather than generating arbitrary SQL queries.

### 3. Retrieval-Augmented Generation (RAG)

MarketMind AI incorporates a RAG pipeline to retrieve relevant information from its business knowledge base.

The pipeline includes:

- Document loading and text extraction.
- Text chunking with overlapping segments.
- Gemini embedding generation.
- Vector indexing using FAISS.
- Similarity-based document retrieval.
- Context-grounded answer generation.

The knowledge base contains:

- Dataset documentation.
- Database table descriptions.
- Business metric definitions.
- Business interpretation guidelines.

### 4. LangGraph Workflow Orchestration

LangGraph coordinates the assistant's execution workflow.

The workflow supports:

- Query classification.
- Analytics execution.
- Knowledge retrieval.
- Combined analytics and RAG processing.
- Specialist analysis.
- Final answer synthesis.

This provides a structured approach to routing user questions to the appropriate components.

### 5. CrewAI Multi-Agent System

MarketMind AI uses three specialized AI agents:

| Agent | Responsibility |
|---|---|
| Data Analyst | Examines analytical results and identifies patterns. |
| Business Researcher | Retrieves and interprets relevant business knowledge. |
| Strategy Consultant | Develops actionable business recommendations. |

The agents collaborate through sequential task execution to produce business-oriented analysis and recommendations.

### 6. Interactive Streamlit Dashboard

The application provides a user-friendly interface with dedicated sections:

- **Overview:** High-level business KPIs.
- **Analytics:** Interactive business performance analysis.
- **AI Assistant:** Conversational business intelligence.
- **About:** Project information and methodology.

---

## System Architecture

```text
                    USER
                      |
                      v
              STREAMLIT INTERFACE
                      |
                      v
             LANGGRAPH WORKFLOW
                      |
              QUERY CLASSIFICATION
                      |
          +-----------+-----------+
          |           |           |
          v           v           v
       ANALYTICS     RAG       SPECIALIST
          |           |        WORKFLOW
          v           v           |
      GEMINI       GEMINI        CREWAI
     FUNCTION     EMBEDDINGS       |
     CALLING          |        +---+---+
          |           v        |   |   |
          v         FAISS     DA  BR  SC
      POSTGRESQL      |        |   |   |
          |           |        +---+---+
          +-----------+------------+
                      |
                      v
                ANSWER SYNTHESIS
                      |
                      v
                STREAMLIT OUTPUT
```

**Architecture components:**

- PostgreSQL stores structured e-commerce data.
- Python and Pandas perform analytical computations.
- Gemini powers natural-language understanding, function calling, and embeddings.
- FAISS provides vector similarity search.
- LangGraph manages workflow orchestration.
- CrewAI coordinates specialized business agents.
- Streamlit provides the interactive application.

---

## Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Database | PostgreSQL |
| Data Analysis | Pandas |
| Generative AI | Google Gemini |
| AI Function Calling | Gemini Function Calling |
| RAG | LangChain components, FAISS |
| Embeddings | Gemini Embedding Model |
| Workflow Orchestration | LangGraph |
| Multi-Agent Framework | CrewAI |
| Frontend | Streamlit |
| Testing | Pytest |
| Version Control | Git, GitHub |

---

## Dataset

**Olist Brazilian E-Commerce Public Dataset**

The project uses the publicly available Olist Brazilian E-Commerce Dataset, containing historical e-commerce transactions from 2016 to 2018.

The dataset includes nine CSV files:

| Dataset | Description |
|---|---|
| Customers | Customer information and location. |
| Geolocation | Brazilian geographic coordinates. |
| Sellers | Seller information and location. |
| Products | Product attributes and categories. |
| Category Translation | Portuguese-to-English category translations. |
| Orders | Order information and status. |
| Order Items | Products, prices, freight, sellers, and order items. |
| Payments | Payment methods and transaction values. |
| Reviews | Customer review scores and comments. |

The dataset is used for analytical and experimental purposes. It does not represent current e-commerce market conditions.

Dataset source: [Olist Brazilian E-Commerce Public Dataset – Kaggle](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce)

### Database Structure

The project uses a relational PostgreSQL database with primary keys, foreign keys, and relationships between the nine tables.

The database supports analytical queries across customers, orders, products, payments, reviews, and sellers.

---

## Selected Analytical Findings

The following results were obtained from the historical dataset using the project's analytical functions.

| Metric | Result |
|---|---:|
| Total Revenue (Product Value) | R$13,591,643.70 |
| Total Orders | 99,441 |
| Eligible Delivered Orders | 96,470 |
| Average Actual Delivery Time | 12.56 days |
| Average Estimated Delivery Time | 23.74 days |
| Late Delivery Rate | 8.11% |
| Average Review Score – On-Time Orders | 4.29 |
| Average Review Score – Late Orders | 2.57 |

Additional findings:

- Health & Beauty was the highest-revenue product category, generating approximately R$1.26 million.
- São Paulo generated approximately R$5.20 million in product revenue.
- The highest-revenue individual product generated R$63,885 across 195 units.
- Late-delivered orders had a lower average review score than on-time orders.

**Interpretation note:** These are descriptive findings. The difference in review scores indicates an association between delivery performance and customer satisfaction, not proof of causation.

---

## Project Structure

```text
MarketMind-AI/
│
├── app/
│   ├── components/
│   │   ├── charts.py
│   │   ├── chat_interface.py
│   │   ├── kpi_cards.py
│   │   ├── sidebar.py
│   │   └── source_viewer.py
│   │
│   ├── pages/
│   │   ├── 1_Overview.py
│   │   ├── 2_Analytics.py
│   │   ├── 3_AI_Assistant.py
│   │   └── 4_About.py
│   │
│   └── streamlit_app.py
│
├── data/
│   └── raw/
│
├── docs/
│   ├── architecture.md
│   └── methodology.md
│
├── knowledge_base/
│   ├── business_knowledge/
│   ├── business_metrics/
│   └── dataset_documentation/
│
├── notebooks/
│   └── 01_data_exploration.ipynb
│
├── src/
│   ├── agents/
│   ├── ai/
│   ├── analytics/
│   ├── insights/
│   ├── rag/
│   ├── database.py
│   └── ingestion.py
│
├── tests/
│
├── vector_store/
│   ├── marketmind.index
│   └── metadata.json
│
├── .env.example
├── .gitignore
├── requirements.txt
├── run.py
└── README.md
```

---

## Installation and Setup

### Prerequisites

Ensure you have the following installed:

- Python 3.11
- PostgreSQL
- Git
- Google Gemini API key

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/MarketMind-AI.git

cd MarketMind-AI
```

Replace `YOUR_USERNAME` with your GitHub username.

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it:

**Windows:**

```bash
.venv\Scripts\activate
```

**Git Bash:**

```bash
source .venv/Scripts/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root using `.env.example` as a reference.

Configure your credentials:

```dotenv
DB_HOST=localhost
DB_PORT=5432
DB_NAME=marketmind_ai
DB_USER=postgres
DB_PASSWORD=your_postgresql_password

GEMINI_API_KEY=your_gemini_api_key
GEMINI_MODEL=gemini-3.1-flash-lite
```

Use your own database credentials and Gemini API key.

**Important:** Never commit your `.env` file or expose API keys publicly.

### 5. Set Up the Dataset

Download the Olist Brazilian E-Commerce Dataset from Kaggle.

Extract the nine CSV files into:

```text
data/raw/
```

The CSV filenames should match the original Olist dataset filenames expected by the ingestion scripts.

### 6. Set Up PostgreSQL

Create a PostgreSQL database named:

```sql
CREATE DATABASE marketmind_ai;
```

Configure the database credentials in your `.env` file.

Run the project's database ingestion process to create and populate the required tables before using the analytics and AI components.

### 7. Run the Application

Launch the Streamlit application:

```bash
streamlit run app/streamlit_app.py
```

Open the local URL displayed in your terminal to access MarketMind AI.

---

## Testing

The project includes tests covering major components:

- Database connectivity.
- Data ingestion.
- Analytical functions.
- Insight generation.
- Gemini integration.
- RAG document loading.
- Embedding generation.
- Vector retrieval.
- AI assistant and routing.
- LangGraph workflows.
- CrewAI specialist workflows.

Run the test suite using:

```bash
pytest
```

Some integration tests require valid database credentials, an available Gemini API key, and network connectivity.

---

## Design Principles

MarketMind AI follows several important design principles:

1. **Deterministic Analytics:** Numerical business metrics are calculated using approved Python and SQL functions.
2. **Grounded AI Responses:** The assistant uses analytical results and retrieved knowledge as context.
3. **Controlled Function Calling:** Gemini can invoke approved analytical functions rather than execute unrestricted SQL.
4. **Modular Architecture:** Analytics, AI, RAG, agents, and frontend components are separated.
5. **Responsible Interpretation:** Historical data is not presented as current business performance, and observed associations are not automatically treated as causal relationships.

---

## Limitations

- The dataset covers historical transactions from 2016–2018 and does not represent current market conditions.
- The project is an experimental portfolio implementation, not a production-ready enterprise platform.
- AI-generated interpretations and recommendations may require human review.
- Results depend on the quality and availability of the dataset, database, and external AI services.
- The analytical findings are descriptive and do not establish causality.
- The project does not implement a real-time e-commerce data pipeline.

---

## Future Scope

Potential improvements include:

- Sales forecasting and demand prediction.
- Customer segmentation and RFM analysis.
- Customer churn prediction.
- Product recommendation systems.
- Seller performance benchmarking.
- Automated anomaly detection.
- More advanced agent collaboration.
- Real-time data integration.
- Model evaluation and response-quality benchmarking.
- Deployment using cloud infrastructure.

---

## Project Objective

The objective of MarketMind AI is to demonstrate the practical integration of Business Intelligence, data analytics, Generative AI, RAG, function calling, and multi-agent systems into a unified e-commerce decision-support application.

It showcases how structured business data and unstructured business knowledge can be combined to make analytical insights more accessible through natural-language interaction.

---

## Author

Developed as a portfolio project to explore the intersection of **Business Intelligence, Data Analytics, Generative AI, and Agentic AI**.

**MarketMind AI — Turning E-Commerce Data into Business Intelligence.**
