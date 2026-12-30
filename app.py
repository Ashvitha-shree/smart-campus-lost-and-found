import streamlit as st
from services import user_service

st.set_page_config(page_title="Campus Lost and Found", page_icon="🎒", layout="wide")

@st.cache_resource
def bootstrap():
    user_service.ensure_admin()

bootstrap()
user = st.session_state.get("user")

def page(name, title):
    return st.Page(f"pages/{name}.py", title=title)

if not user:
    pages = [page("login", "Login"), page("register", "Register")]
else:
    pages = [page("dashboard", "Home"), page("search_items", "Search"),
             page("claim_items", "Claims"), page("report_found", "Report Found"),
             page("my_reports", "My Reports"), page("profile", "Profile")]
    if user.role == "student":
        pages.insert(3, page("report_lost", "Report Lost"))
    if user.role == "admin":
        pages.append(page("admin_dashboard", "Admin"))

current = st.navigation(pages)
if user:
    st.sidebar.text(f"{user.full_name} ({user.role})")
    if st.sidebar.button("Logout"):
        st.session_state.clear()
        st.rerun()
current.run()
