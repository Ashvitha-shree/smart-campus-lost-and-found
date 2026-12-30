import os
from contextlib import contextmanager
import mysql.connector
from dotenv import load_dotenv

load_dotenv()

@contextmanager
def transaction():
    """One connection, one transaction: commit on success, else roll back."""
    conn = mysql.connector.connect(
        host=os.getenv("DB_HOST", "localhost"), port=int(os.getenv("DB_PORT", "3306")),
        user=os.getenv("DB_USER", "campus"), password=os.getenv("DB_PASSWORD", ""),
        database=os.getenv("DB_NAME", "smart_campus_lost_found"))
    cur = conn.cursor(dictionary=True, buffered=True)
    try:
        yield cur
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        cur.close()
        conn.close()

def fetch_all(sql, params=()):
    with transaction() as cur:
        cur.execute(sql, params)
        return cur.fetchall()

def execute(sql, params=()):
    with transaction() as cur:
        cur.execute(sql, params)
        return cur.lastrowid
