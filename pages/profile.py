from dataclasses import replace
import streamlit as st
from repositories import user_repository

user = st.session_state.user
st.title("My Profile")
with st.form("profile"):
    st.text(f"{user.email} · {user.role}")
    name = st.text_input("Full name", user.full_name)
    phone = st.text_input("Phone", user.phone)
    dept = st.text_input("Department", user.department)
    year = st.number_input("Year of study (0 = not applicable)", 0, 5, user.year_of_study or 0)
    if st.form_submit_button("Save"):
        if not (name.strip() and phone.strip() and dept.strip()):
            st.error("All fields are required.")
        else:
            user_repository.update_profile(user.user_id, name, phone, dept, year or None)
            st.session_state.user = replace(user, full_name=name, phone=phone,
                                            department=dept, year_of_study=year or None)
            st.success("Profile saved.")
