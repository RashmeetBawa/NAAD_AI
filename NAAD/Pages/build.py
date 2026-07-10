import streamlit as st
import json
import os

st.set_page_config(page_title="Building Your Companion", page_icon="🧠")

st.title("🧠 Building Your Companion")

st.markdown("""
Give me a few seconds...

I'm not just creating an AI.

I'm learning how to understand you.
""")

# -----------------------------
# Collect Information
# -----------------------------

human_model = {

    "user": {

        "name":