import streamlit as st
from src.components.header import render_header
from src.calculations.example import get_sample_df

st.set_page_config(page_title="Home", page_icon="🏠")
render_header()

st.header("Home")
df = get_sample_df()
st.dataframe(df)