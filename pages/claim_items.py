import streamlit as st
from models.claim_model import Claim
from repositories import claim_repository, found_item_repository, lost_item_repository, user_repository
from services import claim_service
from ui import ICONS, attempt

user = st.session_state.user
st.title("Claims")

if user.role == "student":
    st.subheader("Submit a claim")
    items = {r["found_item_id"]: r for r in found_item_repository.search(status="AVAILABLE")
             if r["finder_id"] != user.user_id}
    lost = {r["lost_item_id"]: r["item_name"] for r in lost_item_repository.by_owner(user.user_id)
            if r["status"] == "LOST"}
    with st.form("claim"):
        found_id = st.selectbox("Found item", items, format_func=lambda i:
                                f"#{i} {items[i]['item_name']} at {items[i]['location']}")
        lost_id = st.selectbox("Matching lost report (optional)", [None, *lost],
                               format_func=lambda i: lost.get(i, "None"))
        proof = st.text_area("Ownership proof (register number, marks, contents)")
        if st.form_submit_button("Submit claim") and found_id:
            attempt(lambda: claim_service.submit(Claim(found_id, user.user_id, proof, lost_id)),
                    "Claim submitted.")

st.subheader("To review")
staff = {u["user_id"]: u["full_name"] for u in user_repository.all_users() if u["role"] == "staff"}
for c in claim_repository.reviewable(user):
    cid = c["claim_id"]
    with st.container(border=True):
        st.text(f"Claim #{cid}: {c['item_name']}")
        st.text("Finder's details: " + c["found_description"])
        st.text("Claimant's proof: " + c["description"])
        remarks = st.text_input("Remarks", key=f"r{cid}")
        a, b = st.columns(2)
        for col, label, ok in ((a, "Approve", True), (b, "Reject", False)):
            if col.button(label, key=f"{label}{cid}"):
                attempt(lambda: claim_service.review(user, cid, ok, remarks), f"{label} saved.")
        if user.role == "admin" and staff:
            who = st.selectbox("Assign to staff", staff, format_func=staff.get, key=f"s{cid}")
            if st.button("Assign", key=f"as{cid}"):
                attempt(lambda: claim_service.assign(user, cid, who), "Assigned.")

st.subheader("My claims")
for c in claim_repository.mine(user.user_id):
    st.text(f"{ICONS[c['claim_status']]} #{c['claim_id']} {c['item_name']}: "
            f"{c['claim_status']} {c['remarks'] or ''}")
