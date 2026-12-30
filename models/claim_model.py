from dataclasses import dataclass

@dataclass
class Claim:
    found_item_id: int
    claimant_id: int
    description: str
    lost_item_id: int | None = None
