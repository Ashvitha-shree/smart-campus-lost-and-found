import pandas as pd
import plotly.express as px
import streamlit as st
from database.connection import fetch_all
from repositories import found_item_repository, lost_item_repository, user_repository
from services import found_item_service, user_service
from ui import attempt

user = st.session_state.user
if user.role != "admin":
    st.stop()
st.title("Admin Dashboard")
users = user_repository.all_users()
lost, found = lost_item_repository.search(), found_item_repository.search()
claims = pd.DataFrame(fetch_all("SELECT claim_id, found_item_id, claimant_id, claim_status FROM claims"),
                      columns=["claim_id", "found_item_id", "claimant_id", "claim_status"])
counts = claims["claim_status"].value_counts()
stats = {"Users": len(users), "Lost": len(lost), "Found": len(found),
         "Returned": sum(r["status"] == "RETURNED" for r in found),
         **{s.title(): int(counts.get(s, 0)) for s in ("PENDING", "APPROVED", "REJECTED")}}
for col, (label, value) in zip(st.columns(len(stats)), stats.items()):
    col.metric(label, value)
st.plotly_chart(px.bar(x=list(stats), y=list(stats.values()), labels={"x": "", "y": "Count"}))

for tab, data in zip(st.tabs(["Users", "Lost", "Found", "Claims"]), (users, lost, found, claims)):
    tab.dataframe(data, hide_index=True)

with st.expander("Manage found-item status"), st.form("status"):
    item_id = st.number_input("Found item ID", 1, step=1)
    status = st.selectbox("Status", ["AVAILABLE", "UNAVAILABLE", "RETURNED"])
    if st.form_submit_button("Update"):
        attempt(lambda: found_item_service.set_availability(user, item_id, status), "Updated.")

with st.expander("Create staff account"), st.form("staff"):
    f = [st.text_input(x) for x in ("Name", "Email", "Phone", "Department")]
    pw = st.text_input("Password", type="password")
    if st.form_submit_button("Create"):
        attempt(lambda: user_service.register(*f, None, pw, "staff", user), "Staff created.")
