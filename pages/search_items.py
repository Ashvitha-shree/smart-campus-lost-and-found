import streamlit as st
from repositories import found_item_repository, lost_item_repository
from ui import CATEGORIES, card

st.title("Search Items")

def clear():
    for key in ("q", "cat", "loc", "day", "status"):
        st.session_state.pop(key, None)

kind = st.radio("Show", ["found", "lost"], horizontal=True, on_change=clear)
name = st.text_input("Item name", key="q")
a, b, c, d = st.columns(4)
category = a.selectbox("Category", ["", *CATEGORIES], key="cat")
location = b.text_input("Location", key="loc")
day = c.date_input("Date", value=None, key="day")
statuses = ["AVAILABLE", "RETURNED", "UNAVAILABLE"] if kind == "found" else ["LOST", "RETURNED", "WITHDRAWN"]
status = d.selectbox("Status", ["", *statuses], key="status")
st.button("Clear filters", on_click=clear)

repo = found_item_repository if kind == "found" else lost_item_repository
rows = repo.search(name, category, location, day, status)
if not rows:
    st.info("No matching items.")
cols = st.columns(3)
for i, row in enumerate(rows):
    with cols[i % 3]:
        card(row, kind)
