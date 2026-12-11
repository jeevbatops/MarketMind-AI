import streamlit as st
from app.components.source_viewer import render_sources

def render_chat():
    st.title("MarketMind AI Assistant")
    st.caption("Ask questions about the historical Olist e-commerce data.")
    if "marketmind_messages" not in st.session_state:
        st.session_state.marketmind_messages = []

    for msg in st.session_state.marketmind_messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])
            render_sources(msg.get("sources", []))

    question = st.chat_input("Ask about revenue, delivery, products, or customers...")
    if question:
        st.session_state.marketmind_messages.append({"role": "user", "content": question})
        with st.chat_message("user"):
            st.markdown(question)
        with st.chat_message("assistant"):
            with st.spinner("Analyzing..."):
                try:
                    from src.ai.graph import run_marketmind
                    result = run_marketmind(question)
                    answer = result.get("answer", "No answer returned.")
                    sources = result.get("knowledge_sources", [])
                    st.markdown(answer)
                    render_sources(sources)
                    st.session_state.marketmind_messages.append({
                        "role": "assistant", "content": answer, "sources": sources
                    })
                except Exception as exc:
                    st.error(f"Assistant error: {exc}")
