from dataclasses import dataclass

@dataclass(frozen=True)
class User:
    user_id: int
    full_name: str
    email: str
    phone: str
    department: str
    year_of_study: int | None
    role: str
