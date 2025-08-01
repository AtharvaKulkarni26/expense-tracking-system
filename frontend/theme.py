# theme.py
import streamlit as st

def apply_custom_theme():
    st.markdown("""
        <style>
        .stApp {
            background-color: #1e1e1e;
            color: #ffffff;
        }

        /* Tabs */
        .stTabs [data-baseweb="tab"] {
            background-color: #2b2b2b;
            color: #ffffff;
            border: 1px solid #444;
            border-radius: 5px 5px 0 0;
        }

        .stTabs [aria-selected="true"] {
            background-color: #3a3a3a;
            color: #00ffcc;
        }

        /* Card-like containers */
        .custom-box {
            background-color: #2a2a2a;
            padding: 20px;
            border-radius: 10px;
            box-shadow: 0 0 10px rgba(0,0,0,0.5);
            margin-bottom: 20px;
        }
        </style>
    """, unsafe_allow_html=True)
