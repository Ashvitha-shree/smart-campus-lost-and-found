import streamlit as st
from models.found_item_model import FoundItem
from services import found_item_service as service
from ui import CATEGORIES, attempt

st.title("Report a Found Item")
with st.form("found", clear_on_submit=False):
    name = st.text_input("Item name")
    category = st.selectbox("Category", CATEGORIES)
    description = st.text_area("Description / identifying details")
    day = st.date_input("Date found", max_value="today")
    location = st.text_input("Location")
    image = st.file_uploader("Photo", type=["jpg", "jpeg", "png"])
    if st.form_submit_button("Submit report"):
        item = FoundItem(st.session_state.user.user_id, name, category, description, day, location)
        attempt(lambda: service.report(item, image), "Report saved.")
