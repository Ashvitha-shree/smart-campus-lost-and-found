import streamlit as st
from repositories import found_item_repository, lost_item_repository
from services import found_item_service, lost_item_service
from ui import CATEGORIES, attempt, card

user = st.session_state.user
st.title("My Reports")
for tab, kind, repo in zip(st.tabs(["Lost", "Found"]), ("lost", "found"),
                           (lost_item_repository, found_item_repository)):
    with tab:
        for row in repo.by_owner(user.user_id):
            item_id = row[f"{kind}_item_id"]
            card(row, kind)
            if row["status"] not in ("LOST", "AVAILABLE", "UNAVAILABLE"):
                continue
            if row["status"] != "UNAVAILABLE":
                with st.expander("Edit"), st.form(f"edit{kind}{item_id}"):
                    name = st.text_input("Name", row["item_name"])
                    cat = st.selectbox("Category", CATEGORIES, CATEGORIES.index(row["category"]))
                    desc = st.text_area("Description", row["description"])
                    loc = st.text_input("Location", row["location"])
                    if st.form_submit_button("Save"):
                        def save():
                            lost_item_service.validate(name, cat, desc, loc, row[f"{kind}_date"])
                            repo.update(item_id, user.user_id, name, cat, desc, loc)
                        attempt(save, "Updated.")
            if kind == "lost":
                if st.button("Withdraw", key=f"w{item_id}"):
                    attempt(lambda: lost_item_service.withdraw(user, item_id), "Withdrawn.")
            else:
                new = "UNAVAILABLE" if row["status"] == "AVAILABLE" else "AVAILABLE"
                if st.button(f"Mark {new.lower()}", key=f"a{item_id}"):
                    attempt(lambda: found_item_service.set_availability(user, item_id, new), "Updated.")
