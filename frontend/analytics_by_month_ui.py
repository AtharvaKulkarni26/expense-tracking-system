import streamlit as st
from datetime import datetime
import requests
import pandas as pd
import plotly.express as px


API_URL = "http://localhost:8000"


def analytics_months_tab():
    response = requests.get(f"{API_URL}/monthly_summary/")
    monthly_summary = response.json()

    df = pd.DataFrame(monthly_summary)
    df.rename(columns={
        "expense_month": "Month Number",
        "month_name": "Month Name",
        "total": "Total"
    }, inplace=True)
    df_sorted = df.sort_values(by="Month Number", ascending=False)
    df_sorted.set_index("Month Number", inplace=True)

    month_order = [
        "January", "February", "March", "April", "May", "June",
        "July", "August", "September", "October", "November", "December"
    ]

    st.subheader("📆 Expense Breakdown By Months")

    bar_fig = px.bar(
        df_sorted,
        x="Month Name",
        y="Total",
        color_discrete_sequence=["green"],
        category_orders={"Month Name": month_order}
    )
    st.plotly_chart(bar_fig, use_container_width=True)

   # st.bar_chart(data=df_sorted.set_index("Month Name")['Total'], width=0, height=0, use_container_width=True)

    df_sorted["Total"] = df_sorted["Total"].map("{:.2f}".format)

    st.table(df_sorted.sort_index())

