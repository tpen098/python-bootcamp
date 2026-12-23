import pandas as pd
import streamlit as st

sales = pd.read_csv("data/sales.csv")
companies = pd.read_csv("data/companies.csv")

st.line_chart(sales, x="Month")
st.scatter_chart(
    companies, x="Employees",
    y="Revenue", color="Sector",
)
