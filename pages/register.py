import streamlit as st
from services import user_service
from ui import attempt

st.title("Student Registration ")
with st.form("register"):
    name = st.text_input("Full name")
    email = st.text_input("College email")
    phone = st.text_input("Phone")
    dept = st.text_input("Department")
    year = st.selectbox("Year of study", [1, 2, 3, 4])
    pw = st.text_input("Password (8+ characters)", type="password")
    if st.form_submit_button("Register"):
        attempt(lambda: user_service.register(name, email, phone, dept, year, pw),
                "Registered. Now log in.")
