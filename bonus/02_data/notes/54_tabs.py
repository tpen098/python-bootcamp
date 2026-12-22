import streamlit as st

open_tab, done_tab = st.tabs(["Open", "Done"])

with open_tab:
    st.write("Printer jam")

with done_tab:
    st.write("New mouse")
