import os
import sqlite3
from typing import Optional

from werkzeug.security import check_password_hash, generate_password_hash


DB_PATH = os.path.join(os.path.dirname(__file__), "users.db")


def _get_conn():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    with _get_conn() as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                password_hash TEXT NOT NULL,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP
            )
            """
        )


def create_user(username: str, password: str) -> bool:
    username = (username or "").strip()
    if not username or not password:
        return False

    pw_hash = generate_password_hash(password)
    try:
        with _get_conn() as conn:
            conn.execute(
                "INSERT INTO users (username, password_hash) VALUES (?, ?)",
                (username, pw_hash),
            )
        return True
    except sqlite3.IntegrityError:
        return False


def verify_user(username: str, password: str) -> bool:
    username = (username or "").strip()
    if not username or not password:
        return False

    with _get_conn() as conn:
        row = conn.execute(
            "SELECT password_hash FROM users WHERE username = ?",
            (username,),
        ).fetchone()
        if not row:
            return False
        return check_password_hash(row["password_hash"], password)


def user_exists(username: str) -> bool:
    username = (username or "").strip()
    if not username:
        return False

    with _get_conn() as conn:
        row = conn.execute(
            "SELECT 1 FROM users WHERE username = ?",
            (username,),
        ).fetchone()
        return row is not None


def get_user_id(username: str) -> Optional[int]:
    username = (username or "").strip()
    if not username:
        return None

    with _get_conn() as conn:
        row = conn.execute(
            "SELECT id FROM users WHERE username = ?",
            (username,),
        ).fetchone()
        return int(row["id"]) if row else None

