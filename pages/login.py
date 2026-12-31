import streamlit as st
from services import user_service

st.title("🎓 Smart Campus Lost and Found")
st.write("Report it, find it, get it back.")
with st.form("login"):
    email = st.text_input("Institution email_ID")
    password = st.text_input("Password", type="password")
    if st.form_submit_button("Log in"):
        try:
            st.session_state.user = user_service.login(email, password)
            st.rerun()
        except ValueError as exc:
            st.error(str(exc))
