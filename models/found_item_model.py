from dataclasses import dataclass
from datetime import date

@dataclass
class FoundItem:
    finder_id: int
    item_name: str
    category: str
    description: str
    found_date: date
    location: str
    image_path: str | None = None
