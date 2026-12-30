import uuid
from datetime import date
from pathlib import Path
from PIL import Image
from repositories import lost_item_repository as repo

def save_image(file):
    """Re-encode uploads: rejects non-images and strips metadata such as GPS."""
    if file is None:
        return None
    Path("uploads").mkdir(exist_ok=True)
    path = f"uploads/{uuid.uuid4().hex}.jpg"
    img = Image.open(file).convert("RGB")
    img.thumbnail((1200, 1200))
    img.save(path, "JPEG")
    return path

def validate(name, category, description, location, day):
    if not all(v.strip() for v in (name, category, description, location)):
        raise ValueError("All fields are required.")
    if day > date.today():
        raise ValueError("Date cannot be in the future.")

def report(item, image=None):
    validate(item.item_name, item.category, item.description, item.location, item.lost_date)
    item.image_path = save_image(image)
    return repo.create(item)

def withdraw(user, item_id):
    if item_id not in [r["lost_item_id"] for r in repo.by_owner(user.user_id) if r["status"] == "LOST"]:
        raise PermissionError("You can withdraw only your own open report.")
    repo.set_status(item_id, "WITHDRAWN")
