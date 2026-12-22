import pandas as pd
import streamlit as st

file = st.file_uploader("Tickets", type="csv")

if file is not None:
    tickets = pd.read_csv(file)
    st.dataframe(tickets)
