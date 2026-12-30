from dataclasses import dataclass
from datetime import date

@dataclass
class LostItem:
    user_id: int
    item_name: str
    category: str
    description: str
    lost_date: date
    location: str
    image_path: str | None = None
