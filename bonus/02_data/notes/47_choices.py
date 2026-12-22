import streamlit as st

department = st.selectbox(
    "Department", ["HR", "Legal", "Tech"]
)
priority = st.radio(
    "Priority", ["Low", "Medium", "High"]
)
tags = st.multiselect(
    "Tags", ["Laptop", "Printer", "Email"]
)

st.write(department, priority, tags)
