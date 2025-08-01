import streamlit as st
from add_update_ui import add_update_tab
from analytics_ui import analytics_tab
from analytics_by_month_ui import analytics_months_tab
from theme import apply_custom_theme

API_URL = "http://localhost:8000"

apply_custom_theme()

st.title("📊 Expense Management System")

tab1, tab2, tab3 = st.tabs(["➕ Add/Update", "📈 Analytics", "📅 Analytics by Month"])

with tab1:
    add_update_tab()

with tab2:
    analytics_tab()

with tab3:
    analytics_months_tab()