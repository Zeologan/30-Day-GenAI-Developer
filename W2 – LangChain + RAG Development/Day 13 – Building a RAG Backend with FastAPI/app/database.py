
import sqlite3

from app.config import DATABASE_PATH, STORAGE_DIR

def get_connection():

    STORAGE_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    connection = sqlite3.connect(
        str(DATABASE_PATH)
    )

    connection.row_factory = sqlite3.Row

    return connection

def initialize_database():

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS messages (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            conversation_id TEXT NOT NULL,

            username TEXT NOT NULL,

            role TEXT NOT NULL,

            content TEXT NOT NULL,

            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP

        )
    """)

    cursor.execute("""
        CREATE INDEX IF NOT EXISTS
        idx_messages_conversation
        ON messages(username, conversation_id)
    """)

    connection.commit()

    connection.close()

def save_message(
    conversation_id: str,
    username: str,
    role: str,
    content: str
):

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO messages (
            conversation_id,
            username,
            role,
            content
        )
        VALUES (?, ?, ?, ?)
    """, (
        conversation_id,
        username,
        role,
        content
    ))

    connection.commit()

    connection.close()

def get_chat_history(
    conversation_id: str,
    username: str
):

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""
        SELECT role, content, created_at
        FROM messages
        WHERE conversation_id = ?
        AND username = ?
        ORDER BY id ASC
    """, (
        conversation_id,
        username
    ))

    messages = [
        dict(row)
        for row in cursor.fetchall()
    ]

    connection.close()

    return messages