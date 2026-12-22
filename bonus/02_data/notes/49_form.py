import streamlit as st

with st.form("new_ticket"):
    title = st.text_input("Title")
    hours = st.slider("Hours", 1, 24, 2)
    sent = st.form_submit_button("Add ticket")

if sent:
    st.success(f"Added {title} ({hours} hours)")
