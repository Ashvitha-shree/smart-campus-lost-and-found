from database.connection import execute, fetch_all

COLS = "user_id, full_name, email, phone, department, year_of_study, role"

def create(name, email, phone, dept, year, pw_hash, role):
    return execute("INSERT INTO users (full_name,email,phone,department,year_of_study,"
                   "password_hash,role) VALUES (%s,%s,%s,%s,%s,%s,%s)",
                   (name, email, phone, dept, year, pw_hash, role))

def by_email(email):
    rows = fetch_all(f"SELECT {COLS}, password_hash FROM users WHERE email=%s", (email,))
    return rows[0] if rows else None

def all_users():
    return fetch_all(f"SELECT {COLS} FROM users ORDER BY user_id")

def update_profile(user_id, name, phone, dept, year):
    execute("UPDATE users SET full_name=%s, phone=%s, department=%s, year_of_study=%s "
            "WHERE user_id=%s", (name, phone, dept, year, user_id))
