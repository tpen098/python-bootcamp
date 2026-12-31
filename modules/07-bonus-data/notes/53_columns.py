import streamlit as st

left, right = st.columns(2)

with left:
    st.metric("Open", 4)

with right:
    st.metric("Done", 9)
