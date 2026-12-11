import streamlit as st

def render_bar_chart(data, x, y, title):
    st.subheader(title)
    if data is None or data.empty or x not in data or y not in data:
        st.info("No chart data available.")
        return
    st.bar_chart(data.set_index(x)[[y]])

def render_line_chart(data, x, y, title):
    st.subheader(title)
    if data is None or data.empty or x not in data or y not in data:
        st.info("No chart data available.")
        return
    st.line_chart(data.set_index(x)[[y]])
