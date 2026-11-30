import sqlite3
from pathlib import Path

# Define the location of the SENTINEL database

BASE_DIR = Path(__file__).resolve().parent.parent

DATABASE_PATH = BASE_DIR / "data" / "sentinel.db"

def get_connection():
    """Connect to the SENTINEL SQLite database."""

    DATABASE_PATH.parent.mkdir(parents=True, exist_ok=True)

    connection = sqlite3.connect(DATABASE_PATH)

    return connection

def initialize_database():
    """Create the investigations table if it doesn't exist."""

    connection = get_connection()

    try:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS investigations (

                id INTEGER PRIMARY KEY AUTOINCREMENT,

                reference TEXT UNIQUE NOT NULL,

                title TEXT NOT NULL,

                description TEXT,

                status TEXT NOT NULL DEFAULT 'Open',

                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP

            )
        """)

        connection.commit()

    finally:
        connection.close()