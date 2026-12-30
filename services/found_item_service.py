from repositories import found_item_repository as repo
from services.lost_item_service import save_image, validate

def report(item, image=None):
    validate(item.item_name, item.category, item.description, item.location, item.found_date)
    item.image_path = save_image(image)
    return repo.create(item)

def set_availability(user, item_id, status):
    if status not in ("AVAILABLE", "UNAVAILABLE", "RETURNED"):
        raise ValueError("Unknown status.")
    own = {r["found_item_id"]: r["status"] for r in repo.by_owner(user.user_id)}
    finder_ok = own.get(item_id) in ("AVAILABLE", "UNAVAILABLE") and status != "RETURNED"
    if user.role != "admin" and not finder_ok:
        raise PermissionError("You cannot make this status change.")
    repo.set_status(item_id, status)
