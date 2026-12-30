import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).parent / "chatbot.db"

def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    with get_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS chats (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                question TEXT NOT NULL,
                answer TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

def save_chat(question, answer):
    with get_connection() as conn:
        conn.execute(
            "INSERT INTO chats (question, answer) VALUES (?, ?)",
            (question, answer)
        )

def get_chats():
    with get_connection() as conn:
        return conn.execute(
            "SELECT * FROM chats ORDER BY id DESC"
        ).fetchall()
def delete_chat(chat_id):
    with get_connection() as conn:
        conn.execute(
            "DELETE FROM chats WHERE id = ?",
            (chat_id,)
        )
