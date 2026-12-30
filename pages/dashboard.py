import streamlit as st
from repositories import claim_repository, found_item_repository, lost_item_repository

user = st.session_state.user
st.title("🎒 Campus Home")
a, b, c = st.columns(3)
a.metric("Items waiting to be claimed", len(found_item_repository.search(status="AVAILABLE")))
b.metric("Open lost reports", len(lost_item_repository.search(status="LOST")))
c.metric("Claims awaiting your review", len(claim_repository.reviewable(user)))
