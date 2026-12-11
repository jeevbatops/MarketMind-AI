# MarketMind AI Architecture

- **Data:** CSV datasets ingested into PostgreSQL with relational keys.
- **Analytics:** Approved Python functions execute deterministic SQL metrics.
- **Knowledge:** Project documentation is chunked, embedded, and indexed in FAISS.
- **AI:** Gemini handles language tasks and approved function calls.
- **Orchestration:** LangGraph routes analytics, RAG, and combined workflows.
- **Specialists:** CrewAI runs bounded analyst and research tasks.
- **UI:** Streamlit provides overview, analytics, and assistant pages.

Guardrails: do not invent metrics; preserve metric populations; ground RAG
claims in retrieved documentation; never present historical data as live.
