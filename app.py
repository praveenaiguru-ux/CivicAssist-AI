import streamlit as st
from frontend.dashboard import render_app
st.set_page_config(page_title="CivicAssist AI", layout="wide")
render_app()
