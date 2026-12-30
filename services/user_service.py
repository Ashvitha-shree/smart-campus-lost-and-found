import os
import re
import bcrypt
from mysql.connector import IntegrityError
from models.user_model import User
from repositories import user_repository as repo

def register(name, email, phone, dept, year, password, role="student", actor=None):
    email = email.strip().lower()
    if not all(str(v).strip() for v in (name, email, phone, dept, password)):
        raise ValueError("All fields are required.")
    if not re.fullmatch(r"[\w.+-]+@[\w-]+(\.[\w-]+)+", email):
        raise ValueError("Enter a valid email address.")
    if not 8 <= len(password.encode()) <= 72:
        raise ValueError("Password must be 8 to 72 bytes.")
    if role != "student" and (actor is None or actor.role != "admin"):
        raise PermissionError("Only an admin can create staff or admin accounts.")
    hashed = bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()
    try:
        return repo.create(name.strip(), email, phone, dept, year, hashed, role)
    except IntegrityError as exc:
        raise ValueError("That email is already registered.") from exc

def login(email, password):
    row = repo.by_email(email.strip().lower())
    pw = password.encode()
    if not row or len(pw) > 72 or not bcrypt.checkpw(pw, row.pop("password_hash").encode()):
        raise ValueError("Invalid email or password.")
    return User(**row)

def ensure_admin():
    """Create the first admin from .env, so no password is stored in SQL."""
    email, pw = os.getenv("ADMIN_EMAIL"), os.getenv("ADMIN_PASSWORD")
    if email and pw and not repo.by_email(email.lower()):
        system = User(0, "system", "", "", "", None, "admin")
        register("Administrator", email, "0000000000", "Admin", None, pw, "admin", system)
