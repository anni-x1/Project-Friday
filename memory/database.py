import sqlite3
import os
from core.config import config

def init_db():
    os.makedirs(os.path.dirname(config.DATABASE_PATH), exist_ok=True)
    conn = sqlite3.connect(config.DATABASE_PATH)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS interactions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
            user_input TEXT,
            jarvis_response TEXT
        )
    ''')
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS preferences (
            key TEXT PRIMARY KEY,
            value TEXT
        )
    ''')
    conn.commit()
    conn.close()

def log_interaction(user_input: str, response: str):
    try:
        conn = sqlite3.connect(config.DATABASE_PATH)
        cursor = conn.cursor()
        cursor.execute("INSERT INTO interactions (user_input, jarvis_response) VALUES (?, ?)", (user_input, response))
        conn.commit()
        conn.close()
    except Exception as e:
        print(f"Database error: {e}")

# Initialize database on module load
init_db()
