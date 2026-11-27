
import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

DB_PATH = BASE_DIR / "UniSphere.db"


def get_connection():
    """Create and return a database connection."""
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON")
    return connection


def create_tables():

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            name TEXT NOT NULL,
            programme TEXT,
            year INTEGER,
            bio TEXT,
            skills TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS connection_requests (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            sender_id INTEGER NOT NULL,
            receiver_id INTEGER NOT NULL,
            status TEXT NOT NULL DEFAULT 'pending',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            UNIQUE(sender_id, receiver_id),
            FOREIGN KEY(sender_id) REFERENCES students(id)
                ON DELETE CASCADE,
            FOREIGN KEY(receiver_id) REFERENCES students(id)
                ON DELETE CASCADE,
            CHECK(sender_id != receiver_id),
            CHECK(status IN ('pending', 'accepted', 'rejected', 'cancelled'))
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS connections (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student1_id INTEGER NOT NULL,
            student2_id INTEGER NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            UNIQUE(student1_id, student2_id),
            FOREIGN KEY(student1_id) REFERENCES students(id)
                ON DELETE CASCADE,
            FOREIGN KEY(student2_id) REFERENCES students(id)
                ON DELETE CASCADE,
            CHECK(student1_id < student2_id)
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS posts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            author_id INTEGER NOT NULL,
            content TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY(author_id) REFERENCES students(id)
                ON DELETE CASCADE
        )
    """)

    cursor.execute("""
        CREATE INDEX IF NOT EXISTS idx_students_username
        ON students(username)
    """)

    cursor.execute("""
        CREATE INDEX IF NOT EXISTS idx_posts_author
        ON posts(author_id)
    """)

    cursor.execute("""
        CREATE INDEX IF NOT EXISTS idx_requests_receiver
        ON connection_requests(receiver_id, status)
    """)

    connection.commit()
    connection.close()


if __name__ == "__main__":

    create_tables()

    print("UniSphere database created successfully!")
    print("Database location:", DB_PATH)
