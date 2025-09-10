import streamlit as st

def init_state():
    if "counter" not in st.session_state:
        st.session_state.counter = 0