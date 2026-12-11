import streamlit as st
from app.components.chat_interface import render_chat

st.set_page_config(page_title="MarketMind | AI Assistant", page_icon="🤖", layout="wide")
render_chat()
