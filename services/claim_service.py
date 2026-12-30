from mysql.connector import IntegrityError
from database.connection import transaction
from repositories import claim_repository as repo

def submit(claim):
    if not claim.description.strip():
        raise ValueError("Describe how you can prove ownership.")
    try:
        with transaction() as cur:
            item = repo.lock_found(cur, claim.found_item_id)
            if not item or item["status"] != "AVAILABLE":
                raise ValueError("This item is not available for claims.")
            if item["finder_id"] == claim.claimant_id:
                raise ValueError("You cannot claim an item you reported.")
            if claim.lost_item_id and not repo.owns_lost(cur, claim.lost_item_id, claim.claimant_id):
                raise PermissionError("That lost report is not yours or is closed.")
            return repo.insert(cur, claim)
    except IntegrityError as exc:
        raise ValueError("You already have an active claim for this item.") from exc

def review(reviewer, claim_id, approve, remarks=""):
    with transaction() as cur:
        claim = repo.get(cur, claim_id)
        if not claim:
            raise ValueError("Claim not found.")
        item = repo.lock_found(cur, claim["found_item_id"])
        allowed = reviewer.role == "admin" or reviewer.user_id in (
            item["finder_id"], claim["assigned_staff_id"])
        if not allowed or reviewer.user_id == claim["claimant_id"]:
            raise PermissionError("You are not authorized to review this claim.")
        if claim["claim_status"] != "PENDING" or (approve and item["status"] != "AVAILABLE"):
            raise ValueError("This claim can no longer be reviewed that way.")
        repo.decide(cur, claim_id, "APPROVED" if approve else "REJECTED", reviewer.user_id, remarks)
        if approve:
            repo.close_item(cur, claim, reviewer.user_id)

def assign(admin, claim_id, staff_id):
    if admin.role != "admin":
        raise PermissionError("Only an admin can assign claims.")
    with transaction() as cur:
        repo.assign(cur, claim_id, staff_id)
