import streamlit as st

hours = st.slider("Hours", 1, 24, 8)
rate = st.number_input("Rate", value=250)
rush = st.toggle("Rush job")

cost = hours * rate * (2 if rush else 1)
st.metric("Cost", f"PHP {cost:,}")
