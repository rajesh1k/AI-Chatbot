
import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent.parent
DATABASE_PATH = BASE_DIR / "chatbot.db"


def get_connection():
    connection = sqlite3.connect(DATABASE_PATH)
    connection.row_factory = sqlite3.Row
    return connection


def create_conversation(conversation_id):
    with get_connection() as connection:
        connection.execute(
            """
            INSERT INTO conversations (conversation_id)
            VALUES (?)
            """,
            (conversation_id,)
        )


def get_previous_response_id(conversation_id):
    with get_connection() as connection:
        cursor = connection.execute(
            """
            SELECT previous_response_id
            FROM conversations
            WHERE conversation_id = ?
            """,
            (conversation_id,)
        )
        result = cursor.fetchone()

        return result["previous_response_id"] if result else None


def save_message(conversation_id, role, content):
    with get_connection() as connection:
        connection.execute(
            """
            INSERT INTO messages (conversation_id, role, content)
            VALUES (?, ?, ?)
            """,
            (conversation_id, role, content)
        )


def update_previous_response_id(conversation_id, response_id):
    with get_connection() as connection:
        connection.execute(
            """
            UPDATE conversations
            SET previous_response_id = ?
            WHERE conversation_id = ?
            """,
            (response_id, conversation_id)
        )

def init_db():
    with get_connection() as connection:

        connection.execute("""
            CREATE TABLE IF NOT EXISTS conversations (
                conversation_id TEXT PRIMARY KEY,
                previous_response_id TEXT
            )
        """)

        connection.execute("""
            CREATE TABLE IF NOT EXISTS messages (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                conversation_id TEXT NOT NULL,
                role TEXT NOT NULL,
                content TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (conversation_id)
                    REFERENCES conversations(conversation_id)
            )
        """)

def get_conversation_history(conversation_id):
    with get_connection() as connection:
        cursor = connection.execute(
            """
            SELECT role, content
            FROM messages
            WHERE conversation_id = ?
            ORDER BY id ASC
            """,
            (conversation_id,)
        )

        return cursor.fetchall()

