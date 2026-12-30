"""Functions taking `cur` run inside the caller's transaction."""
from database.connection import fetch_all

SELECT = ("SELECT c.*, f.item_name, f.finder_id, f.description AS found_description "
          "FROM claims c JOIN found_items f USING (found_item_id) ")

def lock_found(cur, found_id):
    cur.execute("SELECT * FROM found_items WHERE found_item_id=%s FOR UPDATE", (found_id,))
    return cur.fetchone()

def get(cur, claim_id):
    cur.execute("SELECT * FROM claims WHERE claim_id=%s FOR UPDATE", (claim_id,))
    return cur.fetchone()

def owns_lost(cur, lost_id, user_id):
    cur.execute("SELECT 1 FROM lost_items WHERE lost_item_id=%s AND user_id=%s AND status='LOST'",
                (lost_id, user_id))
    return cur.fetchone() is not None

def insert(cur, c):
    cur.execute("INSERT INTO claims (found_item_id,claimant_id,description,lost_item_id) "
                "VALUES (%s,%s,%s,%s)",
                (c.found_item_id, c.claimant_id, c.description, c.lost_item_id))
    return cur.lastrowid

def decide(cur, claim_id, status, reviewer_id, remarks):
    cur.execute("UPDATE claims SET claim_status=%s, reviewer_id=%s, remarks=%s WHERE claim_id=%s",
                (status, reviewer_id, remarks, claim_id))

def close_item(cur, claim, reviewer_id):
    cur.execute("UPDATE found_items SET status='RETURNED' WHERE found_item_id=%s",
                (claim["found_item_id"],))
    cur.execute("UPDATE lost_items SET status='RETURNED' WHERE lost_item_id=%s",
                (claim["lost_item_id"],))
    cur.execute("UPDATE claims SET claim_status='REJECTED', reviewer_id=%s, "
                "remarks='Another claim was approved' "
                "WHERE found_item_id=%s AND claim_status='PENDING'",
                (reviewer_id, claim["found_item_id"]))

def mine(user_id):
    # claimant view: no found_description, which would leak ownership details
    return fetch_all("SELECT c.claim_id, f.item_name, c.claim_status, c.remarks, c.submitted_at "
                     "FROM claims c JOIN found_items f USING (found_item_id) "
                     "WHERE c.claimant_id=%s ORDER BY c.submitted_at DESC", (user_id,))

def reviewable(user):
    if user.role == "admin":
        return fetch_all(SELECT + "WHERE c.claim_status='PENDING'")
    return fetch_all(SELECT + "WHERE c.claim_status='PENDING' AND c.claimant_id<>%s "
                     "AND (f.finder_id=%s OR c.assigned_staff_id=%s)",
                     (user.user_id,) * 3)

def assign(cur, claim_id, staff_id):
    cur.execute("UPDATE claims SET assigned_staff_id=%s WHERE claim_id=%s AND claim_status='PENDING'",
                (staff_id, claim_id))
