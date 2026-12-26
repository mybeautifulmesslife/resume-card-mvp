import sqlite3
from pathlib import Path
from contextlib import closing

DB_PATH = Path.home() / ".resume-card" / "cards.db"


def open_database():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    connection = sqlite3.connect(DB_PATH)

    connection.execute("""
        CREATE TABLE IF NOT EXISTS cards (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            content TEXT NOT NULL,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        )
    """)

    connection.commit()
    return connection


def save_card(content):
    with closing(open_database()) as connection:
        connection.execute(
            "INSERT INTO cards (content) VALUES (?)",
            (content,)
        )
        connection.commit()


def load_latest_card():
    with closing(open_database()) as connection:
        result = connection.execute(
            "SELECT content FROM cards ORDER BY id DESC LIMIT 1"
        ).fetchone()

        return result[0] if result else None