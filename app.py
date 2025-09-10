import streamlit as st
from src.state import init_state
from src.components.header import render_header

st.set_page_config(page_title="My Streamlit App", layout="wide")
init_state()
render_header()

st.title("Welcome")
st.write("This is the main entry point. Use the Pages menu (left) to navigate.")