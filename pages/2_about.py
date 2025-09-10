import streamlit as st
from src.components.header import render_header

st.set_page_config(page_title="About", page_icon="ℹ️")
render_header()

st.header("About")
st.write("This page describes the app and how to use it.")