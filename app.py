import streamlit as st
import os
from components.header import render_header
from components.footer import render_footer
from utils.model_utils import generate_response
from config.model_config import PAGE_CONFIG

st.set_page_config(**PAGE_CONFIG)

def load_css():
    with open(os.path.join("static", "css", "custom.css"), "r") as f:
        css_content = f.read()
        st.markdown(f"<style>{css_content}</style>", unsafe_allow_html=True)

load_css()
render_header()

# No model loading needed; handled in utils
render_footer()