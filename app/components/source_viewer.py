import streamlit as st

def render_sources(sources):
    if not sources:
        return
    with st.expander("Sources and retrieval evidence"):
        for i, source in enumerate(sources, 1):
            if isinstance(source, dict):
                name = source.get("filename") or source.get("source") or "Knowledge-base document"
                st.markdown(f"**{i}. {name}**")
                if source.get("similarity") is not None:
                    st.caption(f"Similarity: {source['similarity']:.3f}")
                content = source.get("content") or source.get("text")
                if content:
                    st.write(content)
            else:
                st.write(f"{i}. {source}")
