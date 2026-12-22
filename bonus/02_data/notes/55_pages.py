import streamlit as st


def show_tickets():
    st.title("Tickets")


def show_reports():
    st.title("Reports")


page = st.navigation([
    st.Page(show_tickets, title="Tickets"),
    st.Page(show_reports, title="Reports"),
])
page.run()
