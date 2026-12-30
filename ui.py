import os
import streamlit as st

CATEGORIES = ["ID Card", "Wallet", "Books", "Mobile Phone", "Earphones", "Keys", "Bag", "Other"]
ICONS = {"LOST": "🔴", "AVAILABLE": "🟢", "RETURNED": "✅", "WITHDRAWN": "⚪",
         "UNAVAILABLE": "⚪", "PENDING": "🟡", "APPROVED": "✅", "REJECTED": "❌"}

def attempt(action, success):
    try:
        action()
        st.success(success)
    except (ValueError, PermissionError) as exc:
        st.error(str(exc))
    except Exception as exc:
        print(exc)
        st.error("Something went wrong. Check the server logs.")

def card(row, kind):
    with st.container(border=True):
        st.text(f"{row['item_name']}  (#{row[kind + '_item_id']})")
        st.caption(f"{ICONS[row['status']]} {row['status']} · {row['category']} · {row[kind + '_date']}")
        st.text("Location: " + row["location"])
        if row.get("image_path") and os.path.exists(row["image_path"]):
            st.image(row["image_path"], width=200)
        if row.get("description"):
            with st.expander("Details"):
                st.text(row["description"])
